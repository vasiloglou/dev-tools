"""Read a milestone roadmap and its committed evidence from local Git snapshots."""

from collections import defaultdict
from graphlib import CycleError, TopologicalSorter
from hashlib import sha256
import json
import os
from pathlib import Path
import re
import runpy
import stat
import subprocess
import sys
from types import SimpleNamespace
import unicodedata


class Invalid(ValueError):
    """A request has no valid preview."""


def require(condition, message="invalid-manifest"):
    if not condition:
        raise Invalid(message)


def document(raw):
    def unique(pairs):
        result = dict(pairs)
        require(len(result) == len(pairs), "duplicate-key")
        return result

    def invalid_constant(_):
        raise Invalid("invalid-json")

    return json.loads(raw.decode("utf-8"), object_pairs_hook=unique, parse_constant=invalid_constant)


def fields(obj, *keys):
    return isinstance(obj, dict) and obj.keys() == set(keys)


def ident(value):
    require(isinstance(value, str) and re.fullmatch("[a-z0-9]+(?:-[a-z0-9]+)*", value))
    return value


def normalized(value):
    return unicodedata.normalize("NFC", value).casefold()


def path_name(value, *, scope=False):
    require(isinstance(value, str) and value and not re.search(r"[\x00-\x1f\x7f\\:*?\[\]]", value),
            "invalid-path")
    parts = (value.removesuffix("/") if scope else value).split("/")
    require(all(normalized(p) not in ("", ".", "..", ".git") and not p.endswith(".")
                for p in parts), "invalid-path")
    return value


def branch(value):
    require(isinstance(value, str) and value.startswith("refs/heads/"), "invalid-ref")
    path_name(value)
    require(not any(c in value for c in (" ", "~", "^", "@{", ".."))
            and all(not p.startswith(".") and not p.endswith(".lock") for p in value.split("/")),
            "invalid-ref")
    return value


def inside(scopes, path):
    return any(path == s or s.endswith("/") and path.startswith(s) for s in scopes)


def overlap(left, right):
    a, b = (normalized(s.rstrip("/")).split("/") for s in (left, right))
    return a[:len(b)] == b or b[:len(a)] == a


def selection(selected):
    if isinstance(selected, str):
        selected = selected.split(",")
    return None if selected is None else list(selected)


def decode(raw, *, selected):
    m = document(raw)
    require(fields(m, "version", "milestones", "outputs", "inputs") and type(m["version"]) is int
            and m["version"] == 1 and all(isinstance(m[k], list) for k in ("milestones", "outputs", "inputs"))
            and m["milestones"])
    slugs, topics, bases, outputs, paths = {}, set(), set(), {}, []
    for item in m["milestones"]:
        require(fields(item, "slug", "ref", "base", "writes"))
        slug, ref, base = ident(item["slug"]), branch(item["ref"]), item["base"]
        require(slug not in slugs and normalized(ref) not in topics, "duplicate-milestone")
        slugs[slug] = item
        topics.add(normalized(ref))
        if fields(base, "ref"):
            bases.add(normalized(branch(base["ref"])))
        else:
            require(fields(base, "output"))
            ident(base["output"])
        writes = item["writes"]
        require(isinstance(writes, dict) and "close" in writes and "phase-1" in writes)
        for unit, scopes in writes.items():
            require(unit == "close" or re.fullmatch(r"phase-[1-9][0-9]*", unit))
            require(isinstance(scopes, list) and scopes)
            for s in scopes:
                path_name(s, scope=True)
            require(len(set(map(normalized, scopes))) == len(scopes))
    require(not topics & bases, "ambiguous-ref")
    refs = topics | bases
    for ref in refs:
        parts = ref.split("/")
        require(not any("/".join(parts[:i]) in refs for i in range(3, len(parts))), "ambiguous-ref")
    selected = selection(selected)
    require(selected is None or (selected and set(selected) <= slugs.keys()
            and len(set(selected)) == len(selected)), "unknown-selection")

    def scoped(slug, unit, path):
        require(slug in slugs and unit in slugs[slug]["writes"], "unknown-unit")
        require(inside(slugs[slug]["writes"][unit], path_name(path)), "outside-writes")
        require(not any(overlap(path, prior) for prior in paths), "destination-conflict")
        paths.append(path)

    for out in m["outputs"]:
        require(fields(out, "id", "from", "unit", "path", "proof"))
        key = ident(out["id"])
        require(key not in outputs and out["proof"] in ("digest", "qualified", "decision"))
        scoped(out["from"], out["unit"], out["path"])
        outputs[key] = out
    edges, base_inputs = set(), set()
    for edge in m["inputs"]:
        require(isinstance(edge, dict))
        artifact = edge.get("mode") == "artifact"
        require(fields(edge, "to", "phase", "mode", "output", *(["dest"] if artifact else []))
                and edge["mode"] in ("base", "artifact"))
        slug, unit, key = edge["to"], edge["phase"], ident(edge["output"])
        require(key in outputs, "unknown-output " + key)
        require(slug in slugs and unit in slugs[slug]["writes"], "unknown-unit")
        require(outputs[key]["from"] != slug and (slug, unit, key) not in edges, "invalid-edge")
        edges.add((slug, unit, key))
        if artifact:
            scoped(slug, unit, edge["dest"])
        elif unit != "close":
            # The committed plan determines which numbered phase comes first.
            base_inputs.add((slug, key))
    spellings = {}
    for path in [*paths, *(scope for item in slugs.values() for scopes in item["writes"].values()
                           for scope in scopes)]:
        parts = path.rstrip("/").split("/")
        for i in range(1, len(parts) + 1):
            literal = "/".join(parts[:i])
            require(spellings.setdefault(normalized(literal), literal) == literal, "destination-conflict")
    for slug, item in slugs.items():
        if "output" in item["base"]:
            require((slug, item["base"]["output"]) in base_inputs, "invalid-base")
    return m


def graph(manifest, *, orders):
    """Order the dependencies among the milestones included in orders."""
    deps = {}
    for slug, units in orders.items():
        for i, unit in enumerate(units):
            deps[slug, unit] = [(slug, units[i-1])] if i else []
    producers = {o["id"]: (o["from"], o["unit"]) for o in manifest["outputs"]}
    for e in manifest["inputs"]:
        consumer = e["to"], e["phase"]
        producer = producers[e["output"]]
        if consumer in deps and producer in deps:
            deps[consumer].append(producer)
    try:
        return {key: deps[key] for key in TopologicalSorter(deps).static_order()}
    except CycleError:
        raise Invalid("cycle") from None


OID = re.compile(r"(?:[a-f0-9]{40}|[a-f0-9]{64})")


class Snapshot:
    def __init__(self, root):
        self.root = root
        self.cache = {}
        self.tips = {}
        self.trees = {}
        self.env = dict(PATH=os.defpath, LC_ALL="C", GIT_OPTIONAL_LOCKS="0",
                        GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull,
                        GIT_NO_LAZY_FETCH="1", GIT_ALLOW_PROTOCOL="", GIT_TERMINAL_PROMPT="0")

    def git(self, *args, fresh=False):
        if fresh or args not in self.cache:
            proc = subprocess.run(["git", "--no-replace-objects", "--literal-pathspecs", *args],
                                  cwd=self.root, env=self.env, stdin=subprocess.DEVNULL,
                                  capture_output=True, check=False)
            if proc.returncode > 1 and args[0] != "rev-parse":
                raise Invalid("git-read")
            self.cache[args] = None if proc.returncode else proc.stdout
        return self.cache[args]

    def resolve(self, ref, *, fresh=False):
        if not fresh and ref in self.tips:
            return self.tips[ref]
        if ref == "HEAD":
            data = self.git("rev-parse", "--verify", "--quiet", "HEAD^{commit}", fresh=fresh)
        else:
            data = self.git("for-each-ref", "--format=%(refname)%00%(objectname)%00%(objecttype)%00%(symref)",
                            ref, fresh=fresh)
            rows = [line.split(b"\0") for line in data.splitlines()]
            exact = [row for row in rows if os.fsdecode(row[0]) == ref]
            require(not exact or (len(exact) == 1 and exact[0][2:] == [b"commit", b""]), "ambiguous-ref")
            data = exact[0][1] if exact else None
        oid = data.decode("ascii").strip() if data else None
        require(oid is None or OID.fullmatch(oid), "invalid-revision")
        if not fresh:
            self.tips[ref] = oid
        return oid

    def ancestor(self, older, newer):
        return bool(isinstance(older, str) and OID.fullmatch(older) and newer
                    and self.resolve_object(older) and
                    self.git("merge-base", "--is-ancestor", older, newer) is not None)

    def resolve_object(self, oid):
        return self.git("rev-parse", "--verify", "--quiet", oid + "^{commit}") == (oid + "\n").encode()

    def entry(self, revision, path):
        if not revision:
            return None
        tree = revision
        parts = path.rstrip("/").split("/")
        for index, component in enumerate(parts):
            if tree not in self.trees:
                rows = self.git("ls-tree", "-z", tree).split(b"\0")
                entries = {}
                for row in filter(None, rows):
                    header, name = row.split(b"\t", 1)
                    mode, _, oid = header.decode("ascii").split()
                    literal = os.fsdecode(name)
                    entries.setdefault(normalized(literal), {})[literal] = mode, oid
                self.trees[tree] = entries
            aliases = self.trees[tree].get(normalized(component), {})
            require(not aliases or aliases.keys() == {component}, "path-alias")
            entry = aliases.get(component)
            if not entry:
                return None
            mode, tree = entry
            if mode != "040000":
                break
        return entry if index == len(parts) - 1 else (mode, None)

    def blob(self, rev, path):
        entry = self.entry(rev, path)
        if entry and entry[0] in ("100644", "100755") and entry[1]:
            return self.git("cat-file", "blob", entry[1])
        return None

    def bound(self, rev, pin, expected=None):
        if not isinstance(pin, dict) or not isinstance(pin.get("path"), str):
            return None
        path = path_name(pin["path"])
        if expected and path != expected:
            return None
        data = self.blob(rev, path)
        return data if data is not None and sha256(data).hexdigest() == pin.get("sha256") else None


def plan_order(data, writes):
    if data is None:
        phases = sorted((s for s in writes if s != "close"), key=lambda s: int(s[6:]))
    else:
        phases = ["phase-" + n for n in re.findall(r"^### Phase ([1-9][0-9]*)\b",
                                                    data.decode("utf-8"), re.M)]
        close = [line[len(b"dvt-close "):] for line in data.splitlines() if line.startswith(b"dvt-close ")]
        if close:
            require(len(close) == 1, "plan-order")
            declared = document(close[0])
            require(isinstance(declared, dict) and isinstance(declared.get("phases"), list), "plan-order")
            phases = declared["phases"]
    return [*phases, "close"]


def predicate(kind, data):
    if kind == "digest":
        return True
    try:
        value = document(data)
    except (UnicodeError, ValueError):
        return False
    if kind == "qualified":
        return value == {"decision": "qualified"}
    return value == {"decision": "supported"} or (
        fields(value, "decision", "reason") and value["decision"] == "refused"
        and isinstance(value["reason"], str) and bool(value["reason"].strip()))


def _native_snapshot(root, planning, slug, unit, tip, topic):
    """Called in an isolated interpreter with the installed plugin as its working directory."""
    root = Path(root)
    plugin = Path.cwd()
    scripts = plugin / "skills/process-phase/scripts"
    reader = scripts / "milestone_state.py"
    require(reader.resolve() == reader and reader.is_file(), "missing-native-reader")

    # Only replay the installed reader's Git observations. Some optional native
    # contracts need a coordinator or a live test replay and must wait here.
    def read_only(event, args):
        if event == "subprocess.Popen":
            executable, argv, cwd, _ = args
            argv = [os.fsdecode(word) for word in argv]
            words = argv[1:]
            if words[:2] == ["-C", str(root)]:
                words = words[2:]
            if words[:1] == ["--no-replace-objects"]:
                words = words[1:]
            require(executable == "git" and (cwd and Path(cwd) == root or argv[1:3] == ["-C", str(root)])
                    and words and (words[0] in {"cat-file", "ls-tree", "log", "merge-base",
                                                "rev-list", "rev-parse", "diff-tree"}
                                   or words == ["branch", "--show-current"])
                    and not any(w.startswith("--output") or w in {"--textconv", "--ext-diff", "--filters"}
                                for w in words), "native-read")
        elif event == "open":
            name, _, flags = args
            if isinstance(name, (str, bytes)):
                path = Path(os.fsdecode(name)).resolve()
                require(not path.is_relative_to(root) and
                        (path.is_relative_to(plugin) or path.is_relative_to(Path(os.__file__).resolve().parent)),
                        "native-read")
            elif isinstance(name, int) and (flags & os.O_ACCMODE) == os.O_WRONLY:
                require(stat.S_ISFIFO(os.fstat(name).st_mode), "native-read")
                return
            require(not flags & (os.O_CREAT | os.O_TRUNC | os.O_RDWR | os.O_WRONLY), "native-read")
        elif event.startswith(("socket.", "sqlite3.connect", "fcntl.", "os.exec", "os.spawn")) or event in {
            "os.system", "os.remove", "os.rename", "os.rmdir", "os.mkdir", "os.chmod", "os.link",
            "os.symlink", "os.truncate", "os.utime",
        }:
            raise Invalid("native-read")

    sys.addaudithook(read_only)
    api = runpy.run_path(str(reader))
    # Use the installed phase tool for the reader's adoption and prerequisite
    # policy, under the same isolated, read-only interpreter as the reader.
    tool = scripts / "phase_tool.py"
    require(tool.resolve() == tool and tool.is_file(), "missing-native-reader")
    checkout = api["Checkout"](root, SimpleNamespace(**runpy.run_path(str(tool))), revision=tip)
    milestone = api["Milestone"](checkout, planning, slug, unit)
    binding = milestone.binding(tip)
    fact = dict(project=checkout.project, slug=slug, unit=unit, tip=tip, plan_sha256=binding["plan_sha256"])
    if any(name[4:] == unit + ".md" for name in milestone.inventory(tip)):
        try:
            proof = milestone.completion()
        except api["Refusal"]:
            return dict(fact, wait="record")
        state = proof.state
        details = proof.details
        fact["record"] = dict(path=f"{milestone.home}/{details['record']}", revision=details["record_revision"],
                              sha256=details["record_sha256"])
    else:
        state = milestone.state(tip)
        if state.status != "ready":
            fact["wait"] = "verify"
    require(state.binding == binding and "refs/heads/" + state.receipt["branch"] == topic, "native-binding")
    return fact


def installed_fact(db, plugin, planning, slug, unit, tip, topic):
    entry = Path(__file__).resolve()
    if (not plugin or plugin.is_relative_to(db.root)
            or plugin / "skills/process-roadmap/scripts/roadmap.py" != entry):
        return None
    # Keep the host's environment untouched and project import paths out of the
    # interpreter. Only this installation supplies Python code to the reader.
    run = ("import json,runpy,sys\n"
           "read = runpy.run_path(sys.argv[1])['_native_snapshot']\n"
           "print(json.dumps(read(*sys.argv[2:])))")
    env = dict(db.env, GIT_CONFIG_PARAMETERS="'core.fsmonitor=false' 'log.showSignature=false'")
    result = subprocess.run([sys.executable, "-I", "-S", "-B", "-c", run, str(entry), str(db.root),
                             planning, slug, unit, tip, topic], cwd=plugin, env=env, timeout=60,
                            stdin=subprocess.DEVNULL, capture_output=True)
    return document(result.stdout) if result.returncode == 0 else None


class Evidence:
    """Keep the accepted prefix and its proven outputs for one observation."""

    def __init__(self, db, manifest, planning, observer, plugin):
        self.db, self.planning, self.plugin = db, planning, plugin
        self.native = set()
        self.verify = observer.get("verify")
        new = observer.get("new")
        self.new = new if isinstance(new, (list, tuple, set)) else ()
        self.items = {m["slug"]: m for m in manifest["milestones"]}
        self.inputs, self.outputs = defaultdict(list), defaultdict(list)
        for e in manifest["inputs"]:
            self.inputs[e["to"], e["phase"]].append(e)
        for o in manifest["outputs"]:
            key = o["from"], o["unit"]
            self.outputs[key].append(o)
        self.orders, self.plans, self.revisions = {}, {}, {}
        self.records, self.proofs, self.reasons, self.links = {}, {}, {}, {}
        self.facts = {}
        self.record_history = {}
        self.proof_history = {}
        roots = db.git("rev-list", "--max-parents=0", db.tips["HEAD"]).splitlines()
        full_history = db.git("rev-parse", "--is-shallow-repository").strip() == b"false"
        self.project = roots[0].decode() if len(roots) == 1 and full_history else None
        for item in self.items.values():
            db.resolve(item["ref"])
            if "ref" in item["base"]:
                db.resolve(item["base"]["ref"])
        for slug, item in self.items.items():
            tip = db.tips[item["ref"]]
            if tip is None and slug in self.new:
                if "output" in item["base"]:
                    continue  # Its starting revision needs a verified producer record.
                tip = self.base(slug)
            self.set_plan(slug, tip)

    def folder(self, slug):
        return f"{self.planning}/milestones/{slug}"

    def check_paths(self, slug, tip):
        paths = {s for scopes in self.items[slug]["writes"].values() for s in scopes}
        for unit in self.items[slug]["writes"]:
            paths.update(o["path"] for o in self.outputs[slug, unit])
            paths.update(e["dest"] for e in self.inputs[slug, unit] if "dest" in e)
        for path in paths:
            for rev in {self.db.tips["HEAD"], tip}:
                entry = self.db.entry(rev, path)
                require(not entry or entry[0] not in ("120000", "160000"), "invalid-path")
            current = self.db.root
            for part in path.rstrip("/").split("/"):
                current = current / part
                require(not current.is_symlink(), "invalid-path")

    def set_plan(self, slug, tip):
        self.check_paths(slug, tip)
        path = f"{self.folder(slug)}/notes/{slug}-plan.md"
        plan = self.db.blob(tip, path)
        item = self.items[slug]
        order = plan_order(plan, item["writes"])
        require(len(order) == len(item["writes"]) and set(order) == item["writes"].keys(), "plan-order")
        base = item["base"]
        if plan is not None and "output" in base:
            first_inputs = self.inputs[slug, order[0]]
            require(any(e["mode"] == "base" and e["output"] == base["output"] for e in first_inputs),
                    "invalid-base")
        self.plans[slug] = sha256(plan).hexdigest() if plan is not None else None
        self.orders[slug] = order
        self.revisions[slug] = tip

    def base(self, slug):
        base = self.items[slug]["base"]
        if "ref" in base:
            return self.db.tips[base["ref"]]
        proof = self.proofs.get(base["output"])
        return proof["record"]["revision"] if proof else None

    def fact(self, slug, unit, tip):
        key = slug, unit, tip
        if key not in self.facts:
            try:
                approval = f"{self.folder(slug)}/notes/{unit}-approval.json"
                if (tip and unit != "close"
                        and self.db.git("log", "-1", "--full-history", "--no-show-signature", "--format=%H", tip, "--", approval)):
                    self.native.add(key)
                    self.facts[key] = installed_fact(self.db, self.plugin, self.planning, *key,
                                                     self.items[slug]["ref"])
                else:
                    self.facts[key] = self.verify(*key) if callable(self.verify) and tip else None
            except (OSError, ValueError, LookupError, subprocess.SubprocessError):
                self.facts[key] = None
        fact = self.facts[key]
        if (isinstance(fact, dict) and self.project and fact.get("project") == self.project
                and fact.get("slug") == slug and fact.get("unit") == unit and fact.get("tip") == tip):
            return fact
        return {}

    def gate(self, slug, unit, tip, fact):
        folder = self.folder(slug)
        if not self.plans[slug]:
            return "plan"
        if not fact:
            return "verify"
        if fact.get("plan_sha256") != self.plans[slug]:
            return "plan-ruling"
        if (slug, unit, tip) in self.native:
            return fact.get("wait")
        for key, reason in (("review", "plan-review"), ("ruling", "plan-ruling")):
            pin = fact.get(key)
            if not fields(pin, "path", "sha256") or self.db.bound(tip, pin) is None:
                return reason
        if unit != "close":
            spec = self.db.blob(tip, f"{folder}/notes/{unit}-spec.md")
            if spec is None:
                return "spec"
            pin = fact.get("spec_ruling")
            if (not fields(pin, "path", "sha256", "spec_sha256")
                    or pin["spec_sha256"] != sha256(spec).hexdigest()
                    or self.db.bound(tip, pin) is None):
                return "spec-ruling"
        return None

    def base_inputs(self, base, links):
        """Require the proof and bytes on the starting base, even after a topic merge."""
        return all(base and self.db.ancestor(link["record"]["revision"], base)
                   and self.db.bound(base, link) is not None for link in links if link["mode"] == "base")

    def input_links(self, key, tip, *, historical=False, revisions=None):
        links = []
        for edge in self.inputs[key]:
            name = edge["output"]
            proof = (self.proofs.get(name) if revisions is None
                     else self.proof_history.get((name, revisions.get(name))))
            if not proof or not tip:
                continue
            if edge["mode"] == "base":
                if (not self.db.ancestor(proof["record"]["revision"], tip)
                        or self.db.bound(tip, proof) is None):
                    continue
            else:
                entry = self.db.entry(tip, edge["dest"])
                if (entry or historical) and self.db.bound(tip, dict(path=edge["dest"], sha256=proof["sha256"])) is None:
                    continue
            links.append(dict(output=name, mode=edge["mode"], dest=edge.get("dest", proof["path"]), **proof))
        return links

    def numbered(self, slug, unit, tip):
        folder = self.folder(slug)
        # Include removed names so deleting a competing child cannot hide a fork.
        names = self.db.git("log", "--full-history", "-m", "--format=", "--no-renames",
                            "--diff-filter=A", "--name-only", "-z", tip, "--", folder).split(b"\0")
        pattern = re.compile(re.escape(folder) + r"/([0-9]{3,})-" + re.escape(unit) + r"\.md")
        return sorted({(int(m[1]), m[0]) for name in names
                       if (m := pattern.fullmatch(os.fsdecode(name)))})

    def unique_record(self, key, tip, pin):
        # A branch merge may carry two rulings for different bytes at the same
        # numbered path. Counting distinct filenames alone would miss this fork.
        rev, path = pin["revision"], pin["path"]
        changes = self.db.git("log", "--full-history", "--no-show-signature", "--format=%H",
                              tip, "--", path).splitlines()
        for oid in changes:
            other = oid.decode()
            if other == rev:
                continue
            if (*key, rev) in self.native:
                # The native reader verifies the record before the roadmap marker is attached.
                if self.db.entry(other, path) is None or self.db.ancestor(other, rev):
                    continue
            if self.db.bound(other, pin) is None:
                return False
            if (*key, rev) not in self.native:
                prior = self.fact(*key, other).get("record")
                if isinstance(prior, dict) and prior.get("path") == path and prior != pin:
                    return False
        return True

    def successor(self, key, tip, pin, body, current):
        slug, unit = key
        rev = pin["revision"]
        authority = body["supersedes"]
        require(fields(authority, "record", "check", "ruling"))
        prior = authority["record"]
        require(fields(prior, "revision", "path", "sha256") and prior["revision"] != rev
                and self.db.ancestor(prior["revision"], rev)
                and self.db.entry(prior["revision"], pin["path"]) is None)
        closed = unit == "close"
        if not closed:
            # Only a strictly later close can inherit this successor.
            for _, path in self.numbered(slug, "close", tip):
                additions = self.db.git("log", "--full-history", "-m", "--no-renames", "--diff-filter=A",
                                        "--no-show-signature", "--format=%H", tip, "--", path)
                if any(oid == rev or not self.db.ancestor(rev, oid) for oid in additions.decode().splitlines()):
                    closed = True
                    break
        snapshots = (rev, tip) if current and rev != tip else (rev,)
        for snapshot in snapshots:
            fact = self.fact(slug, unit, snapshot)
            require((slug, unit, snapshot) not in self.native and fact.get("supersedes") == authority
                    and (not closed or fact.get("followup") is True))
        check, ruling = authority["check"], authority["ruling"]
        folder = f"{self.folder(slug)}/evidence/{unit}/"
        for blob in (body["inputs"], check, ruling):
            require(fields(blob, "path", "sha256") and path_name(blob["path"]).startswith(folder)
                    and inside(self.items[slug]["writes"][unit], blob["path"])
                    and self.db.entry(prior["revision"], blob["path"]) is None
                    and self.db.bound(rev, blob) is not None and self.db.bound(tip, blob) is not None)
        expected = dict(project=self.project, slug=slug, unit=unit, prior=prior,
                        plan_sha256=self.plans[slug], inputs=body["inputs"], outputs=body["outputs"])
        require(document(self.db.bound(rev, check)) == expected
                and document(self.db.bound(rev, ruling)) == dict(check=check, decision="approved"))
        return prior

    def accept(self, key, tip, pin, previous):
        names = self.numbered(*key, tip)
        if not names or len({n for n, _ in names}) != len(names):
            return False
        head = pin
        versions = {}
        outputs = {}
        for index in reversed(range(len(names))):
            current = index == len(names) - 1
            if not fields(pin, "revision", "path", "sha256") or pin["path"] != names[index][1]:
                return False
            verified = self.record_version(key, tip, pin, previous, current, replacement=index > 0)
            if not verified:
                return False
            body, base, proven = verified
            versions[(*key, pin["revision"])] = pin, base
            outputs.update({(name, pin["revision"]): proof for name, proof in proven.items()})
            if current:
                live_base, live_outputs = base, proven
            if index:
                pin = self.successor(key, tip, pin, body, current)
        self.record_history.update(versions)
        self.proof_history.update(outputs)
        self.proofs.update(live_outputs)
        self.starting[key[0]] = live_base
        self.records[key] = head
        return True

    def record_version(self, key, tip, pin, previous, current, *, replacement):
        slug, unit = key
        folder = self.folder(slug)
        rev = pin["revision"]
        if not self.db.ancestor(rev, tip):
            return False
        historical = self.fact(slug, unit, rev)
        if (historical.get("record") != pin or self.gate(slug, unit, rev, historical)
                or not self.unique_record(key, tip, pin)):
            return False
        plan = self.db.blob(rev, f"{folder}/notes/{slug}-plan.md")
        if plan is None or sha256(plan).hexdigest() != self.plans[slug]:
            return False
        record = self.db.bound(rev, pin)
        if record is None or self.db.bound(tip, pin) is None:
            return False
        marker = b"dvt-roadmap-record "
        lines = [line[len(marker):] for line in record.splitlines() if line.startswith(marker)]
        if len(lines) != 1:
            return False
        body = document(lines[0])
        members = ("inputs", "outputs", "supersedes") if replacement else ("inputs", "outputs")
        if not fields(body, *members) or not fields(body["inputs"], "path", "sha256"):
            return False
        data = self.db.bound(rev, body["inputs"])
        if data is None or self.db.bound(tip, body["inputs"]) is None:
            return False
        history = document(data)
        if not fields(history, "project", "slug", "unit", "plan_sha256", "base", "predecessor", "links"):
            return False
        revisions = None if current else {link["output"]: link["record"]["revision"] for link in history["links"]}
        links = self.input_links(key, rev, historical=True, revisions=revisions)
        if current and links != self.input_links(key, tip, historical=True):
            return False
        base = history["base"]
        if not self.db.ancestor(base, rev):
            return False
        if previous:
            predecessor = history["predecessor"]
            order = self.orders[slug]
            prior_unit = order[order.index(unit) - 1]
            if (self.record_history.get((slug, prior_unit, predecessor["revision"])) != (predecessor, base)
                    or not self.db.ancestor(predecessor["revision"], rev) or current and previous != predecessor):
                return False
            previous = predecessor
        elif "output" in self.items[slug]["base"]:
            output = self.items[slug]["base"]["output"]
            if not any(link["output"] == output and link["record"]["revision"] == base for link in links):
                return False
        elif not self.db.ancestor(base, self.base(slug)):
            return False
        if not self.base_inputs(base, links):
            return False
        expected = dict(project=self.project, slug=slug, unit=unit, plan_sha256=self.plans[slug],
                        base=base, predecessor=previous, links=links)
        if history != expected or len(links) != len(self.inputs[key]):
            return False
        declarations = self.outputs[key]
        if not fields(body["outputs"], *(o["id"] for o in declarations)):
            return False
        proven = {}
        for out in declarations:
            name = out["id"]
            claim = body["outputs"][name]
            if not fields(claim, "path", "sha256"):
                return False
            blob = self.db.bound(rev, claim, out["path"])
            if blob is None or (current and self.db.bound(tip, claim) is None) or not predicate(out["proof"], blob):
                return False
            proven[name] = dict(ref=self.items[slug]["ref"], record=pin, **claim)
        return body, base, proven

    def evaluate(self, manifest):
        self.starting = {}
        # Deferred new topics cannot supply records. Verification still checks
        # every declared input link when walking an existing producer's history.
        self.evaluate_units(graph(manifest, orders=self.orders))
        pending = [slug for slug in self.items if slug not in self.orders]
        if pending:
            for slug in pending:
                self.set_plan(slug, self.base(slug))
            # Check every edge again with the orders from the verified bases.
            units = graph(manifest, orders=self.orders)
            self.evaluate_units(key for key in units if key[0] in pending)

    def evaluate_units(self, units):
        for slug, unit in units:
            key = slug, unit
            item, order = self.items[slug], self.orders[slug]
            exists = self.db.tips[item["ref"]] is not None
            tip = self.revisions[slug]
            self.links[key] = self.input_links(key, tip)
            i = order.index(unit)
            previous = self.records.get((slug, order[i-1])) if i else None
            if i and not previous:
                continue
            fact = self.fact(slug, unit, tip)
            reason = self.gate(slug, unit, tip, fact)
            if not tip:
                reason = "topic"
            if reason is None and exists and fact.get("record") is not None:
                try:
                    if not self.accept(key, tip, fact["record"], previous):
                        reason = "record"
                except (ValueError, UnicodeError, TypeError, KeyError):
                    reason = "record"
            elif reason is None and exists and self.numbered(slug, unit, tip):
                reason = "record"
            elif (reason is None and not previous and "ref" in item["base"]
                  and not self.db.ancestor(self.base(slug), tip)):
                reason = "base"
            elif not reason and not self.base_inputs(self.starting.get(slug) or self.base(slug), self.links[key]):
                reason = "base"
            elif not reason and unit == "close":
                reason = "close-ruling"
            self.reasons[key] = reason


ACTIONS = {"plan": "write-plan", "plan-review": "review-plan", "plan-ruling": "rule-plan",
           "spec": "write-spec", "spec-ruling": "rule-spec", "close-ruling": "rule-close",
           "verify": "verify-decision", "topic": "reconcile-topic", "base": "reconcile-base", "record": "recheck-record"}


def live_state(observation):
    live = observation.get("live") or {}
    status = live.get("status") if isinstance(live, dict) else None
    if status == "current":
        free, active, paths = (live.get(k) for k in ("free", "active", "paths"))
        held = live.get("held", [])
        if (type(free) is int and free >= 0 and isinstance(active, list)
                and all(isinstance(a, str) for a in active) and len(set(active)) == len(active)
                and isinstance(paths, list) and isinstance(held, list)):
            try:
                require(len({ident(slug) for slug in held}) == len(held) and not set(active).intersection(held))
                for path in paths:
                    path_name(path, scope=True)
            except Invalid:
                pass
            else:
                return live
    return dict(status="stale" if status == "stale" else "unavailable", free="?", active=[], paths=[])


def observed_holds(db, project, live):
    """Supplement live observations with one read of the atomically published book.

    Status takes no progress lock and cannot authorize a launch or release.
    """
    if live["status"] != "current":
        return live
    try:
        raw = db.git("rev-parse", "--path-format=absolute", "--git-common-dir")
        require(raw and raw.endswith(b"\n"))
        common = Path(os.fsdecode(raw[:-1]))
        try:
            (common / "dvt-roadmap-reservations.json").lstat()
        except FileNotFoundError:
            return live
        dispatch = runpy.run_path(str(Path(__file__).with_name("dispatch.py")))
        execution = dispatch["companions"]()[1]
        book = execution.roadmap_book(common)
        held = set(live.get("held", []))
        paths = list(live["paths"])
        for owner in book["owners"].values():
            if owner["state"] == "held":
                require(owner["project"] == project)
                held.add(owner["slug"])
                paths.extend(owner["paths"])
        return live_state(dict(live=dict(live, held=sorted(held), paths=paths)))
    except Exception:
        # Never advertise eligibility or expose private details on an unsafe read.
        return live_state({})


def row(evidence, slug, live, selected):
    order = evidence.orders[slug]
    complete = [unit for unit in order if (slug, unit) in evidence.records]
    pos = len(complete)
    current = order[pos] if pos < len(order) else "-"
    active = slug in live["active"]
    held = slug in live.get("held", ())
    worker = "?" if live["status"] != "current" else "active" if active else "-"
    phases, waits, verified = [], [], []
    action = "none"
    if held:
        worker, action = "held", "reconcile-effects"
        if current == "-":
            waits.append("close:held")
    for i, unit in enumerate(order):
        key = slug, unit
        prefix = unit.removeprefix("phase-") + ":"
        links = [link["output"] for link in evidence.links[key]]
        verified.extend(k for k in links if k not in verified)
        if unit == "close" and unit != current:
            continue
        reasons = []
        if i > pos:
            reasons.append("after-" + order[i-1].removeprefix("phase-"))
        missing = ["need-" + e["output"] for e in evidence.inputs[key] if e["output"] not in links]
        reasons.extend(missing)
        state = "done" if i < pos else "wait"
        if unit == current:
            gate = evidence.reasons.get(key)
            if gate:
                reasons.append(gate)
            resource = None
            if live["status"] != "current":
                resource = "live"
            elif held:
                resource = "held"
            elif not active:
                if not live["free"]:
                    resource = "capacity"
                for scope in evidence.items[slug]["writes"][unit]:
                    if any(overlap(scope, path) for path in live["paths"]):
                        reasons.append("path-" + scope.rstrip("/"))
                        resource = resource or "path"
            if resource and resource != "path":
                reasons.append(resource)
            if held:
                state = "wait"
            elif active:
                state, action = "active", "observe"
            elif missing:
                action = "verify-inputs"
            elif gate:
                state = "wait" if gate in ("verify", "record", "topic", "base") or resource else "gate"
                action = ACTIONS[gate]
            elif resource:
                action = "check-live" if resource == "live" else "wait-" + resource
            elif selected:
                state, action = "eligible", "check-authority"
            else:
                state, action = "evidence", "none"
        if unit != "close":
            phases.append(state)
        waits.extend(prefix + reason for reason in reasons)
    return dict(slug=slug, selection="selected" if selected else "evidence", current=current,
                last=complete[-1] if complete else "-", worker=worker, phases=phases,
                verified=verified, waits=waits, next=action)


def observe(root, manifest, *, planning, observer, db=None, selected=None, plugin=None):
    if db is None:
        db = Snapshot(root)
        db.resolve("HEAD")
    evidence = Evidence(db, manifest, planning, observer or {}, plugin)
    evidence.evaluate(manifest)
    live = observed_holds(db, evidence.project, live_state(observer or {}))
    rows = [row(evidence, slug, live, selected is None or slug in selected) for slug in evidence.items]
    return dict(rows=rows, live=live)


def render(rows, *, name, live, operation="preview"):
    lines = [f"{operation} {name} live={live['status']} free={live['free']} authority=unchecked"]
    for r in rows:
        words = [r["slug"], r["selection"]]
        for key in ("current", "last", "worker", "phases", "verified", "waits", "next"):
            value = r[key]
            if isinstance(value, list):
                value = ",".join(value) or "-"
            words.append(f"{key}={value}")
        lines.append(" ".join(words))
    return "\n".join(lines) + "\n"

def delivery(root, harness):
    home = Path(__file__).resolve().parents[2]
    source = home.name == "milestone" and home.parent.name == "skills"
    skills = home.parent if source else home
    setup = skills / "workflow-routing/scripts/setup.py"
    require(setup.is_file() and setup.resolve() == setup, "missing-workflow-reader")
    plugin = skills.parent if (skills.parent / ".claude-plugin/plugin.json").is_file() and not source else None
    try:
        api = runpy.run_path(str(setup))
        api["resolve_workflow"](root, harness=harness, plugin=plugin, requested="milestone")
        _, saved = api["saved_route"](root)
    except (OSError, ValueError, KeyError, TypeError):
        raise Invalid("workflow-conflict") from None
    settings = root / ".devtools/phase_tool.settings.json"
    if not source and not plugin:
        for name in ("process-roadmap-phase", "process-phase"):
            companion = skills / name / "scripts/phase_tool.settings.json"
            if companion.is_file():
                settings = companion
                break
    require(settings.resolve() == settings, "invalid-settings")
    config = document(settings.read_bytes()) if settings.is_file() else {}
    require(isinstance(config, dict), "invalid-settings")
    planning = config.get("planning_dir", ".planning")
    if not source and not plugin:
        marker = skills / "process-phase/references/routing-planning-root.md"
        require(marker.resolve() == marker, "invalid-settings")
        if marker.is_file():
            planning = marker.read_text(encoding="utf-8").strip()
            require(config.get("planning_dir", planning) == planning, "planning-conflict")
    require(not saved or saved.get("planning_dir") == planning, "planning-conflict")
    return path_name(planning), plugin


def preview(root, name, *, harness, selected=None, observer=None, operation="preview"):
    ident(name)
    require(harness in ("claude", "codex"), "invalid-harness")
    root = Path(root).resolve()
    selected = selection(selected)
    planning, plugin = delivery(root, harness)
    path = f"{planning}/roadmaps/{name}.json"
    for attempt in range(2):
        if attempt:
            # Recheck committed evidence, but the host sampled live state and
            # confirmed new topics before the refs changed.
            observer = {"verify": (observer or {}).get("verify"), "live": {"status": "stale"}}
        db = Snapshot(root)
        location = db.git("rev-parse", "--show-toplevel")
        require(location and Path(os.fsdecode(location.rstrip(b"\n"))).resolve() == root, "invalid-root")
        head = db.resolve("HEAD")
        require(head, "missing-head")
        raw = db.blob(head, path)
        require(raw is not None, "missing-manifest")
        manifest = decode(raw, selected=selected)
        result = observe(root, manifest, planning=planning, observer=observer, db=db, selected=selected, plugin=plugin)
        if all(db.resolve(ref, fresh=True) == tip for ref, tip in db.tips.items()):
            return render(**result, name=name, operation=operation)
    # Continuing ref movement precludes a verified prefix for this observation.
    for r, item in zip(result["rows"], manifest["milestones"]):
        order = sorted((s for s in item["writes"] if s != "close"), key=lambda s: int(s[6:]))
        r.update(current=order[0], last="-", phases=["wait"] * len(order),
                 waits=[order[0].removeprefix("phase-") + ":moving-ref"], verified=[], next="observe")
    return render(**result, name=name, operation=operation)


def run(root, name, *, harness, selected=None, workers, supervisor=None):
    """Dispatch through the trusted host supplied by the invoking application."""
    script = Path(__file__).with_name("dispatch.py")
    require(script.is_file() and not script.is_symlink(), "missing-supervisor-adapter")
    return runpy.run_path(str(script))["run"](root, name, harness=harness, selected=selected,
                                              workers=workers, supervisor=supervisor)


def resume(root, name, *, harness, supervisor=None):
    """Resume the selection authenticated by the invoking supervisor."""
    script = Path(__file__).with_name("dispatch.py")
    require(script.is_file() and not script.is_symlink(), "missing-supervisor-adapter")
    return runpy.run_path(str(script))["resume"](root, name, harness=harness, supervisor=supervisor)


USAGE = """usage: roadmap.py NAME [preview|status|run|resume] [options]

Read the milestone roadmap NAME and its committed evidence from local Git snapshots.

  preview, status  --harness HARNESS [--select UNIT]
  run              --harness HARNESS [--select UNIT] --workers N
  resume           --harness HARNESS
"""


def main(argv=None, *, observer=None, supervisor=None):
    args = list(sys.argv[1:] if argv is None else argv)
    if args in (["--help"], ["-h"]):
        sys.stdout.write(USAGE)
        return 0
    old_bytecode = sys.dont_write_bytecode
    sys.dont_write_bytecode = True
    try:
        require(args, "missing-name")
        name = args.pop(0)
        operation = "preview"
        if args and not args[0].startswith("-"):
            operation = args.pop(0)
            require(operation in ("preview", "status", "run", "resume"), "unsupported-operation " +
                    (operation if re.fullmatch(r"[a-z0-9-]+", operation) else "?"))
        options = {}
        while args:
            flag = args.pop(0)
            flags = ("--harness", "--select", "--workers") if operation == "run" else ("--harness", "--select")
            if operation == "resume":
                flags = ("--harness",)
            require(flag in flags and flag not in options and args, "invalid-option")
            options[flag] = args.pop(0)
        if operation == "resume":
            code, report = resume(Path.cwd(), name, harness=options.get("--harness"), supervisor=supervisor)
            print(report.rstrip(), file=sys.stderr if code == 2 else sys.stdout)
            return code
        if operation == "run":
            if "--workers" not in options and supervisor is None:
                raise Invalid("unsupported-operation run")
            count = options.get("--workers", "")
            require(re.fullmatch(r"[1-9][0-9]*", count), "invalid-worker-limit")
            code, report = run(Path.cwd(), name, harness=options.get("--harness"), selected=options.get("--select"),
                               workers=int(count), supervisor=supervisor)
            print(report.rstrip(), file=sys.stderr if code == 2 else sys.stdout)
            return code
        output = preview(Path.cwd(), name, harness=options.get("--harness"),
                         selected=options.get("--select"), observer=observer, operation=operation)
    except Invalid as error:
        print("error", error, file=sys.stderr)
        return 2
    except (ValueError, UnicodeError, OSError, TypeError, KeyError, RecursionError):
        print("error invalid-input", file=sys.stderr)
        return 2
    finally:
        sys.dont_write_bytecode = old_bytecode
    sys.stdout.write(output)
    return 0


if __name__ == "__main__":
    sys.exit(main())
