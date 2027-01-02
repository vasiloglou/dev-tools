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
import importlib
import json
import os
from pathlib import Path
import re
import runpy
import stat
import subprocess
import sys
import tempfile
import time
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
        if len(args) == 3 and args[:2] == ("ls-tree", "-z"):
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
            need(config and config["delivery"].get(self.harness) == "sync"
                 and config["workflow"] == getattr(self, "workflow", "milestone"), "provider authority")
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

    def recover(self, op, row):
        return recover_owner(self, op, row)

    def pending_unit(self, ev, slug, reserved):
        verified = list(dict.fromkeys(link["output"] for unit in ev.orders[slug]
                                      for link in ev.links.get((slug, unit), [])))
        unit = None if reserved else first(ev, slug)
        return unit, verified, None

    def admit(self, ev, slug, unit):
        return admit((self, ev), slug, unit, host=self.host)

    def settle(self, launch, event):
        return settle(launch, event, host=self.host)


SKILLS = HERE.parents[2] if HERE.parents[1].name == "milestone" else HERE.parents[1]


def controller():
    """Load the controller and its two siblings from this delivery."""
    scripts = SKILLS / "coders/scripts"
    names = ("usage_accounting", "usage_capture", "usage_controller")
    for name in names:
        source = scripts / (name + ".py")
        need(source.is_file() and source.resolve() == source, "controller", Integration)
        if name in sys.modules:
            need(Path(sys.modules[name].__file__).resolve() == source,
                 "controller", Integration)
    sys.path.insert(0, str(scripts))
    try:
        return importlib.import_module("usage_controller")
    finally:
        sys.path.pop(0)


class PhaseContext(Context):
    """Adapt committed roadmap phases to the shared coordinator and v1 owner book."""

    def __init__(self, root, harness, phases, workers, host):
        need(harness in ("claude", "codex") and type(workers) is int and workers > 0,
             "invalid invocation", Integration)
        self.root, self.harness, self.host = Path(root).resolve(), harness, host
        self.planning, self.plugin = road.delivery(self.root, harness, requested="phase")
        self.reader = road.phase_reader(self.plugin)
        self.native, self.execution, self.registration_lock, self.routing = companions()
        db = road.Snapshot(self.root)
        need(gitpath(db, "--show-toplevel") == self.root, "invalid root", Integration)
        self.common = gitpath(db, "--git-common-dir").resolve()
        self.path = self.common / "dvt-roadmap-reservations.json"
        base = db.resolve("HEAD")
        need(base, "missing head", Integration)
        project = self.native.Checkout(self.root, self.reader, revision=base).project
        body = dict(road.phase_documents(db, base, self.planning), phases=phases)
        data = road.read_phase_inputs(body, reader=self.reader)
        road.require(data["selected"] <= data["rows"].keys(), "unknown-phase")
        self.selected = {road.ident("roadmap-phase-" + key.replace(".", "-")): key
                         for key in data["rows"] if key in data["selected"]}
        self.grant = dict(project=project, base=base, selected=list(self.selected.values()), workers=workers)
        self.integration = "HEAD"
        self.initial = data
        self.db = db
        self.base_branch = self.reader.parse_frontmatter(body["state"]).get("base_branch")

    workflow = "phase"

    def bind(self, grant, *, starting=False):
        db = self.db
        self.name = grant["run_id"]
        self.integration = road.branch(grant["integration_ref"])
        self.protected = road.branch("refs/heads/" + self.base_branch)
        self.routing_files = route_files(self.root, self.harness)
        schedule = grant["schedule"]
        need(re.fullmatch(road.RUN_ID, self.name) and type(grant["auto"]) is bool
             and isinstance(schedule, dict) and set(schedule) == set(self.selected.values())
             and all(re.fullmatch("[0-9a-f]{64}", value) for value in schedule.values()),
             "invalid phase grant", Integration)
        self.graph = [(k, v["edges"]) for k, v in self.initial["rows"].items()]
        self.grant.update(workflow=self.workflow, provider=self.provider(self.root), harness=self.harness,
                          common_sha256=checksum(os.fsencode(self.common)), graph_sha256=fingerprint(self.graph),
                          run_id=self.name, integration_ref=self.integration, auto=grant["auto"],
                          schedule=deepcopy(schedule))
        if "integrated_regression" in grant:
            command = grant["integrated_regression"]
            need(self.native.run_command(command), "invalid integrated regression", Integration)
            self.grant["integrated_regression"] = command
        need(fingerprint(grant) == fingerprint(self.grant), "phase grant mismatch", Integration)
        self.run_authority()
        self.head = db.resolve(self.integration)
        need(self.head and (not starting or self.head == self.grant["base"]), "integration start", Integration)
        self.check_tip(self.head)

    def check_tip(self, expected):
        db = self.db
        base = self.grant["base"]
        need(db.resolve("HEAD", fresh=True) == base and db.resolve(self.protected, fresh=True) == base
             and db.resolve(self.integration, fresh=True) == expected, "changed phase ref", Held)
        occupied = db.git("worktree", "list", "--porcelain", "-z", fresh=True).split(b"\0")
        forbidden = [self.protected, *(os.fsdecode(r[7:]) for r in occupied if r.startswith(b"branch "))]
        need(all(road.normalized(self.integration) != road.normalized(r) for r in forbidden),
             "unsafe integration branch", Integration)

    def phase_observation(self):
        self.run_authority()
        need(self.routing_files == route_files(self.root, self.harness)
             and self.provider(self.root) == self.grant["provider"], "route changed", Held)
        return self.host.phase_observation(self.head)

    def observe(self):
        self.db = road.Snapshot(self.root)
        self.head = self.db.resolve(self.integration)
        need(self.db.ancestor(self.grant["base"], self.head), "integration history", Held)
        host = self.phase_observation()
        ev = self.evaluate(self.head, host)
        if self.integration != "HEAD":
            self.check_tip(self.head)
        need(self.db.resolve(self.integration, fresh=True) == self.head, "coordinator revision changed")
        return ev

    def evaluate(self, head, host):
        need(isinstance(host, dict) and host.get("head") == head, "stale phase observation")
        ev = SimpleNamespace(db=self.db, head=head, planning=self.planning,
                             reader=self.reader, history={}, host=host)
        body = dict(road.phase_documents(self.db, head, self.planning),
                    phases=",".join(self.selected.values()))
        if self.integration != "HEAD":
            ev.host = dict(host, verify=self.host.verify)
            ev.landings = self.history(head, host.get("accepted", {}))
        proof = valid_phase if self.integration != "HEAD" else road.phase_proof
        ev.report = road.phase_eligibility(body, reader=self.reader, observation=ev, proof=proof)
        ev.rows = ev.report["rows"]
        if self.integration != "HEAD":
            rows, done = ev.history[head]
            need([(k, v["edges"]) for k, v in rows.items()] == self.graph
                 and done == self.initial["done"] | ev.landings.keys()
                 and self.reader.parse_frontmatter(body["state"]).get("base_branch") == self.base_branch,
                 "integration graph", Held)
            ev.stale = set()
            for phase in done & ev.rows.keys():
                if not valid_phase(ev, phase):
                    ev.stale.add(phase)
                    ev.rows[phase].update(holds=["proof"], next="verify")
        need(road.delivery(self.root, self.harness, requested="phase") == (self.planning, self.plugin),
             "route changed")
        return ev

    def history(self, head, accepted):
        # Only the host's durable, authenticated merges may extend this run.
        base = self.grant["base"]
        by_merge = {entry["merge"]: key for key, entry in accepted.items()}
        prior = base
        result = {}
        starts = {base}
        for merge in self.db.git("rev-list", "--first-parent", "--reverse", f"{base}..{head}").decode().splitlines():
            history = self.db.git("rev-list", "--parents", "-1", merge).decode().split()
            need(len(history) == 3, "unrecognized integration", Held)
            _, parent, topic = history
            key = by_merge.get(merge)
            need(key in self.grant["selected"] and parent == prior and key not in result,
                 "unrecognized integration", Held)
            entry = accepted[key]
            need(entry["proof"]["kind"] == "native" and entry["proof"]["transition"] == topic
                 and entry["start"] in starts
                 and self.db.ancestor(entry["start"], topic), "integration receipt", Held)
            starts.add(merge)
            prior, result[key] = merge, entry
        need(prior == head, "integration ancestry", Held)
        return result

    def admit(self, ev, slug, unit):
        phase = self.selected[slug]
        row = ev.rows[phase]
        need(type(row["slot"]) is int, ",".join(row["holds"]) or "capacity")
        binding = current_binding(self, phase)
        # The report escapes path names. Only original paths may enter the book.
        paths = road.phase_scope(ev, phase, row["state"])
        need(paths and all(road.path_name(p, scope=True) for p in paths), "scope")
        ref = road.branch(binding["ref"]) if "ref" in binding else None
        account = native_hash(binding["account"]) if binding.get("account") else None
        ticket = dict(root=str(self.root), harness=self.harness, grant=self.grant,
                      project=self.grant["project"], slug=slug, phase=phase, unit=unit, order=[unit],
                      head=ev.head, tip=ev.head, base=ev.head, paths=paths, inputs=row["verified"],
                      sources=[], attempt=uuid.uuid4().hex, coordinator_pid=os.getpid(),
                      binding_id=fingerprint(binding), account_id=account,
                      ref=ref, checkout=binding.get("checkout"), new=False)
        if self.integration != "HEAD":
            self.prepare(ticket, binding, ev)
        else:
            with self.locked() as book:
                available(self, book, ticket, evidence=None)
                need(ev.db.resolve("HEAD", fresh=True) == ev.head, "coordinator revision changed")
        return self.launch(ticket)

    def validate_workers(self, start=None):
        identities, directories = set(), []
        issues = []
        if start is not None:
            pending = set(self.selected.values()) - self.initial["done"]
            shortage = road.decision_shortage(self, pending)
            if shortage:
                issues.append(shortage)
        for phase in self.selected.values():
            binding = scoped_binding(self.host, phase)
            if binding is None or self.integration == "HEAD":
                continue
            self.phase_binding(phase, binding)
            route = binding["route"]
            if start is not None and phase in pending:
                match = self.reader.BRANCH_NAME.fullmatch(route["branch"])
                if not match or match[1] != phase:
                    issues.append(phase + " register phase branch")
                api = controller()
                try:
                    api.identity(route["executable"])
                except api.Compatibility:
                    issues.append(phase + " controller unavailable")
                for path, _ in road.shared_manifests(self, binding["paths"]):
                    if path not in binding.get("catalog", []):
                        issues.append(phase + " reserve " + path)
            for field in ("agent", "ref"):
                identity = field, road.normalized(binding[field])
                need(identity not in identities, "duplicate phase worker", Integration)
                identities.add(identity)
            for field in ("repo", "state", "trace_root"):
                path = route[field]
                need(str(Path(path).resolve()) == path and not any(road.overlap(path, p) for p in directories),
                     "overlapping phase directories", Integration)
                directories.append(path)
        if issues:
            for key, row in start.rows.items():
                if "proof" in row["holds"]:
                    issues.append(key + " verify predecessor history")
            raise Integration(", ".join(issues))

    def record_stop(self, slug, ticket, saved, stopped, proofs, waits):
        stopped.add(slug)
        proofs[slug] = ticket["inputs"]
        waits[slug] = "completed" if saved["result"] == "completed" else "wait " + saved["reason"]

    stale_hold = "held stale completion"

    def pending_unit(self, ev, slug, reserved):
        phase = self.selected[slug]
        row = ev.rows[phase]
        unit = None if row["state"] == "complete" else "phase-1"
        reason = self.stale_hold if phase in getattr(ev, "stale", ()) else None
        return unit, row["verified"], reason

    def reconcile_stale(self, held, waits):
        if self.integration != "HEAD":
            final = self.observe()
            for slug, phase in self.selected.items():
                if phase in final.stale:
                    held.add(slug)
                    waits[slug] = self.stale_hold

    def phase_binding(self, phase, binding):
        g = self.grant
        route, selection = binding["route"], binding["selection"]
        ref = road.branch(binding["ref"])
        verify = selection["verification"]
        try:
            api = controller()
            api._verify_selection(selection)
            api._verify_provider(selection["provider"])
            # Check the full route before setup. The new checkout may not exist yet.
            api._progress_route(route, measured=False)
        except Exception:
            raise Integration("invalid phase controller route") from None
        need("milestone_budget" not in route and binding["phase"] == phase and binding["run_id"] == self.name
             and binding["project"] == g["project"] and binding["common_sha256"] == g["common_sha256"]
             and binding["enforce_paths"] is True and binding["account"] and binding["agent"]
             and route["producer"] == "controller" and route["repo"] == binding["checkout"] and route["branch"] == ref[11:]
             and all(road.normalized(ref) != road.normalized(r) for r in (self.integration, self.protected))
             and selection == dict(scope="roadmap", phase=phase, phases=[phase], milestone=None,
                                   verification=verify, provider=g["provider"], harness=self.harness)
             and road.fields(verify, "native", "capture", "review", "refactoring")
             and all(type(v) is bool for v in verify.values()) and verify["native"] and verify["capture"]
             and all(type(binding["limits"][k]) is int and binding["limits"][k] >= 0
                     for k in ("capture", "controller", "repair", "review", "commit")),
             "invalid phase binding", Integration)

    def prepare(self, t, binding, ev):
        key = t["phase"]
        self.phase_binding(key, binding)
        branch = self.reader.BRANCH_NAME.fullmatch(binding["route"]["branch"])
        need(branch and branch[1] == key, "register phase branch", Held)
        shared = [f"{self.planning}/{name}.md" for name in ("ROADMAP", "STATE", "DECISIONS", "REQUIREMENTS")]
        shared.extend(road.path_name(p) for p in binding.get("catalog", []))
        product = t["paths"]
        for path, _ in road.shared_manifests(ev, product):
            need(path in shared, "reserve " + path, Held)
        need(product == binding["paths"], "scope")
        evidence = [f"{self.planning}/{key}-DVT-{kind}.json" for kind in ("VERIFICATION", "COMPLETION")]
        folder = road.path_name(binding["folder"])
        need(folder.rpartition("/")[0] == f"{self.planning}/phases"
             and folder.split("/")[-1].startswith(key + "-"), "phase folder")
        evidence.append(folder + "/")
        need(not any(road.overlap(p, self.planning) for p in product)
             and not any(road.overlap(p, s) for p in product + evidence for s in shared)
             and not any(road.overlap(p, r) for p in product + evidence + shared
                         for r in (*self.routing_files, ".devtools/governed-completion.json")), "protected scope")
        pins = phase_inputs(ev, key)
        need(not any(road.overlap(p, path) for pin in pins.values() for path in pin["outputs"]
                     for p in product + evidence + shared), "protected input")
        new = ev.db.resolve(t["ref"], fresh=True) is None
        need(not new or binding.get("create") is True, "setup grant")
        t.update(name=self.name, product=product, paths=product + evidence, shared=shared,
                 pins=pins, new=new, protected=self.protected)
        t["binding_id"] = phase_identity(t, binding)
        checkout(t, absent=new)
        if not new:
            clean_checkout(t)

    def current(self, t, *, completed=False):
        binding = current_binding(self, t["phase"])
        need(fingerprint(t["grant"]) == fingerprint(self.grant)
             and phase_identity(t, binding) == t["binding_id"] and self.selected[t["slug"]] == t["phase"]
             and t["name"] == self.name and t["protected"] == self.protected, "phase authority", Held)
        ev = self.observe()
        key = t["phase"]
        need(t["tip"] in {self.grant["base"], *(r["merge"] for r in ev.landings.values())}
             and ev.db.ancestor(t["tip"], ev.head) and t["tip"] == t["head"] == t["base"]
             and phase_inputs(ev, key) == t["pins"] and ev.rows[key]["verified"] == t["inputs"]
             and (completed or ev.rows[key]["state"] != "complete" and ev.host["gates"].get(key) == "clear"
                  and road.phase_scope(ev, key, ev.rows[key]["state"]) == t["product"]),
             "stale phase inputs", Held)
        return ev

    def launch(self, t):
        ev = self.current(t)
        need(ev.head == t["tip"] and type(ev.rows[t["phase"]]["slot"]) is int, "phase readiness")
        return launch_reserved(self, t)

    def settle(self, launch, event):
        t = launch.ticket
        if event.get("attempt") != t["attempt"]:
            return None
        stopped = self.host.stopped(launch.handle)
        if stopped is False:
            self.current(t)
            return None
        need(stopped is True, "uncertain phase stop", Held)
        return self.finish(t, launch.slot)

    def finish(self, t, slot, *, released=False, recovering=False):
        with self.locked() as book:
            row = phase_owner(book, t)
            need(row["slot_id"] == fingerprint(slot), "slot identity", Held)
        ev = self.observe()
        regression_stopped = getattr(self.host, "regression_stopped", None)
        if regression_stopped is not None:
            need(regression_stopped(deepcopy(t)) is True, "regression still running", Held)
        completion = self.host.completion(deepcopy(t))
        need(isinstance(completion, dict), "missing completion receipt", Held)
        if completion.get("result") == "wait":
            current = self.current(t)
            need(completion.get("attempt") == t["attempt"] and completion.get("settled") is True,
                 "unsettled phase", Held)
            unused = (recovering and t["new"] and row["state"] != "active"
                      and row.get("result", "wait") == "wait"
                      and not os.path.lexists(t["checkout"]) and self.db.resolve(t["ref"], fresh=True) is None)
            if not unused:
                need(audit_phase(self, t, clean=True) == t["tip"], "unsettled phase", Held)
            with self.locked() as book:
                saved = match(book, t)
                self.check_tip(current.head)
                if unused:
                    checkout(t, absent=True)
                    need(not os.path.lexists(t["checkout"]) and not os.path.lexists(self.common / t["ref"]),
                         "partial setup", Held)
                need(saved == row and self.db.resolve(t["ref"], fresh=True) == (None if unused else t["tip"]),
                     "changed phase", Held)
                saved.update(state="yielding", result="wait", reason=public_reason(t, completion.get("reason", "wait")))
                self.publish(book)
        else:
            integrate_phase(self, t, expected_tip=ev.head, completion=completion)
            with self.locked() as book:
                saved = match(book, t)
                need(saved["state"] == "yielding" and saved["result"] == "completed", "unsettled phase", Held)
        release_stopped(self, t, slot, saved, released=released)
        return saved

    def restart(self, op, saved):
        """Continue a verified checkpoint in its existing slot, without settling it."""
        old, revision = op["ticket"], op["restart_at"]
        need(op["state"] == "stopped" and op["settled"] is True and not op.get("released")
             and saved["state"] == "held" and "result" not in saved and revision != old["tip"]
             and callable(getattr(self.host, "regression_stopped", None))
             and callable(getattr(self.host, "save_restart", None)), "unconfirmed restart", Held)
        need(self.host.regression_stopped(deepcopy(old)) is True, "regression still running", Held)
        binding = current_binding(self, old["phase"])
        prior = op.get("previous_binding", binding)
        need(phase_identity(old, prior) == old["binding_id"], "previous binding", Held)
        # Authenticate the old history under its original scope, even when the
        # host has since approved a missing manifest or a fresh repair allowance.
        need(audit_phase(self, old, clean=True) == revision, "checkpoint changed", Held)
        ev = self.observe()
        extra = [p for p, _ in road.shared_manifests(ev, old["product"]) if p not in old["shared"]]
        expected = dict(prior, limits=binding["limits"])
        if extra:
            expected["catalog"] = prior.get("catalog", []) + extra
        need(fingerprint(binding) == fingerprint(expected), "repair binding", Held)
        t = dict(deepcopy(old), paths=old["product"], coordinator_pid=os.getpid(),
                 restart_at=revision, generation=old["generation"] + 1)
        self.prepare(t, binding, ev)
        need(t["paths"] == old["paths"] and t["pins"] == old["pins"]
             and t["shared"] == old["shared"] + extra and not t["new"], "repair scope", Held)
        # Stage both generations privately before the atomic book exchange.
        # If interrupted, only the generation matching the book can run.
        need(self.host.save_restart(deepcopy(t)) is True, "restart acknowledgement", Held)
        self.current(t)
        with self.locked() as book:
            row = match(book, old)
            need(row == saved and self.db.resolve(t["ref"], fresh=True) == revision,
                 "changed operation", Held)
            self.check_tip(ev.head)
            clean_checkout(t)
            row.update(state="active", generation=t["generation"], binding_id=t["binding_id"],
                       coordinator_pid=t["coordinator_pid"])
            self.publish(book)
            saved.update(row)
        handle = self.host.launch(deepcopy(t))
        need(handle is not None, "restart acknowledgement", Held)
        return SimpleNamespace(ctx=self, ticket=t, slot=op["slot"], handle=handle)

    def recover(self, op, saved):
        if "restart_at" in op:
            return self.restart(op, saved)
        t = deepcopy(op["ticket"])
        if op["state"] == "stopped" and op["settled"] is True:
            return self.finish(t, op["slot"], released=op.get("released") is True, recovering=True)
        need(op["state"] == "live" and saved["state"] in ("active", "held")
             and not op.get("released") and callable(getattr(self.host, "attach", None)),
             "unsettled operation", Held)
        self.current(t)
        revision = audit_phase(self, t)
        with self.locked() as book:
            row = match(book, t)
            need(row == saved and self.db.resolve(t["ref"], fresh=True) == revision, "changed operation", Held)
            row["state"] = "active"
            self.publish(book)
            saved.update(row)
        handle = self.host.attach(deepcopy(t))
        need(handle is not None, "live attachment", Held)
        return SimpleNamespace(ctx=self, ticket=t, slot=op["slot"], handle=handle)


def phase_identity(t, binding):
    return fingerprint([binding, {k: v for k, v in t.items() if k not in ("generation", "binding_id")}])


def valid_phase(ev, key):
    # Follow saved input identities as well as the current output blobs. A
    # replacement at identical bytes still invalidates the original consumer.
    if not hasattr(ev, "valid"):
        ev.valid = {}
    if key not in ev.valid:
        ev.valid[key] = False
        pin = road.phase_proof(ev, key)
        if not pin:
            return False
        if key in ev.landings:
            receipt = ev.landings[key]
            edges = ev.history[ev.head][0][key]["edges"]
            if (receipt["proof"] != ev.host["proofs"][key] or set(receipt["pins"]) != set(edges)
                    or any(not valid_phase(ev, dep) or receipt["pins"][dep] != ev.host["proofs"][dep]
                           for dep in edges)):
                return False
        ev.valid[key] = pin
    return ev.valid[key]


def phase_inputs(ev, key):
    row = ev.rows[key]
    need(not row["waiting"] and all(valid_phase(ev, k) for k in row["recorded"]), "stale predecessor", Held)
    return {k: deepcopy(ev.host["proofs"][k]) for k in row["recorded"]}


def phase_checkout(ctx, t):
    checkout(t)
    root = Path(t["checkout"])
    need(ctx.provider(root) == ctx.grant["provider"]
         and road.delivery(root, ctx.harness, requested="phase") == (ctx.planning, ctx.plugin),
         "checkout route", Held)


def phase_owner(book, t):
    # An interrupted publication can still own the exact shared files.
    row = book["owners"].get(owner_key(t))
    if row and row["paths"] == t["paths"] + t["shared"]:
        return match(book, dict(t, paths=row["paths"]))
    return match(book, t)


def phase_delta(db, before, after):
    data = db.git("diff", "--no-renames", "--no-ext-diff", "--no-textconv", "--name-only", "-z",
                  "--ignore-submodules=none", before, after, "--")
    paths = {road.path_name(os.fsdecode(p)) for p in data.split(b"\0") if p}
    for path in paths:
        for rev in (before, after):
            entry = db.entry(rev, path)
            need(not entry or entry[0] in ("100644", "100755") and entry[1], "unsafe phase delta", Held)
    return paths


def audit_phase(ctx, t, *, clean=False):
    phase_checkout(ctx, t)
    db = ctx.db
    revision = db.resolve(t["ref"], fresh=True)
    prior = t["tip"]
    need(revision and db.ancestor(prior, revision), "phase ancestry", Held)
    scope = t["paths"] + t["shared"]
    live, _ = work_paths(dict(t, paths=scope))
    need(not clean or not live, "dirty phase checkout", Held)
    history = []
    for line in db.git("rev-list", "--parents", "--reverse", f"{prior}..{revision}").decode().splitlines():
        commit, parent = line.split()
        paths = phase_delta(db, parent, commit)
        need(parent == prior and all(road.inside(scope, p) for p in paths), "phase commit scope", Held)
        history.append(dict(parent=parent, revision=commit, paths=sorted(paths)))
        prior = commit
    # Authenticate each stage and its allowed edits, including reverted writes.
    need(prior == revision and ctx.host.replay(deepcopy(t), history, sorted(live)) is True
         and db.resolve(t["ref"], fresh=True) == revision, "phase checkpoints", Held)
    return revision


def regression_failures(host, base, revision, result):
    """One focused comparison per failing node on the same base and environment."""
    failures = result.get("failures")
    need(result.get("revision") == revision and isinstance(failures, dict) and failures
         and all(isinstance(k, str) and k and isinstance(v, str) and v for k, v in failures.items()),
         "invalid regression report", Held)
    env = result.get("environment")
    need(isinstance(env, str) and env, "missing regression environment", Held)
    need(isinstance(getattr(host, "baseline_cache", None), dict)
         and callable(getattr(host, "focused_baseline", None)), "focused baseline unavailable", Held)
    cache = host.baseline_cache.setdefault((base, env), {})
    need(isinstance(cache, dict), "invalid focused baseline", Held)
    missing = sorted(failures.keys() - cache.keys())
    if missing:
        # Only the trusted host can authorize and run these exact IDs.
        reply = host.focused_baseline(base, env, missing.copy())
        need(isinstance(reply, dict) and reply.get("revision") == base and reply.get("environment") == env
             and isinstance(reply.get("results"), dict) and reply["results"].keys() == set(missing), "incomplete focused baseline", Held)
        cache.update(reply["results"])
    inherited = sorted(k for k, value in failures.items() if cache[k] == value)
    return dict(base=base, inherited=inherited, unresolved=sorted(failures.keys() - set(inherited)))


def verify_manifests(ctx, ticket, revision, *, parent=None):
    """Read committed objects only. Never run a project generator or grant writes."""
    if not any(p.endswith(".sha256") for p in ctx.reader.SETTINGS["shared_files"]):
        return
    db = Database(ctx.root)
    try:
        base = SimpleNamespace(db=db, reader=ctx.reader, head=ticket["tip"])
        for path, original in road.shared_manifests(base, ticket["product"]):
            need(path in ticket["shared"], "reserve shared manifest " + path, Held)
            rows = road.manifest_rows(db, revision, path)
            expected = original.keys() | rows.keys()
            if parent is not None:
                expected.update(road.manifest_rows(db, parent, path))
            for name in expected:
                blob = db.blob(revision, name)
                if name not in rows and db.entry(revision, name) is None:
                    continue
                need(blob is not None and rows.get(name) == checksum(blob),
                     "regenerate shared manifest " + path, Held)
    except road.Invalid as exc:
        raise Held("check shared manifest") from exc
    finally:
        db.close()


def phase_schedule(ctx, t, tested):
    db, key = ctx.db, t["phase"]
    marker = road.document(db.blob(tested, f"{ctx.planning}/{key}-DVT-VERIFICATION.json"))
    dec = marker.get("dec")
    need(isinstance(dec, str) and ctx.reader.DEC_ID.fullmatch(dec) and dec == t.get("dec", dec),
         "verification decision", Held)
    verify = current_binding(ctx, key)["selection"]["verification"]
    requirements, regression = marker["requirements"], marker["regression"]
    need(marker["format"] == "roadmap-verification/1" and isinstance(requirements, dict) and requirements
         and "regression" not in requirements and all(map(ctx.native.run_command, requirements.values()))
         and ctx.native.run_command(regression) and regression not in requirements.values()
         and ctx.grant.get("integrated_regression") not in [regression, *requirements.values()]
         and marker["phase"] == key and marker["project"] == t["project"] and marker["planning_dir"] == ctx.planning
         and marker["base"] == ctx.grant["base"] and marker["base_branch"] == ctx.base_branch
         and marker["branch"] == t["ref"][11:] and marker["driver"] == ctx.harness
         and all(marker[k] is verify[k] for k in ("capture", "review", "refactoring"))
         and fingerprint({k: marker[k] for k in ("requirements", "regression")}) == ctx.grant["schedule"][key],
         "verification schedule", Held)


def phase_result(ctx, t, completion):
    db, key = ctx.db, t["phase"]
    topic = audit_phase(ctx, t, clean=True)
    tested = completion["revision"]
    need(completion["kind"] == "native" and topic == completion["transition"]
         and db.git("rev-list", "--parents", "-1", topic).decode().split() == [topic, tested]
         and db.ancestor(t["tip"], tested), "native phase completion", Held)
    phase_schedule(ctx, t, tested)
    documents = road.phase_documents(db, topic, ctx.planning)
    rows, done = road.phase_records(**documents, reader=ctx.reader)
    start = road.phase_documents(db, t["tip"], ctx.planning)
    original, before = road.phase_records(**start, reader=ctx.reader)
    need(key not in before and done == before | {key} and rows == (original | {key: dict(original[key], state="complete")}),
         "worker completion set", Held)
    delta = phase_delta(db, t["tip"], topic)
    products = {p for p in delta if road.inside(t["product"], p)}
    need(products == set(completion["outputs"]) and not any(road.inside(t["product"], p)
         for p in phase_delta(db, tested, topic)), "untested phase delta", Held)
    return topic, delta


def integrate_phase(ctx, ticket, *, expected_tip, completion):
    t, key = ticket, ticket["phase"]
    ev = ctx.observe()
    need(ev.head == expected_tip, "integration moved", Held)
    prior = ev.landings.get(key)
    ev = ctx.current(t, completed=bool(prior))
    need(ev.head == expected_tip, "integration moved", Held)
    db = ev.db
    topic, delta = phase_result(ctx, t, completion)
    shared = set(t["shared"])
    exclusive = delta - shared
    # A crash after update-ref must replay the same merge without preparing
    # another one. The host retains the candidate receipt before publication.
    if prior:
        merge = prior["merge"]
        _, parent, _ = db.git("rev-list", "--parents", "-1", merge).decode().split()
        if merge != expected_tip:
            # A later merge can follow a completed book update while release
            # is still pending. Never roll its writer pins back.
            need(key not in ev.stale and prior["attempt"] == t["attempt"] and prior["proof"] == completion
                 and prior["pins"] == t["pins"] and prior["start"] == t["tip"]
                 and ctx.host.verify_integration(deepcopy(t), parent, topic, merge) is True,
                 "changed publication", Held)
            with ctx.locked() as book:
                row = match(book, t)
                ctx.check_tip(expected_tip)
                need(row.get("result") == "completed" and db.resolve(t["ref"], fresh=True) == topic,
                     "unsettled publication", Held)
                row["state"] = "yielding"
                ctx.publish(book)
            return merge
    else:
        parent = expected_tip
    combined = dict(t, paths=t["paths"] + t["shared"])
    with ctx.locked() as book:
        row = phase_owner(book, t)
        need(row["slot_id"] and row["state"] in ("active", "held", "yielding"), "phase ownership", Held)
        ctx.check_tip(expected_tip)
        # Between CAS and the book update the widened row still protects the
        # parent's writer pins. Replay that exact comparison before replacing them.
        pending = prior is not None and row.get("result") != "completed"
        need(not pending or row["paths"] == combined["paths"], "unsettled publication", Held)
        comparison = dict(combined, tip=parent if pending else expected_tip)
        available(ctx, book, comparison, evidence=None, exchange=dict(t, paths=row["paths"]))
        row["paths"] = combined["paths"]
        ctx.publish(book)
        reserved = deepcopy(row)

    def require_candidate(ok, reason):
        # Only a definite rejection before publication can surrender shared paths.
        if ok is False and not prior:
            with ctx.locked() as book:
                row = match(book, combined)
                ctx.check_tip(expected_tip)
                need(row == reserved and db.resolve(t["ref"], fresh=True) == topic, "phase reservation", Held)
                row.update(paths=t["paths"], state="held")
                ctx.publish(book)
        need(ok is True, reason, Held)

    if not prior:
        ctx.run_authority()
        merge = ctx.host.prepare_integration(deepcopy(t), parent, deepcopy(completion))
    need(isinstance(merge, str) and road.OID.fullmatch(merge) and db.resolve_object(merge),
         "integration parents", Held)
    require_candidate(db.git("rev-list", "--parents", "-1", merge).decode().split() == [merge, parent, topic]
                      and db.ancestor(t["tip"], parent), "integration parents")
    changed = phase_delta(db, parent, merge)
    require_candidate(changed - shared == exclusive and all(road.inside(t["paths"], p)
                      and db.entry(parent, p) == db.entry(t["tip"], p)
                      and db.entry(merge, p) == db.entry(topic, p) for p in exclusive), "integration delta")
    # Compare against the live parent, including any siblings already published.
    previous, _ = road.phase_decisions(ctx, parent, [])
    try:
        used, assigned = road.phase_decisions(ctx, merge, [key] if "dec" in t else [])
    except ValueError:
        require_candidate(False, "integration decisions")
    added = used.keys() - previous.keys()
    require_candidate(assigned.get(key) == t.get("dec")
                      and all(used.get(dec) == rows for dec, rows in previous.items())
                      and all(len(used[dec]) == 1 for dec in added), "integration decisions")
    verify_manifests(ctx, t, merge, parent=parent)
    result = ctx.evaluate(merge, ctx.host.phase_observation(merge))
    receipt = result.landings[key]
    require_candidate(receipt["attempt"] == t["attempt"] and receipt["start"] == t["tip"]
                      and receipt["proof"] == completion and receipt["pins"] == t["pins"]
                      and result.stale <= ev.stale - {key} and phase_inputs(result, key) == t["pins"]
                      and result.history[merge][1] == ev.history[expected_tip][1] | {key},
                      "integration evidence")
    # Host replay binds regenerated shared content, governed comparisons and
    # command receipts to this exact candidate, independently of worker events.
    require_candidate(ctx.host.verify_integration(deepcopy(t), parent, topic, merge), "integration replay")
    command = ctx.grant.get("integrated_regression")
    if command and set(ctx.grant["selected"]) <= result.history[merge][1]:
        request = dict(run_id=ctx.name, revision=merge, command=command)
        ctx.check_tip(expected_tip)
        require_candidate(ctx.host.preflight(deepcopy(t), merge), "candidate preflight")
        reply = ctx.host.integrated_regression(deepcopy(request), replay=bool(prior))
        require_candidate(fingerprint(reply) == fingerprint(dict(request, exit=0)), "integrated regression")
    current = ctx.current(t, completed=bool(prior))
    need(current.head == expected_tip and audit_phase(ctx, t, clean=True) == topic, "integration changed", Held)
    # Shared files are regenerated under reservation against the exact parent.
    # Both availability checks still enforce any existing writer pins.
    writers = {}
    for path in exclusive:
        entry = db.entry(merge, path)
        writers[path] = dict(revision=merge, entry=list(entry) if entry else None)
    ctx.run_authority()
    with ctx.locked() as book:
        row = match(book, combined)
        need(row == reserved and db.resolve(t["ref"], fresh=True) == topic, "phase reservation", Held)
        available(ctx, book, comparison, evidence=None, exchange=combined)
        ctx.check_tip(expected_tip)
        if not prior:
            need(all(other is row or other.get("dec") not in added for other in book["owners"].values()),
                 "reserved decision", Held)
            need(db.git("update-ref", "--no-deref", ctx.integration, merge, expected_tip, fresh=True) == b"",
                 "publication race", Held)
        ctx.check_tip(merge)
        row.update(paths=t["paths"], state="yielding", result="completed", reason="receipt")
        book["accepted"].update(writers)
        ctx.publish(book)
    return merge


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
    binding = scoped_binding(ctx.host, slug)
    need(binding is not None, "milestone authority")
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


def milestone_binding(ctx, ev, slug):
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
    need(ev.plans[slug] and binding.get("plan_sha256") == ev.plans[slug], "plan authority")
    return binding


def candidate(ctx, ev, slug, unit):
    binding = milestone_binding(ctx, ev, slug)
    ref, order = binding["ref"], ev.orders[slug]
    tip = ev.revisions[slug]
    need(tip, "topic base")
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
    need(ev.base_inputs(base, links), "base inputs")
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
    need(row and row.get("dec") == t.get("dec") and all(row[k] == t[k] for k in ("attempt", "unit", "tip", "base", "generation",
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


def refresh(ctx, t, path, pin, *, evidence=None, committed_only=False):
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
    if committed_only or t["new"] and not Path(t["checkout"]).exists():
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
            refresh(ctx, t, path, pin, evidence=evidence,
                    committed_only=bool(exchange) and isinstance(ctx, PhaseContext))


def reservation(t):
    keys = ("attempt", "unit", "ref", "tip", "base", "paths", "binding_id", "generation",
            "account_id", "project", "slug")
    if "dec" in t:
        keys += ("dec",)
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


def discard(ctx, t, expected=None):
    with ctx.locked() as book:
        if expected is None:
            match(book, t)
        else:
            need(book["owners"].get(owner_key(t)) == expected, "reservation changed", Held)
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


def native_step(db, t, parent, revision, stage):
    """Validate one reserved transition, including changes later reverted by a repair."""
    need(db.git("rev-list", "--parents", "-1", revision).decode().split() == [revision, parent],
         "commit ancestry", Held)
    _, paths = work_paths(dict(t, tip=parent), revision=revision)
    for path in paths:
        entry = writer_entry(db, revision, path)
        need(entry is None or entry[0] in ("100644", "100755"), "unsafe write", Held)
    evidence = Path(t["manifest_path"]).parent
    home = evidence.parent.parent
    unit = t["unit"]
    progress = str(home / "notes" / (unit + "-progress.json"))
    verification = str(evidence / "verification.json")
    attestation = str(evidence / "attestation.json")
    if stage == "prepare":
        anchors = {str(home / "notes" / (unit + "-" + kind + "-START.json")) for kind in ("SAFETY", "REACH")}
        inputs = {t["manifest_path"], *(link["dest"] for link in t["inputs"])}
        need({progress, t["manifest_path"]} <= paths <= inputs | anchors | {progress}, "native start", Held)
    elif stage == "attest":
        need(verification in paths and attestation not in paths and
             all(road.inside([str(evidence) + "/"], path) or re.fullmatch(
                 re.escape(str(home / "notes/reviews" / unit)) + r"-r[1-9][0-9]*/.+", path) for path in paths), "verification evidence", Held)
    elif stage == "commit":
        need(len(paths) == 2 and attestation in paths and any(re.fullmatch(
            re.escape(str(home)) + r"/[0-9]{3,}-" + re.escape(unit) + r"\.md", path) for path in paths),
            "native record", Held)
    else:
        need(stage in ("gates", "affected-gates") and paths and
             not paths.intersection((progress, verification, attestation, t["manifest_path"])), "tested revision", Held)
    return paths


def unit_writes(db, t, revision):
    """Replay the same bounded history during acceptance and stopped-worker recovery."""
    if not t.get("native"):
        need(db.git("rev-list", "--parents", "-1", revision).decode().split() == [revision, t["tip"]],
             "commit ancestry", Held)
        return set()
    commits = db.git("rev-list", "--first-parent", "-6", t["tip"] + ".." + revision).decode().splitlines()
    need(len(commits) in (4, 5), "native history", Held)
    stages = ["prepare", "gates"] + (["affected-gates"] if len(commits) == 5 else []) + ["attest", "commit"]
    changed = set()
    parent = t["tip"]
    for stage, head in zip(stages, reversed(commits)):
        changed.update(native_step(db, t, parent, head, stage))
        parent = head
    return changed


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
    return launch_reserved(ctx, t, ev)


STAGES = frozenset(("admission", "inputs", "work-intent", "discovery", "qualification", "requalification",
                    "prepare", "ready", "plan", "implementation", "gates", "diff",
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
        history = unit_writes(ctx.db, t, revision)
        live, changed = work_paths(t, revision=revision)
        changed.update(history)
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
    release_stopped(ctx, t, launch.slot, saved)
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
    if reason in ("base", "base inputs"):
        return "reconcile-base"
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
        phases = isinstance(ctx, PhaseContext)
        if phases:
            need(t["phase"] == ctx.selected[t["slug"]] and t["unit"] == "phase-1"
                 and ctx.db.ancestor(t["head"], ctx.head), "phase operation", Held)
        need(row and op["slot"] is not None and t["root"] == str(ctx.root) and t["name"] == ctx.name
             and (phases or t["head"] == ctx.head) and t["harness"] == ctx.harness and t["project"] == ctx.grant["project"]
             and fingerprint(t["grant"]) == fingerprint(ctx.grant), "operation identity", Held)
        identity = reservation(t)
        if phases and row["paths"] == t["paths"] + t["shared"]:
            identity["paths"] = row["paths"]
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


def release_stopped(ctx, t, slot, disposition, *, released=False):
    if not released:
        acknowledged = ctx.host.release(slot)
        need(acknowledged is not False or not isinstance(ctx, PhaseContext), "capacity acknowledgement", Held)
    discard(ctx, t, disposition)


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


def check_native_draft(db, ticket, retry):
    """Replay a private, unaccepted prefix and compare every outstanding file."""
    checkout(ticket)
    commits = retry["checkpoints"]
    need(isinstance(commits, list) and 1 <= len(commits) <= 3 and
         all(road.OID.fullmatch(c) for c in commits), "native checkpoints", Held)
    need(db.refs([ticket["ref"]])[ticket["ref"]] == commits[-1], "changed native topic", Held)
    parent = ticket["tip"]
    evidence = Path(ticket["manifest_path"]).parent
    home = evidence.parent.parent
    record = re.compile(re.escape(str(home)) + r"/[0-9]{3,}-" + re.escape(ticket["unit"]) + r"\.md")
    excluded = {str(evidence / name) for name in ("verification.json", "attestation.json")}
    for stage, revision in zip(("prepare", "gates", "affected-gates"), commits):
        paths = native_step(db, ticket, parent, revision, stage)
        need(not any(record.fullmatch(p) for p in paths), "unexpected native record", Held)
        if stage == "prepare":
            excluded.update(paths)
        else:
            need(paths.isdisjoint(excluded), "changed native input", Held)
        parent = revision
    root = Path(ticket["checkout"])
    index = Database(root)
    try:
        need(index.git("diff", "--cached", "--no-ext-diff", "--no-textconv", "--quiet",
                       "--ignore-submodules=none", parent, "--") == b"", "staged native work", Held)
    finally:
        index.close()
    live, _ = work_paths(ticket)
    files = {}
    for path in live:
        file = root / path
        need(path not in excluded and not record.fullmatch(path) and file.is_file(), "native draft", Held)
        mode = "100755" if file.stat().st_mode & stat.S_IXUSR else "100644"
        files[path] = [mode, checksum(file.read_bytes())]
    need(files == retry["files"], "changed native draft", Held)


def retry_native(ctx, op, saved, t, ev, observed):
    """Archive an explicitly settled attempt. No phase credit or budget reset."""
    request = op["native_retry"]
    key = t["slug"], t["unit"]
    need(op["state"] == "stopped" and op["settled"] is True and saved["state"] == "held"
         and t.get("native") is True and (*key, t["tip"]) in ev.native and key[1] != "close"
         and not saved.get("receipt") and not saved.get("result")
         and [u for u in t["order"] if (key[0], u) in ev.records] == t["order"][:t["order"].index(key[1])]
         and callable(getattr(ctx.host, "archive_native", None)), "native retry authority", Held)
    ref = request["ref"]
    archive = dict(t, ref=ref, checkout=request["checkout"])
    path = Path(archive["checkout"])
    need(ref.startswith("refs/heads/") and ref not in observed and
         all(item["ref"] != ref for item in ev.items.values()) and
         ctx.db.git("check-ref-format", ref) == b"" and path.is_absolute() and path.resolve() == path
         and not os.path.lexists(path) and fresh_pins(ctx, [ref])[ref] is None,
         "native archive destination", Held)
    authorize(ctx, t)
    with ctx.locked() as book:
        need(match(book, t) == saved, "reservation changed", Held)
        source_owners(ctx, book, t)
        check_refs(ctx, t, committed=True, observed=observed)
        check_native_draft(ctx.db, t, request)
    # The trusted host owns the private worktree move. Never run a host
    # operation under the shared lock or let its acknowledgement prove state.
    need(ctx.host.archive_native(deepcopy(t), deepcopy(request)) is True, "native archive", Held)
    authorize(ctx, t)
    tree = Path(t["checkout"])
    need(ctx.provider(tree) == ctx.grant["provider"]
         and road.delivery(tree, ctx.harness) == (ctx.planning, ctx.plugin), "checkout route", Held)
    with ctx.locked() as book:
        need(match(book, t) == saved, "reservation changed", Held)
        source_owners(ctx, book, t)
        check_native_draft(ctx.db, archive, request)
        checkout(t)
        clean_checkout(t)
        expected = observed | {t["ref"]: t["tip"], ref: request["checkpoints"][-1]}
        need(fresh_pins(ctx, expected) == expected, "changed native retry", Held)
    need(ctx.host.release(op["slot"]) is True, "capacity acknowledgement", Held)
    discard(ctx, t, saved)


def recover_owner(ctx, op, saved):
    t = deepcopy(op["ticket"])
    live = op["state"] == "live"
    need(live or op["state"] == "stopped" and op["settled"] is True, "unsettled operation", Held)
    slug, unit = t["slug"], t["unit"]
    binding = authorize(ctx, t)
    if ("native_retry" not in op and not live and not saved.get("receipt") and saved.get("result") != "completed"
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
    if "native_retry" in op:
        return retry_native(ctx, op, saved, t, ev, observed)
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


def scoped_binding(host, name):
    binding = host.binding(name)
    if binding is not None:
        need(isinstance(binding, dict) and binding.get("enforce_paths") is True,
             "missing host scope enforcement", Integration)
    return binding


def draft_targets(ctx, ev, source):
    """Only direct consumers with one unverified producer. Never draft a close."""
    if isinstance(ctx, PhaseContext):
        for slug, phase in ctx.selected.items():
            row = ev.rows[phase]
            if row["waiting"] == [source["phase"]] and row["recorded"] == row["verified"]:
                yield slug, phase
    else:
        outputs = {item["id"] for item in ev.outputs[source["slug"], source["unit"]]}
        for slug in ctx.selected:
            unit = first(ev, slug)
            if not unit or unit == "close" or slug == source["slug"]:
                continue
            key = slug, unit
            missing = {e["output"] for e in ev.inputs[key]} - {e["output"] for e in ev.links[key]}
            if missing and missing <= outputs:
                yield key


def draft_storage(binding, identity):
    return {k: str(Path(binding["route"][k]).with_name(f"dvt-draft-{identity}-{k}"))
            for k in ("state", "trace_root")}


def draft_ticket(ctx, ev, source, revision, slug, unit):
    """Use the approved successor binding, but give the draft its own ref and checkout."""
    phase = isinstance(ctx, PhaseContext)
    target = unit if phase else slug
    if phase:
        binding = current_binding(ctx, target)
        ctx.validate_workers()
        ctx.phase_binding(unit, binding)
        row, live = ev.rows[unit], ev.report["live"]
        need(live["status"] == "current" and live["free"] and row["worker"] == "idle"
             and row["holds"] == ["dependency"], "phase readiness")
        paths = road.phase_scope(ev, unit, row["state"])
        need(paths == binding["paths"] and all(p not in ev.landings or
             ctx.db.ancestor(ev.landings[p]["merge"], source["tip"]) for p in row["verified"]), "inputs")
        need(all(path in binding.get("catalog", []) for path, _ in road.shared_manifests(ev, paths)),
             "shared manifest")
        inputs = [path for key in row["verified"] for path in ev.host["proofs"][key]["outputs"]]
        order = ["phase-1"]
    else:
        binding = milestone_binding(ctx, ev, slug)
        order = ev.orders[slug]
        # A separate draft ledger cannot spend or attest a single-ledger milestone budget.
        need(binding["auto"] and "milestone_budget" not in binding["route"]
             and ev.reasons[slug, unit] is None, "milestone authority")
        paths = [p for p in ev.items[slug]["writes"][unit] if not road.overlap(p, ctx.planning)]
        need(ev.db.ancestor(ev.revisions[slug], revision), "consumer history")
        outputs = {o["id"]: o["path"] for o in source["outputs"]}
        inputs = [edge.get("dest") or outputs.get(edge["output"]) or ev.proofs[edge["output"]]["path"]
                  for edge in ev.inputs[slug, unit]]
        need(all(ev.db.blob(revision, p) is not None and
                 (edge["output"] not in outputs or ev.db.blob(revision, outputs[edge["output"]]) == ev.db.blob(revision, p))
                 for edge, p in zip(ev.inputs[slug, unit], inputs)) and all(
            ev.db.bound(revision, dict(path=l["dest"], sha256=l["sha256"])) is not None
            for l in ev.links[slug, unit]), "unavailable input")
        paths = [p for p in paths if p not in inputs]
    need(binding.get("create") is True, "setup grant")
    checks = binding["checks"].get(unit, binding["checks"])
    need(checks["test_files"] and binding["route"]["max_turns"] >= 2, "draft checks")
    protected = (*ctx.routing_files, ctx.planning, ".devtools/governed-completion.json", *inputs, *binding.get("catalog", []))
    need(paths and all(road.path_name(p, scope=True) and not any(road.overlap(p, f) for f in (*protected, *checks["test_files"]))
                       for p in paths) and all(binding["limits"][k] >= 4 for k in ("controller", "capture")), "scope")
    identity = fingerprint([ctx.grant, slug, unit])
    branch = "codex/dvt-draft-" + identity
    return dict(root=str(ctx.root), project=ctx.grant["project"], harness=ctx.harness, name=ctx.name,
                grant=deepcopy(ctx.grant), head=ev.head if phase else ctx.head, slug=slug, order=order,
                unit="phase-1" if phase else unit, phase=unit, paths=paths, shared=[], sources=[], new=True,
                tip=revision, base=revision, ref="refs/heads/" + branch, checkout=binding["checkout"],
                account_id=native_hash(binding["account"]), binding_id=fingerprint(binding),
                attempt=identity[:32], coordinator_pid=os.getpid(),
                draft=dict(id=identity, target=target, upstream=source["ref"],
                           consumer=revision if phase else ev.revisions[slug],
                           storage=draft_storage(binding, identity)))


def check_draft(ctx, t, *, admitted=False):
    ctx.run_authority()
    binding = current_binding(ctx, t["draft"]["target"])
    identity = fingerprint([ctx.grant, t["slug"], t["phase"]])
    upstream = ctx.db.resolve(t["draft"]["upstream"], fresh=True) if not admitted else t["tip"]
    need(upstream and (upstream == t["tip"] or ctx.db.ancestor(t["tip"], upstream) and
         all(road.overlap(p, ctx.planning) for p in phase_delta(ctx.db, t["tip"], upstream))),
         "changed producer", Held)
    need(identity == t["draft"]["id"] and t["ref"] == "refs/heads/codex/dvt-draft-" + identity
         and fingerprint(binding) == t["binding_id"] and t["draft"]["storage"] == draft_storage(binding, identity)
         and ctx.db.resolve(t["ref"], fresh=True) == t["tip"], "changed provisional inputs", Held)
    checkout(t)
    need(ctx.provider(Path(t["checkout"])) == ctx.grant["provider"]
         and ctx.routing_files == route_files(ctx.root, ctx.harness), "draft routing", Held)
    return binding


def reserve_decision(ctx, book, t):
    """Choose under the same lock as worker ownership, including held workers."""
    used, assigned = road.phase_decisions(ctx, t["tip"], [t["phase"]])
    reserved = {row["dec"] for row in book["owners"].values() if "dec" in row}
    dec = assigned.get(t["phase"])
    if dec is None:
        taken = used.keys() | reserved
        dec = next((f"DEC-{i:03d}" for i in range(ctx.reader.DEC_LIMIT) if f"DEC-{i:03d}" not in taken), None)
    need(dec and dec not in reserved, "decision-ids")
    return dec


def durable_storage(ctx, binding):
    """A supervised run must survive cleanup of the system scratch volume."""
    route = binding["route"]
    paths = (ctx.root, ctx.common, getattr(ctx.host, "run_dir", ctx.common),
             binding["checkout"], route["state"], route["trace_root"])
    scratch = {Path(p).resolve() for p in (tempfile.gettempdir(), "/tmp", "/var/tmp")}
    need(not any(Path(p).resolve().is_relative_to(d) for p in paths for d in scratch),
         "use persistent supervisor storage outside temporary directories", Integration)


def launch_reserved(ctx, t, ev=None, source=None):
    """Reserve paths once under lock, then claim the account slot outside it."""
    host, draft = ctx.host, t.get("draft")
    phase = isinstance(ctx, PhaseContext)
    if draft:
        checkout(t, absent=True)
        ctx.run_authority()
    elif phase:
        binding = current_binding(ctx, t["phase"])
        need(phase_identity(t, binding) == t["binding_id"], "phase authority", Held)
    else:
        observed = verified_refs(ctx, t, ctx.observe())
    if not draft and callable(getattr(host, "poll_workers", None)):
        durable_storage(ctx, binding if phase else current_binding(ctx, t["slug"]))
    with ctx.locked() as book:
        available(ctx, book, t, evidence=ev)
        if draft:
            need(match(book, source)["state"] in ("active", "held")
                 and ctx.db.resolve(source["ref"], fresh=True) == t["tip"], "draft base")
        elif phase:
            ctx.check_tip(t["tip"])
            t["dec"] = reserve_decision(ctx, book, t)
            t["binding_id"] = phase_identity(t, binding)
        else:
            check_refs(ctx, t, observed=observed)
        need(ctx.db.resolve(t["ref"], fresh=True) == (None if t["new"] else t["tip"]), "topic base")
        t["generation"] = book["generation"] + 1
        row = book["owners"][owner_key(t)] = reservation(t)
        if draft:
            row["reason"] = "provisional"
        ctx.publish(book)
    try:
        slot = host.reserve(deepcopy(t))
    except Exception:
        hold(ctx, t)
        raise Held("capacity acknowledgement") from None
    if slot is None:
        discard(ctx, t)
        raise Wait("account capacity")
    started = False
    try:
        with ctx.locked() as book:
            match(book, t)["slot_id"] = fingerprint(slot)
            ctx.publish(book)
        if not (draft or phase):
            authorize(ctx, t)
            if t["new"]:
                observed = verified_refs(ctx, t)
                with ctx.locked() as book:
                    match(book, t)
                    source_owners(ctx, book, t)
                    check_refs(ctx, t, observed=observed)
        if t["new"]:
            if phase and not draft:
                ctx.current(t)
                ctx.check_tip(t["tip"])
            checkout(t, absent=True)
            started = not draft
            need(ctx.db.resolve(t["ref"], fresh=True) is None
                 and host.setup(deepcopy(t)) is True, "setup acknowledgement", Held)
            if not (draft or phase):
                t["pins"][t["ref"]] = t["tip"]
        if draft:
            check_draft(ctx, t)
        elif phase:
            ctx.current(t)
            phase_checkout(ctx, t)
        else:
            checkout(t)
            need(ctx.provider(Path(t["checkout"])) == ctx.grant["provider"], "provider authority")
            authorize(ctx, t)
            observed = verified_refs(ctx, t, ctx.observe())
        clean_checkout(t)
        with ctx.locked() as book:
            row = match(book, t)
            if not (draft or phase):
                source_owners(ctx, book, t)
                check_refs(ctx, t, observed=observed)
            elif phase and not draft:
                ctx.check_tip(t["tip"])
            need(row["state"] == "reserved" and ctx.db.resolve(t["ref"], fresh=True) == t["tip"],
                 "changed checkout", Held)
            row["state"] = "active"
            ctx.publish(book)
        started = True
        handle = host.launch(deepcopy(t))
        need(handle is not None, "launch acknowledgement", Held)
        return SimpleNamespace(ctx=ctx, ticket=t, handle=handle, slot=slot)
    except Exception as exc:
        if not started and (draft or isinstance(exc, Wait) and not phase):
            try:
                if draft:
                    archive(ctx, t)
                need(host.release(slot) is not False, "release", Held)
                discard(ctx, t)
            except Exception:
                hold(ctx, t)
                raise Held("capacity acknowledgement") from None
            raise
        hold(ctx, t)
        raise Held("dispatch acknowledgement") from None


def direct_verification(root, phase, check, *, plugin, auto, revision, prepared, launch):
    """Offer one authorized draft before waiting on a direct driver's live check.

    The trusted host supplies approved (checkout, revision) pairs, reserves a
    unique slot and starts the isolated coder in launch(). Never run project
    commands from a status response or turn a pending preparation into authority.
    """
    if auto is not True or not prepared or check.poll() is not None:
        return None
    home = HERE.parents[2]
    tool = home / "skills/process-phase/scripts/phase_tool.py"

    def status(folder, unit):
        result = subprocess.run([home / "bin/dvt-python", "-I", "-B", tool, "--format", "json",
                                 "--expect-plugin", plugin, "status", "--brief", "--phase", unit],
                                cwd=folder, capture_output=True, timeout=30)
        reply = json.loads(result.stdout)
        need(result.returncode == 0 and reply.get("ok") is True and reply.get("plugin") == plugin,
             "check the selected phase driver")
        return reply["data"]

    source = road.Snapshot(root)
    for unit in status(root, phase).get("downstream", []):
        if unit not in prepared:
            continue
        folder, pin = prepared[unit]
        ready = status(folder, unit)
        if not pin or ready.get("prepared_revision") != pin or ready.get("preparation_base") != revision:
            continue
        need(source.resolve("HEAD", fresh=True) == revision and source.git("status", "--porcelain") == b"",
             "producer changed during verification")
        if check.poll() is None:
            return launch(unit, folder, pin)
        break
    return None


def prepare_successors(ctx, ev, source, notices):
    """Queue input-independent preparation, never a second coding turn."""
    prepare = getattr(ctx.host, "prepare_draft", None)
    if not callable(prepare):
        return
    phase = isinstance(ctx, PhaseContext)
    if phase and not ctx.grant["auto"]:
        return
    for slug, unit in draft_targets(ctx, ev, source):
        key = ("prepare", slug, unit)
        if key in notices:
            continue
        if phase:
            if set(ev.rows[unit]["holds"]) - {"dependency", "scope", "capacity"}:
                continue
        elif not (scoped_binding(ctx.host, slug) or {}).get("auto"):
            continue
        with ctx.locked() as book:
            if any(r["slug"] == slug for r in book["owners"].values()):
                continue
        notices.add(key)
        prepare(deepcopy(source), slug, unit, None)


def start_downstream(ctx, source, revision, active, notices):
    """A host opts in by supporting preparation and private retention."""
    phase = isinstance(ctx, PhaseContext)
    if (source.get("draft") or len(active) >= ctx.grant["workers"] or revision == source["tip"]
            or phase and not ctx.grant["auto"] or not all(callable(getattr(ctx.host, k, None))
            for k in ("prepare_draft", "retain_draft", "saved_draft", "completion"))):
        return
    ctx.run_authority()
    if phase:
        ev = ctx.current(source)
    else:
        authorize(ctx, source)
        ev = ctx.observe()
        verified_refs(ctx, source, ev)
    for slug, unit in list(draft_targets(ctx, ev, source)):
        key = (slug, unit)
        if key in notices or (*key, revision) in notices or len(active) >= ctx.grant["workers"]:
            continue
        try:
            with ctx.locked() as book:
                if any(r["slug"] == slug for r in book["owners"].values()):
                    continue
            if ctx.db.resolve("refs/heads/codex/dvt-draft-" + fingerprint([ctx.grant, *key]), fresh=True):
                notices.add(key)
                continue
            if phase and (ev.rows[unit]["holds"] != ["dependency"] or not ev.report["live"]["free"]):
                continue
            notices.add(key)
            ready = ctx.host.prepare_draft(deepcopy(source), slug, unit, revision)
            if ready == "pending" or ready is False:
                notices.discard(key)
                if ready is False:
                    notices.add((*key, revision))  # Declined this pin. A new MVP may supply missing inputs.
            if ready is not True:
                continue
            ev = ctx.current(source) if phase else ctx.observe()
            if (slug, unit) not in draft_targets(ctx, ev, source):
                continue
            t = draft_ticket(ctx, ev, source, revision, slug, unit)
            if phase:
                need(audit_phase(ctx, source, clean=True) == revision, "draft revision")
                ctx.check_tip(ev.head)
            else:
                need(ctx.db.ancestor(source["tip"], revision), "draft ancestry")
                work_paths(source, revision=revision)
                clean_checkout(source)
            active[t["attempt"]] = launch_reserved(ctx, t, source=source)
        except Exception:
            # Uncertain effects retain their own reservation, never the producer's.
            continue


def archive(ctx, t):
    # Preserve the isolated branch. Only move our own stopped draft, never an ordinary topic.
    root = Path(t["checkout"])
    dest = root.with_name("dvt-draft-" + t["draft"]["id"])
    if root.exists():
        need(not dest.exists(), "archive collision", Held)
        checkout(t)
        need(ctx.db.git("worktree", "move", str(root), str(dest), fresh=True) is not None, "archive", Held)
    return dict(t, checkout=str(dest))


def checked_paths(ctx, d, result):
    try:
        check_draft(ctx, d, admitted=True)
        live, _ = work_paths(d)
        if live and result["digest"] == draft_digest(d, live):
            return live
    except (Wait, Held, OSError, KeyError, road.Invalid):
        return


def offer_draft(ctx, t):
    """Only a normally admitted worker may consult a privately saved patch."""
    lookup = getattr(ctx.host, "saved_draft", None)
    try:
        saved = lookup and lookup(t["slug"], t.get("phase", t["unit"]))
        if not saved:
            return
        d, result = saved
        need(result["attempt"] == d["attempt"] and result["settled"] is True and result["result"] == "draft", "draft")
        need(all(d[k] == t[k] for k in ("grant", "slug", "unit", "project"))
             and d["phase"] == t.get("phase", t["unit"]) and set(d["paths"]) <= set(t["paths"])
             and (ctx.db.ancestor(d["tip"], t["tip"]) if isinstance(ctx, PhaseContext) else
                  all(ctx.db.bound(d["tip"], dict(path=l["dest"], sha256=l["sha256"])) is not None
                      for l in t["inputs"])), "draft mismatch")
        live = checked_paths(ctx, d, result)
        # Named producers can change their own code. Compare the consumer to
        # its original base and the actual inputs to the draft's checkout.
        base = d["draft"]["consumer"]
        need(live and ctx.db.ancestor(base, t["tip"]) and all(road.overlap(p, ctx.planning)
             for p in phase_delta(ctx.db, base, t["tip"])), "draft drift")
        if base != d["tip"]:
            changed = phase_delta(ctx.db, base, d["tip"])
            checks = current_binding(ctx, t["slug"])["checks"]
            protected = [*d["paths"], *checks.get(t["unit"], checks)["test_files"]]
            need(not any(road.overlap(p, q) for p in changed for q in protected), "changed target")
        return d, result, live
    except Exception:
        return  # An unavailable private draft cannot veto ordinary admission.


def finish_draft(ctx, t, slot, *, released=False, settled=True):
    with ctx.locked() as book:
        row = deepcopy(match(book, t))
        need(row["reason"] == "provisional" and row["slot_id"] == fingerprint(slot), "draft identity")
    # A confirmed stop releases capacity even if the private cache was lost.
    try:
        result = ctx.host.completion(deepcopy(t)) if settled else None
    except Exception:
        result = None
    original, t = t, archive(ctx, t)
    keep = (isinstance(result, dict) and result.get("attempt") == t["attempt"]
            and result.get("settled") is True and result.get("result") == "draft"
            and bool(checked_paths(ctx, t, result)))
    try:
        ctx.host.retain_draft(deepcopy(t), keep)
    except Exception:
        pass  # Already parked and stopped. An unavailable cache cannot own a slot.
    release_stopped(ctx, original, slot, row, released=released)


def draft_digest(t, paths, root=None):
    root = root or Path(t["checkout"])
    return fingerprint([t["draft"], t["tip"], t["binding_id"],
                        [(p, (root / p).stat().st_mode, checksum((root / p).read_bytes())) for p in sorted(paths)]])


def intervention(progress, current):
    """Decide from host measurements, never from log volume or polling frequency."""
    stage = progress["stage"]
    if stage == "regression" and current and progress.get("revision") and progress["revision"] != current:
        return "obsolete-regression"
    if progress["idle_seconds"] >= 600:
        return "stalled"
    outcome = progress.get("mvp")
    if outcome is not None and (not isinstance(outcome, dict) or not outcome.get("case")
            or outcome.get("expected") is None or "observed" not in outcome
            or fingerprint(outcome["expected"]) != fingerprint(outcome["observed"])):
        return "mvp-miss"
    if stage == "preparation" and progress["elapsed_seconds"] >= 1200:
        return "preparation-budget"
    if stage in ("verification", "regression") and 0 < 2 * progress["implementation_seconds"] < progress["elapsed_seconds"]:
        return "verification-budget"


def preparation_activity(launch, progress):
    """Give an active child a fresh idle interval, without extending the launch budget."""
    pid = getattr(launch.handle, "pid", None)
    if (progress.get("stage") != "preparation" or not isinstance(pid, int) or pid <= 0
            or progress.get("idle_seconds", 0) < 540):
        return progress
    try:
        sample = subprocess.run(["ps", "-axo", "pid=,ppid=,time="], text=True,
                                capture_output=True, check=True, timeout=2)
    except (OSError, subprocess.SubprocessError):
        return progress
    children = {row[0]: row[2] for line in sample.stdout.splitlines()
                if len(row := line.split()) == 3 and row[1] == str(pid)}
    now = time.monotonic()
    previous = getattr(launch, "child_cpu", {})
    if any(p in previous and previous[p] != cpu for p, cpu in children.items()):
        launch.last_activity = now
    launch.child_cpu = children
    if hasattr(launch, "last_activity"):
        return dict(progress, idle_seconds=min(progress["idle_seconds"], now - launch.last_activity))
    return progress


def wait_event(ctx, active, notices, waiting):
    handles = [launch.handle for launch in active.values()]
    poll = getattr(ctx.host, "poll_workers", None)
    if poll is None:
        return ctx.host.wait(handles), None
    event = poll(handles, 30)
    if event is not None and event.get("attempt") in active and ctx.host.stopped(active[event["attempt"]].handle) is True:
        return event, None
    for attempt, launch in list(active.items()):
        signalled = event is not None and event.get("attempt") == attempt
        ticket = launch.ticket
        try:
            if ticket.get("draft") and ctx.host.stopped(launch.handle) is True:
                return dict(attempt=attempt), None
            progress = ctx.host.progress(launch.handle)
            if not isinstance(progress, dict) or not {"stage", "idle_seconds"} <= progress.keys():
                raise Held("missing worker progress")
            progress = preparation_activity(launch, progress)
            launch.missing_since = None
        except Exception:
            if not ticket.get("draft"):
                raise
            now = time.monotonic()
            if getattr(launch, "missing_since", None) is None:
                launch.missing_since = now
            progress = dict(stage="unknown", idle_seconds=now - launch.missing_since)
        paused = progress["stage"] in ("verification", "regression", "local-close", "close", "review", "dependency", "decision")
        current = ctx.db.resolve(ticket["ref"], fresh=True) if paused and progress.get("revision") else None
        reason = intervention(progress, current)
        if (not event and not ticket.get("draft") and current and progress.get("revision") == current
                and progress.get("mvp") and reason in (None, "verification-budget")):
            waiting.append((ticket, current))
        elif (current and not ticket.get("draft") and progress.get("mvp") is None
              and callable(getattr(ctx.host, "prepare_draft", None)) and reason in (None, "verification-budget")):
            reason = "mvp-missing"
        key = (attempt, reason)
        if (not ticket.get("draft") and (event is None or signalled) and reason in ("stalled", "obsolete-regression")
                and key in notices and progress["idle_seconds"] >= 1200):
            return None, attempt
        if reason and key not in notices:
            try:
                ctx.host.intervene(deepcopy(ticket), reason, deepcopy(progress))
            except Exception:
                if not ticket.get("draft"):
                    raise
            notices.add(key)
    return event, None


def coordinate(ctx, *, operations=None):
    phases = isinstance(ctx, PhaseContext)
    active, waits, stopped, held = {}, {}, set(), set()
    actions = {}
    notices, waiting = set(), []
    proofs = {slug: [] for slug in ctx.selected}
    # Validate scope integration for the whole selection before writing anything.
    if not phases:
        for slug in ctx.selected:
            scoped_binding(ctx.host, slug)
    if operations is not None:
        for op, row in saved_owners(ctx, operations):
            if op is None:
                held.add(row["slug"])
                waits[row["slug"]] = row["unit"] + " held reservation identity"
                continue
            try:
                t = op["ticket"]
                attach = False
                if row.get("reason") == "provisional" or t.get("draft"):
                    need(t.get("draft") and row.get("reason") == "provisional"
                         and row["state"] in ("reserved", "active", "held"), "draft recovery", Held)
                    notices.add((t["slug"], t["phase"]))
                    if op["state"] == "stopped":
                        finish_draft(ctx, t, op["slot"], released=op.get("released") is True,
                                     settled=op.get("settled") is True)
                        continue
                    need(row["state"] != "reserved" and op["state"] == "live" and not op.get("released"),
                         "draft recovery", Held)
                    check_draft(ctx, t)
                    attach = True
                elif op.get("detached"):
                    need(op["state"] == "stopped" and not op.get("released"), "detached job", Held)
                    finished = ctx.host.regression_stopped(deepcopy(t))
                    need(type(finished) is bool, "detached job", Held)
                    attach = not finished
                    if attach and phases:
                        ctx.current(t)
                        audit_phase(ctx, t, clean=True)
                    elif attach:
                        authorize(ctx, t)
                if attach:
                    handle = ctx.host.attach(deepcopy(t))
                    need(handle is not None, "missing job", Held)
                    launch = SimpleNamespace(ctx=ctx, ticket=t, slot=op["slot"], handle=handle)
                else:
                    launch = ctx.recover(op, row)
            except Exception as exc:
                hold(ctx, op["ticket"], expected=row)
                held.add(row["slug"])
                reason = "uncertain worker effects"
                if phases and isinstance(exc, Held) and str(exc) in (
                        "regression still running", "phase checkpoints", "dirty phase checkout",
                        "checkpoint changed", "repair binding", "unconfirmed restart", "previous binding"):
                    reason = str(exc)
                waits[row["slug"]] = row["unit"] + " held " + reason
            else:
                if phases and isinstance(launch, dict):
                    ctx.record_stop(row["slug"], op["ticket"], launch, stopped, proofs, waits)
                elif launch is not None:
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
                unit, proofs[slug], reason = ctx.pending_unit(ev, slug, slug in owners)
                if reason:
                    held.add(slug)
                    waits[slug] = reason
                    continue
                if slug in owners:
                    if owners[slug] == "held":
                        held.add(slug)
                        waits[slug] = "held reservation"
                    else:
                        waits[slug] = "wait reserved milestone"
                        actions[slug] = wait_action("reserved milestone")
                    continue
                if unit is None:
                    waits[slug] = "completed"
                    stopped.add(slug)
                    continue
                try:
                    launch = ctx.admit(ev, slug, unit)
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
                    try:
                        prepare_successors(ctx, ev, launch.ticket, notices)
                    except Exception:
                        pass  # Optional preparation cannot strand an admitted worker.
                    if len(active) == ctx.grant["workers"]:
                        break
        if not active:
            break
        for source, revision in waiting:
            if source["attempt"] in active:
                try:
                    start_downstream(ctx, source, revision, active, notices)
                except Exception:
                    continue  # A failed optional observation cannot stop another worker.
        waiting.clear()
        try:
            event, stalled = wait_event(ctx, active, notices, waiting)
            if stalled is not None:
                ticket = active[stalled].ticket
                hold(ctx, ticket)
                held.add(ticket["slug"])
                waits[ticket["slug"]] = "held stalled worker"
                del active[stalled]
                continue
            if not phases:
                steer_changed(ctx, active, notices)
            if event is None and getattr(ctx.host, "poll_workers", None) is not None:
                continue
            launch = active.get(event.get("attempt"))
            if launch is None:
                continue
            slug = launch.ticket["slug"]
            try:
                if launch.ticket.get("draft"):
                    if ctx.host.stopped(launch.handle) is not True:
                        continue
                    finish_draft(ctx, launch.ticket, launch.slot)
                    del active[launch.ticket["attempt"]]
                    continue
                saved = ctx.settle(launch, event)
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
    if phases:
        ctx.reconcile_stale(held, waits)
    report = []
    for slug in ctx.selected:
        state = waits.get(slug, "wait")
        if slug in held:
            action = "reconcile-effects"
        elif state == "completed":
            action = "none"
        else:
            action = actions.get(slug, "check-authority")
        name = ctx.selected[slug] if phases else slug
        report.append(f"{name} {state} verified={','.join(proofs[slug]) or '-'} next={action}\n")
    return int(bool(held)), "".join(report)


def execute_phases(root, phases, *, harness, operation, workers=None, auto=False, run_id=None, supervisor=None,
                   takeover=None):
    """The host owns private grants and receipts. Status never opens the owner book."""
    host = supervisor
    try:
        starting = operation == "run"
        need(operation in ("run", "resume", "status") and harness in ("codex", "claude")
             and (starting and type(workers) is int and workers > 0 and run_id is None and type(auto) is bool
                  or not starting and workers is None and not auto and re.fullmatch(road.RUN_ID, run_id or "")),
             "invalid phase request", Integration)
        required = ["run_grant", "phase_observation", "verify"]
        if takeover is not None:
            need(operation == "resume" and not hasattr(host, "saved_run"), "unexpected takeover", Integration)
        elif not starting:
            required.append("saved_run")
        if operation != "status":
            required.extend(("binding", "reserve", "release", "setup", "launch", "wait", "stopped",
                             "replay", "completion", "prepare_integration", "verify_integration"))
        need((operation == "status" or harness == "codex")
             and all(callable(getattr(host, method, None)) for method in required),
             "supply a qualified phase supervisor with a measured Codex route", Integration)
        ctx = PhaseContext(root, harness, phases, workers if starting else 1, host)
        need(all(ctx.initial["facts"].values()), "invalid phase selection", Integration)
        operations = None
        if starting:
            grant = host.run_grant()
            need(isinstance(grant, dict) and grant.get("auto") is auto, "phase delegation", Integration)
        else:
            saved = host.saved_run(run_id) if takeover is None else deepcopy(takeover)
            need(isinstance(saved, dict) and isinstance(saved.get("grant"), dict),
                 "unknown phase run", Integration)
            grant = saved["grant"]
            need(grant["run_id"] == run_id and type(grant["workers"]) is int and grant["workers"] > 0,
                 "invalid saved phase run", Integration)
            ctx.grant["workers"] = grant["workers"]
            if operation == "resume":
                operations = saved.get("operations")
                need(saved.get("exclusive") is True and isinstance(operations, list), "exclusive takeover", Held)
        try:
            ctx.bind(grant, starting=starting)
            if operation != "status" and "integrated_regression" in grant:
                need(callable(getattr(host, "preflight", None)) and callable(getattr(host, "integrated_regression", None)),
                     "missing integrated regression supervisor", Integration)
            ev = ctx.observe()
        except Wait as exc:
            if starting:
                return 0, f"wait {exc}\n"
            raise
        if operation == "status":
            return 0, f"run-id={ctx.name} " + road.render_phases(ev.report, operation=operation)
        ctx.validate_workers(ev if starting else None)
        code, report = coordinate(ctx, operations=operations)
        return code, f"run-id={ctx.name} phases={','.join(ctx.selected.values())}\n" + report
    except Integration as exc:
        return 2, f"error {exc}\n"
    except (Held, Wait) as exc:
        return 1, f"held {exc}\n"
    except (KeyError, TypeError, ValueError, OSError, RecursionError):
        return 2, "error invalid phase request or authority\n"
    except Exception:
        return 1, "held phase supervisor unavailable\n"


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
