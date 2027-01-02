"""Run the installed measured milestone controller in one reserved checkout child."""

from contextlib import contextmanager, ExitStack
from copy import deepcopy
from hashlib import sha256
import json
import os
from pathlib import Path
import re
import runpy
import stat
from types import SimpleNamespace


HERE = Path(__file__).resolve().parent
dispatch = SimpleNamespace(**runpy.run_path(str(HERE / "dispatch.py")))
road = dispatch.road
MARKER = b"dvt-roadmap-record "
DIRECTORY = os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW


controller = dispatch.controller


def encoded(value):
    return (json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False) + "\n").encode()


def exact_name(directory, part):
    # Even on a case-sensitive volume, disallow aliases on another worker's volume.
    dispatch.need(all(name == part or road.normalized(name) != road.normalized(part)
                      for name in os.listdir(directory)), "path alias", dispatch.Held)


@contextmanager
def parent_fd(root, path, *, create=False):
    road.path_name(path)
    parts = path.split("/")
    with ExitStack() as opened:
        parent = os.open(root, DIRECTORY)
        opened.callback(os.close, parent)
        for part in parts[:-1]:
            exact_name(parent, part)
            try:
                child = os.open(part, DIRECTORY, dir_fd=parent)
            except FileNotFoundError:
                if not create:
                    raise
                os.mkdir(part, mode=0o755, dir_fd=parent)
                child = os.open(part, DIRECTORY, dir_fd=parent)
            parent = child
            opened.callback(os.close, parent)
            dispatch.need(".git" not in os.listdir(parent), "nested checkout", dispatch.Held)
        exact_name(parent, parts[-1])
        directory = (root / path).parent
        dispatch.need(directory.resolve() == directory and
                      os.path.samestat(directory.stat(), os.fstat(parent)), "unsafe parent", dispatch.Held)
        yield parent, parts[-1]


def regular(fd):
    info = os.fstat(fd)
    dispatch.need(stat.S_ISREG(info.st_mode) and info.st_nlink == 1, "unsafe file", dispatch.Held)
    return info


def read_file(root, path):
    with parent_fd(root, path) as (parent, name):
        fd = os.open(name, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK, dir_fd=parent)
        with os.fdopen(fd, "rb") as stream:
            info = regular(fd)
            data = stream.read()
            dispatch.need(os.path.samestat(info, os.stat(name, dir_fd=parent, follow_symlinks=False)),
                          "file changed", dispatch.Held)
            return data


def unused(root, path):
    try:
        with parent_fd(root, path) as (parent, name):
            os.stat(name, dir_fd=parent, follow_symlinks=False)
    except FileNotFoundError:
        return
    raise dispatch.Wait("inputs")


def create_file(root, path, data):
    with parent_fd(root, path, create=True) as (parent, name):
        flags = os.O_WRONLY | os.O_NOFOLLOW | os.O_CREAT | os.O_EXCL
        with os.fdopen(os.open(name, flags, 0o644, dir_fd=parent), "wb") as stream:
            stream.write(data)
            stream.flush()
            os.fsync(stream.fileno())
            created = regular(stream.fileno())
        os.fsync(parent)
        return created


def distinct(paths):
    seen = []
    for path in paths:
        road.path_name(path)
        dispatch.need(not any(road.overlap(path, other) for other in seen), "inputs")
        seen.append(path)


def write_inputs(ticket, *, checkout, evidence, before_write=None, created=None):
    """Preflight the entire transfer, then publish only new, reserved files.

    The caller owns the active reservation and authenticated inputs permission.
    Return live byte digests, including inherited blobs, for subsequent checks.
    """
    t, db = ticket, evidence.db
    root = Path(checkout)
    dispatch.need(root == Path(t["checkout"]) == root.resolve(), "checkout")
    slug, unit = key = t["slug"], t["unit"]
    tip, base = t["tip"], t["base"]
    links = evidence.input_links(key, tip)
    order = evidence.orders[slug]
    index = order.index(unit)
    previous = evidence.records.get((slug, order[index - 1])) if index else None
    folder = evidence.folder(slug)
    manifest = f"{folder}/evidence/{unit}/inputs.json"
    dispatch.need(t["ref"] == evidence.items[slug]["ref"] and tip == evidence.revisions[slug]
                  and t["paths"] == evidence.items[slug]["writes"][unit]
                  and t["outputs"] == evidence.outputs[key]
                  and t["manifest_path"] == manifest and t["project"] == evidence.project and
                  t["plan_sha256"] == evidence.plans[slug] and t["inputs"] == links and
                  len(links) == len(evidence.inputs[key]) and (not index or previous) and
                  t["predecessor"] == previous and base == (evidence.starting.get(slug) or evidence.base(slug))
                  and db.ancestor(base, tip), "inputs")
    history = {k: t[k] for k in ("project", "slug", "unit", "plan_sha256", "base", "predecessor")}
    copies = {}
    pins = {}
    distinct([manifest, *(link["dest"] for link in links), *(o["path"] for o in t["outputs"])])
    for link in links:
        dest = link["dest"]
        revision = link["record"]["revision"]
        source = db.bound(revision, link)
        dispatch.need(source is not None, "inputs")
        if link["mode"] == "base":
            dispatch.need(dest == link["path"] and db.ancestor(revision, base)
                          and db.bound(base, link) == source and db.bound(tip, link) == source
                          and read_file(root, dest) == source, "base inputs")
        else:
            dispatch.need(link["mode"] == "artifact" and road.inside(t["paths"], dest), "inputs")
            if db.entry(tip, dest) is None:
                copies[dest] = source
            else:
                # A manual refresh may have committed the exact input already.
                dispatch.need(db.bound(tip, dict(link, path=dest)) == source
                              and read_file(root, dest) == source, "inputs")
        pins[dest] = link["sha256"]
    copies[manifest] = encoded(dict(history, links=links))
    for path in copies:
        dispatch.need(road.inside(t["paths"], path) and db.entry(tip, path) is None, "inputs")
        unused(root, path)
    for index, (path, data) in enumerate(copies.items()):
        if before_write is not None:
            before_write(partial=index > 0)
        info = create_file(root, path, data)
        if created is not None:
            created[path] = info
    pins[manifest] = sha256(copies[manifest]).hexdigest()
    return pins


class Supervisor:
    """Adapt the ordinary workflow callbacks to the currently owned unit."""

    def __init__(self, owner, route, selection, host, api):
        self.owner, self.t, self.host = owner, owner.ticket, host
        self.ctx = owner.ctx
        self.route, self.selection, self.api = route, selection, api
        self.root = Path(self.t["checkout"])
        binding = dispatch.authorize(owner.ctx, self.t)
        dispatch.need(binding["route"] == route and binding["selection"] == selection
                      and selection["scope"] == "milestone" and selection["phase"] is None
                      and selection["phases"] == self.t["order"][:-1], "milestone authority")
        self.checks = binding.get("checks")
        self.limits = binding["limits"]
        self.charged = set()
        self.wait_reason = None
        self.reset()

    @property
    def verify_application(self):
        """Only the trusted host supplies the application observer, never the checkout."""
        return getattr(self.host, "verify_application", None)

    def reset(self):
        self.held = None
        self.inputs_ready = False
        self.created = {}
        self.pins = {}
        self.record = None
        self.revision = self.checkpoint_tip = None
        self.usage_before = self.usage_proof = None
        self.measured_turn = False
        self.capture_state = self.route["state"]

    def usage_files(self, state=None):
        # The controller validates the external state directory before any workflow callback.
        state = Path(state or self.capture_state)
        digests = []
        for name in ("controller.json", "implementation.json"):
            try:
                data = read_file(state, name)
            except FileNotFoundError:
                digests.append(None)
            else:
                digests.append(sha256(data).digest())
        return tuple(digests)

    def measured(self):
        # advance has verified the stopped turn and its capture. Bind those private
        # bytes across every subsequent effect, including barriers inside host calls.
        if self.measured_turn and self.usage_proof and self.capture_state != self.route["state"]:
            self.check_pins()
            return
        observed = self.usage_files()
        dispatch.need(self.usage_before is not None and all(observed)
                      and all(a != b for a, b in zip(self.usage_before, observed)),
                      "capture", dispatch.Held)
        self.usage_before, self.usage_proof = None, observed
        # A repair starts a new capture interval, but still belongs to this unit.
        self.measured_turn = True

    def confirm_wait(self):
        if self.usage_before is not None:
            dispatch.need(self.usage_files() == self.usage_before, "uncertain capture", dispatch.Held)
        if self.revision is not None:
            self.verify_commit()
        dispatch.need(self.owner.accepted or (self.revision is None and not self.measured_turn),
                      "unaccepted effects", dispatch.Held)
        if self.inputs_ready and self.created and not self.owner.accepted:
            self.undo_preparation()
        self.current(audit=True, settling=True)

    def undo_preparation(self):
        """Withdraw only this unit's unchanged, untracked preparation files."""
        live, _ = self.owner.audit()
        self.check_pins()
        dispatch.need(live == self.created.keys(), "uncommitted effects", dispatch.Held)
        db = dispatch.Database(self.root)
        try:
            dispatch.need(db.git("ls-files", "-z", "--", *self.created) == b"",
                          "staged inputs", dispatch.Held)
        finally:
            db.close()
        with ExitStack() as stack:
            files = []
            for path, original in self.created.items():
                parent, name = stack.enter_context(parent_fd(self.root, path))
                files.append((parent, name, original))
                self.check_created(parent, name, original)
            for parent, name, original in files:
                self.check_created(parent, name, original)
                os.unlink(name, dir_fd=parent)
                os.fsync(parent)
        for path in self.created:
            del self.pins[path]
        self.created.clear()

    @staticmethod
    def check_created(parent, name, original):
        current = os.stat(name, dir_fd=parent, follow_symlinks=False)
        dispatch.need(os.path.samestat(original, current) and current.st_nlink == 1
                      and current.st_ctime_ns == original.st_ctime_ns
                      and current.st_mtime_ns == original.st_mtime_ns
                      and current.st_mode == original.st_mode, "changed input", dispatch.Held)

    def wait(self, reason):
        # advance redacts host exceptions. Preserve only deliberate, known refusals.
        self.wait_reason = reason
        raise dispatch.Wait(reason)

    def permit(self, unit, stage, work=None, *, after=False):
        result = self.host.authorize(self.route, self.selection, unit, stage, work)
        if result is False and not after:
            self.wait(stage)
        dispatch.need(result is True, "milestone authority", dispatch.Held)

    def adopt_implementation(self, unit, prepare, binding):
        t = getattr(self, "ticket", self.t)
        saved = dispatch.offer_draft(self.ctx, t)
        if not saved:
            return
        d, result, paths = saved
        try:
            proof = result["proof"]
            state = d["draft"]["storage"]["state"]
            usage = self.usage_files(state)
            if (proof["journal"] != str(Path(state) / "implementation.json")
                    or dispatch.fingerprint([v.hex() for v in usage]) != result["capture"]):
                return
            mode = "governed" if (self.root / ".devtools/governed-completion.json").exists() else "legacy"
            coverage = json.loads(self.api.capture.check_phase(Path(proof["journal"]), self.root, *binding,
                                  "codex", proof["session"], proof["completed"], False, final=mode))
            if coverage["trace_issues"] or not coverage["observations"]:
                return
        except (OSError, ValueError, KeyError, AttributeError, TypeError):
            return
        self.permit(unit, "implementation")
        if not self.inputs_ready:
            self.prepare_inputs(unit, adopting=True)
        prepare(True)
        self.capture_state, self.usage_proof = state, usage
        for path in sorted(paths):
            dispatch.need(not any(road.overlap(path, p) for p in self.pins), "protected input", dispatch.Held)
            data = read_file(Path(d["checkout"]), path)
            self.current(audit=False)
            with parent_fd(self.root, path, create=True):
                self.api.replace_file(self.root, path, data, lambda parent: self.current(audit=False))
        self.current(audit=True)
        dispatch.need(dispatch.draft_digest(d, paths, self.root) == result["digest"], "adopted bytes", dispatch.Held)
        self.measured_turn = True
        return proof

    def debit(self, stage, actions):
        for action in actions:
            if not self.limits[action]:
                self.wait(action)
        for index, action in enumerate(actions):
            # A resumed phase keeps the same slot and cumulative budget. A new
            # controller launch must not reuse the interrupted generation's debit.
            unit = self.t["unit"]
            charge = [self.t["attempt"], unit, stage, action]
            if "restart_at" in self.t:
                charge.append(self.t["generation"])
            key = dispatch.fingerprint(charge)
            if key in self.charged:
                continue
            if self.t.get("draft"):
                dispatch.need(len(self.charged) < 4, "reserve ordinary capacity", dispatch.Held)
            allowed = self.host.debit(self.t["attempt"], unit, action, key)
            if allowed is False:
                # Retain the attempt if a previous debit in this batch succeeded.
                dispatch.need(index == 0, "partial debit", dispatch.Held)
                self.wait(action)
            dispatch.need(allowed is True, "uncertain debit", dispatch.Held)
            self.charged.add(key)

    def check_pins(self):
        if self.usage_proof is not None:
            dispatch.need(self.usage_proof == self.usage_files(), "capture changed", dispatch.Held)
        for path, digest in self.pins.items():
            dispatch.need(sha256(read_file(self.root, path)).hexdigest() == digest,
                          "input or record changed", dispatch.Held)

    def current(self, *, audit=False, settling=False):
        if self.checkpoint_tip is not None:
            head = self.owner.current(allow_commit=True)
            dispatch.need(head == (self.revision or self.checkpoint_tip), "changed native tip", dispatch.Held)
            if audit:
                live, _ = dispatch.work_paths(self.t, revision=head)
                dispatch.need(not (self.revision or settling) or not live, "uncommitted effects", dispatch.Held)
        elif audit:
            live, _ = self.owner.audit(allow_commit=self.revision is not None)
            if self.revision or settling:
                dispatch.need(not live, "uncommitted effects", dispatch.Held)
        else:
            self.owner.current(allow_commit=self.revision is not None)
        self.check_pins()

    def verify_commit(self):
        t, db = self.t, self.owner.ctx.db
        revision = self.owner.current(allow_commit=True)
        parents = db.git("rev-list", "--parents", "-1", revision).decode().split()
        dispatch.need(parents == [revision, self.checkpoint_tip or t["tip"]] and self.revision in (None, revision),
                      "commit ancestry", dispatch.Held)
        live, _ = dispatch.work_paths(t, revision=revision)
        dispatch.need(not live, "uncommitted effects", dispatch.Held)
        for path, digest in self.pins.items():
            dispatch.need(db.bound(revision, dict(path=path, sha256=digest)) is not None,
                          "commit contents", dispatch.Held)
        self.check_pins()
        self.revision = revision

    def exchange(self, unit):
        if unit == self.t["unit"]:
            return
        try:
            self.owner.exchange(unit)
        except dispatch.Wait as exc:
            if self.owner.accepted:
                self.wait(dispatch.public_reason(self.t, str(exc)))
            raise
        self.reset()

    def state(self):
        state = self.host.state()
        order = self.t["order"]
        index = order.index(self.t["unit"])
        prefix = order[:index + int(bool(self.owner.accepted))]
        dispatch.need(state["completed"] == [u for u in prefix if u != "close"] and
                      state["closed"] is ("close" in prefix), "checkpoint disagreement", dispatch.Held)
        return state

    def receipt(self, unit):
        return self.host.receipt(unit)

    def authorize(self, route, selection, unit, stage, work=None):
        phase = isinstance(self, PhaseSupervisor)
        dispatch.need(route == self.route and selection == self.selection, "route changed", dispatch.Held)
        if not phase and stage == "admission" and unit is not None:
            self.exchange(unit)
        if unit is None and (stage == "admission" or stage == "plan" and not phase):
            dispatch.need(work is None, "admission", dispatch.Held)
        else:
            dispatch.need((unit or "close") == self.t["unit"], "unit order", dispatch.Held)
        if stage in ("gates", "affected-gates"):
            self.measured()
        self.current(audit=phase and work is None)
        self.permit(unit, stage, work)
        if work is None:
            return True
        files = work["files"]
        qualifying = stage in ("qualification", "requalification")
        target = (("roadmap." + unit, "phase-" + unit.split(".")[0])
                  if self.selection["scope"] == "roadmap" else (self.t["slug"], unit))
        dispatch.need((self.inputs_ready or qualifying) and (work["milestone"], work["phase"]) == target
                      and (qualifying and work["purpose"] == "qualification" and not files
                           or stage == "implementation" or not self.t.get("draft") and stage in ("repair", "recovery")),
                      "implementation", dispatch.Held)
        if phase:
            dispatch.need(all(road.inside(self.t["product"], road.path_name(p, scope=True)) for p in files),
                          "phase work scope", dispatch.Held)
        elif files:
            self.owner.scope(files)
            dispatch.need(not any(road.overlap(p, pin) for p in files for pin in (*self.pins, self.record)),
                          "protected evidence", dispatch.Held)
        for action in ("capture", "controller"):
            self.permit(unit, action, work)
        self.debit(stage, (["repair"] if stage == "repair" else []) + ["capture", "controller"])
        return True

    def qualification_status(self, outcome, reason):
        self.host.qualification_status(outcome, reason)

    def preview_work(self, unit, stage):
        self.current(audit=True)
        dispatch.need(unit == self.t["unit"], "unit order", dispatch.Held)
        return self.host.preview_work(unit, stage)

    def prepare_authorized(self, unit, reservation):
        dispatch.need(unit == self.t["unit"] and reservation, "unit order", dispatch.Held)
        self.held = reservation
        if not self.inputs_ready:
            self.prepare_inputs(unit)

    def controller_capacity(self):
        state = Path(self.route["state"])
        with self.api.ledger(state, self.route["max_turns"], settling=True) as book:
            rows = book["attempts"]
            if self.held is not None:
                dispatch.need(book["version"] == 2 and rows and rows[-1]["reservation"] == self.held
                              and rows[-1]["status"] == "reserved" and rows[-1]["journal"] == "implementation.json"
                              and all(r["status"] not in self.api.INCONCLUSIVE for r in rows[:-1]),
                              "controller", dispatch.Held)
                return
            dispatch.need(not any(row["status"] in self.api.INCONCLUSIVE for row in rows),
                          "uncertain capture", dispatch.Held)
            if not self.api.capacity(book):
                self.wait("controller")

    def prepare_inputs(self, unit, *, adopting=False):
        t, ev = self.t, self.owner.evidence
        self.current(audit=True)
        # Adoption has a verified private capture and makes no new reservation.
        if unit is not None and (not adopting or any(Path(self.route["state"]).iterdir())):
            self.controller_capacity()
        record = self.host.record_path(unit)
        folder = ev.folder(t["slug"])
        dispatch.need(isinstance(record, str) and re.fullmatch(
            re.escape(folder) + r"/[0-9]{3,}-" + re.escape(t["unit"]) + r"\.md", record),
            "record", dispatch.Held)
        self.owner.scope([record, *(o["path"] for o in t["outputs"])])
        distinct([record, t["manifest_path"], *(l["dest"] for l in t["inputs"]),
                  *(o["path"] for o in t["outputs"])])
        unused(self.root, record)
        self.record = record
        plan = f"{folder}/notes/{t['slug']}-plan.md"
        self.pins[plan] = t["plan_sha256"]
        previous = t["predecessor"]
        if previous:
            self.pins[previous["path"]] = previous["sha256"]
        fact = ev.fact(t["slug"], t["unit"], t["tip"])
        for key in ("review", "ruling", "spec_ruling"):
            pin = fact.get(key)
            if pin:
                self.pins[pin["path"]] = pin["sha256"]
        if t["unit"] != "close":
            spec = f"{folder}/notes/{t['unit']}-spec.md"
            data = ev.db.blob(t["tip"], spec)
            dispatch.need(data is not None, "spec-ruling")
            self.pins[spec] = sha256(data).hexdigest()
        def approved(*, partial):
            try:
                self.current()
            except dispatch.Wait:
                if partial:
                    raise dispatch.Held("changed inputs authority") from None
                raise
            self.permit(unit, "inputs", after=partial)

        try:
            pins = write_inputs(t, checkout=self.root, evidence=ev, before_write=approved,
                                created=self.created)
        except dispatch.Wait as exc:
            self.wait(dispatch.public_reason(t, str(exc)))
        self.pins.update(pins)
        self.inputs_ready = True
        self.check_pins()

    def reconcile(self, unit):
        if isinstance(self, PhaseSupervisor):
            self.current()
            dispatch.need(unit == self.t["phase"] and self.host.reconcile(unit) is True, "reconcile", dispatch.Held)
            self.current()
            return True
        if unit is None:
            self.exchange("close")
        dispatch.need((unit or "close") == self.t["unit"], "unit order", dispatch.Held)
        self.current()
        self.permit(unit, "close-reconciliation" if unit is None else "admission")
        result = self.host.reconcile(unit)
        dispatch.need(result is True, "receipt", dispatch.Held)
        if not self.inputs_ready:
            state = Path(self.route["state"])
            legacy = False
            if (state / "controller.lock").exists():
                with self.api.ledger(state, self.route["max_turns"], settling=True) as book:
                    legacy = book["version"] == 1
            if unit is None or legacy:
                self.prepare_inputs(unit)
        return True

    def work(self, unit, stage):
        dispatch.need(self.inputs_ready and unit == self.t["unit"], "unit order", dispatch.Held)
        self.current(audit=True)
        self.permit(unit, stage)
        self.controller_capacity()
        work = self.host.work(unit, stage)
        self.capture_state = self.route["state"]
        self.usage_before = self.usage_files()
        self.usage_proof = None
        return work

    def bind_record(self):
        t = self.t
        outputs = {}
        for out in t["outputs"]:
            data = read_file(self.root, out["path"])
            dispatch.need(road.predicate(out["proof"], data), "invalid output", dispatch.Held)
            digest = sha256(data).hexdigest()
            outputs[out["id"]] = dict(path=out["path"], sha256=digest)
            self.pins[out["path"]] = digest
        path = t["manifest_path"]
        marker = MARKER + encoded(dict(inputs=dict(path=path, sha256=self.pins[path]), outputs=outputs))
        with parent_fd(self.root, self.record) as (parent, name):
            flags = os.O_RDWR | os.O_APPEND | os.O_NOFOLLOW | os.O_NONBLOCK
            with os.fdopen(os.open(name, flags, dir_fd=parent), "r+b") as stream:
                regular(stream.fileno())
                body = stream.read()
                dispatch.need(not any(line.startswith(MARKER) for line in body.splitlines()),
                              "duplicate record", dispatch.Held)
                addition = (b"" if body.endswith(b"\n") else b"\n") + marker
                stream.write(addition)
                stream.flush()
                os.fsync(stream.fileno())
        self.pins[self.record] = sha256(body + addition).hexdigest()
        self.check_pins()

    def review(self, stage, unit):
        dispatch.need(stage in ("diff", "close-review"), "review", dispatch.Held)
        self.current(audit=True)
        self.permit(unit, stage)
        self.permit(unit, "review")
        self.debit(stage, ["review"])
        result = self.host.review(stage, unit)
        self.current()
        return result

    def stage(self, stage, unit, proof):
        self.current(audit=True)
        self.permit(unit, stage)
        if stage in ("record", "close-record"):
            self.owner.scope([self.record, *(o["path"] for o in self.t["outputs"])])
            unused(self.root, self.record)
        if stage in ("commit", "close", "complete"):
            dispatch.need(self.record in self.pins, "record", dispatch.Held)
            if stage == "complete":
                self.verify_commit()
            else:
                if stage == "close":
                    self.permit(unit, "commit")
                self.debit(stage, ["commit"])
        checkpoint = self.t.get("native") and stage in ("prepare", "gates", "affected-gates", "attest")
        if checkpoint:
            self.permit(unit, "commit")
            self.debit(stage, ["commit"])
        result = self.host.stage(stage, unit, proof)
        dispatch.need(result is True, "uncertain workflow effect", dispatch.Held)
        if checkpoint:
            revision = self.owner.current(allow_commit=True)
            dispatch.native_step(self.ctx.db, self.t, self.checkpoint_tip or self.t["tip"], revision, stage)
            self.checkpoint_tip = revision
            self.current(audit=True)
            self.permit(unit, "commit", after=True)
        if stage in ("record", "close-record"):
            self.current(audit=True)
            self.permit(unit, stage, after=True)
            self.bind_record()
        elif stage in ("commit", "complete", "close"):
            self.verify_commit()
            if stage == "complete":
                self.permit(unit, stage, after=True)
                self.owner.accept()
        return True

    def accept_close(self):
        # The controller checked the final range. Credit only that same commit.
        self.verify_commit()
        self.permit(None, "close", after=True)
        self.owner.accept()


class PhaseSupervisor(Supervisor):
    """Keep one native roadmap selection and its capture for this attempt."""

    def __init__(self, ticket, route, selection, host, api):
        self.ticket, self.host, self.api = ticket, host, api
        self.root = Path(ticket["checkout"])
        g, phase = ticket["grant"], ticket["phase"]
        self.t = dict(ticket, unit=phase)
        if g.get("workflow") == "phase":
            self.ctx = dispatch.PhaseContext(ticket["root"], ticket["harness"], ",".join(g["selected"]),
                                             g["workers"], host)
            self.ctx.bind(g)
        else:
            self.ctx = dispatch.Context(ticket["root"], ticket["name"], ticket["harness"],
                                        g["selected"], g["workers"], host, saved_grant=g)
        if "draft" in ticket:
            binding = dispatch.check_draft(self.ctx, ticket)
            self.t["product"] = ticket["paths"]
            route = dict(binding["route"], branch=ticket["ref"][11:], **ticket["draft"]["storage"])
            selection = binding["selection"]
        else:
            binding = dispatch.current_binding(self.ctx, phase)
            self.ctx.phase_binding(phase, binding)
            dispatch.need(route == binding["route"] and selection == binding["selection"]
                          and route["repo"] == ticket["checkout"] and binding["ref"] == ticket["ref"]
                          and ticket["unit"] == "phase-1", "phase selection", dispatch.Held)
        self.checks = binding.get("checks")
        self.route, self.selection, self.limits = route, selection, binding["limits"]
        self.charged, self.tested = set(), None
        self.reset()
        self.inputs_ready = True
        self.current()

    def current(self, *, audit=True, settling=False):
        t = self.ticket
        self.ctx.current(t)
        if audit or settling:
            revision = dispatch.audit_phase(self.ctx, t, clean=settling)
        else:
            # The controller reauthorizes during atomic replacement. Pin the
            # last full audit until gates can inspect the live tree again.
            dispatch.phase_checkout(self.ctx, t)
            revision = self.revision
        with self.ctx.locked() as book:
            row = dispatch.match(book, t)
            dispatch.need(row["state"] == "active" and row["slot_id"] and revision
                          and self.ctx.db.resolve(t["ref"], fresh=True) == revision,
                          "phase ownership", dispatch.Held)
        self.check_pins()
        self.revision = revision
        return revision

    def state(self):
        return self.host.state()

    def stage(self, stage, unit, proof):
        dispatch.need(unit == self.t["phase"], "phase stage", dispatch.Held)
        self.permit(unit, stage)
        before = self.current(settling=stage == "regression")
        if stage in ("gates", "affected-gates", "regression", "attest", "local-close"):
            dispatch.phase_schedule(self.ctx, self.ticket, before)
            path = f"{self.ctx.planning}/{unit}-DVT-VERIFICATION.json"
            dispatch.need(read_file(self.root, path) == self.ctx.db.blob(before, path),
                          "changed verification schedule", dispatch.Held)
        if stage == "regression":
            dispatch.verify_manifests(self.ctx, self.ticket, before)
            if "integrated_regression" in self.ctx.grant:
                dispatch.need(self.host.preflight(deepcopy(self.ticket), before) is True
                              and self.current(settling=True) == before, "regression preflight", dispatch.Held)
        if stage in ("attest", "local-close"):
            dispatch.need(self.tested == before, "untested phase revision", dispatch.Held)
        if stage == "attest":
            dispatch.need(self.measured_turn and proof and proof["completed"], "phase capture", dispatch.Held)
        if stage == "local-close":
            self.permit(unit, "commit")
            self.debit(stage, ["commit"])
        outcome = self.host.stage(stage, unit, proof)
        if stage == "regression" and isinstance(outcome, dict) and "failures" in outcome:
            dispatch.need(self.current(settling=True) == before, "changed regression revision", dispatch.Held)
            dispatch.need(callable(getattr(self.host, "report_failures", None)), "regression failed", dispatch.Held)
            report = dispatch.regression_failures(self.host, self.ticket["tip"], before, outcome)
            self.host.report_failures(unit, report)
            raise dispatch.Held("regression failed")
        dispatch.need(outcome is True, "phase checkpoint", dispatch.Held)
        self.permit(unit, stage, after=True)
        revision = self.current(settling=stage in ("regression", "local-close"))
        if stage == "regression":
            dispatch.need(revision == before, "changed regression revision", dispatch.Held)
            self.tested = revision
        if stage == "ready":
            dispatch.phase_schedule(self.ctx, self.ticket, revision)
            ev = SimpleNamespace(head=revision, db=self.ctx.db, reader=self.ctx.reader,
                                 planning=self.ctx.planning, host={})
            declared = road.phase_scope(ev, unit, "plan_approved")
            dispatch.need(declared and set(declared) == set(self.t["product"]), "phase plan", dispatch.Held)
        return True


class DraftSupervisor(PhaseSupervisor):
    """Run the measured prefix in a private checkout, with no completion authority."""

    def current(self, *, audit=True):
        t = self.ticket
        dispatch.check_draft(self.ctx, t)
        with self.ctx.locked() as book:
            row = dispatch.match(book, t)
            dispatch.need(row.get("reason") == "provisional" and row["state"] == "active"
                          and row["slot_id"], "draft ownership", dispatch.Held)
        if audit:
            dispatch.work_paths(t)
        self.check_pins()

    def stage(self, stage, unit, proof):
        dispatch.need(stage in ("reuse", "prepare", "ready", "gates", "tools"), "draft boundary", dispatch.Held)
        self.current()
        if stage == "gates":
            self.checked = dispatch.draft_digest(self.t, dispatch.work_paths(self.t)[0])
        return self.host.stage(stage, unit, proof)

    def run(self):
        unit = self.t["phase"]
        proof = self.api._Progress(self.route, self.selection, self).run(provisional=unit)
        self.current()
        live, _ = dispatch.work_paths(self.t)
        dispatch.need(self.measured_turn and proof["completed"] and live
                      and dispatch.draft_digest(self.t, live) == self.checked, "draft proof", dispatch.Held)
        return dict(attempt=self.t["attempt"], result="draft", digest=self.checked, proof=proof,
                    capture=dispatch.fingerprint([v.hex() for v in self.usage_proof]), settled=True)


def advance_worker(ticket, *, route, selection, supervisor):
    """Return the child's disposition. Only confirmed stop can release its slot."""
    owner = adapter = None
    status, reason = "held", "wait"
    try:
        api = controller()
        dispatch.need(os.getpid() != ticket["coordinator_pid"], "checkout", dispatch.Held)
        api.at_checkout(Path(ticket["checkout"]), ticket["ref"].removeprefix("refs/heads/"),
                        ticket["grant"]["common_sha256"])
        if ticket.get("draft"):
            return DraftSupervisor(ticket, route, selection, supervisor, api).run()
        if ticket["grant"].get("workflow") == "phase":
            phase = PhaseSupervisor(ticket, route, selection, supervisor, api)
            # The private checkout child passes the full run to phase-tool subprocesses.
            prior = os.environ.get("DVT_ROADMAP_PHASES")
            os.environ["DVT_ROADMAP_PHASES"] = ",".join(ticket["grant"]["selected"])
            try:
                result = api.advance(route, selection, phase)
            finally:
                if prior is None:
                    os.environ.pop("DVT_ROADMAP_PHASES", None)
                else:
                    os.environ["DVT_ROADMAP_PHASES"] = prior
            dispatch.need(result == {"status": "completed"}, "phase receipt", dispatch.Held)
            phase.current(settling=True)
            return "completed"
        owner = dispatch.Worker(ticket, supervisor)
        adapter = Supervisor(owner, route, selection, supervisor, api)
        result = api.advance(route, selection, adapter)
        dispatch.need(result == {"status": "completed"}, "receipt", dispatch.Held)
        status = "completed"
    except Exception:
        if ticket.get("draft"):
            return dict(attempt=ticket["attempt"], result="held", settled=True)
        if adapter and adapter.wait_reason:
            try:
                adapter.confirm_wait()
                status, reason = "wait", adapter.wait_reason
            except Exception:
                status = "held"
    if owner is None:
        return "held"
    try:
        return owner.finish(status, reason)
    except Exception:
        owner.ctx.db.close()
        return "held"
