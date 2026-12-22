"""G2 executable host contract. Imported by test_process_roadmap after Story is defined.

dispatch.run(root, name, *, harness, selected, workers, supervisor) -> (code, public text).
The host's run_grant() and binding(slug) return *fresh*, independently authenticated
JSON mappings (schemas below). verify(slug, unit, tip) is the preview verifier.
reserve(ticket) -> opaque slot or None, release(slot), setup(ticket) -> bool,
launch(ticket) -> process handle, wait(handles) -> one {attempt, kind} hint,
stopped(handle) -> bool. Kinds are receipt, wait, held, exit. Only the parent
can confirm stop. A launch exception after reservation has uncertain effects.

Tickets are JSON mappings with at least project, slug, unit, attempt, checkout,
ref, paths, base (original), tip (unit pin), generation and the run grant.
reserve is the atomic project-external slot debit. For bounded effects the
child uses debit(attempt, unit, action, key) -> bool: a stable one-use key per
logical expenditure, including distinct reviewer/repair charges. An inputs
authorization precedes any manifest or artifact write. An unsupported scope
enforcer is a missing integration (2). A stale signed tuple is a wait (0).
wait takes the live handles owned by this invocation (including unconfirmed
exits); a host may redeliver a previous event. The coordinator never waits
on another invocation's handle. Completed proof and confirmed stop are distinct.
Ticket paths are relative scopes. setup creates a permitted missing checkout at
base. The child runs worker.advance_worker(ticket, route=..., selection=...,
supervisor=...) -> completed/wait/held (string). It can use run_grant, binding,
verify and the ordinary usage_controller supervisor operations. The trusted host
owns private intake/action checks and counters behind authorize; it supplies
record_path(unit) for the ordinary numbered record, including None for close.
The adapter prepares inputs, binds outputs after record/close-record and checks
actual Git effects at acceptance. record and close-record write ordinary text,
commit and close commit it, complete and close attest it. No fixture operation
advances a successor, selects a launch, exchanges paths or constructs a receipt
for the roadmap reader. Qualification and the synthetic stdio peer are private.
"""
from collections import Counter
from concurrent.futures import FIRST_COMPLETED, ThreadPoolExecutor, wait
from contextlib import contextmanager
from copy import deepcopy
import hmac
import inspect
import json
import os
from pathlib import Path
import queue
import runpy
import subprocess
import sys
import threading
import uuid

import pytest

from test_release_plugins import ROOT, commit, git
from test_usage_controller import MODEL, capture_journals, schemas, stdio_server

BOUND = 120
CLOSE = "close"
ENTRY = ROOT / "skills/milestone/process-roadmap/scripts/roadmap.py"


def publish(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name("." + uuid.uuid4().hex)
    tmp.write_bytes(data)
    tmp.replace(path)


class Credential:
    """A signed, replaceable test-host credential outside every checkout."""
    def __init__(self, path, key, claims):
        self.path, self.key = path, key
        self.issue(claims)

    def issue(self, claims):
        mac = hmac.digest(self.key, encoded(claims), "sha256").hex()
        publish(self.path, encoded([claims, mac]))

    def read(self):
        claims, mac = json.loads(self.path.read_bytes())
        assert hmac.compare_digest(mac, hmac.digest(self.key, encoded(claims), "sha256").hex())
        return claims


class Account:
    def __init__(self, limit):
        self.limit = limit
        self.lock = threading.Lock()
        self.active = {}
        self.debits = []
        self.peak = 0

    def reserve(self, ticket):
        with self.lock:
            if len(self.active) >= self.limit:
                return None
            attempt = ticket["attempt"]
            assert attempt not in self.debits, "duplicate account debit"
            slot = uuid.uuid4().hex
            self.active[slot] = attempt
            self.debits.append(attempt)
            self.peak = max(self.peak, len(self.active))
            return slot

    def release(self, slot):
        with self.lock:
            del self.active[slot]


def seed(s, *, finished=(0, 1), prefixes=None, scopes=(), plan=None, provider="dvtm"):
    """Commit variant before granting authority. All topics fork from the declared output."""
    for i, unit, path in scopes:
        s.items[i]["writes"][unit].append(path)
    s.blob(s.manifest, encoded(s.data))
    if provider:
        s.blob(".devtools/workflow-routing.json", dict(version=1, workflow="milestone",
               providers={"codex": provider}, delivery={"codex": "plugin", "claude": "disabled"}))
    s.blob("note.txt", b"provider transport sentinel\n")
    if plan:
        i, addition = plan
        with (s.writer / s.plan(i)).open("a") as stream:
            stream.write(addition)
    facts = {(s.slugs[i], unit): s.gates(i, unit) for i, m in enumerate(s.items)
             for unit in m["writes"]}
    base = s.save("approved plans and per-unit rulings")
    s.by_tip[base].update(facts)
    git(s.root, "merge", "--ff-only", base)
    for i, item in enumerate(s.items):
        output = item["base"].get("output")
        if output and output not in s.proofs:
            continue
        start = s.proofs[output]["record"]["revision"] if output else base
        s.start(i, start)
        decision = {2: {"decision": "qualified"}, 3: {"decision": "supported"},
                    4: {"decision": "refused", "reason": "fixture unsupported"}}.get(i)
        for unit in (item["writes"] if i in finished else (prefixes or {}).get(i, ())):
            s.accept(i, unit, decision=decision)
    git(s.writer, "switch", "-q", "--detach")
    return s


def make_peer(directory):
    # Run the existing transport fixture as a real executable, under the real
    # controller's filtered environment, in each worker's own checkout.
    exe = directory / "codex"
    (directory / "schema.json").write_text(json.dumps(schemas("0.177.4")))
    body = ("from pathlib import Path\nfrom datetime import datetime, timezone\n"
            "import json, sys, uuid\n" + inspect.getsource(capture_journals)
            + inspect.getsource(stdio_server) + """
if sys.argv[1:] == ["--version"]:
    print("codex-cli 0.177.4")
elif sys.argv[1:] == ["app-server", "generate-json-schema", "--experimental", "--out", "schema"]:
    for name, doc in json.loads(Path(__file__).with_name("schema.json").read_bytes()).items():
        target = Path("schema") / name
        target.parent.mkdir(exist_ok=True, parents=True)
        target.write_text(json.dumps(doc))
else:
    assert sys.argv[1:] == ["--disable", "hooks", "--disable", "apps", "app-server", "--stdio"]
    config = json.loads(Path(__file__).with_name("peer.json").read_bytes())
    stdio_server(dict(config, session=str(uuid.uuid4()), turn=str(uuid.uuid4())))
""")
    exe.write_text(f"#!{sys.executable}\n" + body)
    exe.chmod(0o700)
    return str(exe)


class WorkerHost:
    """Every decision is queried afresh over the private provider channel."""
    def __getattr__(self, name):
        def call(*args):
            print(json.dumps([name, args]), flush=True)
            line = sys.stdin.readline()
            if not line:
                raise RuntimeError("host disconnected")
            return json.loads(line)
        return call


def child():
    ticket, entry, scripts, route, selected, automatic = json.loads(sys.stdin.readline())
    sys.path.insert(0, scripts)
    import usage_controller as controller
    host = WorkerHost()
    # Qualification belongs to the host and grants no implementation effects.
    if automatic:
        controller.qualification_root = lambda: Path(route["state"]).parent / "qualification"
    elif not (Path(route["state"]) / "controller.json").exists():
        request = dict(milestone=ticket["slug"], phase=selected["phases"][0],
                       purpose="qualification", files=[], reviews=0, prompt=PRIVATE)
        controller.drive(route, request, lambda *_: True)
    host.started(os.getpid(), str(Path.cwd()))
    adapter = runpy.run_path(str(Path(entry).with_name("worker.py")))["advance_worker"]
    answer = adapter(ticket, route=route, selection=selected, supervisor=host)
    assert answer in ("completed", "wait", "held"), answer
    host.finished(answer)


class Host:
    def __init__(self, s, indices, workers, *, account=None, entry=ENTRY, provider="dvtm"):
        self.s, self.indices, self.workers = s, tuple(indices), workers
        self.entry, self.provider = Path(entry), provider
        self.private = s.root.parent / ("private-" + uuid.uuid4().hex)
        self.private.mkdir(mode=0o700)
        self.key = os.urandom(32)
        self.account = account or Account(workers)
        self.condition = threading.Condition()
        self.trace, self.errors, self.handles, self.threads = [], [], {}, []
        self.events = queue.Queue()
        self.future = None
        self.paused, self.stop_pending = set(), set()
        self.allow_stop = set()
        self.bindings, self.routes, self.selections, self.completed = {}, {}, {}, {}
        self.tickets, self.denied, self.faults, self.answers = {}, set(), {}, {}
        self.cost = Counter()
        self.charges = {}
        self.grant_check = None
        self.coordinator = s.root
        self.common = Path(git(s.root, "rev-parse", "--path-format=absolute", "--git-common-dir"))
        self.book = self.common / "dvt-roadmap-reservations.json"
        common_sha256 = digest(os.fsencode(self.common.resolve()))
        self.run = self.credential("run", dict(project=s.project, common_sha256=common_sha256, provider=provider,
            manifest_sha256=digest((s.root / s.manifest).read_bytes()),
            selected=[s.slugs[i] for i in sorted(indices)], workers=workers))
        for i in indices:
            slug, item = s.slugs[i], s.items[i]
            checkout = s.root.parent / ("checkout-" + slug)
            ref = item["ref"]
            exists = bool(git(s.root, "branch", "--list", ref[11:]))
            if exists and not checkout.exists():
                git(s.root, "worktree", "add", "-q", checkout, ref[11:])
            state = self.private / slug
            state.mkdir()
            for d in ("usage", "traces"):
                (state / d).mkdir(mode=0o700)
            route = dict(repo=str(checkout), branch=ref[11:], state=str(state / "usage"),
                         trace_root=str(state / "traces"), model=MODEL, version="0.177.4",
                         producer="controller", executable=make_peer(state), reviews=2,
                         max_turns=12, timeout=30)
            self.routes[slug] = route
            self.selections[slug] = dict(scope="milestone", milestone=slug, phase=None,
                phases=[u for u in item["writes"] if u != CLOSE], provider=provider, harness="codex",
                verification=dict(native=True, capture=True, review=True, refactoring=True))
            self.bindings[slug] = self.credential(slug + ".grant", dict(
                project=s.project, common_sha256=common_sha256, slug=slug, ref=ref,
                checkout=str(checkout), create=not exists,
                plan_sha256=digest((s.root / s.plan(i)).read_bytes()), auto=False,
                route=route, selection=self.selections[slug], enforce_paths=True, account="shared",
                limits=dict(controller=12, capture=12, review=12, repair=2, commit=12)))
            tip = git(checkout, "rev-parse", "HEAD") if exists else None
            self.completed[slug] = [unit for unit in item["writes"]
                                    if (s.verify(slug, unit, tip) or {}).get("record")]
            self.peer(slug)

    def credential(self, name, value):
        return Credential(self.private / name, self.key, value)

    def peer(self, slug, *, unit=None, file=None):
        route = self.routes[slug]
        config = dict(route, automatic=self.faults.get((slug, "automatic"), False), account=PRIVATE, private=PRIVATE, log=str(self.private / slug / "rpc"),
                      fault=self.faults.get((slug, "peer"), ""), edit=bool(file),
                      edit_path=file, text=f"measured {slug} {unit}\n")
        publish(self.private / slug / "peer.json", encoded(config))

    def log(self, kind, slug="", unit=None, *args):
        with self.condition:
            self.trace.append((kind, slug, unit, *args))
            self.condition.notify_all()

    def seen(self, kind, slug=None, unit=None):
        return [r for r in self.trace if r[0] == kind and (slug is None or r[1] == slug)
                and (unit is None or r[2] == unit)]

    def until(self, predicate):
        with self.condition:
            assert self.condition.wait_for(
                lambda: self.errors or predicate() or self.future and self.future.done(), BOUND), self.trace[-12:]
            assert not self.errors, self.errors
            assert predicate(), ("run returned before barrier", self.trace[-12:])

    def barrier(self, kind, slug, unit):
        key = kind, slug, unit
        self.log(*key)
        with self.condition:
            assert self.condition.wait_for(lambda: key not in self.paused, BOUND), key

    def resume(self, kind, slug, unit):
        with self.condition:
            self.paused.discard((kind, slug, unit))
            self.condition.notify_all()

    def run_grant(self):
        return self.run.read()

    def binding(self, slug):
        return self.bindings[slug].read() if slug in self.bindings else None

    def verify(self, slug, unit, tip):
        return self.s.verify(slug, unit, tip)

    def reserve(self, ticket):
        return self.account.reserve(ticket)

    def release(self, slot):
        attempt = self.account.active[slot]
        if attempt in self.handles:
            assert self.stopped(self.handles[attempt]), "release before verified stop"
        self.account.release(slot)
        self.log("release", slot)

    def setup(self, ticket):
        slug = ticket["slug"]
        assert self.binding(slug)["create"]
        assert ticket["attempt"] in self.account.active.values()
        assert ticket["attempt"] in self.book.read_text()
        self.log("setup", slug, ticket["unit"])
        git(self.coordinator, "worktree", "add", "-qb", ticket["ref"][11:], ticket["checkout"], ticket["base"])
        return True

    def launch(self, ticket):
        t = deepcopy(ticket)
        slug, attempt = t["slug"], t["attempt"]
        assert attempt in self.account.active.values()
        owners = json.loads(self.book.read_bytes())["owners"].values()
        owner, = [o for o in owners if o["attempt"] == attempt]
        assert set(t["paths"]) == set(owner["paths"])
        assert all(self.stopped(h) for a, h in self.handles.items() if self.tickets[a]["slug"] == slug)
        self.tickets[attempt] = t
        self.log("launch", slug, t["unit"], attempt)
        if self.faults.get((slug, "launch")) == "reserved":
            raise OSError("host lost before process acknowledgement")
        scripts = (ROOT / "skills/coders/scripts" if self.entry == ENTRY else
                   self.entry.parents[2] / "coders/scripts")
        err = self.private / f"{attempt}.err"
        bootstrap = ("import os, sys, json, runpy\nfrom pathlib import Path\n"
                     + f"PRIVATE = {PRIVATE!r}\n" + inspect.getsource(WorkerHost)
                     + inspect.getsource(child) + "\nchild()\n")
        with err.open("w") as stderr:
            proc = subprocess.Popen([sys.executable, "-B", "-I", "-S", "-c", bootstrap],
                cwd=t["checkout"], stdin=subprocess.PIPE,
                stdout=subprocess.PIPE, stderr=stderr, text=True, bufsize=1)
        self.handles[attempt] = proc
        print(json.dumps([t, str(self.entry), str(scripts), self.routes[slug], self.selections[slug],
                          self.faults.get((slug, "automatic"), False)]),
              file=proc.stdin, flush=True)
        thread = threading.Thread(target=self.serve, args=(t, proc, err), daemon=True)
        self.threads.append(thread)
        thread.start()
        if self.faults.get((slug, "launch")) == "launched":
            raise OSError("host lost after process launch")
        return proc

    def serve(self, t, proc, err):
        slug, attempt = t["slug"], t["attempt"]
        try:
            for line in proc.stdout:
                name, args = json.loads(line)
                result = self.operation(t, name, *args)
                print(json.dumps(result), file=proc.stdin, flush=True)
            code = proc.wait(timeout=BOUND)
            if code and not self.faults.get((slug, "launch")):
                raise AssertionError(err.read_text())
            self.log("exited", slug, None, attempt)
            self.events.put(dict(kind="exit", attempt=attempt))
        except Exception as exc:
            with self.condition:
                self.errors.append(repr(exc))
                self.condition.notify_all()
            self.events.put(dict(kind="held", attempt=attempt))
        finally:
            proc.stdin.close()
            proc.stdout.close()

    def wait(self, handles):
        assert handles and all(h in self.handles.values() for h in handles)
        self.log("waiting", "", None, tuple(h.pid for h in handles))
        return self.events.get(timeout=BOUND)

    def stopped(self, handle):
        attempt, = [a for a, h in self.handles.items() if h is handle]
        slug = self.tickets[attempt]["slug"]
        return handle.poll() is not None and (slug not in self.stop_pending or attempt in self.allow_stop)

    def confirm(self, slug):
        attempt = self.seen("exited", slug)[-1][-1]
        self.allow_stop.add(attempt)
        self.events.put(dict(kind="exit", attempt=attempt))

    def operation(self, t, op, *args):
        slug, root = t["slug"], Path(t["checkout"])
        i = self.s.slugs.index(slug)
        done = self.completed[slug]
        if op in ("verify", "run_grant", "binding"):
            return getattr(self, op)(*args)
        if op == "debit":
            attempt, unit, action, key = args
            assert attempt == t["attempt"] and key and action in self.binding(slug)["limits"]
            identity = (slug, attempt, unit, action)
            with self.condition:
                if key in self.charges:
                    return self.charges[key] == identity
                if self.cost[slug, action] >= self.binding(slug)["limits"][action]:
                    return False
                self.charges[key] = identity
                self.cost[slug, action] += 1
                self.log("debit", slug, unit, action)
            return True
        if op == "started":
            assert args == (self.handles[t["attempt"]].pid, str(root))
            self.log("started", slug, None, *args)
        elif op == "finished":
            status, = args
            self.answers[t["attempt"]] = status
            self.log("finished", slug, status)
            self.events.put(dict(kind="receipt" if status == "completed" else status, attempt=t["attempt"]))
        elif op == "state":
            return dict(completed=[u for u in done if u != CLOSE], closed=CLOSE in done,
                        repair=self.faults.get((slug, "repair"), False), recovery=False)
        elif op == "receipt":
            return (args[0] or CLOSE) in done
        elif op == "reconcile":
            return True
        elif op == "authorize":
            route, selection, unit, stage, *rest = args
            assert route == self.routes[slug] and selection == self.selections[slug]
            self.log("check", slug, unit, stage)
            return (slug, stage) not in self.denied and (
                self.grant_check is None or self.grant_check(slug, stage))
        elif op == "qualification_status":
            self.log("qualification", slug, *args)
        elif op in ("work", "preview_work"):
            unit, stage = args
            file = f"{self.s.folder(i)}/{unit}-work.txt"
            self.peer(slug, unit=unit, file=self.faults.get((slug, "request"), file))
            return dict(milestone=slug, phase=unit, purpose="implementation", files=[file],
                        reviews=0, prompt=PRIVATE)
        elif op == "record_path":
            return self.record_path(i, args[0] or CLOSE)
        elif op in ("stage", "review"):
            stage, raw_unit, *proof = args
            unit = raw_unit or CLOSE
            self.barrier("before-" + stage, slug, unit)
            self.log("effect", slug, unit, stage)
            if stage == "diff" and self.faults.get((slug, "ask-repair")):
                self.faults[slug, "repair"] = True
            if stage == "affected-gates":
                self.faults[slug, "repair"] = False
            if stage == "attest":
                rows = self.usage(slug)
                assert rows[-1]["status"] == "completed"
                assert proof == [dict(session=rows[-1]["session"], completed=rows[-1]["run"],
                                      journal=str(Path(self.routes[slug]["state"]) / "implementation.json"))]
            if stage in ("record", "close-record"):
                record = root / self.record_path(i, unit)
                record.write_text(f"# Ordinary workflow record for {slug} {unit}\n")
                for o in self.s.outputs.values():
                    if (o["from"], o["unit"]) == (slug, unit):
                        decision = {2: {"decision": "qualified"}, 3: {"decision": "supported"},
                                    4: {"decision": "refused", "reason": "verified unsupported"}}[i]
                        publish(root / o["path"], encoded(decision))
                if "registry.json" in self.s.items[i]["writes"][unit]:
                    publish(root / "registry.json", encoded([slug, unit]))
            if stage in ("commit", "close"):
                old = git(root, "rev-parse", "HEAD")
                commit(root, f"{slug} {unit}")
                tip = git(root, "rev-parse", "HEAD")
                self.s.by_tip[tip] = deepcopy(self.s.by_tip[old])
            if stage in ("complete", "close"):
                tip = git(root, "rev-parse", "HEAD")
                path = self.record_path(i, unit)
                pin = dict(path=path, revision=tip, sha256=digest((root / path).read_bytes()))
                if self.faults.get((slug, "verify")) != unit:
                    self.s.by_tip[tip][slug, unit]["record"] = pin
                done.append(unit)
                self.log("receipt", slug, unit, tip)
                self.events.put(dict(kind="receipt", attempt=t["attempt"]))
            return True
        else:
            raise AssertionError(f"unknown supervisor operation {op}")

    def record_path(self, i, unit):
        n = list(self.s.items[i]["writes"]).index(unit) + 2
        return f"{self.s.folder(i)}/{n:03}-{unit}.md"

    def usage(self, slug):
        path = Path(self.routes[slug]["state"]) / "controller.json"
        return json.loads(path.read_bytes())["attempts"] if path.exists() else []

    def invoke(self):
        api = runpy.run_path(str(self.entry.with_name("dispatch.py")))
        code, report = api["run"](self.coordinator, NAME, selected=[self.s.slugs[i] for i in self.indices],
                                  harness="codex", workers=self.workers, supervisor=self)
        assert PRIVATE not in report
        return code, report

    @contextmanager
    def running(self):
        pool = ThreadPoolExecutor(max_workers=1)
        future = self.future = pool.submit(self.invoke)
        def wake(f):
            if f.exception():
                with self.condition:
                    self.errors.append(repr(f.exception()))
                    self.condition.notify_all()
            self.log("returned")
        future.add_done_callback(wake)
        try:
            yield future
        finally:
            with self.condition:
                self.paused.clear()
                self.stop_pending.clear()
                self.condition.notify_all()
            for a, h in list(self.handles.items()):
                if h.poll() is None and not future.done():
                    self.events.put(dict(kind="exit", attempt=a))
            pool.shutdown(wait=True)
            for h in self.handles.values():
                if h.poll() is None:
                    h.kill()
                h.wait(timeout=BOUND)
            for thread in self.threads:
                thread.join(timeout=BOUND)
                assert not thread.is_alive()


def replay(h, slug):
    # Read immutable objects and ordinary attestations in a third checkout.
    s = h.s
    observer = s.root.parent / "replay"
    if not observer.exists():
        git(s.root, "worktree", "add", "--detach", "-q", observer, git(s.root, "rev-parse", "HEAD"))
    api = runpy.run_path(str(h.entry))
    out = api["preview"](observer, NAME, harness="codex", selected=[slug],
                         observer=dict(verify=h.verify, live=dict(status="current", free=1, active=[], paths=[])))
    return row(out, s, s.slugs.index(slug))


def checked_result(future, h, code=0):
    actual, report = future.result(timeout=BOUND)
    assert not h.errors and actual == code, (report, h.errors, h.trace[-12:])
    return report


@pytest.mark.parametrize("limit,variant", [(1, "both"), (2, "both"), (3, "both"), (3, "reverse"),
                                         (3, "silence"), (3, "unverified"), (2, "evidence-only")])
def early_duckdb(story, limit, variant):
    evidence_only = variant == "evidence-only"
    s = seed(story(), finished=(0, 1, 4) if evidence_only else (0, 1))
    indices = (2, 3, 5) if evidence_only else (2, 3, 4, 5)
    h = Host(s, indices, limit)
    duck, pyrel, souffle, rules = s.slugs[2:]
    initial = [s.slugs[i] for i in indices if i != 5][:limit]
    h.paused.update(("before-prepare", slug, P1) for slug in initial)
    controlled = limit == 3 or evidence_only
    if controlled:
        h.stop_pending.add(duck)
        h.paused.add(("before-close", duck, CLOSE))
    if variant == "silence":
        h.denied.add((souffle, "close-ruling"))
    if variant == "unverified":
        h.faults[souffle, "verify"] = CLOSE
    with h.running() as run:
        h.until(lambda: all(h.seen("before-prepare", slug, P1) for slug in initial))
        assert [r[1] for r in h.seen("launch")] == initial
        live = {p.pid for p in h.handles.values() if p.poll() is None}
        assert len(live) == len(initial)
        assert {r[-2] for r in h.seen("started")} == live
        assert len({r[-1] for r in h.seen("started")}) == len(initial)
        if not controlled:
            for slug in initial:
                h.resume("before-prepare", slug, P1)
        else:
            h.resume("before-prepare", duck, P1)
            h.until(lambda: h.seen("before-close", duck, CLOSE))
            assert not h.seen("receipt", duck, CLOSE) and not h.seen("launch", rules)
            h.resume("before-close", duck, CLOSE)
            h.until(lambda: h.seen("exited", duck))
            assert replay(h, duck)["current"] == "-"
            # An exited handle with no stop confirmation still owns the charge.
            assert not h.seen("launch", rules) and len(h.account.active) == len(initial)
            h.confirm(duck)
            h.until(lambda: h.seen("receipt", rules, P2))
            for sibling in initial[1:]:
                assert not h.seen("receipt", sibling)
                assert h.handles[h.seen("launch", sibling)[0][-1]].poll() is None
            assert replay(h, rules)["last"] == P2 and not h.seen("before-prepare", rules, P3)
            first, second = (souffle, pyrel) if variant == "reverse" else (pyrel, souffle)
            h.resume("before-prepare", first, P1)
            h.until(lambda: h.seen("exited", first))
            h.events.put(dict(kind="exit", attempt=h.seen("exited", first)[0][-1]))
            if not evidence_only:
                assert not h.seen("before-prepare", rules, P3)
                h.resume("before-prepare", second, P1)
        checked_result(run, h, 1 if variant == "unverified" else 0)
    assert h.account.peak == limit
    first_launches = list(dict.fromkeys(r[1] for r in h.seen("launch")))
    assert first_launches == [s.slugs[i] for i in indices]
    if evidence_only:
        assert not h.seen("launch", souffle)
    blocked = variant in ("silence", "unverified")
    assert len(h.seen("before-prepare", rules, P3)) == int(not blocked)
    assert replay(h, rules)["last"] == (P2 if blocked else CLOSE)
    if not blocked:
        preparation, = h.seen("before-prepare", rules, P3)
        for slug in (pyrel,) if evidence_only else (pyrel, souffle):
            proof, = h.seen("receipt", slug, CLOSE)
            assert h.trace.index(proof) < h.trace.index(preparation)
    sessions = []
    for slug in h.routes:
        for r in h.usage(slug):
            assert (r["milestone"], r["repo"]) == (slug, h.routes[slug]["repo"])
            if r["status"] == "completed":
                sessions.append(r["session"])
        measured = [r for r in h.usage(slug) if r["status"] == "completed"]
        assert h.cost[slug, "controller"] == len(measured)
        assert h.cost[slug, "review"] == sum(r[-1] in ("diff", "close-review") for r in h.seen("effect", slug))
    assert sessions and len(set(sessions)) == len(sessions)


def checkout(h, slug):
    return Path(h.routes[slug]["repo"])


def native_wave(h, path, *, publish_row):
    from types import SimpleNamespace
    scripts = ROOT / "skills/phase/process-phase/scripts"
    api = runpy.run_path(str(scripts / "milestone_state.py"))
    db = api["Checkout"](h.s.root, SimpleNamespace())
    native = api["Milestone"](db, h.s.planning, h.s.slugs[2 if path == "milestone-only/" else 0], P1).execution
    track = dict(id="writer", paths=[path], coder="codex/fixture", account="shared")
    cap = 1 if path == "capacity-only/" else 3
    limits = dict(effective_tracks=cap, max_sessions_per_account=cap)
    # Exercise the native reservation reader/publisher used by wave-start.
    _, rows = native.reservations()
    native.occupied(rows, 1, [track], limits)
    if publish_row:
        admission = dict(native.m.unit, wave=1, branch=db.branch, limits=limits, format="milestone-wave/2",
                         head=db.head, driver="codex", assignments={"writer": dict(track=track)})
        rows[native.key_for(1)] = dict(admission=admission)
        native.publish(rows, native.stem + "1-start.json", admission)


@pytest.mark.parametrize("kind,reverse", [(k, r) for k in ("slot", "milestone", "account", "path")
                                         for r in (False, True)] +
                         [(k, False) for k in ("crash-reserved", "crash-launched", "simultaneous", "corrupt-book", "linked-book")] +
                         [(k, r) for k in ("exact", "ancestor", "case", "unicode", "wave-capacity", "wave-milestone") for r in (False, True)])
def contention(story, kind, reverse):
    paths = {"exact": "src/Café.py", "ancestor": "src/", "case": "src/CAFÉ.py",
             "unicode": "src/Cafe\u0301.py", "wave-capacity": "capacity-only/", "wave-milestone": "milestone-only/"}
    s = seed(story(), scopes=[(2, P1, "src/Café.py"), (3, P1, "src/Café.py")])
    duck, pyrel, souffle = s.slugs[2:5]
    if kind in paths:
        capacity_only = kind == "wave-capacity"
        h = Host(s, (2,) if reverse or capacity_only else (2, 4), 1 if capacity_only else 3)
        if not reverse:
            native_wave(h, paths[kind], publish_row=True)
            old = (h.common / "dvt-milestone-waves.json").read_bytes()
            with h.running() as run:
                report = checked_result(run, h)
            assert not h.seen("launch", duck) and not h.usage(duck)
            assert duck in report
            if not capacity_only:
                assert replay(h, souffle)["last"] == CLOSE
            assert (h.common / "dvt-milestone-waves.json").read_bytes() == old
        else:
            h.paused.add(("before-prepare", duck, P1))
            with h.running() as run:
                h.until(lambda: h.seen("before-prepare", duck, P1))
                with pytest.raises(Exception) as denied:
                    native_wave(h, paths[kind], publish_row=True)
                assert denied.value.args[0] == "POOL_LIMIT", denied.value
                assert not (h.common / "dvt-milestone-waves.json").exists()
                if not capacity_only:
                    native_wave(h, "unrelated/", publish_row=True)
                h.resume("before-prepare", duck, P1)
                checked_result(run, h)
        return

    if kind in ("corrupt-book", "linked-book"):
        h = Host(s, (2,), 1)
        sentinel = h.private / "owner-only"
        sentinel.write_bytes(encoded(dict(version=1, generation=0, owners={}, accepted={})))
        if kind == "corrupt-book":
            h.book.write_bytes(b'{"version":1,"owners":')
        else:
            h.book.symlink_to(sentinel)
        before = h.book.read_bytes()
        with h.running() as run:
            checked_result(run, h, 1)
        assert not h.seen("launch") and not h.account.debits
        assert h.book.read_bytes() == before and h.book.is_symlink() == (kind == "linked-book")
        return
    if kind.startswith("crash"):
        h = Host(s, (2,), 1)
        h.faults[duck, "launch"] = kind.split("-")[1]
        h.paused.add(("before-prepare", duck, P1))
        with h.running() as run:
            checked_result(run, h, 1)
            owner, = json.loads(h.book.read_bytes())["owners"].values()
            assert owner["attempt"] in h.account.active.values()
            restart = Host(s, (2,), 1, account=h.account)
            with restart.running() as again:
                checked_result(again, restart, 1)
            assert not restart.seen("launch") and len(h.account.debits) == 1
            assert not h.seen("effect", duck, P1)
        return

    other = s
    if kind == "account":
        base = s.root.parent / "different-project"
        base.mkdir()
        other = seed(Story(base, renamed=True))
        assert s.project != other.project
    slots = 1 if kind == "slot" else 2
    shared = Account(1 if kind == "account" else 3)
    # Different project slots, same milestone, or same normalized path. Keep
    # the slot race disjoint so neither paths nor account capacity can mask it.
    second = {"milestone": 2, "simultaneous": 2, "path": 3}.get(kind, 4)
    a, b = Host(s, (2,), slots, account=shared), Host(other, (second,), slots, account=shared)
    if s is other:
        b.coordinator = s.root.parent / "coordinator-b"
        git(s.root, "worktree", "add", "--detach", "-q", b.coordinator, git(s.root, "rev-parse", "HEAD"))
    if kind == "simultaneous":
        gate = threading.Barrier(2)
        for host in (a, b):
            host.paused.add(("before-prepare", duck, P1))
            enter = host.invoke
            def simultaneous(enter=enter):
                gate.wait(BOUND)
                return enter()
            host.invoke = simultaneous
        with a.running() as left, b.running() as right:
            try:
                returned, _ = wait([left, right], BOUND, return_when=FIRST_COMPLETED)
                loser, = returned
                winner, winning_run = (a, left) if loser is right else (b, right)
                checked_result(loser, b if loser is right else a)
                winner.until(lambda: winner.seen("before-prepare", duck, P1))
                assert len(shared.debits) == 1 and len(a.seen("launch") + b.seen("launch")) == 1
            finally:
                for host in (a, b):
                    host.resume("before-prepare", duck, P1)
            checked_result(winning_run, winner)
        return
    first, later = (b, a) if reverse else (a, b)
    slug = first.s.slugs[first.indices[0]]
    first.paused.add(("before-prepare", slug, P1))
    with first.running() as run:
        first.until(lambda: first.seen("before-prepare", slug, P1))
        # Enter through the other linked coordinator while the winner is inside
        # the actual worker. The loser must return without waiting on a foreign handle.
        with later.running() as competing:
            report = checked_result(competing, later)
        assert later.s.slugs[later.indices[0]] in report
        assert len(shared.debits) == 1 and not later.seen("launch") and not later.seen("effect")
        first.resume("before-prepare", slug, P1)
        checked_result(run, first)
    assert replay(first, slug)["last"] == CLOSE and not shared.active


@pytest.mark.parametrize("boundary", ["phase-exchange", "close-exchange", "final-prefix"])
def successor(story, boundary):
    closing = boundary != "phase-exchange"
    contested = CLOSE if closing else P2
    writer_unit = CLOSE if closing else P1
    prefixes = {}
    if closing:
        prefixes[3] = [P1, P2]
        prefixes[5] = [P1, P2] if boundary == "final-prefix" else [P1]
    # Use 29 and 30 for close, whose close has no support edges. Both
    # already have a verified final prefix in the direct close-entry variant.
    other = 4 if closing else 5
    if closing:
        prefixes[other] = prefixes.pop(5)
    s = seed(story(), finished=(0, 1, 2), prefixes=prefixes,
             scopes=[(3, writer_unit, "registry.json"), (other, contested, "registry.json")])
    indices = (3, other) if closing else (3, 4, 5)
    writer, reader = s.slugs[3], s.slugs[other]
    first_stage = "before-close-review" if closing else "before-prepare"
    # Start the owner first. Then enter the contender with independent run
    # authority; admission or a successor exchange now observes the same owner.
    a = Host(s, (3,), 3)
    a.paused.add((first_stage, writer, writer_unit))
    h = Host(s, tuple(i for i in indices if i != 3), 3, account=a.account)
    with a.running() as arun:
        a.until(lambda: a.seen(first_stage, writer, writer_unit))
        with h.running() as brun:
            reason = checked_result(brun, h)
        assert "registry.json" in reason
        assert not h.seen("before-close-review" if closing else "before-prepare", reader, contested)
        assert not (checkout(h, reader) / "registry.json").exists()
        assert list(a.account.active.values()) == [a.seen("launch", writer)[0][-1]]
        assert replay(h, reader)["last"] == (P2 if closing else P1)
        if not closing:
            assert replay(h, s.slugs[4])["last"] == CLOSE
        a.resume(first_stage, writer, writer_unit)
        checked_result(arun, a)
    rev = a.seen("receipt", writer, writer_unit)[0][-1]
    ledger = json.loads(a.book.read_bytes())
    assert "registry.json" in json.dumps(ledger["accepted"]) and rev in json.dumps(ledger["accepted"])
    before = git(checkout(h, reader), "rev-parse", "HEAD")
    with h.running() as stale:
        report = checked_result(stale, h)
    assert "refresh" in report.lower() and git(checkout(h, reader), "rev-parse", "HEAD") == before
    assert not h.seen("launch", reader, contested) and not h.account.active
    # Owner separately integrates the exact accepted revision; dispatch has no
    # merge authority. Preserve the ordinary signed gates over identical bytes.
    root = checkout(h, reader)
    git(root, "-c", "user.name=Owner", "-c", "user.email=o@example.invalid",
        "merge", "--no-ff", "-qm", "owner authorized refresh", rev)
    refreshed = git(root, "rev-parse", "HEAD")
    s.by_tip[refreshed] = deepcopy(s.by_tip[before])
    assert git(root, "show", "HEAD:registry.json") == git(root, "show", rev + ":registry.json")
    with h.running() as fresh:
        checked_result(fresh, h)
    admitted, = h.seen("launch", reader, contested)
    ticket = h.tickets[admitted[-1]]
    assert ticket["tip"] == refreshed and ticket["base"] == s.bases[other]
    assert replay(h, reader)["last"] == CLOSE


def committed(root, rev, path):
    return subprocess.check_output(["git", "show", f"{rev}:{path}"], cwd=root)


@pytest.mark.parametrize("fault", ["ok", "ancestry", "blob", "symlink", "hardlink", "occupied", "ancestor",
                                   "undeclared", "producer", "copy", "predecessor", "copy-grant"])
def inputs(story, fault):
    variant = fault == "undeclared"
    s = story()
    dest_edge = s.data["inputs"][-1]
    if variant:
        dest_edge["dest"] = "outside/decision.json"
    prefixes = {} if fault in ("ok", "ancestry", "blob", "undeclared") else {5: [P1, P2]}
    seed(s, finished=(0, 1, 2, 3, 4), prefixes=prefixes)
    h = Host(s, (5,), 1)
    slug = s.slugs[5]
    root = checkout(h, slug)
    start = git(root, "rev-parse", "HEAD")
    dest = root / dest_edge["dest"]
    guard = h.private / "protected"
    guard.write_bytes(b"private immutable sentinel")
    if fault in ("ancestry", "blob"):
        proof = s.proofs["duckdb"]
        if fault == "ancestry":
            git(root, "reset", "--hard", s.proofs["contract"]["record"]["revision"])
            publish(root / proof["path"], committed(s.root, proof["record"]["revision"], proof["path"]))
        else:
            publish(root / proof["path"], b"changed qualified result")
        commit(root, "separate ancestry and byte changes")
        s.by_tip[git(root, "rev-parse", "HEAD")] = deepcopy(s.by_tip[start])
    if fault in ("symlink", "hardlink", "occupied", "ancestor"):
        dest.parent.parent.mkdir(parents=True, exist_ok=True)
        if fault == "ancestor":
            dest.parent.symlink_to(h.private, target_is_directory=True)
        else:
            dest.parent.mkdir(exist_ok=True)
            if fault == "symlink":
                dest.symlink_to(guard)
            elif fault == "hardlink":
                os.link(guard, dest)
            else:
                dest.write_bytes(b"preexisting user content")
    if fault == "copy-grant":
        h.denied.add((slug, "inputs"))
    late = fault in ("producer", "copy", "predecessor")
    boundary = "before-gates"
    if late:
        h.paused.add((boundary, slug, P3))
    before = git(root, "rev-parse", "HEAD")
    with h.running() as run:
        if late:
            h.until(lambda: h.seen(boundary, slug, P3))
            assert dest.read_bytes() == committed(s.root, s.proofs["souffle"]["record"]["revision"],
                                                  s.outputs["souffle"]["path"])
            if fault == "copy":
                dest.write_bytes(b"substituted during work")
            elif fault == "producer":
                proof = s.proofs["souffle"]
                ref = proof["ref"]
                git(s.root, "update-ref", ref, proof["record"]["revision"] + "^", proof["record"]["revision"])
            else:
                path = root / s.folder(5) / "evidence" / P3 / "inputs.json"
                data = json.loads(path.read_bytes())
                data["predecessor"]["revision"] = s.project
                publish(path, encoded(data))
            h.resume(boundary, slug, P3)
        checked_result(run, h, 1 if late else 2 if variant else 0)
    assert guard.read_bytes() == b"private immutable sentinel"
    if fault != "ok":
        if variant:
            assert not h.seen("launch") and not (root / "outside").exists()
        elif late:
            assert replay(h, slug)["last"] == P2
            assert h.account.active and len(h.account.debits) == 1
        else:
            assert git(root, "rev-parse", "HEAD") == before
            assert not h.seen("before-prepare", slug) and not h.seen("before-record", slug)
            assert not any(r["purpose"] == "implementation" for r in h.usage(slug))
            if fault == "occupied":
                assert dest.read_bytes() == b"preexisting user content"
            if fault == "copy-grant":
                assert not dest.exists()
            if fault in ("hardlink", "symlink", "ancestor", "occupied", "copy-grant"):
                assert not (root / s.data["inputs"][-2]["dest"]).exists()
        return
    assert replay(h, slug)["last"] == CLOSE
    observer = s.root.parent / "replay"
    previous = None
    for unit in (P1, P2, P3, CLOSE):
        _, _, _, tip = h.seen("receipt", slug, unit)[0]
        path = h.record_path(5, unit)
        raw = committed(observer, tip, path)
        lines = [line for line in raw.splitlines() if line.startswith(b"dvt-roadmap-record ")]
        line, = lines
        marker = json.loads(line.partition(b" ")[2])
        pin = marker["inputs"]
        manifest = committed(observer, tip, pin["path"])
        assert digest(manifest) == pin["sha256"] and marker["outputs"] == {}
        edges = [e for e in s.data["inputs"] if (e["to"], e["phase"]) == (slug, unit)]
        expected = []
        for edge in edges:
            key = edge["output"]
            proof = s.proofs[key]
            dest = edge.get("dest", proof["path"])
            expected.append(dict(output=key, mode=edge["mode"], dest=dest, **proof))
            source = committed(observer, proof["record"]["revision"], proof["path"])
            assert committed(observer, tip, dest) == source and digest(source) == proof["sha256"]
            if edge["mode"] == "base":
                git(observer, "merge-base", "--is-ancestor", proof["record"]["revision"], s.bases[5])
                assert committed(observer, s.bases[5], dest) == source
        assert json.loads(manifest) == dict(project=s.project, slug=slug, unit=unit, base=s.bases[5],
            plan_sha256=h.binding(slug)["plan_sha256"], predecessor=previous, links=expected)
        previous = dict(path=path, sha256=digest(raw), revision=tip)


def patch_grant(credential, **changes):
    credential.issue(credential.read() | changes)


def real_review_permission(h, slug):
    from test_milestone_grants import HARNESS, NOW, REFUSAL, canonical, identity, private
    from test_milestone_permissions_journey import Journey, intake, selection
    lab = Journey(h.private / "permission-lab")
    root = checkout(h, slug)
    # Codex intake inventories every registered inheritor of the main hooks.
    trees = [dict(root=identity(r), admin=identity(Path(git(r, "rev-parse", "--absolute-git-dir"))),
                  refs=[git(r, "symbolic-ref", "HEAD")]) for r in (h.s.root, root)]
    hooks = h.common.parent / ".codex/hooks.json"
    hooks.parent.mkdir(exist_ok=True)
    private(hooks, lab.hooks.read_bytes())
    lab.hooks = hooks
    lab.pins.update(clone=identity(h.common), worktrees=trees)
    private(lab.host, canonical(lab.pins))
    lab.terms.update(worktrees=trees)
    del lab.terms["actions"]["commit"]
    lab.prepare_scope(root, slug)
    proposal = lab.prepare()
    lab.apply(proposal, lab.sign(proposal))
    decision = intake(lab, slug, "fresh", repo=root, required=["capture", "review"],
                      write=True, answer=selection("standing"))
    assert decision["receipt"]["actions"] == ["capture", "review"]
    def current(name, stage):
        if stage != "diff":
            return True
        assert name == slug
        result = subprocess.run([sys.executable, "-I", "-S", "-B", "-c", HARNESS, lab.home,
            str(NOW), "-", lab.script, "check", root, "codex", name, "review"], env=lab.env,
            cwd=lab.base, capture_output=True, timeout=30)
        if result.returncode == 0:
            assert json.loads(result.stdout) == lab.terms
            return True
        assert (result.returncode, result.stdout, result.stderr) == (2, b"", REFUSAL)
        return False
    assert current(slug, "diff")
    h.grant_check = current
    return lab


CLI_CASES = {"missing-host": ["--workers", "1"], "zero": ["--workers", "0"],
             "negative": ["--workers", "-1"], "no-limit": [], "double": ["--workers", "1", "--workers", "1"],
             "cli-grant": ["--workers", "1", "--grant", "private-fixture-74a1"], "bad-selection": ["--workers", "1", "--select", "absent"],
             "workflow": ["--workers", "1"], "invalid-graph": ["--workers", "1"]}
STAGES = ["prepare", "ready", "inputs", "implementation", "gates", "diff", "repair", "refactoring",
          "attest", "record", "commit", "complete", "exit-gates", "close-review", "sweep", "close-ruling",
          "close-record", "close"]


@pytest.mark.parametrize("case", [*CLI_CASES, "branch", "directory", "plan", "manifest", "selection",
    "worker-cap", "provider", "project", "scope-enforcement", "no-setup-grant", "producer", "entry", "completion", "cross-credit",
    "extra-write", "undeclared-diff", "generation", "revoke", "manual", "ambiguous", "explicit", "order-disagreement",
    *["deny-" + stage for stage in STAGES],
    *["exhaust-" + action for action in ("capture", "controller", "repair", "review", "commit")]])
def authority(story, capsysbinary, case):
    from test_commit_install import feature_snapshot
    extra = ""
    if case in ("ambiguous", "explicit", "order-disagreement"):
        extra = "\n```markdown\n### Phase 9 · Example only\n```\n"
        if case != "ambiguous":
            extra += "dvt-close " + encoded(dict(phases=[P1, P2])).decode()
    s = seed(story(), plan=(3, extra) if extra else None)
    pyrel, souffle = s.slugs[3:5]
    indices = (3, 4) if case in ("manual", "plan", "cross-credit") else (3,)
    h = Host(s, indices, len(indices))
    binding, root = h.bindings[pyrel], checkout(h, pyrel)
    if case == "no-setup-grant":
        # DuckDB can now supply a pinned base, but no rules topic exists.
        s.start(2, s.proofs["contract"]["record"]["revision"])
        s.finish(2, {"decision": "qualified"})
        git(s.writer, "switch", "-q", "--detach")
        target = s.slugs[5]
        setup = Host(s, (5,), 1)
        patch_grant(setup.bindings[target], create=False)
        refs = git(s.root, "show-ref")
        with setup.running() as run:
            reason = checked_result(run, setup)
        assert target in reason and not setup.seen("setup") and not setup.seen("launch")
        assert git(s.root, "show-ref") == refs and not checkout(setup, target).exists()
        assert not setup.account.debits
        return
    if case in CLI_CASES:
        if case == "workflow":
            path = s.root / ".devtools/workflow-routing.json"
            publish(path, encoded(json.loads(path.read_bytes()) | {"workflow": "phase"}))
            commit(s.root, "saved phase workflow conflicts with run")
        if case == "invalid-graph":
            bad = deepcopy(s.data)
            bad["inputs"][0]["output"] = "nonexistent"
            publish(s.root / s.manifest, encoded(bad))
            commit(s.root, "unknown dependency")
            patch_grant(h.run, manifest_sha256=digest(encoded(bad)))
        main = runpy.run_path(str(ENTRY))["main"]
        before = feature_snapshot(s.root.parent)
        assert main([NAME, "run", *CLI_CASES[case], "--harness", "codex"],
                    supervisor=None if case == "missing-host" else h) == 2
        out, err = capsysbinary.readouterr()
        assert err and PRIVATE.encode() not in out + err
        if case == "missing-host":
            assert b"supervisor" in err.lower()
        assert before == feature_snapshot(s.root.parent) and not h.account.debits
        return
    if case == "branch":
        git(root, "switch", "-qc", "not-the-approved-topic")
    if case == "directory":
        patch_grant(binding, checkout=str(s.root))
    if case == "plan":
        with (root / s.plan(3)).open("a") as stream:
            stream.write("Owner amended just this plan.\n")
        old = git(root, "rev-parse", "HEAD")
        commit(root, "new plan bytes")
        s.by_tip[git(root, "rev-parse", "HEAD")] = deepcopy(s.by_tip[old])
    if case in ("manifest", "selection", "worker-cap", "provider", "project"):
        patch_grant(h.run, **{"manifest": {"manifest_sha256": "0"*64}, "selection": {"selected": [souffle]},
                              "worker-cap": {"workers": 2}, "provider": {"provider": "dvtp"},
                              "project": {"common_sha256": "0"*64}}[case])
    if case == "scope-enforcement":
        patch_grant(binding, enforce_paths=False)
    if case == "order-disagreement":
        patch_grant(binding, selection=h.selections[pyrel] | {"phases": [P2, P1]})
    if case == "producer":
        patch_grant(binding, route=h.routes[pyrel] | {"producer": "hook+controller"})
    if case in ("entry", "completion", "extra-write"):
        # Inject below the controller, via the actual stdio transport. A child
        # reporting success cannot supply its own live entry or receipt.
        if case == "extra-write":
            h.faults[pyrel, "request"] = "forbidden.txt"
        else:
            h.faults[pyrel, "peer"] = "early-edit" if case == "entry" else "foreign-stop"
    if case == "manual":
        tip = git(root, "rev-parse", "HEAD")
        s.by_tip[tip][pyrel, P1]["spec_ruling"] = None
        patch_grant(h.bindings[souffle], auto=True)
    if case.startswith("deny-"):
        denied = case.removeprefix("deny-")
        h.denied.add((pyrel, denied))
    if case.startswith("exhaust-"):
        action = case.removeprefix("exhaust-")
        patch_grant(binding, limits=binding.read()["limits"] | {action: 0})
    if case in ("deny-repair", "exhaust-repair"):
        h.faults[pyrel, "ask-repair"] = True
    if case in ("revoke", "undeclared-diff", "cross-credit", "generation"):
        h.paused.add(("before-gates", pyrel, P1))
        if case == "cross-credit":
            h.paused.add(("before-gates", souffle, P1))
        if case == "revoke":
            lab = real_review_permission(h, pyrel)
    tip = git(root, "rev-parse", "HEAD")
    with h.running() as run:
        if case in ("revoke", "undeclared-diff", "cross-credit", "generation"):
            h.until(lambda: h.seen("before-gates", pyrel, P1))
            if case == "revoke":
                lab.run("revoke")
            elif case == "generation":
                book = json.loads(h.book.read_bytes())
                owner, = book["owners"].values()
                book["generation"] += 1
                owner["generation"] = book["generation"]
                publish(h.book, encoded(book))
            elif case == "undeclared-diff":
                # An external effect after measured entry must survive as a hold.
                (root / "note.txt").rename(root / "renamed.txt")
                (root / "untracked.txt").write_text("unexpected")
            else:
                h.until(lambda: h.seen("before-gates", souffle, P1))
                received = h.usage(souffle)[-1]
                ledger = Path(h.routes[pyrel]["state"]) / "controller.json"
                state = json.loads(ledger.read_bytes())
                state["attempts"][-1].update(run=received["run"], session=received["session"])
                publish(ledger, encoded(state))
                ledger.chmod(0o600)
                h.resume("before-gates", souffle, P1)
            h.resume("before-gates", pyrel, P1)
        holds = ("entry", "completion", "cross-credit", "undeclared-diff", "extra-write", "generation")
        # Only untouched input preparation can unwind on a refusal.
        pending = case in {"deny-gates", "deny-diff", "deny-repair", "deny-refactoring", "deny-attest",
                           "deny-record", "deny-commit", "deny-complete", "deny-close", "revoke",
                           "exhaust-review", "exhaust-repair", "exhaust-commit"}
        status = 1 if case in holds or pending else 2 if case == "scope-enforcement" else 0
        report = checked_result(run, h, status)
    public = report.encode() + b"".join(capsysbinary.readouterr())
    if h.book.exists():
        public += h.book.read_bytes()
    public += subprocess.check_output(["git", "log", "--all", "-p", "--format=%B"], cwd=s.root)
    assert PRIVATE.encode() not in public and str(h.private).encode() not in public
    if case == "explicit":
        assert replay(h, pyrel)["last"] == CLOSE
        return
    if case in ("plan", "manual", "cross-credit"):
        assert replay(h, souffle)["last"] == CLOSE
    if case.startswith("deny-") or case.startswith("exhaust-") or case == "revoke":
        stage = case.partition("-")[2] if case != "revoke" else "diff"
        effect = {"controller": "implementation", "capture": "implementation", "review": "diff"}.get(stage, stage)
        if pending:
            assert "held" in report and h.account.active and h.answers[h.seen("launch", pyrel)[0][-1]] == "held"
            assert git(root, "status", "--porcelain") or git(root, "rev-parse", "HEAD") != tip
        else:
            assert stage in report.lower() or effect in report.lower(), report
            assert not h.account.active and not git(root, "status", "--porcelain")
        assert not [r for r in h.seen("effect", pyrel) if r[-1] == effect]
        if effect == "implementation":
            assert not any(r["purpose"] == "implementation" for r in h.usage(pyrel))
        if effect == "repair":
            assert len([r for r in h.usage(pyrel) if r["purpose"] == "implementation"]) <= 1
        assert CLOSE not in h.completed[pyrel]
    elif case in holds:
        assert h.account.active and pyrel in report
        assert not (root / "forbidden.txt").exists()
        assert P1 not in h.completed[pyrel] and git(root, "rev-parse", "HEAD") == tip
    else:
        assert not h.seen("effect", pyrel) and git(root, "rev-parse", "HEAD") == tip
        assert not h.usage(pyrel)
        assert any(reason in report.lower() for reason in {
            "ambiguous": ("order",), "order-disagreement": ("order",), "manual": ("ruling", "gate"),
            "plan": ("plan",), "directory": ("checkout",), "branch": ("branch", "topic", "checkout"),
            "producer": ("producer", "capture", "route"), "scope-enforcement": ("scope", "host"),
        }.get(case, ("authority", "grant")))


# Import after defining the cases so both pytest collection orders work.
from test_process_roadmap import NAME, P1, P2, P3, PRIVATE, Story, digest, encoded, row
