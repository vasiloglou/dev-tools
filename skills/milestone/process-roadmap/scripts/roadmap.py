"""Read a milestone roadmap and its committed evidence from local Git snapshots."""

from collections import defaultdict
from graphlib import CycleError, TopologicalSorter
from hashlib import sha256
import json
import os
from pathlib import Path
import re
import runpy
import shutil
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

    # The snapshot cannot write, run project commands, or read project settings.
    # Send only the installed reader's observations to the installed GND judge.
    checker = plugin / "skills/components/scripts/rules_check.py"
    judge = [sys.executable, "-I", "-S", "-B", str(checker), "--root", str(plugin),
             "check", "--prerequisites", "/dev/stdin", "--format", "json"]
    evidence = set()
    panel = None

    def prerequisites(facts):
        require(checker.resolve() == checker and checker.is_file(), "missing-native-judge")
        return subprocess.run(judge, cwd=plugin, input=json.dumps({"facts": facts}),
                              text=True, capture_output=True, timeout=30)

    def read_only(event, args):
        if event == "subprocess.Popen":
            executable, argv, cwd, _ = args
            argv = [os.fsdecode(word) for word in argv]
            if executable == sys.executable and argv == judge and cwd and Path(cwd) == plugin:
                return
            words = argv[1:]
            if words[:2] == ["-C", str(root)]:
                words = words[2:]
            if words[:1] == ["--no-replace-objects"]:
                words = words[1:]
            if words[:1] == ["--no-optional-locks"]:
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
                require(path in evidence or
                        (not path.is_relative_to(root) and
                         (path.is_relative_to(plugin) or path.is_relative_to(Path(os.__file__).resolve().parent)
                          or panel is not None and path.is_relative_to(panel))), "native-read")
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
    tools = runpy.run_path(str(tool), init_globals={"_SNAPSHOT_PREREQUISITES": prerequisites})
    checkout = api["Checkout"](root, SimpleNamespace(**tools), revision=tip)
    milestone = api["Milestone"](checkout, planning, slug, unit)
    # Authorize only the subject-specific private receipt and its registered
    # manifest. The regular plan reader still checks all hashes and history.
    review = runpy.run_path(str(scripts / "review_tool.py"))
    history = review["PlanHistory"](root, root / milestone.plan, tip, False)
    receipt = review["_light_store"](history)
    if receipt.exists():
        require(receipt.resolve() == receipt and receipt.parent.stat().st_uid == os.getuid()
                and not receipt.parent.stat().st_mode & 0o077, "native-receipt")
        evidence.add(receipt)
        record = review["_light_read"](receipt)
        folder = Path(record["folder"])
        require(folder.is_absolute() and folder.resolve() == folder and not folder.is_relative_to(root)
                and record["grant"]["path"] == milestone.plan, "native-bundle")
        evidence.update((folder / "synthesis.json", folder / "PANEL-REVIEW.md"))
        panel = folder / "panel-run"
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
    gnd = shutil.which("gnd")
    if gnd and Path(gnd).is_absolute() and not Path(gnd).resolve().is_relative_to(db.root):
        env["PATH"] += os.pathsep + str(Path(gnd).parent)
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


def delivery(root, harness, *, requested="milestone"):
    home = Path(__file__).resolve().parents[2]
    source = home.name == "milestone" and home.parent.name == "skills"
    skills = home.parent if source else home
    setup = skills / "workflow-routing/scripts/setup.py"
    require(setup.is_file() and setup.resolve() == setup, "missing-workflow-reader")
    plugin = skills.parent if (skills.parent / ".claude-plugin/plugin.json").is_file() and not source else None
    try:
        api = runpy.run_path(str(setup))
        api["resolve_workflow"](root, harness=harness, plugin=plugin, requested=requested)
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


# Integrity guard for the installed model. Reject missing safety inputs at load
# time. Only the model's own preconditions form the rules passed to phase_decide.
PHASE_INPUTS = {
    "selection_valid": {"definitions_known", "selection_closed", "acyclic"},
    "inputs_ready": {"selection_valid", "dependencies_recorded", "outputs_verified"},
    "slot_available": {"inputs_ready", "unfinished", "gate_clear", "scope_known", "paths_clear",
                       "worker_idle", "capacity_free"},
}
PHASE_FACTS = set(PHASE_INPUTS).union(*PHASE_INPUTS.values())


def phase_model():
    """Read only the unary, positive, single-assert subset of GND v2."""
    path = Path(__file__).resolve().parents[1] / "phase-preview/model.orm.json"
    try:
        require(path.resolve() == path and path.is_file())
        model = document(path.read_bytes())
        require(fields(model, "version", "model_id", "object_types", "fact_types", "operations")
                and type(model["version"]) is int and model["version"] == 2
                and model["model_id"] == "urn:dev-tools:roadmap:phase_preview"
                and model["object_types"] == [dict(id="phase", name="Phase", kind="value", primitive="String")])
        names, rules = set(), {}
        for fact in model["fact_types"]:
            require(fields(fact, "id", "reading", "roles") and re.fullmatch("[a-z][a-z0-9_]*", fact["id"])
                    and fact["id"] not in names and fact["roles"] == [dict(object_type="phase", role_name="phase")])
            require(isinstance(fact["reading"], str) and fact["reading"].strip())
            names.add(fact["id"])
        require(names == PHASE_FACTS)
        for op in model["operations"]:
            require(fields(op, "id", "reading", "parameters", "preconditions", "effects", "frame",
                           "source", "status", "provenance") and op["parameters"] == [dict(name="phase", object_type="phase")]
                    and op["frame"] == dict(modality="alethic") and op["id"] not in rules)
            effect = op["id"].removeprefix("phase_")
            require(effect in names and op["effects"] == [{"assert": dict(fact_type=effect, bind={"phase": "$phase"})}])
            required, ids = set(), set()
            require(isinstance(op["reading"], str) and op["reading"].strip()
                    and isinstance(op["preconditions"], list) and op["preconditions"])
            for pre in op["preconditions"]:
                require(fields(pre, "id", "require", "modality", "source", "status", "provenance")
                        and pre["modality"] == "alethic" and isinstance(pre["require"], list) and pre["require"])
                require(re.fullmatch("[a-z][a-z0-9_]*", pre["id"]) and pre["id"] not in ids)
                ids.add(pre["id"])
                for item in (op, pre):
                    require(item["source"] == "explicit" and item["status"] == "confirmed"
                            and fields(item["provenance"], "user_quote") and isinstance(item["provenance"]["user_quote"], str))
                for atom in pre["require"]:
                    require(fields(atom, "fact_type", "bind") and atom["bind"] == {"phase": "$phase"}
                            and atom["fact_type"] in names and atom["fact_type"] not in required)
                    required.add(atom["fact_type"])
            require(PHASE_INPUTS[effect] <= required)
            rules[op["id"]] = required, effect, names
        require(rules.keys() == {"phase_" + name for name in PHASE_INPUTS})
        return rules
    except (OSError, TypeError, ValueError, KeyError, AttributeError, RecursionError):
        raise Invalid("invalid-model") from None


def phase_decide(rule, facts):
    """Each invocation operates on the facts bound to just one phase."""
    required, effect, vocabulary = rule
    require(isinstance(facts, dict) and facts.keys() <= vocabulary
            and all(type(value) is bool for value in facts.values()), "invalid-model")
    missing = {name for name in required if facts.get(name) is not True}
    if not missing:
        facts[effect] = True
    return missing


def phase_ids(value, reader, error="invalid-roadmap"):
    require(isinstance(value, str), error)
    ids = []
    for token in value.split(","):
        token = token.strip(" \t")
        parts = token.split(".")
        require(len(parts) <= 4 and token.isascii() and all(p.isdecimal() for p in parts), error)
        try:
            ids.append(reader.norm_phase(token))
        except ValueError:
            raise Invalid(error) from None
    require(len(ids) == len(set(ids)), error)
    return ids


def phase_records(roadmap, state, reader, *, history_key=None):
    """Validate the full graph at HEAD, or just one phase's completion in history."""
    front, _ = reader.split_frontmatter(state)
    require(front, "invalid-roadmap")
    raw = {}
    for line in front:
        if line.startswith((" ", "\t", "#", "- ", "-\t")) or ":" not in line:
            continue
        key, sep, value = line.partition(":")
        if history_key is not None and key.strip().strip("'\"").strip() != "completed_phases":
            continue
        if key.startswith(("'", '"')):
            require(len(key) >= 2 and key.endswith(key[0]), "invalid-roadmap")
            key = key[1:-1]
            require(key not in reader.STATE_KEYS and "\\" not in key, "invalid-roadmap")
        require(sep and key and key == key.strip() and key not in raw
                and all(ch.isprintable() or unicodedata.category(ch) == "Zs" for ch in key)
                and '"' not in key and "'" not in key, "invalid-roadmap")
        raw[key] = value.strip(" \t")
    require("completed_phases" in raw, "invalid-roadmap")
    value = raw["completed_phases"]
    if value.startswith(("'", '"')):
        require(len(value) >= 2 and value.endswith(value[0]), "invalid-roadmap")
        value = value[1:-1]
    metadata = reader.parse_frontmatter(state)
    require(metadata.get("completed_phases") == value, "invalid-roadmap")
    if history_key is None:
        require("phase_status" not in metadata or metadata["phase_status"] in reader.STATUSES, "invalid-roadmap")
        if "current_phase" in metadata:
            require(len(phase_ids(metadata["current_phase"], reader)) == 1, "invalid-roadmap")
    done = set(phase_ids(value, reader)) if value else set()
    declarations = {}
    history_lines = []
    current = None
    for line in roadmap.splitlines():
        if line.startswith("## "):
            current = None
        tokens = line.split(maxsplit=1)
        if len(tokens) != 2:
            continue
        marker, content = tokens
        if marker == "##" and content[:5].casefold() == "phase":
            heading = reader.PHASE_HEADING.match(line)
            title = content[5:].lstrip()
            if title.startswith(("+", "-")):
                title = title[1:].lstrip()
            title = title.lstrip(".")
            if not title[:1].isdecimal():
                continue
            if history_key is not None:
                current = None
                end = 1
                while end < len(title) and (title[end].isdecimal() or
                                            title[end] == "." and title[end+1:end+2].isdecimal()):
                    end += 1
                number = title[:end]
                if number.count(".") >= 4 or reader.norm_phase(number) != history_key:
                    continue
                history_lines.append(line)
            require(heading and heading[2].strip(), "invalid-roadmap")
            key, = phase_ids(heading[1], reader)
            require(key not in declarations, "invalid-roadmap")
            current = declarations[key] = {}
        if current is None or line[0].isspace() or marker not in ("-", "*", "+"):
            continue
        if not content.startswith("**"):
            continue
        label = content[2:].partition(":")[0].partition("**")[0].partition("(")[0]
        label = " ".join(label.casefold().split())
        if history_key is not None:
            if label != "status":
                continue
            history_lines.append(line)
        elif label not in ("slug", "status", "depends on"):
            continue
        field = reader.FIELD_LINE.match(line)
        require(field, "invalid-roadmap")
        name = (field[1].partition("(")[0] if field[1].endswith(")") else field[1]).strip()
        require(name in ("Slug", "Status", "Depends on") and name not in current, "invalid-roadmap")
        current[name] = field[2].strip()
    if history_key is not None:
        # Keep the original heading and status for the shared reader. Dependency
        # prose and other phases do not witness this completion transition.
        require(history_key in declarations, "invalid-roadmap")
        roadmap = "\n".join(history_lines)
    for values in declarations.values():
        require("Status" in values, "invalid-roadmap")
        if history_key is not None:
            status = values["Status"].strip("` ")
            require(values["Status"] in (status, f"`{status}`"), "invalid-roadmap")
            values["edges"] = []
            continue
        require("Depends on" in values, "invalid-roadmap")
        deps = values["Depends on"]
        values["edges"] = [] if deps == "none" else phase_ids(deps, reader)
    rows = {}
    for entry in reader.parse_roadmap(roadmap):
        key, status = entry["id"], entry["status"]
        require(key in declarations and status in reader.STATUSES and key not in rows
                and declarations[key]["edges"] == entry["depends_on"], "invalid-roadmap")
        rows[key] = dict(state=status, edges=entry["depends_on"])
    require(rows.keys() == declarations.keys(), "invalid-roadmap")
    require({k for k in rows if rows[k]["state"] == "complete"} == done & rows.keys(), "invalid-roadmap")
    return rows, done


def read_phase_inputs(body, *, reader) -> dict:
    selected = set(phase_ids(body["phases"], reader, "invalid-selection"))
    rows, done = phase_records(body["roadmap"], body["state"], reader)
    edges, pending = {}, list(selected)
    while pending:
        key = pending.pop()
        if key not in edges:
            edges[key] = rows.get(key, {}).get("edges", [])
            pending.extend(edges[key])
    try:
        TopologicalSorter(edges).prepare()
        acyclic = True
    except CycleError:
        acyclic = False
    facts = dict(definitions_known=edges.keys() <= rows.keys(),
                 selection_closed=edges.keys() <= selected | done, acyclic=acyclic)
    return dict(rows=rows, selected=selected, done=done, facts=facts)


def phase_documents(db, rev, planning):
    docs = {}
    try:
        for name in ("ROADMAP", "STATE"):
            raw = db.blob(rev, f"{planning}/{name}.md")
            require(raw is not None and b"\0" not in raw)
            docs[name.lower()] = raw.decode("utf-8").replace("\r\n", "\n")
        return docs
    except ValueError:
        raise Invalid("invalid-roadmap") from None


def phase_history(ctx, rev, key):
    if rev == ctx.head:
        return ctx.history[rev]
    pair = tuple(ctx.db.entry(rev, f"{ctx.planning}/{name}.md") for name in ("ROADMAP", "STATE"))
    if (pair, key) not in ctx.history:
        docs = phase_documents(ctx.db, rev, ctx.planning)
        ctx.history[pair, key] = phase_records(**docs, reader=ctx.reader, history_key=key)
    return ctx.history[pair, key]


def phase_children(db, rev, folder):
    mode, tree = db.entry(rev, folder) or (None, None)
    require(mode == "040000")
    return sorted(name.decode() for name in db.git("ls-tree", "-z", "--name-only", tree).split(b"\0") if name)


def phase_folder(ctx, rev, key):
    parent = f"{ctx.planning}/phases"
    name, = [n for n in phase_children(ctx.db, rev, parent)
             if n.startswith(key + "-") and ctx.db.entry(rev, f"{parent}/{n}")[0] in ("040000", "120000", "160000")]
    folder = f"{parent}/{name}"
    require(ctx.db.entry(rev, folder)[0] == "040000")
    return path_name(folder)


def phase_proof(ctx, key):
    """The host rules on approval or native replay. Git independently binds that ruling."""
    db, head, planning = ctx.db, ctx.head, ctx.planning
    try:
        proof = ctx.host["proofs"][key]
        rev, transition = proof["revision"], proof["transition"]
        require(db.ancestor(transition, head) and db.ancestor(rev, transition))
        require(db.git("rev-parse", "--is-shallow-repository").strip() == b"false")
        project, = db.git("rev-list", "--max-parents=0", head).decode().splitlines()
        landing, *parents = db.git("rev-list", "--parents", "-1", transition).decode().split()
        require(landing == transition)
        parent = parents[0] if parents else None
        if parent:
            before, prior = phase_history(ctx, parent, key)
            require(key in before and key not in prior)
        else:
            require(transition == project)
        # Path simplification can hide a reopen behind a merge with an unchanged tree.
        history = db.git("rev-list", "--ancestry-path", "--parents", f"{transition}..{head}")
        revisions = {transition}
        witnesses = {transition, *parents}
        for line in history.decode().splitlines():
            revision, *sources = line.split()
            revisions.add(revision)
            if len(sources) > 1:
                witnesses.update(sources)
        require(head in revisions and all(phase_history(ctx, r, key)[0][key]["state"] == "complete"
                                          for r in revisions))
        decision = ctx.host["verify"](key, transition, head)
        require(isinstance(decision, dict) and decision["project"] == project and decision["phase"] == key
                and decision["transition"] == transition and decision["tip"] == head)
        selection_path = f"{planning}/{key}-DVT-VERIFICATION.json"
        companion = f"{planning}/{key}-DVT-COMPLETION.json"
        governed = any(db.entry(r, ".devtools/governed-completion.json") or db.entry(r, companion)
                       for r in witnesses)
        selected = db.git("rev-list", "--full-history", "-1", head, "--", selection_path)
        if selected or governed:
            require(len(parents) == 1 and proof["kind"] == "native" and decision["decision"] == "replayed"
                    and decision["report_sha256"] == proof["report_sha256"] and rev == parent)
            spine = db.git("rev-list", "--first-parent", f"{parent}..{head}").decode().splitlines()
            if transition not in spine:
                # Only a coordinator with an authenticated publication receipt may
                # follow the second parent. Preview has no such authority.
                merge = ctx.landings[key]["merge"]
                require(merge in spine and merge in revisions)
                landing, prior, topic = db.git("rev-list", "--parents", "-1", merge).decode().split()
                require(landing == merge and topic == transition and key not in phase_history(ctx, prior, key)[1])
            approval = db.blob(parent, selection_path)
            require(approval and approval == db.blob(transition, selection_path) == db.blob(head, selection_path))
            receipt = f"{phase_folder(ctx, transition, key)}/{key}-EVIDENCE/attestation.json"
            report = db.blob(transition, receipt)
            require(not db.entry(parent, receipt) and report and report == db.blob(head, receipt))
            require(all(db.entry(r, path) == db.entry(transition, path)
                        for r in revisions for path in (selection_path, receipt, companion)))
            marker, attestation = document(approval), document(report)
            for record, form in ((marker, "roadmap-verification/1"), (attestation, "phase-verification/1")):
                require(record["format"] == form and record["project"] == project
                        and record["planning_dir"] == planning and record["phase"] == key)
            require(attestation["scope"] == "phase-" + key and attestation["revision"] == parent
                    and attestation["approval_sha256"] == sha256(approval).hexdigest())
            if governed:
                raw = db.blob(transition, companion)
                require(decision.get("governed") is True and raw and raw == db.blob(head, companion))
                retained = document(raw)
                require(retained["format"] == "governed-completion/1" and retained["revision"] == parent
                        and retained["attestation_sha256"] == proof["report_sha256"])
        else:
            require(proof["kind"] == "ordinary" and decision["decision"] == "approved" and rev == transition)
            report = db.blob(transition, f"{planning}/ROADMAP.md")
        require(sha256(report).hexdigest() == proof["report_sha256"])
        outputs = proof["outputs"]
        require(isinstance(outputs, dict) and outputs)
        for path, pin in outputs.items():
            path_name(path)
            if pin is None:
                deleted_from = parent if rev == transition else ctx.landings[key]["start"]
                require(deleted_from and db.ancestor(deleted_from, rev) and db.blob(deleted_from, path) is not None)
                expected = None
            else:
                require(isinstance(pin, list) and len(pin) == 2 and pin[0] in ("100644", "100755")
                        and OID.fullmatch(pin[1]))
                expected = tuple(pin)
            require(db.entry(rev, path) == db.entry(transition, path) == db.entry(head, path) == expected)
        return f"{key}@{rev}"
    except Exception:
        # A verifier may be absent or refuse with a private diagnostic.
        return None


def phase_path(value):
    # Colons in relative file names are escaped in the report. Reject drive paths.
    require(isinstance(value, str) and not re.match(r"^[A-Za-z]:", value))
    path_name(value.replace(":", "_"), scope=True)
    value.encode("utf-8")
    return value


def phase_unique(pairs):
    result = dict(pairs)
    require(len(result) == len(pairs))
    return result


def phase_plan_path(reader, path):
    wildcard = re.search(r"[*?\[\]]", path)
    if wildcard:
        reader._exposure_path(path, scope=True)
        # Reserve the entire parent, even for a partially literal component.
        parent = path[:wildcard.start()].rpartition("/")[0]
        require(parent)
        path = parent + "/"
    return phase_path(path)


def phase_scope(ctx, key, state):
    try:
        supplied = ctx.host.get("scopes", {})
        require(isinstance(supplied, dict))
        paths = supplied.get(key)
        if key in supplied:
            require(isinstance(paths, list) and paths and len({phase_path(p) for p in paths}) == len(paths))
        if state in ("plan_approved", "implemented", "verified"):
            folder = phase_folder(ctx, ctx.head, key)
            declared = {}
            for name in phase_children(ctx.db, ctx.head, folder):
                if name.endswith("-PLAN.md"):
                    require(re.fullmatch(re.escape(key) + r"-[0-9]+-PLAN\.md", name))
                    raw = ctx.db.blob(ctx.head, f"{folder}/{name}")
                    require(raw and b"\0" not in raw)
                    text = raw.decode().replace("\r\n", "\n")
                    front, _ = ctx.reader.split_frontmatter(text)
                    if text.startswith("---"):
                        ctx.reader._exposure_identity(front, key, name.removesuffix("-PLAN.md"))
                    tasks = ctx.reader.parse_plan(text, unique=phase_unique)["tasks"]
                    require(tasks and len({t["id"] for t in tasks}) == len(tasks))
                    for task in tasks:
                        checkpoint = task["type"] in ("checkpoint:human-verify", "checkpoint:decision")
                        require(task["id"] and (task["files"] or checkpoint))
                        for path in task["files"]:
                            declared[phase_plan_path(ctx.reader, path)] = None
            require(declared and (paths is None or set(paths) == declared.keys()))
            return list(declared)
        return paths
    except (ValueError, TypeError, KeyError, OSError):
        return None


def phase_live(ctx, rows, scopes):
    host, reader = ctx.host, ctx.reader
    try:
        live = host["live"]
        require(live["status"] == "current" and type(live["free"]) is int and live["free"] >= 0)
        active, held, paths = live["active"], live["held"], live["paths"]
        require(all(isinstance(v, list) for v in (active, held, paths)))
        owners = active + held
        for owner in owners:
            require(isinstance(owner, str) and re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]*", owner))
            if owner.replace(".", "").isdigit():
                require(phase_ids(owner, reader) == [owner])
        require(len(set(owners)) == len(owners))
        require(owners or not paths)
        supplied = host.get("scopes", {})
        require(isinstance(supplied, dict))
        for owner in owners:
            if owner not in scopes:
                scopes[owner] = phase_scope(ctx, owner, rows.get(owner, {}).get("state"))
            require(scopes[owner] or (paths and owner not in supplied))
        occupied = []
        for path in paths:
            phase_path(path)
            matches = owners if len(owners) == 1 else [
                owner for owner in owners if owner in supplied
                and inside(map(normalized, scopes[owner]), normalized(path))]
            occupied.append((matches[0] if len(matches) == 1 else "?", path))
        for owner in owners:
            occupied.extend((owner, path) for path in scopes[owner] or ())
        return live, list(dict.fromkeys(occupied))
    except (ValueError, KeyError, TypeError):
        live = host.get("live")
        stale = isinstance(live, dict) and live.get("status") == "stale"
        return dict(status="stale" if stale else "unavailable", free="?", active=[], held=[]), []


def phase_escape(path):
    return "".join("".join("%%%02X" % byte for byte in ch.encode()) if ch.isspace() or ch in ",%:"
                   else ch for ch in path)


PHASE_ACTIONS = dict(dependency="wait", proof="verify", gate="request-gate", scope="declare-scope",
                     conflict="resolve-conflict", worker="observe-worker", capacity="observe-capacity",
                     model="inspect-model")


def phase_decisions(ctx, revision, phases):
    """Read the committed register and retain existing verification assignments."""
    register = ctx.db.blob(revision, f"{ctx.planning}/DECISIONS.md") or b""
    # Historical collisions occupy one ID, but cannot authorize a verification.
    used = defaultdict(list)
    for line in register.decode().splitlines():
        row = ctx.reader.DEC_ROW.match(line)
        if row:
            used[row[1]].append(line)
    assigned = {}
    for key in phases:
        raw = ctx.db.blob(revision, f"{ctx.planning}/{key}-DVT-VERIFICATION.json")
        if raw is not None:
            marker = document(raw)
            dec = marker.get("dec") if isinstance(marker, dict) else None
            require(isinstance(dec, str) and len(used.get(dec, ())) == 1 and dec not in assigned.values(),
                    "invalid-decision")
            assigned[key] = dec
    return used, assigned


def decision_shortage(ctx, phases):
    """Each new phase verification needs a distinct decision."""
    used, assigned = phase_decisions(ctx, ctx.head, phases)
    needed = len(phases) - len(assigned)
    free = ctx.reader.DEC_LIMIT - len(used)
    return f"decision IDs needed={needed} free={free}" if needed > free else None


def manifest_rows(db, revision, path):
    data = db.blob(revision, path)
    require(data, "missing shared manifest")
    rows = {}
    for line in data.decode().splitlines():
        item = re.fullmatch(r"([0-9a-f]{64}) [ *](.+)", line)
        require(item, "invalid shared manifest")
        name = path_name(item[2])
        require(name not in rows, "duplicate shared manifest entry")
        rows[name] = item[1]
    return rows


def shared_manifests(ctx, paths):
    for path in ctx.reader.SETTINGS["shared_files"]:
        if path.endswith(".sha256") and not any(c in path for c in "*?["):
            path = path_name(path)
            rows = manifest_rows(ctx.db, ctx.head, path)
            require(any(ctx.db.entry(ctx.head, name) for name in rows), "unresolved shared manifest")
            if any(inside(paths, source) for source in rows):
                yield path, rows


def phase_eligibility(body, *, reader, observation, proof=phase_proof) -> dict:
    data = read_phase_inputs(body, reader=reader)
    rules = phase_model()
    selection_facts = data["facts"]
    denied = phase_decide(rules["phase_selection_valid"], selection_facts)
    if denied:
        errors = dict(definitions_known="unknown-phase", selection_closed="missing-prerequisite", acyclic="cycle")
        raise Invalid(next((code for name, code in errors.items() if name in denied), "invalid-selection"))

    ctx = observation
    ctx.history[ctx.head] = data["rows"], data["done"]
    scopes = {key: phase_scope(ctx, key, data["rows"][key]["state"]) for key in data["selected"]}
    live, occupied = phase_live(ctx, data["rows"], scopes)
    current = live["status"] == "current"
    gates = ctx.host.get("gates", {})
    proofs, rows, used = {}, {}, 0
    for key, entry in data["rows"].items():
        if key not in data["selected"]:
            continue
        state = entry["state"]
        complete = state == "complete"
        recorded = [k for k in entry["edges"] if k in data["done"]]
        waiting = [k for k in entry["edges"] if k not in data["done"]]
        for predecessor in recorded:
            if predecessor not in proofs:
                proofs[predecessor] = proof(ctx, predecessor)
        verified = [proofs[k] for k in recorded if proofs[k]]
        facts = dict(selection_facts, dependencies_recorded=not waiting, outputs_verified=len(verified) == len(recorded))
        inputs = phase_decide(rules["phase_inputs_ready"], facts)
        scope = scopes[key]
        worker = ("?" if not current else "active" if key in live["active"] else
                  "held" if key in live["held"] else "idle")
        conflicts = [owner + ":" + phase_escape(path) for owner, path in occupied
                     if owner != key and any(overlap(p, path) for p in scope or ())]
        facts.update(unfinished=not complete, gate_clear=isinstance(gates, dict) and gates.get(key) == "clear",
                     scope_known=bool(scope) and all(":" not in p for p in scope),
                     paths_clear=not conflicts, worker_idle=worker == "idle",
                     capacity_free=current and used < live["free"])
        blocked = phase_decide(rules["phase_slot_available"], facts)
        holds, slot = [], "-" if current else "?"
        if facts.get("slot_available"):
            used += 1
            slot = used
            occupied.extend((key, p) for p in scope)
        elif not complete:
            if "dependencies_recorded" in inputs:
                holds.append("dependency")
            if "outputs_verified" in inputs:
                holds.append("proof")
            if inputs - PHASE_INPUTS["inputs_ready"]:
                holds.append("model")
            for fact, hold in (("gate_clear", "gate"), ("scope_known", "scope"),
                               ("paths_clear", "conflict"), ("worker_idle", "worker")):
                if fact in blocked and (hold not in ("gate", "worker") or current or hold == "gate" and gates):
                    holds.append(hold)
            if not current or not holds:
                holds.append("capacity" if "capacity_free" in blocked else "model")
        rows[key] = dict(state=state, graph="complete" if complete else "waiting" if waiting else "eligible",
                         recorded=recorded, verified=verified, waiting=waiting,
                         scope=[phase_escape(p) for p in scope] if scope else "?", conflict=conflicts,
                         slot=slot, worker=worker, holds=holds,
                         next="done" if complete else PHASE_ACTIONS[holds[0]] if holds else "request-authority")
    return dict(head=ctx.head, live=live, rows=rows)


def render_phases(report, *, operation) -> str:
    rows, live = report["rows"], report["live"]
    lines = [f"{operation} phases={','.join(rows)} head={report['head']} "
             f"live={live['status']} free={live['free']} authority=unchecked"]
    for key, row_data in rows.items():
        words = [key]
        for name, value in row_data.items():
            if isinstance(value, list):
                value = ",".join(value) or "-"
            words.append(f"{name}={value}")
        lines.append(" ".join(words))
    return "\n".join(lines) + "\n"


def phase_reader(plugin):
    home = Path(__file__).resolve().parents[2]
    if home.name == "milestone" and home.parent.name == "skills":
        folder = home.parent / "phase/process-phase"
    else:
        folder = home / "process-roadmap-phase"
        if not plugin and not folder.exists():
            folder = home / "process-phase"
    tool = folder / "scripts/phase_tool.py"
    require(tool.resolve() == tool and tool.is_file(), "missing-phase-reader")
    reader = SimpleNamespace(**runpy.run_path(str(tool)))
    require(not reader.SETTINGS_ERROR, "invalid-settings")
    return reader


def preview_phases(root, phases, *, harness, observer=None, operation="preview") -> str:
    require(harness in ("claude", "codex"), "invalid-harness")
    require(operation in ("preview", "status"), "invalid-option")
    root = Path(root).resolve()
    old_bytecode = sys.dont_write_bytecode
    sys.dont_write_bytecode = True
    try:
        for attempt in range(2):
            planning, plugin = delivery(root, harness, requested="phase")
            reader = phase_reader(plugin)
            db = Snapshot(root)
            location = db.git("rev-parse", "--show-toplevel")
            require(location and Path(os.fsdecode(location.rstrip(b"\n"))).resolve() == root, "invalid-root")
            head = db.resolve("HEAD")
            require(head, "missing-head")
            host = observer if isinstance(observer, dict) else {}
            if attempt or host and host.get("head") != head:
                host = {"live": {"status": "stale"}}
            ctx = SimpleNamespace(db=db, head=head, planning=planning, reader=reader, history={}, host=host)
            body = dict(phase_documents(db, head, planning), phases=phases)
            report = phase_eligibility(body, reader=reader, observation=ctx)
            if operation == "preview":
                pending = [key for key, row in report["rows"].items() if row["state"] != "complete"]
                shortage = decision_shortage(ctx, pending)
                if shortage:
                    for key in pending:
                        row = report["rows"][key]
                        row["slot"] = "-"
                        row["holds"].append("decision-ids")
                        row["next"] = "resolve-decisions"
                    raise Invalid(shortage + "\n" + render_phases(report, operation=operation).rstrip())
            output = render_phases(report, operation=operation)
            if db.resolve("HEAD", fresh=True) == head and delivery(root, harness, requested="phase") == (planning, plugin):
                return output
        raise Invalid("moving-ref")
    finally:
        sys.dont_write_bytecode = old_bytecode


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
       roadmap.py --phases LIST [preview|status] --harness HARNESS
       roadmap.py --phases LIST run --workers N [--auto] --harness HARNESS
       roadmap.py --phases LIST status|resume --run-id ID --harness HARNESS

Read the milestone roadmap NAME and its committed evidence from local Git snapshots.

  preview, status  --harness HARNESS [--select UNIT]
  run              --harness HARNESS [--select UNIT] --workers N
  resume           --harness HARNESS
"""


def phase_request(args, observer, supervisor):
    require(args[0] == "--phases" and args.count("--phases") == 1 and len(args) >= 4, "invalid-option")
    phases = args[1]
    args = args[2:]
    op = "preview" if args[0].startswith("-") else args.pop(0)
    if op == "preview" or op == "status" and "--run-id" not in args:
        require(len(args) == 2 and args[0] == "--harness" and args[1] != "--harness", "invalid-option")
        sys.stdout.write(preview_phases(Path.cwd(), phases, harness=args[1], observer=observer, operation=op))
        return 0

    require(op in ("run", "resume", "status"), "invalid-option")
    flags = {"--harness", "--workers", "--auto"} if op == "run" else {"--harness", "--run-id"}
    options = {}
    while args:
        flag = args.pop(0)
        require(flag in flags and flag not in options and (flag == "--auto" or args), "invalid-option")
        options[flag] = True if flag == "--auto" else args.pop(0)
    harness = options.get("--harness")
    require(harness in ("codex", "claude"), "invalid-harness")
    count, run_id = options.get("--workers"), options.get("--run-id")
    if op == "run":
        require(count and re.fullmatch("[1-9][0-9]*", count), "invalid-option")
    else:
        require(run_id and re.fullmatch(RUN_ID, run_id), "invalid-option")
        if op == "status" and supervisor is not None:
            # A proxy may delegate the lookup to a method on the actual host.
            from inspect import getattr_static, isroutine
            require(getattr_static(supervisor, "saved_run", None) is not None
                    or isroutine(getattr(supervisor, "saved_run", None)), "invalid-option")
    script = Path(__file__).with_name("dispatch.py")
    require(script.is_file() and not script.is_symlink(), "missing-supervisor-adapter")
    code, report = runpy.run_path(str(script))["execute_phases"](
        Path.cwd(), phases, harness=harness, operation=op, workers=int(count) if count else None,
        auto="--auto" in options, run_id=run_id, supervisor=supervisor)
    print(report.rstrip(), file=sys.stderr if code == 2 else sys.stdout)
    return code


RUN_ID = r"[A-Za-z0-9][A-Za-z0-9_.-]{0,127}"


def main(argv=None, *, observer=None, supervisor=None):
    args = list(sys.argv[1:] if argv is None else argv)
    if args in (["--help"], ["-h"]):
        sys.stdout.write(USAGE)
        return 0
    old_bytecode = sys.dont_write_bytecode
    sys.dont_write_bytecode = True
    try:
        require(args, "missing-name")
        if "--phases" in args:
            return phase_request(args, observer, supervisor)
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
