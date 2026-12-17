"""Coordinate milestone workers through the invoking application's trusted supervisor.

Load this installed module with runpy. In the checkout child construct Worker(ticket, host)
once. Call current() before each effect (allow_commit=True only between the authorized
commit and acceptance), scope(paths) before granting writes, audit() before use and
after effects, and accept() immediately
after the native complete or close attestation. Call exchange(unit) before preparing
the next unit, including "close" from reconcile(None) after the verified final phase.
The initial null admission and the controller's plan effect retain the current unit.
The ticket is updated in place.
inputs, predecessor, outputs, manifest_path and base in it describe the current unit.
Use evidence for the pinned Phase 1 reader. Call finish("completed"), finish("wait",
stage) or finish("held") before reporting to the parent. Only the parent releases a
slot, after it has independently confirmed stop. An exception with unknown effects
requires a hold. Wait and Held carry public reason codes only.
"""

from contextlib import contextmanager
from copy import copy, deepcopy
from functools import lru_cache
from hashlib import sha256
import json
import os
from pathlib import Path
import re
import runpy
import stat
import subprocess
import tempfile
from types import SimpleNamespace
import uuid


HERE = Path(__file__).resolve().parent
road = SimpleNamespace(**runpy.run_path(str(HERE / "roadmap.py")))


class Wait(ValueError):
    """A known boundary blocked progress before the proposed effect."""


class Held(ValueError):
    """Ownership must survive this invocation."""


class Integration(ValueError):
    """The requested integration is unavailable."""


def need(condition, reason, error=Wait):
    if not condition:
        raise error(reason)


def checksum(data):
    return sha256(data).hexdigest()


def fingerprint(value):
    return checksum(json.dumps(value, sort_keys=True, separators=(",", ":"),
                               allow_nan=False).encode())


def native_hash(value):
    return checksum((json.dumps(value, sort_keys=True, indent=2) + "\n").encode())


@lru_cache(maxsize=1)
def companions():
    home = HERE.parents[1]
    if home.name == "milestone" and home.parent.name == "skills":
        skills = home.parent
        folder = skills / "phase/process-phase/scripts"
    else:
        skills = home
        folder = skills / "process-phase/scripts"
        if not (folder / "milestone_state.py").is_file():
            folder = skills / "process-roadmap-phase/scripts"
    def installed(path):
        need(path.resolve() == path and path.is_file(), "missing reservation integration", Integration)
        return SimpleNamespace(**runpy.run_path(str(path)))
    native = installed(folder / "milestone_state.py")
    execution = SimpleNamespace(**native.Milestone.companion("milestone_execution.py"))
    need(hasattr(execution, "roadmap_book"), "incompatible wave integration", Integration)
    return (native, execution, installed(folder / "phase_tool.py").registration_lock,
            installed(skills / "workflow-routing/scripts/setup.py"))


class Database(road.Snapshot):
    """Refresh all ref names in one observation. Only immutable Git reads are shared."""

    def __init__(self, root):
        super().__init__(root)
        self.batch = None

    def object(self, oid):
        need(road.OID.fullmatch(oid), "invalid revision", Held)
        if self.batch is None:
            self.batch = subprocess.Popen(["git", "--no-replace-objects", "cat-file", "--batch"],
                                          stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                          stderr=subprocess.DEVNULL, cwd=self.root, env=self.env)
        self.batch.stdin.write(oid.encode() + b"\n")
        self.batch.stdin.flush()
        header = self.batch.stdout.readline().split()
        need(len(header) == 3 and header[0] == oid.encode(), "missing object", Held)
        size = int(header[2])
        data = self.batch.stdout.read(size)
        need(len(data) == size and self.batch.stdout.read(1) == b"\n", "invalid object", Held)
        return header[1], data

    def close(self):
        if self.batch is not None:
            self.batch.stdin.close()
            self.batch.stdout.close()
            self.batch.wait()
            self.batch = None

    def git(self, *args, fresh=False):
        if args[:2] == ("cat-file", "blob"):
            if args not in self.cache:
                kind, data = self.object(args[2])
                need(kind == b"blob", "invalid blob", Held)
                self.cache[args] = data
            return self.cache[args]
        if args[:2] == ("ls-tree", "-z"):
            # Feed Snapshot.entry the ordinary ls-tree layout. A single local
            # cat-file process serves immutable objects throughout a worker.
            oid = args[2]
            kind, data = self.object(oid)
            if kind == b"commit":
                tree, ref = data.split(b"\n", 1)[0].split()
                need(tree == b"tree", "invalid commit", Held)
                kind, data = self.object(ref.decode())
            need(kind == b"tree", "invalid tree", Held)
            rows = []
            width = len(oid) // 2
            pos = 0
            while pos < len(data):
                end = data.index(b"\0", pos)
                mode, name = data[pos:end].split(b" ", 1)
                obj = data[end + 1:end + 1 + width]
                need(len(obj) == width, "invalid tree", Held)
                # Snapshot.entry uses the mode and object ID, including for
                # symlinks and gitlinks. It rejects normalized name aliases.
                kind = {b"40000": b"tree", b"160000": b"commit"}.get(mode, b"blob")
                rows.append(mode.zfill(6) + b" " + kind + b" " + obj.hex().encode() + b"\t" + name + b"\0")
                pos = end + 1 + width
            return b"".join(rows)
        return super().git(*args, fresh=fresh)

    def refs(self, refs):
        refs = set(refs)
        result = dict.fromkeys(refs)
        if "HEAD" in refs:
            result["HEAD"] = self.resolve("HEAD", fresh=True)
        refs.discard("HEAD")
        if refs:
            rows = self.git("for-each-ref", "--format=%(refname)%00%(objectname)%00%(objecttype)%00%(symref)",
                            *sorted(refs), fresh=True)
            for line in rows.splitlines():
                name, oid, kind, sym = line.split(b"\0")
                name = os.fsdecode(name)
                if name in refs:
                    need(kind == b"commit" and not sym and road.OID.fullmatch(oid.decode()),
                         "ambiguous topic")
                    result[name] = oid.decode()
        return result


def fenced_order(plan):
    fence = None
    ambiguous = explicit = False
    for line in plan.splitlines():
        marker = re.match(rb"^ {0,3}(" + b"\x60" + rb"{3,}|~{3,})(.*)$", line)
        if marker:
            token, tail = marker.groups()
            if fence is None:
                # A backtick in a backtick fence's info string rules out an opener.
                if token.startswith(b"~") or b"\x60" not in tail:
                    fence = token
            elif token.startswith(fence) and not tail.strip(b" \t"):
                fence = None
        elif fence and line.startswith(b"dvt-close "):
            # plan_order counts every close declaration, including examples.
            return True
        elif fence and re.match(rb"^### Phase [1-9][0-9]*\b", line):
            ambiguous = True
        elif fence is None and line.startswith(b"dvt-close "):
            explicit = True
    return ambiguous and not explicit


class RunEvidence(road.Evidence):
    """An ambiguous order blocks this producer and its dependents only."""

    def set_plan(self, slug, tip):
        path = f"{self.folder(slug)}/notes/{slug}-plan.md"
        plan = self.db.blob(tip, path)
        if plan and fenced_order(plan):
            self.orders[slug] = road.plan_order(None, self.items[slug]["writes"])
            self.plans[slug] = None
            self.revisions[slug] = tip
            return
        super().set_plan(slug, tip)


def gitpath(db, option):
    raw = db.git("rev-parse", "--path-format=absolute", option, fresh=True)
    need(raw, "checkout")
    return Path(os.fsdecode(raw.rstrip(b"\n")))


class Context:
    def __init__(self, root, name, harness, selected, workers, host, *, saved_grant=None):
        road.ident(name)
        need(harness in ("claude", "codex") and type(workers) is int and workers > 0,
             "invalid invocation", Integration)
        self.root, self.name, self.harness = Path(root).resolve(), name, harness
        self.host = host
        self.planning, self.plugin = road.delivery(self.root, harness)
        self.native, self.execution, self.registration_lock, self.routing = companions()
        provider = self.provider(self.root)
        self.db = Database(self.root)
        try:
            self.load(name, workers, selected, provider, saved_grant)
        except BaseException:
            self.db.close()
            raise

    def load(self, name, workers, selected, provider, saved_grant):
        need(gitpath(self.db, "--show-toplevel") == self.root, "invalid root", Integration)
        self.common = gitpath(self.db, "--git-common-dir").resolve()
        head = self.db.resolve("HEAD")
        raw = self.db.blob(head, f"{self.planning}/roadmaps/{name}.json")
        if saved_grant is not None:
            need(raw is not None and checksum(raw) == saved_grant["manifest_sha256"], "saved run authority", Held)
        need(raw is not None, "missing manifest", Integration)
        self.manifest = road.decode(raw, selected=selected)
        order = [m["slug"] for m in self.manifest["milestones"]]
        selected = road.selection(selected)
        self.selected = [slug for slug in order if selected is None or slug in selected]
        roots = self.db.git("rev-list", "--max-parents=0", head).splitlines()
        need(len(roots) == 1 and self.db.git("rev-parse", "--is-shallow-repository").strip() == b"false",
             "project authority")
        self.grant = dict(project=roots[0].decode(), common_sha256=checksum(os.fsencode(self.common)),
                          provider=provider, manifest_sha256=checksum(raw), selected=self.selected, workers=workers)
        self.head = head
        self.refs = {"HEAD", *(m["ref"] for m in self.manifest["milestones"]),
                     *(m["base"]["ref"] for m in self.manifest["milestones"] if "ref" in m["base"])}
        self.path = self.common / "dvt-roadmap-reservations.json"
        self.routing_files = route_files(self.root, self.harness)
        if saved_grant is not None:
            need(fingerprint(self.grant) == fingerprint(saved_grant), "saved run authority", Held)
        self.run_authority()

    def provider(self, root):
        _, providers = self.routing.project_route(root, harness=self.harness)
        if not providers:
            config, _ = self.routing.saved_route(root)
            need(config and config["delivery"].get(self.harness) == "sync" and config["workflow"] == "milestone",
                 "provider authority")
            # A synced workflow uses its canonical provider in controller selections.
            return self.routing.NAMESPACES[config["workflow"]]
        need(len(providers) == 1, "provider authority")
        return next(iter(providers))

    def run_authority(self):
        need(fingerprint(self.host.run_grant()) == fingerprint(self.grant), "run authority")

    def observe(self):
        self.db.tips = self.db.refs(self.refs)
        need(self.db.tips["HEAD"] == self.head, "coordinator revision changed")
        observation = dict(verify=self.host.verify, new=self.selected)
        # Keep this observation's tips with its facts when a later replay samples new refs.
        # The immutable object caches and batch reader still belong to the context.
        ev = RunEvidence(copy(self.db), self.manifest, self.planning, observation, self.plugin)
        ev.evaluate(self.manifest)
        return ev

    @contextmanager
    def locked(self):
        path = self.common / "dvt-milestone-progress.lock"
        if path.is_symlink() or path.exists() and (not path.is_file() or path.stat().st_nlink != 1):
            raise Held("unsafe reservation lock")
        with self.registration_lock(path, "BAD_PROGRESS"):
            try:
                book = self.execution.roadmap_book(self.common)
            except (OSError, ValueError, TypeError, KeyError):
                raise Held("invalid reservations") from None
            yield book

    def publish(self, book):
        book["generation"] += 1
        with tempfile.NamedTemporaryFile(dir=self.common, delete=False) as stream:
            temp = Path(stream.name)
            try:
                stream.write((json.dumps(book, sort_keys=True) + "\n").encode())
                stream.flush()
                os.fsync(stream.fileno())
            except BaseException:
                temp.unlink(missing_ok=True)
                raise
        try:
            os.replace(temp, self.path)
            fd = os.open(self.common, os.O_RDONLY)
            try:
                os.fsync(fd)
            finally:
                os.close(fd)
        finally:
            temp.unlink(missing_ok=True)


def route_files(root, harness):
    paths = [".devtools/workflow-routing.json", ".devtools/phase_tool.settings.json",
             ".devtools-receipt.json", ".devtools.toml", ".devtools/workflow-routing/hooks.json",
             ".claude/settings.json", ".claude/settings.local.json", ".codex/config.toml"]
    values = {}
    for name in paths:
        p = root / name
        need(p.resolve() == p, "route")
        values[name] = checksum(p.read_bytes()) if p.exists() else None
    return values


def first(ev, slug):
    return next((u for u in ev.orders[slug] if (slug, u) not in ev.records), None)


def current_binding(ctx, slug):
    binding = ctx.host.binding(slug)
    need(isinstance(binding, dict), "milestone authority")
    need(binding.get("enforce_paths") is True, "missing host scope enforcement", Integration)
    return binding


def checkout(ticket, *, absent=False):
    root = Path(ticket["checkout"])
    need(root.is_absolute() and root.resolve() == root and root != Path(ticket["root"]), "checkout")
    if absent:
        need(not root.exists(), "checkout")
        return
    need(root.is_dir(), "checkout")
    db = Database(root)
    lines = db.git("rev-parse", "--path-format=absolute", "--show-toplevel", "--git-common-dir",
                   "--symbolic-full-name", "HEAD")
    expected = [os.fsencode(root), os.fsencode(ticket["ref"])]
    need(lines and len(lines.splitlines()) == 3, "checkout")
    location, common, ref = lines.splitlines()
    need([location, ref] == expected and checksum(os.fsencode(Path(os.fsdecode(common)).resolve()))
         == ticket["grant"]["common_sha256"], "checkout branch")


def record_marker(record):
    prefix = b"dvt-roadmap-record "
    body, = [line[len(prefix):] for line in record.splitlines() if line.startswith(prefix)]
    return road.document(body)


def relevant_refs(ev, slug, unit):
    refs, sources = {}, {}
    seen = set()
    producers = {o["id"]: pair for pair, outputs in ev.outputs.items() for o in outputs}
    def visit(pair):
        if pair in seen:
            return
        seen.add(pair)
        item, step = pair
        topic = ev.items[item]["ref"]
        refs[topic] = ev.db.tips[topic]
        base = ev.items[item]["base"]
        if "ref" in base:
            refs[base["ref"]] = ev.db.tips[base["ref"]]
        for prior in ev.orders[item][:ev.orders[item].index(step) + 1]:
            for edge in ev.inputs[item, prior]:
                source = producers[edge["output"]]
                proof = ev.proofs.get(edge["output"])
                if proof:
                    item_proof = sources.setdefault(edge["output"], dict(
                        slug=source[0], output=edge["output"], plan_sha256=ev.plans[source[0]],
                        comparisons=[], **proof))
                    comparison = [item, prior, edge.get("dest", "base")]
                    if comparison not in item_proof["comparisons"]:
                        item_proof["comparisons"].append(comparison)
                visit(source)
    visit((slug, unit))
    for source in sources.values():
        tip = refs[source["ref"]]
        if tip != source["record"]["revision"]:
            # The evidence reader verified these bindings at the record revision.
            # A later tip must still carry the same output, record and inputs receipt.
            record = ev.db.bound(tip, source["record"])
            need(record is not None and ev.db.bound(tip, source) is not None
                 and ev.db.bound(tip, record_marker(record)["inputs"]) is not None,
                 "changed proof or topic", Held)
    return refs, list(sources.values())


def candidate(ctx, ev, slug, unit):
    binding = current_binding(ctx, slug)
    ref = ev.items[slug]["ref"]
    selection, route = binding.get("selection"), binding.get("route")
    need(all(binding.get(k) == ctx.grant[k] for k in ("project", "common_sha256"))
         and binding.get("ref") == ref and binding.get("slug") == slug, "milestone authority")
    need(isinstance(selection, dict) and selection.get("scope") == "milestone"
         and selection.get("milestone") == slug and selection.get("phase") is None
         and selection.get("provider") == ctx.grant["provider"] and selection.get("harness") == ctx.harness,
         "selection authority")
    checks = selection.get("verification")
    need(ctx.harness == "codex", "unsupported measured route", Integration)
    need(isinstance(checks, dict) and all(checks.get(k) is True for k in
         ("capture", "native", "review", "refactoring")), "verification authority")
    need(isinstance(route, dict) and route.get("producer") == "controller", "capture producer")
    need(isinstance(binding.get("checkout"), str) and route.get("repo") == binding["checkout"]
         and route.get("branch") == ref[11:], "checkout route")
    need(type(binding.get("auto")) is bool and isinstance(binding.get("account"), str) and binding["account"]
         and isinstance(binding.get("limits"), dict) and all(type(binding["limits"].get(k)) is int
         and binding["limits"][k] >= 0 for k in ("capture", "controller", "repair", "review", "commit")),
         "milestone authority")
    order = ev.orders[slug]
    need(order[:-1] == selection.get("phases"), "phase order")
    tip = ev.revisions[slug]
    need(tip, "topic base")
    need(ev.plans[slug], "plan order")
    need(binding.get("plan_sha256") == ev.plans[slug], "plan authority")
    need(first(ev, slug) == unit, "unit order")
    key = slug, unit
    reason = ev.reasons.get(key)
    if reason == "close-ruling" and unit == "close":
        # Preview marks the forthcoming close ruling as a gate. The worker must
        # still obtain that ruling before close-record. A failed proof stays failed.
        reason = ev.gate(slug, unit, tip, ev.fact(slug, unit, tip))
    need(not reason, reason or "gate")
    links = ev.links[key]
    missing = [e["output"] for e in ev.inputs[key] if not any(l["output"] == e["output"] for l in links)]
    need(not missing, "need " + ",".join(missing))
    base = ev.starting.get(slug) or ev.base(slug)
    need(base and ev.db.ancestor(base, tip), "topic base")
    for link in links:
        if link["mode"] == "base":
            need(ev.db.ancestor(link["record"]["revision"], base) and ev.db.bound(base, link) is not None,
                 "base inputs")
    new = ev.db.tips[ref] is None
    need(not new or binding.get("create") is True, "setup grant")
    index = order.index(unit)
    paths = ev.items[slug]["writes"][unit]
    manifest_path = f"{ev.folder(slug)}/evidence/{unit}/inputs.json"
    need(road.inside(paths, manifest_path), "inputs scope")
    pins, sources = relevant_refs(ev, slug, unit)
    fact = ev.fact(slug, unit, tip)
    t = dict(root=str(ctx.root), name=ctx.name, harness=ctx.harness, project=ctx.grant["project"],
             grant=ctx.grant, slug=slug, ref=ref, checkout=binding["checkout"], unit=unit, tip=tip,
             base=base, paths=paths, plan_sha256=ev.plans[slug], order=order, new=new,
             inputs=links, outputs=ev.outputs[key], predecessor=ev.records.get((slug, order[index-1])) if index else None,
             manifest_path=manifest_path, pins=pins, sources=sources, binding_id=fingerprint(binding),
             native=(slug, unit, tip) in ev.native, gate_id=fingerprint(fact),
             account_id=native_hash(binding["account"]), head=ctx.head)
    checkout(t, absent=new)
    if not new:
        need(ctx.provider(Path(t["checkout"])) == ctx.grant["provider"], "provider authority")
    return t


def owner_key(t):
    return t["project"] + "/" + t["slug"]


def match(book, t):
    row = book["owners"].get(owner_key(t))
    need(row and all(row[k] == t[k] for k in ("attempt", "unit", "tip", "base", "generation",
                                              "binding_id", "paths", "ref")), "reservation changed", Held)
    return row


def fresh_pins(ctx, refs):
    try:
        return ctx.db.refs(refs)
    except (Wait, road.Invalid):
        raise Held("changed proof or topic") from None


def verified_refs(ctx, t, ev=None):
    """Replay moved producers outside the reservation lock, using one set of tips."""
    pins = t["pins"] | {"HEAD": t["head"]}
    actual = fresh_pins(ctx, pins) if ev is None else {ref: ev.db.tips[ref] for ref in pins}
    moved = {ref for ref in pins if ref != t["ref"] and pins[ref] != actual[ref]}
    if not moved and ev is None:
        return actual
    reason = "changed proof or topic"
    producers = {source["ref"] for source in t["sources"]}
    # Manifest topics are disjoint from all starting refs. HEAD is never a producer.
    need(moved <= producers and all(ctx.db.ancestor(pins[r], actual[r]) for r in moved),
         reason, Held)
    try:
        ev = ev or ctx.observe()
        observed, sources = relevant_refs(ev, t["slug"], t["unit"])
        if actual[t["ref"]] in (None, t["tip"]):
            fact = ev.fact(t["slug"], t["unit"], t["tip"])
            need(fingerprint(fact) == t["gate_id"], reason, Held)
        order = ev.orders[t["slug"]]
        index = order.index(t["unit"])
        prior = ev.records.get((t["slug"], order[index - 1])) if index else None
        need((observed | {"HEAD": ev.db.tips["HEAD"]}) == actual and sources == t["sources"]
             and prior == t["predecessor"] and ev.links[t["slug"], t["unit"]] == t["inputs"],
             reason, Held)
    except (Wait, road.Invalid):
        raise Held(reason) from None
    return actual


def check_refs(ctx, t, *, committed=False, observed=None):
    # Locked callers supply the observation so no verifier can run under the lock.
    actual = verified_refs(ctx, t) if observed is None else observed
    need(fresh_pins(ctx, actual) == actual, "changed proof or topic", Held)
    tip = actual[t["ref"]]
    if committed:
        need(tip and ctx.db.ancestor(t["tip"], tip), "changed topic", Held)
    else:
        need(tip == t["pins"][t["ref"]], "changed proof or topic", Held)
    # Advance only producer pins. The consumer's own commit needs a separate receipt.
    t["pins"].update((ref, actual[ref]) for ref in t["pins"] if ref != t["ref"])
    return tip


def native_tracks(ctx, t):
    path = ctx.common / "dvt-milestone-waves.json"
    if not path.exists() and not path.is_symlink():
        return [], []
    db = ctx.native.Checkout(ctx.root, SimpleNamespace(), revision=ctx.head)
    native = ctx.native.Milestone(db, ctx.planning, t["slug"], t["order"][0]).execution
    _, rows = native.reservations()
    tracks, limits = [], []
    for value in rows.values():
        if native.released(value):
            continue
        row = value["admission"]
        need(row["project"] == t["project"], "unmapped wave", Held)
        need(row["milestone"] != t["slug"] and "refs/heads/" + row["branch"] != t["ref"], "wave milestone")
        limits.append(row["limits"])
        for item in row["assignments"].values():
            track = item["track"]
            need(track["paths"] and all(road.path_name(p, scope=True) for p in track["paths"]),
                 "unmapped wave", Held)
            tracks.append(dict(track, account=native_hash(track["account"])))
    return tracks, limits


def source_owners(ctx, book, t):
    for source in t["sources"]:
        owner = book["owners"].get(t["project"] + "/" + source["slug"])
        if owner and not ctx.db.ancestor(source["record"]["revision"], owner["tip"]):
            need(owner["state"] != "held" and owner.get("receipt") == source["record"], "producer receipt")


def writer_entry(db, revision, path):
    # A regular file replacing a directory deletes its old descendants.
    # Keep non-file ancestors visible so links and gitlinks still fail closed.
    entry = db.entry(revision, path)
    if entry and entry[1] is None and entry[0] in ("100644", "100755"):
        return None
    return entry


def refresh(ctx, t, path, pin, *, evidence=None):
    tip = t["tip"]
    entry = writer_entry(ctx.db, tip, path)
    reason = "refresh " + path
    actual = list(entry) if entry else None
    need(ctx.db.ancestor(pin["revision"], tip), reason)
    if evidence is not None:
        # Only a replayed replacement of this exact writer may advance its
        # pin. An arbitrary descendant (even a clean checkout) is insufficient.
        for (slug, unit), current in evidence.records.items():
            revision = current["revision"]
            if (revision == pin["revision"] or (slug, unit, pin["revision"]) not in evidence.record_history
                    or not road.inside(evidence.items[slug]["writes"][unit], path)):
                continue
            # Even an exact match for the old blob is stale after replacement.
            need(ctx.db.ancestor(revision, tip), reason)
            prior = writer_entry(ctx.db, pin["revision"], path)
            need((list(prior) if prior else None) == pin["entry"]
                 and writer_entry(ctx.db, revision, path) == entry, reason)
            need(not entry or entry[0] in ("100644", "100755"), reason)
            ref = evidence.items[slug]["ref"]
            need(ctx.db.refs([ref])[ref] == evidence.db.tips[ref], reason)
            pin.update(revision=revision, entry=actual)
            break
    need(actual == pin["entry"], reason)
    if t["new"] and not Path(t["checkout"]).exists():
        return
    target = Path(t["checkout"]) / path
    need(target.resolve() == target, reason)
    if entry is None:
        need(not target.exists(), reason)
    else:
        need(target.is_file() and target.stat().st_nlink == 1
             and bool(target.stat().st_mode & stat.S_IXUSR) == (entry[0] == "100755")
             and target.read_bytes() == ctx.db.blob(tip, path), reason)


def available(ctx, book, t, *, evidence, exchange=False):
    source_owners(ctx, book, t)
    tracks, limits = native_tracks(ctx, t)
    workers = t["grant"]["workers"]
    for key, row in book["owners"].items():
        need(row["project"] == t["project"], "foreign reservation", Held)
        if key == owner_key(t):
            if exchange:
                match(book, exchange)
                continue
            if row["state"] == "held":
                raise Held("held reservation")
            raise Wait("reserved milestone")
        need(row["ref"] != t["ref"] and row["checkout_id"] != native_hash(t["checkout"]), "reserved checkout")
        workers = min(workers, row["workers"])
        tracks.append(dict(coder=row["driver"], account=row["account_id"], paths=row["paths"]))
    for path in t["paths"]:
        need(not any(road.overlap(path, p) for track in tracks for p in track["paths"]), "path " + path)
    tracks.append(dict(coder=t["harness"], account=t["account_id"], paths=t["paths"]))
    need(len(tracks) <= workers, "capacity")
    for limit in limits:
        try:
            ctx.execution.capacity(tracks, limit)
        except ctx.native.Refusal:
            raise Wait("wave capacity") from None
    for path, pin in book["accepted"].items():
        if any(road.overlap(path, p) for p in t["paths"]):
            refresh(ctx, t, path, pin, evidence=evidence)


def reservation(t):
    keys = ("attempt", "unit", "ref", "tip", "base", "paths", "binding_id", "generation",
            "account_id", "project", "slug")
    # Exchange happens in the child. Keep only public proof coordinates
    # for advisory notifications, never the private launch ticket.
    notices = [[src["output"], src["record"]["revision"], src["path"], *comparison]
               for src in t.get("sources", ()) for comparison in src["comparisons"]]
    return dict({k: t[k] for k in keys}, notices=notices, state="reserved", workers=t["grant"]["workers"],
                driver=t["harness"], checkout_id=native_hash(t["checkout"]), slot_id=None,
                coordinator_pid=t["coordinator_pid"])


def authorize(ctx, t):
    ctx.run_authority()
    need(ctx.routing_files == route_files(ctx.root, ctx.harness), "route changed")
    binding = current_binding(ctx, t["slug"])
    need(fingerprint(binding) == t["binding_id"], "milestone authority")
    return binding


def hold(ctx, t, *, expected=None):
    """A lost acknowledgement may race the child's exchange. Retain that attempt."""
    with ctx.locked() as book:
        row = book["owners"].get(owner_key(t))
        if (row and row["attempt"] == t["attempt"] and row["state"] != "held"
                and (expected is None or row == expected)):
            row["state"] = "held"
            ctx.publish(book)


def discard(ctx, t):
    with ctx.locked() as book:
        match(book, t)
        del book["owners"][owner_key(t)]
        ctx.publish(book)


def work_paths(t, *, revision=None):
    """Inspect staged, unstaged, untracked and committed names, including both rename ends."""
    db = Database(Path(t["checkout"]))
    db.env.update(GIT_CONFIG_COUNT="2", GIT_CONFIG_KEY_0="core.fsmonitor", GIT_CONFIG_VALUE_0="false",
                  GIT_CONFIG_KEY_1="core.untrackedCache", GIT_CONFIG_VALUE_1="false")
    def paths(*args):
        data = db.git(*args)
        need(data is not None, "scope audit", Held)
        return {os.fsdecode(p) for p in data.split(b"\0") if p}
    diff = ("diff", "--no-renames", "--no-ext-diff", "--no-textconv", "--name-only", "-z",
            "--ignore-submodules=none")
    live = paths(*diff, "--") | paths(*diff, "--cached", "--") | paths(
        "ls-files", "--others", "--exclude-standard", "-z", "--")
    committed = paths(*diff, t["tip"], revision, "--") if revision else set()
    for path in live | committed:
        road.path_name(path)
        need(road.inside(t["paths"], path), "undeclared write", Held)
        p = db.root / path
        need(p.resolve() == p and (not p.exists() or p.is_file() and p.stat().st_nlink == 1),
             "unsafe write", Held)
    return live, committed


def clean_checkout(t):
    try:
        live, _ = work_paths(t)
    except Held:
        raise Wait("checkout changes") from None
    need(not live, "checkout changes")


def admit(snapshot, slug, unit, *, host):
    """Reserve, debit and dispatch one candidate. Return the parent's private launch handle."""
    ctx, ev = snapshot
    t = candidate(ctx, ev, slug, unit)
    authorize(ctx, t)
    if not t["new"]:
        clean_checkout(t)
    t.update(attempt=uuid.uuid4().hex, coordinator_pid=os.getpid())
    observed = verified_refs(ctx, t, ctx.observe())
    with ctx.locked() as book:
        available(ctx, book, t, evidence=ev)
        check_refs(ctx, t, observed=observed)
        t["generation"] = book["generation"] + 1
        book["owners"][owner_key(t)] = reservation(t)
        ctx.publish(book)
    # The durable pending owner already excludes every competing local writer.
    # Account calls, setup, launch, and stop confirmation take no Git lock.
    try:
        slot = host.reserve(deepcopy(t))
    except Exception:
        hold(ctx, t)
        raise Held("capacity acknowledgement") from None
    if slot is None:
        discard(ctx, t)
        raise Wait("account capacity")
    remote_started = False
    try:
        with ctx.locked() as book:
            row = match(book, t)
            row["slot_id"] = fingerprint(slot)
            ctx.publish(book)
        authorize(ctx, t)
        if t["new"]:
            observed = verified_refs(ctx, t)
            with ctx.locked() as book:
                match(book, t)
                source_owners(ctx, book, t)
                check_refs(ctx, t, observed=observed)
            remote_started = True
            need(host.setup(deepcopy(t)) is True, "setup acknowledgement", Held)
            t["pins"] = t["pins"] | {t["ref"]: t["tip"]}
            checkout(t)
            clean_checkout(t)
        checkout(t)
        need(ctx.provider(Path(t["checkout"])) == ctx.grant["provider"], "provider authority")
        authorize(ctx, t)
        observed = verified_refs(ctx, t, ctx.observe())
        with ctx.locked() as book:
            row = match(book, t)
            source_owners(ctx, book, t)
            check_refs(ctx, t, observed=observed)
            row["state"] = "active"
            ctx.publish(book)
        remote_started = True
        handle = host.launch(deepcopy(t))
        need(handle is not None, "launch acknowledgement", Held)
    except Wait:
        if remote_started:
            hold(ctx, t)
            raise Held("dispatch acknowledgement") from None
        try:
            host.release(slot)
            discard(ctx, t)
        except Exception:
            hold(ctx, t)
            raise Held("capacity acknowledgement") from None
        raise
    except Exception:
        hold(ctx, t)
        raise Held("dispatch acknowledgement") from None
    return SimpleNamespace(ctx=ctx, ticket=t, slot=slot, handle=handle)


STAGES = frozenset(("admission", "inputs", "prepare", "ready", "plan", "implementation", "gates", "diff",
                    "repair", "affected-gates", "refactoring", "attest", "record", "commit", "complete",
                    "exit-gates", "close-review", "sweep", "close-ruling", "close-record", "close",
                    "capture", "controller", "review", "recovery", "close-reconciliation"))


def public_reason(t, reason):
    # A host exception or controller message may contain grants, journal paths or transcripts.
    if reason in STAGES or reason in ("order", "record", "verify", "spec-ruling", "plan-ruling",
                                      "plan authority", "milestone authority", "run authority", "capacity",
                                      "wave capacity", "topic base", "base inputs", "checkout changes",
                                      "scope", "receipt", "route changed", "phase order", "reserved milestone"):
        return reason
    return "wait"


class Worker:
    """Child-side checks and atomic publication. Each instance belongs to one attempt."""

    def __init__(self, ticket, host):
        self.ticket, self.host = ticket, host
        grant = ticket["grant"]
        self.ctx = Context(ticket["root"], ticket["name"], ticket["harness"], grant["selected"],
                           grant["workers"], host)
        try:
            self.enter(ticket)
        except BaseException:
            self.ctx.db.close()
            raise

    def enter(self, ticket):
        need(self.ctx.grant == ticket["grant"] and self.ctx.head == ticket["head"], "run authority", Held)
        self.checkout_routes = route_files(Path(ticket["checkout"]), ticket["harness"])
        planning, plugin = road.delivery(Path(ticket["checkout"]), ticket["harness"])
        need(planning == self.ctx.planning and plugin == self.ctx.plugin, "checkout route")
        self.current()
        self.evidence = self.ctx.observe()
        observed = verified_refs(self.ctx, ticket, self.evidence)
        pin = candidate(self.ctx, self.evidence, ticket["slug"], ticket["unit"])
        check_refs(self.ctx, ticket, observed=observed)
        need(all(pin[k] == ticket[k] for k in pin if k != "new"), "changed admission", Held)
        self.accepted = None

    def current(self, *, allow_commit=False):
        """Check the fresh binding, checkout, owner generation and relevant immutable pins."""
        ctx, t = self.ctx, self.ticket
        authorize(ctx, t)
        if not t["native"]:
            fact = self.host.verify(t["slug"], t["unit"], t["tip"])
            need(fingerprint(fact) == t["gate_id"], "changed gate", Held)
        checkout(t)
        need(route_files(Path(t["checkout"]), t["harness"]) == self.checkout_routes, "route changed", Held)
        observed = verified_refs(ctx, t)
        with ctx.locked() as book:
            row = match(book, t)
            need(row["state"] == "active" and row["slot_id"], "reservation changed", Held)
            source_owners(ctx, book, t)
            tip = check_refs(ctx, t, committed=allow_commit or bool(row.get("receipt")), observed=observed)
            if row.get("receipt"):
                need(tip == row["receipt"]["revision"], "receipt changed", Held)
        return tip

    def scope(self, paths):
        """Check proposed literal file destinations before delegating work or writing inputs."""
        t = self.ticket
        for path in paths:
            road.path_name(path)
            need(road.inside(t["paths"], path), "undeclared write", Held)
            root = Path(t["checkout"])
            target = root / path
            need(target.resolve() == target and (not target.exists() or
                 target.is_file() and target.stat().st_nlink == 1), "unsafe write", Held)
            parent = root
            for part in path.split("/"):
                if parent.is_dir():
                    need(all(p.name == part or road.normalized(p.name) != road.normalized(part)
                             for p in parent.iterdir()), "path alias", Held)
                parent = parent / part
        return True

    def audit(self, *, allow_commit=False):
        tip = self.current(allow_commit=allow_commit)
        return work_paths(self.ticket, revision=tip if tip != self.ticket["tip"] else None)

    @staticmethod
    def receipt_writers(ctx, t, ev, revision, *, allow_dirty=False):
        """Verify the authorized commit and recover its exact written paths."""
        need(ctx.db.git("rev-list", "--parents", "-1", revision).decode().split() == [revision, t["tip"]],
             "commit ancestry", Held)
        live, changed = work_paths(t, revision=revision)
        need(allow_dirty or not live, "uncommitted effects", Held)
        key = t["slug"], t["unit"]
        pin = ev.records.get(key)
        need(pin and pin["revision"] == revision and ev.starting[t["slug"]] == t["base"],
             "unverified receipt", Held)
        record = ev.db.bound(revision, pin)
        marker = record_marker(record)
        expected = {k: t[k] for k in ("project", "slug", "unit", "plan_sha256", "base", "predecessor")}
        raw = ev.db.bound(revision, marker["inputs"], t["manifest_path"])
        need(raw is not None and road.document(raw) == dict(expected, links=t["inputs"]), "inputs receipt", Held)
        writers = {}
        for path in changed:
            entry = writer_entry(ctx.db, revision, path)
            need(entry is None or entry[0] in ("100644", "100755"), "unsafe write", Held)
            writers[path] = dict(revision=revision, entry=list(entry) if entry else None)
        return pin, writers

    def accept(self):
        """Replay the just-attested record in the coordinator checkout before crediting it."""
        ctx, t = self.ctx, self.ticket
        revision = self.current(allow_commit=True)
        ev = ctx.observe()
        pin, writers = self.receipt_writers(ctx, t, ev, revision)
        self.current(allow_commit=True)
        observed = verified_refs(ctx, t, ev)
        with ctx.locked() as book:
            row = match(book, t)
            source_owners(ctx, book, t)
            need(row["state"] == "active" and check_refs(ctx, t, committed=True, observed=observed) == revision,
                 "changed receipt", Held)
            need(not row.get("receipt") or row["receipt"] == pin, "changed receipt", Held)
            row["receipt"] = pin
            book["accepted"].update(writers)
            ctx.publish(book)
        self.accepted, self.evidence = pin, ev
        return pin

    def exchange(self, unit):
        """Use the existing slot for the immediate successor, or raise Wait before its effects."""
        ctx, t = self.ctx, self.ticket
        if unit == t["unit"]:
            self.current()
            return t
        self.current()
        order = t["order"]
        i = order.index(t["unit"])
        need(self.accepted and order[i + 1:i + 2] == [unit], "unit order", Held)
        # accept() has already replayed the graph. Resample if a sibling produced
        # a decision between acceptance and this exchange.
        ev = self.evidence
        if ctx.db.refs(ctx.refs) != ev.db.tips:
            ev = ctx.observe()
        previous = verified_refs(ctx, t, ev)
        need(check_refs(ctx, t, committed=True, observed=previous) == self.accepted["revision"],
             "changed receipt", Held)
        nxt = candidate(ctx, ev, t["slug"], unit)
        need(nxt["predecessor"] == self.accepted and nxt["base"] == t["base"] and
             nxt["binding_id"] == t["binding_id"], "changed predecessor", Held)
        binding = authorize(ctx, nxt)
        clean_checkout(nxt)
        observed = verified_refs(ctx, nxt)
        with ctx.locked() as book:
            row = match(book, t)
            need(row["state"] == "active" and row.get("receipt") == self.accepted, "changed receipt", Held)
            available(ctx, book, nxt, evidence=ev, exchange=t)
            check_refs(ctx, nxt, observed=observed)
            nxt.update(attempt=t["attempt"], coordinator_pid=t["coordinator_pid"], generation=book["generation"] + 1)
            book["owners"][owner_key(t)] = dict(reservation(nxt), state="active", slot_id=row["slot_id"])
            ctx.publish(book)
        t.update(nxt)
        self.evidence, self.accepted = ev, None
        # A separate process cannot update the launcher's private inventory
        # by mutating its own ticket. Never make an RPC under the Git lock.
        if binding.get("checkpoint_exchange") is True:
            need(self.host.checkpoint_exchange(deepcopy(t)) is True,
                 "exchange acknowledgement", Held)
        return t

    def finish(self, status, reason="wait"):
        """Persist the local disposition before reporting an event. Never release the slot here."""
        t, ctx = self.ticket, self.ctx
        if status == "held":
            hold(ctx, t)
            ctx.db.close()
            return status
        need(status in ("completed", "wait"), "worker disposition", Held)
        with ctx.locked() as book:
            row = match(book, t)
            need(row["state"] == "active", "reservation changed", Held)
            if status == "completed":
                need(t["unit"] == "close" and self.accepted and self.accepted == row.get("receipt"),
                     "unverified close", Held)
            row.update(state="yielding", result=status, reason=public_reason(t, reason))
            ctx.publish(book)
        ctx.db.close()
        return status


def settle(ticket, event, *, host):
    """Settle a parent's launch after confirmed stop. Event contents confer no release authority."""
    launch = ticket
    ctx, t = launch.ctx, launch.ticket
    if event.get("attempt") != t["attempt"] or host.stopped(launch.handle) is not True:
        return None
    key = owner_key(t)
    with ctx.locked() as book:
        row = book["owners"].get(key)
        need(row and row["attempt"] == t["attempt"] and row["slot_id"] == fingerprint(launch.slot),
             "uncertain owner", Held)
        need(row["state"] == "yielding" and row.get("result") in ("wait", "completed"),
             "uncertain worker effects", Held)
        saved = dict(row)
    if saved["result"] == "completed":
        ev = ctx.observe()
        need(saved["unit"] == "close" and saved.get("receipt") and
             ev.records.get((t["slug"], "close")) == saved["receipt"], "unverified close", Held)
        refs, _ = relevant_refs(ev, t["slug"], "close")
        refs["HEAD"] = ctx.head
    with ctx.locked() as book:
        need(book["owners"].get(key) == saved, "changed worker disposition", Held)
        if saved["result"] == "completed":
            need(fresh_pins(ctx, refs) == refs, "changed close", Held)
    host.release(launch.slot)
    with ctx.locked() as book:
        need(book["owners"].get(key) == saved, "changed worker disposition", Held)
        del book["owners"][key]
        ctx.publish(book)
    return saved


def owner_state(row):
    if os.name == "posix":
        try:
            os.kill(row["coordinator_pid"], 0)
        except ProcessLookupError:
            return "held"
        except PermissionError:
            pass
    return row["state"]


def wait_action(reason):
    if reason.startswith("refresh "):
        return "refresh-checkout"
    if reason.startswith("need "):
        return "verify-inputs"
    if reason.startswith("path ") or reason in ("capacity", "account capacity", "wave capacity",
                                                "reserved milestone", "reserved checkout", "wave milestone"):
        return "wait-release"
    return "check-authority"


def steer_changed(ctx, active, sent):
    steer = getattr(ctx.host, "steer", None)
    if not callable(steer):
        return
    try:
        ev = ctx.observe()
    except (Wait, Held, road.Invalid):
        return
    with ctx.locked() as book:
        owners = book["owners"]
    for attempt, launch in active.items():
        row = owners.get(owner_key(launch.ticket))
        if not row or row["attempt"] != attempt:
            continue
        notices = row.get("notices")
        if notices is None:  # An earlier installation reserved this unit.
            notices = reservation(launch.ticket)["notices"]
        for output, old, path, slug, unit, target in notices:
            proof = ev.proofs.get(output)
            if not proof or proof["record"]["revision"] == old:
                continue
            new = proof["record"]["revision"]
            message = (f"{path} changed from {old} to {new}. "
                       f"Refresh {target} and rerun the {slug} {unit} comparison.")
            if (attempt, message) in sent:
                continue
            sent.add((attempt, message))
            try:
                steer(attempt, message)
            except Exception:
                continue


def saved_owners(ctx, operations):
    """Pair the entire private inventory with the selected local reservations."""
    with ctx.locked() as book:
        owners = {row["slug"]: row for row in book["owners"].values() if row["slug"] in ctx.selected}
    need(len(operations) == len(owners) <= ctx.grant["workers"], "operation inventory", Held)
    slots = set()
    pairs = []
    for op in operations:
        t = op["ticket"]
        row = owners.pop(t["slug"], None)
        need(row and op["slot"] is not None and t["root"] == str(ctx.root) and t["name"] == ctx.name
             and t["head"] == ctx.head and t["harness"] == ctx.harness and t["project"] == ctx.grant["project"]
             and fingerprint(t["grant"]) == fingerprint(ctx.grant), "operation identity", Held)
        identity = reservation(t)
        del identity["state"], identity["slot_id"], identity["notices"]
        slot = fingerprint(op["slot"])
        need(slot not in slots, "duplicate slot", Held)
        slots.add(slot)
        # A partial reservation or a concurrent exchange affects only this
        # owner. Keep its capacity and scope, without settling a stale ticket.
        matched = (row["slot_id"] == slot and
                   fingerprint(identity) == fingerprint({k: row[k] for k in identity}))
        pairs.append((op if matched else None, row))
    return pairs


def release_stopped(ctx, t, slot, disposition):
    ctx.host.release(slot)
    with ctx.locked() as book:
        need(match(book, t) == disposition, "reservation changed", Held)
        del book["owners"][owner_key(t)]
        ctx.publish(book)


def retire_unused(ctx, t, saved, binding, slot):
    """Release a settled attempt with no commit. Admission rechecks all gates."""
    ref = t["ref"]
    revision = fresh_pins(ctx, [ref])[ref]
    absent = revision is None and t["new"] and t["pins"][ref] is None
    if not absent and revision != t["tip"]:
        return False
    tree = Path(t["checkout"])
    item = next(m for m in ctx.manifest["milestones"] if m["slug"] == t["slug"])
    need(tree == Path(binding["checkout"]) and ref == binding["ref"] == item["ref"]
         and t["paths"] == item["writes"][t["unit"]], "operation scope", Held)
    checkout(t, absent=absent)
    if absent:
        need(binding.get("create") is True and saved["state"] in ("reserved", "held")
             and not os.path.lexists(tree), "partial setup", Held)
    else:
        need(ctx.provider(tree) == ctx.grant["provider"]
             and road.delivery(tree, ctx.harness) == (ctx.planning, ctx.plugin), "checkout route", Held)
    authorize(ctx, t)
    with ctx.locked() as book:
        row = match(book, t)
        need(row == saved, "reservation changed", Held)
        checkout(t, absent=absent)
        if absent:
            need(not os.path.lexists(tree), "partial setup", Held)
        else:
            clean_checkout(t)
        need(fresh_pins(ctx, [ref, "HEAD"]) == {ref: revision, "HEAD": ctx.head}, "changed topic", Held)
        row["state"] = "held"
        ctx.publish(book)
        disposition = dict(row)
    release_stopped(ctx, t, slot, disposition)
    return True


def recover_owner(ctx, op, saved):
    t = deepcopy(op["ticket"])
    live = op["state"] == "live"
    need(live or op["state"] == "stopped" and op["settled"] is True, "unsettled operation", Held)
    slug, unit = t["slug"], t["unit"]
    binding = authorize(ctx, t)
    if (not live and not saved.get("receipt") and saved.get("result") != "completed"
            and retire_unused(ctx, t, saved, binding, op["slot"])):
        return None
    checkout(t)
    tree = Path(t["checkout"])
    need(tree == Path(binding["checkout"]) and ctx.provider(tree) == ctx.grant["provider"],
         "checkout authority", Held)
    need(road.delivery(tree, ctx.harness) == (ctx.planning, ctx.plugin), "checkout route", Held)
    ev = ctx.observe()
    order = ev.orders[slug]
    revision = ev.db.tips[t["ref"]]
    need(revision and t["ref"] == ev.items[slug]["ref"] and order == t["order"]
         and t["paths"] == ev.items[slug]["writes"][unit] and ev.plans[slug] == t["plan_sha256"]
         and fingerprint(ev.fact(slug, unit, t["tip"])) == t["gate_id"], "operation evidence", Held)
    observed = verified_refs(ctx, t, ev)
    committed = revision != t["tip"]
    pin, writers = None, {}
    if committed:
        pin, writers = Worker.receipt_writers(ctx, t, ev, revision, allow_dirty=live)
    count = order.index(unit) + int(committed)
    need([u for u in order if (slug, u) in ev.records] == order[:count]
         and (saved.get("result") != "completed" or unit == "close" and pin)
         and (not saved.get("receipt") or saved["receipt"] == pin), "receipt prefix", Held)

    if live:
        need(saved["state"] != "reserved" and callable(getattr(ctx.host, "attach", None)),
             "live attachment", Held)
        launch = SimpleNamespace(ctx=ctx, ticket=t, slot=op["slot"])
        attach_ticket = deepcopy(t)
    authorize(ctx, t)
    checkout(t)
    with ctx.locked() as book:
        row = match(book, t)
        need(row == saved, "reservation changed", Held)
        source_owners(ctx, book, t)
        need(check_refs(ctx, t, committed=committed, observed=observed) == revision,
             "checkout changed", Held)
        dirty, _ = work_paths(t)
        need(live or not dirty, "unsettled checkout", Held)
        if pin and (not dirty or row.get("receipt") == pin):
            row["receipt"] = pin
            book["accepted"].update(writers)
        if live:
            need("result" not in row or row["result"] in ("wait", "completed") and isinstance(row.get("reason"), str),
                 "worker disposition", Held)
            row["state"] = "yielding" if "result" in row else "active"
        else:
            row["state"] = "held"
        ctx.publish(book)
        disposition = dict(row)
    if live:
        # On attachment failure compare against our own published state.
        # Further worker progress must still prevent the fallback hold.
        saved.update(disposition)
        launch.handle = ctx.host.attach(attach_ticket)
        need(launch.handle is not None, "live attachment", Held)
        return launch
    release_stopped(ctx, t, op["slot"], disposition)


def coordinate(ctx, *, operations=None):
    host = ctx.host
    active, waits, stopped, held = {}, {}, set(), set()
    actions = {}
    notices = set()
    proofs = {slug: [] for slug in ctx.selected}
    # Validate scope integration for the whole selection before writing anything.
    for slug in ctx.selected:
        binding = host.binding(slug)
        if binding is not None:
            need(isinstance(binding, dict) and binding.get("enforce_paths") is True,
                 "missing host scope enforcement", Integration)
    if operations is not None:
        for op, row in saved_owners(ctx, operations):
            if op is None:
                held.add(row["slug"])
                waits[row["slug"]] = row["unit"] + " held reservation identity"
                continue
            try:
                launch = recover_owner(ctx, op, row)
            except Exception:
                hold(ctx, op["ticket"], expected=row)
                held.add(row["slug"])
                waits[row["slug"]] = row["unit"] + " held uncertain worker effects"
            else:
                if launch is not None:
                    active[row["attempt"]] = launch
    while True:
        busy = {launch.ticket["slug"] for launch in active.values()}
        pending = [s for s in ctx.selected if s not in busy | held | stopped]
        if pending and len(active) < ctx.grant["workers"]:
            try:
                ev = ctx.observe()
                with ctx.locked() as book:
                    owners = {o["slug"]: owner_state(o) for o in book["owners"].values()}
            except Exception:
                if not active:
                    raise
                for slug in pending:
                    held.add(slug)
                    waits[slug] = "held changed observation"
                pending = []
            for slug in pending:
                proofs[slug] = list(dict.fromkeys(link["output"] for unit in ev.orders[slug]
                                                 for link in ev.links.get((slug, unit), [])))
                if slug in owners:
                    if owners[slug] == "held":
                        held.add(slug)
                        waits[slug] = "held reservation"
                    else:
                        waits[slug] = "wait reserved milestone"
                        actions[slug] = wait_action("reserved milestone")
                    continue
                unit = first(ev, slug)
                if unit is None:
                    waits[slug] = "completed"
                    stopped.add(slug)
                    continue
                try:
                    launch = admit((ctx, ev), slug, unit, host=host)
                except Wait as exc:
                    reason = str(exc)
                    actions[slug] = wait_action(reason)
                    waits[slug] = unit + " wait " + reason
                except Held as exc:
                    held.add(slug)
                    waits[slug] = unit + " held " + str(exc)
                except Integration:
                    if not active:
                        raise
                    held.add(slug)
                    waits[slug] = unit + " held host integration"
                except Exception:
                    held.add(slug)
                    waits[slug] = unit + " held invalid reservation or authority"
                else:
                    active[launch.ticket["attempt"]] = launch
                    waits[slug] = unit + " active"
                    if len(active) == ctx.grant["workers"]:
                        break
        if not active:
            break
        try:
            event = host.wait([launch.handle for launch in active.values()])
            steer_changed(ctx, active, notices)
            launch = active.get(event.get("attempt"))
            if launch is None:
                continue
            slug = launch.ticket["slug"]
            try:
                saved = settle(launch, event, host=host)
            except Exception:
                hold(ctx, launch.ticket)
                held.add(slug)
                waits[slug] = "held uncertain worker effects"
            else:
                if saved is None:
                    continue
                if saved["result"] == "wait":
                    reason = public_reason(launch.ticket, saved["reason"])
                    actions[slug] = wait_action(reason)
                    waits[slug] = saved["unit"] + " wait " + reason
                    if not saved.get("receipt"):
                        stopped.add(slug)
                else:
                    waits[slug] = "completed"
                    stopped.add(slug)
            del active[launch.ticket["attempt"]]
        except Exception:
            for launch in active.values():
                hold(ctx, launch.ticket)
            raise Held("supervisor acknowledgement") from None
    report = []
    for slug in ctx.selected:
        state = waits.get(slug, "wait")
        if slug in held:
            action = "reconcile-effects"
        elif state == "completed":
            action = "none"
        else:
            action = actions.get(slug, "check-authority")
        report.append(f"{slug} {state} verified={','.join(proofs[slug]) or '-'} next={action}\n")
    return int(bool(held)), "".join(report)


def run(root, name, *, harness, selected=None, workers, supervisor=None):
    return execute(root, name, harness, selected, workers, supervisor, recovering=False)


def resume(root, name, *, harness, supervisor=None):
    return execute(root, name, harness, None, None, supervisor, recovering=True)


def execute(root, name, harness, selected, workers, supervisor, *, recovering):
    """Return (exit code, public report). Never print host exceptions or private credentials."""
    try:
        if recovering:
            road.ident(name)
            need(harness in ("claude", "codex"), "invalid harness", Integration)
            need(callable(getattr(supervisor, "saved_run", None)),
                 "supply a trusted roadmap supervisor with saved run authority", Integration)
        need(all(callable(getattr(supervisor, k, None)) for k in (
            "run_grant", "binding", "verify", "reserve", "release", "setup", "launch", "wait", "stopped")),
            "supply a trusted roadmap supervisor", Integration)
        operations = None
        if recovering:
            saved = supervisor.saved_run(name)
            need(isinstance(saved, dict) and isinstance(saved.get("grant"), dict),
                 "missing saved run grant", Integration)
            need(saved.get("exclusive") is True, "exclusive takeover required", Held)
            grant = saved["grant"]
            need(road.fields(grant, "project", "common_sha256", "provider", "manifest_sha256", "selected", "workers")
                 and all(isinstance(grant[k], str) for k in ("project", "common_sha256", "provider", "manifest_sha256"))
                 and road.OID.fullmatch(grant["project"]) and grant["provider"] in ("dvtp", "dvtm")
                 and all(re.fullmatch(r"[0-9a-f]{64}", grant[k]) for k in ("common_sha256", "manifest_sha256"))
                 and isinstance(grant["selected"], list) and grant["selected"]
                 and all(road.ident(slug) for slug in grant["selected"])
                 and len(set(grant["selected"])) == len(grant["selected"])
                 and type(grant["workers"]) is int and grant["workers"] > 0, "invalid saved run grant", Integration)
            need(fingerprint(grant) == fingerprint(supervisor.run_grant()), "saved run authority", Held)
            selected, workers = grant["selected"], grant["workers"]
            operations = saved.get("operations")
            need(isinstance(operations, list), "missing operation inventory", Held)
        ctx = Context(root, name, harness, selected, workers, supervisor,
                      saved_grant=grant if recovering else None)
        try:
            return coordinate(ctx, operations=operations)
        finally:
            ctx.db.close()
    except Integration as exc:
        return 2, "error " + str(exc) + "\n"
    except Wait as exc:
        return 0, "wait " + str(exc) + "\n"
    except Held as exc:
        return 1, "held " + str(exc) + "\n"
    except road.Invalid:
        return 2, "error invalid roadmap or workflow\n"
    except (KeyError, TypeError, ValueError, OSError, UnicodeError, RecursionError):
        return 2, "error invalid dispatch inputs\n"
    except Exception:
        return 1, "held supervisor unavailable\n"
