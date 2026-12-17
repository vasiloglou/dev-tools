"""Phase 1 public preview, exercised from an observer worktree on an ordinary project.

The trusted verify(slug, unit, tip) returns None or a decision for this exact
snapshot. Its fields are project (root commit), slug, unit, tip, plan_sha256,
review, ruling, spec_ruling and record. Gate values are null or {path, sha256}
for ordinary workflow decisions at tip. The spec ruling also binds spec_sha256.
The verifier attests the decisions. The reader checks their Git bindings.

record is null or {path, revision, sha256}, pinning a numbered Markdown record.
Its 'dvt-roadmap-record ' line contains JSON with inputs={path,sha256} and
outputs={id:{path,sha256}} at that revision. The committed input JSON binds
project, slug, unit, plan_sha256, base (starting commit), predecessor (previous
record pin or null), and links. Each link binds output, ref, record (producer
pin), path, sha256, mode and dest (base path or declared artifact destination).
A decision artifact is UTF-8 JSON. A completed unit needs the whole predecessor
chain and every declared input at its recorded revision. No self-hash is needed.
"""
from contextlib import nullcontext
from copy import deepcopy
from hashlib import sha256
import json
import os
from pathlib import Path
import re
import runpy
import shutil
import sys
from types import SimpleNamespace

import pytest

from test_commit_install import feature_snapshot
from test_release_plugins import ROOT, commit, git
from test_workflow_routing_setup import write

NOTES = ROOT / ".planning/milestones/parallel-milestones/notes"
NAME = "derivation-backends"
RAW = (NOTES / f"phase-1-corpus/{NAME}.json").read_bytes()
ENTRY = ROOT / "skills/milestone/process-roadmap/scripts/roadmap.py"
PRIVATE = "private-fixture-74a1"
P1, P2, P3 = "phase-1", "phase-2", "phase-3"


def encoded(obj):
    return (json.dumps(obj, ensure_ascii=False) + "\n").encode()


def digest(data):
    return sha256(data).hexdigest()


class Story:
    def __init__(self, tmp, renamed=False):
        self.writer, self.root = tmp / "writer", tmp / "observer"
        self.writer.mkdir()
        self.planning = ".planning" if renamed else ".gnd-planning"
        raw = RAW
        if renamed:
            raw = raw.replace(b".gnd-planning", b".planning")
            for n, item in enumerate(json.loads(RAW)["milestones"]):
                raw = raw.replace(item["slug"].encode(), f"stage-{n}".encode())
            for n, item in enumerate(json.loads(RAW)["outputs"]):
                raw = raw.replace(encoded(item["id"]).strip(), encoded(f"item-{n}").strip())
        self.data = json.loads(raw)
        self.items = self.data["milestones"]
        self.slugs = [m["slug"] for m in self.items]
        self.outputs = {o["id"]: o for o in self.data["outputs"]}
        self.manifest = f"{self.planning}/roadmaps/{NAME}.json"
        self.by_tip, self.bases, self.proofs = {}, {}, {}
        self.observer = dict(live=dict(status="current", free=3, active=[], paths=[]),
                             new=[], verify=self.verify)
        git(self.writer, "init", "--template=", "-qb", "main")
        git(self.writer, "config", "gc.auto", "0")
        self.blob(self.manifest, raw)
        self.blob(".devtools/workflow-routing.json", dict(version=1, workflow="milestone",
                                                        delivery=dict(codex="plugin", claude="disabled")))
        self.blob(".devtools/phase_tool.settings.json", dict(planning_dir=self.planning))
        write(self.writer, f"{self.planning}/PROJECT.md", "# Disposable project\n")
        write(self.writer, ".gitignore", "ignored/\n")
        for i, count in enumerate((4, 2, 3, 2, 2, 3)):
            headings = "".join(f"### Phase {n} · Example {n}\n" for n in range(1, count + 1))
            write(self.writer, self.plan(i), f"# {self.slugs[i]}\n\n{headings}")
        commit(self.writer, "six drafts")
        self.project = self.head()
        self.by_tip[self.project] = {(slug, P1): self.gates(i, P1, "review")
                                     for i, slug in enumerate(self.slugs)}
        git(self.writer, "worktree", "add", "-qb", "observation", self.root, self.project)

    def folder(self, i):
        return f"{self.planning}/milestones/{self.slugs[i]}"

    def plan(self, i):
        return f"{self.folder(i)}/notes/{self.slugs[i]}-plan.md"

    def head(self):
        return git(self.writer, "rev-parse", "HEAD")

    def save(self, message):
        previous = self.head()
        commit(self.writer, message)
        tip = self.head()
        self.by_tip[tip] = deepcopy(self.by_tip[previous])
        return tip

    def sibling(self, tip):
        git(self.writer, "switch", "-q", "--detach", tip + "^")
        git(self.writer, "restore", "--source", tip, "--", ".")
        write(self.writer, "other", "different commit with identical record bytes\n")
        return self.save("competing record")

    def start(self, i, base):
        self.bases[i] = base
        git(self.writer, "switch", "-qC", self.items[i]["ref"].removeprefix("refs/heads/"), base)

    def verify(self, slug, unit, tip):
        fact = self.by_tip.get(tip, {}).get((slug, unit))
        if fact:
            return dict(deepcopy(fact), tip=tip)

    def blob(self, path, content):
        data = content if isinstance(content, bytes) else encoded(content)
        target = self.writer / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
        return dict(path=path, sha256=digest(data))

    def gates(self, i, unit=P1, stage="approved"):
        slug, notes = self.slugs[i], self.folder(i) + "/notes"
        plan = digest((self.writer / self.plan(i)).read_bytes())
        fact = dict(project=self.project, slug=slug, unit=unit, plan_sha256=plan,
                    review=None, ruling=None, spec_ruling=None, record=None)
        if stage != "review":
            fact["review"] = self.blob(f"{notes}/plan-review.md", f"Reviewed {plan}\n".encode())
        if stage not in ("review", "ruling"):
            fact["ruling"] = self.blob(f"{self.folder(i)}/001-plan.md", f"Approved {plan}\n".encode())
        if stage in ("approved", "unruled") and unit != "close":
            spec = self.blob(f"{notes}/{unit}-spec.md", f"# {slug} {unit}\n".encode())
            if stage == "approved":
                fact["spec_ruling"] = dict(self.blob(f"{notes}/{unit}-gate.md", spec),
                                           spec_sha256=spec["sha256"])
        return fact

    def ready(self, i, unit=P1, stage="approved"):
        fact = self.gates(i, unit, stage)
        tip = self.save(f"{self.slugs[i]} {unit} {stage}")
        self.by_tip[tip][self.slugs[i], unit] = fact

    def accept(self, i, unit, decision=None, fault=None):
        slug = self.slugs[i]
        fact = self.gates(i, unit)
        units = list(self.items[i]["writes"])
        n = units.index(unit)
        prev = self.by_tip[self.head()][slug, units[n-1]]["record"] if n else None
        links = []
        for edge in self.data["inputs"]:
            if (edge["to"], edge["phase"]) != (slug, unit):
                continue
            key = edge["output"]
            proof = self.proofs[key]
            links.append(dict(output=key, mode=edge["mode"], dest=edge.get("dest", proof["path"]), **proof))
        if fault == "missing-link":
            links.pop()
        if fault in ("stale-pin", "forked-pin"):
            alternative = deepcopy(links[0])
            alternative["record"]["revision"] = self.shadow
            if fault == "forked-pin":
                links.append(alternative)
            else:
                links[0] = alternative
        history = dict(project=self.project, slug=slug, unit=unit, plan_sha256=fact["plan_sha256"],
                       base=self.bases[i], predecessor=prev, links=links)
        if fault == "missing-predecessor":
            history["predecessor"] = None
        inputs = self.blob(f"{self.folder(i)}/evidence/{unit}/inputs.json", history)
        if fault == "bad-input-digest":
            inputs["sha256"] = "0" * 64
        outputs = {}
        for key, o in self.outputs.items():
            if (o["from"], o["unit"]) == (slug, unit):
                outputs[key] = self.blob(o["path"], decision if decision is not None else {"fixture": key})
                if fault == "bad-output-digest":
                    outputs[key]["sha256"] = "0" * 64
        body = encoded(dict(inputs=inputs, outputs=outputs))
        record = self.blob(f"{self.folder(i)}/{n+2:03}-{unit}.md", b"dvt-roadmap-record " + body)
        if fault == "prior-revision":
            self.shadow = self.save("record proposed, ordinary decision still outstanding")
            self.blob(f"{self.folder(i)}/notes/close-gate.md", record)
        tip = self.save(f"accept {slug} {unit}")
        pin = dict(record, revision=tip)
        self.by_tip[tip][slug, unit] = dict(fact, record=pin)
        for key, blob in outputs.items():
            self.proofs[key] = dict(ref=self.items[i]["ref"], record=pin, **blob)
        return tip

    def finish(self, i, decision=None, fault=None):
        for unit in self.items[i]["writes"]:
            self.accept(i, unit, decision, fault if unit == "close" else None)

    def early(self, *, fault=None, gate="approved"):
        base = self.project
        for i in range(3):
            self.start(i, base)
            for unit in self.items[i]["writes"]:
                if i == 2 and unit == "close" and fault == "new":
                    self.ready(5, stage="no-spec")
                problem = fault if i == 2 and unit == P1 and fault in ("missing-link", "stale-pin", "forked-pin") else None
                if i == 1 and unit == "close" and fault == "stale-pin":
                    problem = "prior-revision"
                if i == 2 and unit == "close" and fault in ("bad-input-digest", "missing-predecessor"):
                    problem = fault
                decision = {"decision": "failed" if fault == "unqualified" else "qualified"}
                base = self.accept(i, unit, decision if i == 2 else None, problem)
            if i == 1:
                contract = base
                if fault == "forked-pin":
                    self.shadow = self.sibling(base)
        for i in (3, 4):
            self.start(i, contract)
            self.ready(i)
        if fault == "new":
            self.observer["new"] = [self.slugs[5]]
        else:
            self.start(5, contract if fault == "bad-ancestry" else base)
            if fault == "bad-ancestry":
                # Matching bytes alone cannot establish descent.
                git(self.writer, "restore", "--source", base, "--", self.data["outputs"][4]["path"])
            if gate != "review":
                self.ready(5, stage=gate)
        self.observer["live"].update(free=1, active=self.slugs[3:5])


@pytest.fixture
def story(tmp_path, monkeypatch):
    monkeypatch.setenv("HOME", str(tmp_path))
    monkeypatch.setenv("GIT_CONFIG_NOSYSTEM", "1")
    monkeypatch.setenv("GIT_CONFIG_GLOBAL", os.devnull)
    monkeypatch.delenv("GIT_OPTIONAL_LOCKS", raising=False)
    monkeypatch.setattr(sys, "dont_write_bytecode", True)
    def build(*, renamed=False, drafts=False):
        s = Story(tmp_path, renamed)
        if drafts:
            for item in s.items:
                git(s.writer, "branch", item["ref"].removeprefix("refs/heads/"))
        monkeypatch.chdir(s.root)
        return s
    return build


def invoke(s, cap, *args, observer=True, code=0):
    assert ENTRY.is_file(), f"missing production preview entry: {ENTRY.relative_to(ROOT)}"
    main = runpy.run_path(str(ENTRY))["main"]
    status = main([NAME, *args, "--harness", "codex"], observer=s.observer if observer else None)
    out, err = cap.readouterr()
    assert status == code, (out, err)
    assert PRIVATE.encode() not in out + err
    if code:
        assert not out and len(err.splitlines()) == 1 and err.strip()
        return err.decode()
    assert not err
    return out.decode()


def row(out, s, i):
    line, = [line for line in out.splitlines() if line.startswith(s.slugs[i] + " ")]
    _, selection, *fields = line.split()
    return dict(selection=selection, **dict(field.split("=", 1) for field in fields))


@pytest.mark.parametrize("name", ["drafts", "early"])
def test_early_duckdb_preview(story, capsysbinary, name):
    s = story(drafts=name == "drafts")
    if name == "early":
        s.early()
    expected = (NOTES / f"phase-1-answers/{name}.txt").read_bytes()
    for operation in ((), ("preview",)):
        out = checked(s, capsysbinary, *operation)
        assert out.encode() == expected
    with capsysbinary.disabled():
        print(out, end="")


@pytest.mark.parametrize("case", ["selection", "evidence-only", "renamed", "no-plan", "review", "ruling", "no-spec",
                                  "unruled", "no-verifier", "no-spec-decision", "changed-spec", "no-live"])
def test_selection_and_gates(story, capsysbinary, case):
    s = story(renamed=case == "renamed")
    gate = {"no-plan": "review", "review": "review", "ruling": "ruling", "no-spec": "no-spec", "unruled": "unruled"}
    s.early(gate=gate.get(case, "approved"))
    if case == "no-plan":
        (s.writer / s.plan(5)).unlink()
        s.save("missing plan")
    decisions = s.by_tip[s.head()]
    if case == "no-verifier":
        del decisions[s.slugs[5], P1]
    if case == "no-spec-decision":
        decisions[s.slugs[5], P1]["spec_ruling"] = None
    if case == "changed-spec":
        s.blob(s.folder(5) + "/notes/phase-1-spec.md", b"Amended spec\n")
        s.save("the old spec ruling names different bytes")
    if case == "no-live":
        del s.observer["live"]
    selected = 3 if case == "evidence-only" else 5
    out = checked(s, capsysbinary, "--select", s.slugs[selected])
    assert len(out.splitlines()) == 7
    for i in set(range(6)) - {selected}:
        evidence = row(out, s, i)
        assert evidence["selection"] == "evidence" and "eligible" not in evidence["phases"]
    target = row(out, s, 5)
    if case == "evidence-only":
        assert row(out, s, selected)["selection"] == "selected"
        assert target["phases"].split(",")[0] == "evidence"
        return
    assert target["selection"] == "selected"
    assert target["verified"].split(",") == [e["output"] for e in s.data["inputs"]
                                             if e["to"] == s.slugs[5] and e["phase"] == P1]
    if case in ("selection", "renamed"):
        assert target["phases"] == "eligible,wait,wait"
    elif case == "no-live":
        assert "live=unavailable free=?" in out and target["worker"] == "?"
        assert "live" in target["next"] and target["phases"].startswith("wait,")
    else:
        reason = {"review": "plan-review", "ruling": "plan-ruling", "no-spec": "spec",
                  "unruled": "spec-ruling", "no-spec-decision": "spec-ruling"}
        assert "eligible" not in target["phases"] and target["waits"] != "-"
        if case in reason:
            assert "1:" + reason[case] in target["waits"].split(",")
        if case in ("unruled", "no-spec-decision"):
            assert target["next"] == "rule-spec" and target["phases"].startswith("gate,")
        if case == "no-plan":
            assert "plan" in target["waits"]


@pytest.mark.parametrize("left,right,reverse,fault,missing", [
    (None, None, False, None, ("pyrel", "souffle")),
    ("supported", None, False, None, ("souffle",)),
    (None, "refused", True, None, ("pyrel",)),
    ("supported", "refused", False, None, ()),
    ("supported", "refused", True, None, ()),
    ("supported", "supported", True, None, ()),
    ("supported", "blank", False, None, ("souffle",)),
    ("supported", "failed", False, None, ("souffle",)),
    ("supported", "silent", False, None, ("souffle",)),
    ("supported", "refused", False, "bad-output-digest", ("souffle",)),
])
def test_decisions(story, capsysbinary, left, right, reverse, fault, missing):
    s = story()
    s.early()
    s.accept(5, P1)
    s.accept(5, P2)
    s.ready(5, P3)
    s.observer["live"].update(active=[], free=3)
    decisions = [(3, left), (4, right)]
    for i, decision in reversed(decisions) if reverse else decisions:
        if decision is None:
            continue
        git(s.writer, "switch", "-q", s.items[i]["ref"].removeprefix("refs/heads/"))
        value = {} if decision == "silent" else {"decision": decision}
        if decision in ("blank", "refused"):
            value = dict(decision="refused", reason="   " if decision == "blank" else "unsupported operator")
        s.finish(i, value, fault if i == 4 else None)
    out = checked(s, capsysbinary)
    target = row(out, s, 5)
    assert target["phases"] == ("done,done,wait" if missing else "done,done,eligible")
    for key in ("pyrel", "souffle"):
        assert (f"3:need-{key}" in target["waits"].split(",")) == (key in missing)
        assert (key in target["verified"].split(",")) == (key not in missing)
    for e in s.data["inputs"]:
        if "dest" in e:
            assert git(s.writer, "ls-tree", s.items[5]["ref"], "--", e["dest"]) == ""
            assert all(not (root / e["dest"]).exists() for root in (s.root, s.writer))


@pytest.mark.parametrize("case", ["new", "lost", "uncertain", "bad-ancestry", "changed-bytes",
                                  "missing-link", "missing-predecessor", "bad-input-digest", "stale-pin", "forked-pin",
                                  "orphaned-record", "record-digest", "withheld-close", "unqualified", "changed-plan", "moving"])
def test_histories(story, capsysbinary, case):
    s = story()
    s.early(fault=case)
    ref = s.items[2]["ref"]
    if case in ("lost", "uncertain"):
        lost = ref if case == "lost" else s.items[5]["ref"]
        git(s.writer, "switch", "-q", "--detach")
        git(s.writer, "branch", "-D", lost.removeprefix("refs/heads/"))
    if case == "changed-bytes":
        s.blob(s.outputs["contract"]["path"], {"contract": "changed"})
        s.save("consumer changes contract")
    if case == "changed-plan":
        git(s.writer, "switch", "-q", s.items[3]["ref"].removeprefix("refs/heads/"))
        with (s.writer / s.plan(3)).open("a") as stream:
            stream.write("\nAmended scope\n")
        s.save("amend only one plan")
        s.observer["live"].update(active=[], free=3)
    if case in ("orphaned-record", "record-digest", "withheld-close"):
        tip = git(s.writer, "rev-parse", ref)
        decisions = s.by_tip[tip]
        pin = decisions[s.slugs[2], "close"]["record"]
        if case == "record-digest":
            pin["sha256"] = "0" * 64
        elif case == "withheld-close":
            del decisions[s.slugs[2], "close"]
        else:
            pin["revision"] = s.sibling(tip)
    moved = []
    if case == "moving":
        old = git(s.writer, "rev-parse", ref)
        def move(slug, unit, tip):
            if not moved and slug == s.slugs[2] and tip == old:
                git(s.writer, "update-ref", ref, old + "^", old)
                moved.append(old)
            return s.verify(slug, unit, tip)
        s.observer["verify"] = move
    out = (invoke if case == "moving" else checked)(s, capsysbinary)
    target = row(out, s, 5)
    assert row(out, s, 1)["last"] == "close"
    if case == "changed-plan":
        assert target["phases"].startswith("eligible,")
        changed = row(out, s, 3)
        assert "eligible" not in changed["phases"] and "plan" in changed["waits"]
    elif case == "new":
        assert target["verified"] == "contract,duckdb" and "1:spec" in target["waits"].split(",")
    else:
        assert "eligible" not in target["phases"] and target["waits"] != "-"
        if case == "moving":
            assert moved and target["verified"] == "contract"
        elif case != "uncertain":
            unavailable = "contract" if case == "changed-bytes" else "duckdb"
            assert unavailable not in target["verified"].split(",")


def test_forward_ref_move_requires_fresh_live_observation(story, capsysbinary):
    s = story()
    s.early()
    s.observer["live"].update(active=[], free=1)
    ref = s.items[2]["ref"]
    close = git(s.writer, "rev-parse", ref)
    parent = git(s.writer, "rev-parse", close + "^")
    git(s.writer, "update-ref", ref, parent, close)
    moved = []

    def advance(slug, unit, tip):
        if not moved and slug == s.slugs[2] and tip == parent:
            git(s.writer, "update-ref", ref, close, parent)
            moved.append(tip)
        return s.verify(slug, unit, tip)

    s.observer["verify"] = advance
    out = invoke(s, capsysbinary)
    assert moved == [parent] and git(s.writer, "rev-parse", ref) == close
    assert "live=stale free=?" in out and "eligible" not in out
    assert row(out, s, 1)["last"] == "close"
    target = row(out, s, 5)
    assert target["worker"] == "?" and target["phases"] == "wait,wait,wait"
    assert "1:live" in target["waits"].split(",") and target["next"] == "check-live"

    s.observer["verify"] = s.verify
    s.observer["live"] = dict(status="current", free=0, active=[], paths=[])
    assert row(checked(s, capsysbinary), s, 5)["next"] == "wait-capacity"


def reordered_consumer(s):
    # Its starting output is produced at the close. A later producer commit
    # carries a different consumer plan, as does the observing checkout.
    s.start(0, s.project)
    headings = b"### Phase 1\n### Phase 2\n"
    s.blob(s.plan(1), headings + b'dvt-close {"phases":["phase-2","phase-1"]}\n')
    s.ready(1, P2)
    s.finish(0)
    base = s.head()
    s.blob(s.plan(1), headings)
    s.save("amend the consumer draft after the producer close")
    for edge in s.data["inputs"]:
        if edge["to"] == s.slugs[1]:
            edge["phase"] = P2
    return base


@pytest.mark.parametrize("base_kind,existing,wrong_phase", [
    ("ref", False, False), ("output", False, False), ("output", True, False),
    ("output", False, True), ("output", True, True),
])
def test_first_phase_at_starting_base(story, capsysbinary, base_kind, existing, wrong_phase):
    s = story()
    base = reordered_consumer(s)
    if base_kind == "ref":
        git(s.writer, "branch", "starting-point", base)
        s.items[1]["base"] = {"ref": "refs/heads/starting-point"}
    if existing:
        s.start(1, base)
    else:
        s.observer["new"] = [s.slugs[1]]
    if wrong_phase:
        first_input = next(e for e in s.data["inputs"] if e["to"] == s.slugs[1] and e["output"] == "query")
        first_input["phase"] = P1
    (s.root / s.manifest).write_bytes(encoded(s.data))
    commit(s.root, "declare the consumer inputs")
    if wrong_phase:
        assert checked(s, capsysbinary, code=2) == "error invalid-base\n"
    else:
        target = row(checked(s, capsysbinary), s, 1)
        assert target["current"] == P2 and target["phases"] == "eligible,wait"
        assert target["verified"] == "query,cases" and target["waits"] == "1:after-2"


def test_new_topic_waits_without_verified_output_base(story, capsysbinary):
    s = story()
    reordered_consumer(s)
    s.observer["new"] = [s.slugs[1]]
    record = s.by_tip[s.head()][s.slugs[0], "close"]["record"]
    record["sha256"] = "0" * 64
    (s.root / s.manifest).write_bytes(encoded(s.data))
    commit(s.root, "declare phase two starting inputs")
    target = row(checked(s, capsysbinary), s, 1)
    assert target["current"] == P1 and target["verified"] == "-"
    assert target["phases"] == "wait,wait" and "1:topic" in target["waits"].split(",")
    assert "2:need-query" in target["waits"].split(",")


@pytest.mark.parametrize("cycle", [False, True])
def test_new_output_base_order_controls_graph(story, capsysbinary, cycle):
    s = story()
    reordered_consumer(s)
    consumer, downstream = s.slugs[1:3]
    s.observer["new"] = [consumer]
    # Route one dependency through a second milestone and back. Numeric
    # order gives the opposite cycle verdict in both cases.
    send, receive = (P1, P2) if cycle else (P2, P1)
    s.data["outputs"].append({"id": "partial", "from": consumer, "unit": send,
                              "path": s.folder(1) + "/partial.json", "proof": "digest"})
    s.items[2]["base"] = {"output": "partial"}
    edges = [e for e in s.data["inputs"] if e["to"] != downstream]
    edges.append(dict(to=downstream, phase=P1, output="partial", mode="base"))
    edges.append(dict(to=consumer, phase=receive, output="duckdb", mode="base"))
    s.data["inputs"] = edges
    (s.root / s.manifest).write_bytes(encoded(s.data))
    commit(s.root, "connect the reordered phases through DuckDB")
    if cycle:
        assert checked(s, capsysbinary, "--select", s.slugs[0], code=2) == "error cycle\n"
    else:
        target = row(checked(s, capsysbinary), s, 1)
        assert target["current"] == P2 and target["phases"] == "eligible,wait"
        assert "1:need-duckdb" in target["waits"].split(",")


@pytest.mark.parametrize("base_kind", ["ref", "output"])
def test_new_topic_checks_paths_at_its_base(story, capsysbinary, base_kind):
    s = story()
    s.start(0, s.project)
    (s.writer / "scratch").symlink_to("elsewhere")
    s.finish(0)
    if base_kind == "ref":
        git(s.writer, "branch", "starting-point", s.head())
        s.items[1]["base"] = {"ref": "refs/heads/starting-point"}
    s.items[1]["writes"][P1].append("scratch/result")
    s.observer["new"] = [s.slugs[1]]
    (s.root / s.manifest).write_bytes(encoded(s.data))
    commit(s.root, "declare a write through a symlink on the new topic base")
    assert checked(s, capsysbinary, code=2) == "error invalid-path\n"


INVALID = ("ghost cycle collision selection run missing utf8 json duplicate-key boolean extra-field "
           "slug output-id ref edge repeated-selection self scope invalid-ref alias symlink traversal "
           "mode output-scope unit plan-order unselected workflow").split()


@pytest.mark.parametrize("case", INVALID)
def test_invalid_graph(story, capsysbinary, case):
    s = story(drafts=True)
    m, outputs, edges = s.items, s.data["outputs"], s.data["inputs"]
    path = s.root / s.manifest
    args = {"selection": ["--select", "ghost"], "run": ["run"],
            "repeated-selection": ["--select", ",".join([s.slugs[0]] * 2)],
            "unselected": ["--select", s.slugs[0]]}.get(case, [])
    edits = {
        "ghost": (edges[9], "output", "ghost"), "collision": (edges[-1], "dest", edges[-2]["dest"]),
        "alias": (edges[-1], "dest", edges[-2]["dest"].replace("pyrel.json", "PYREL.json")),
        "traversal": (edges[-1], "dest", edges[-1]["dest"].replace("inputs/", "inputs/../inputs/")),
        "boolean": (s.data, "version", True), "extra-field": (outputs[0], "verified", True),
        "slug": (m[1], "slug", m[0]["slug"]), "ref": (m[1], "ref", m[0]["ref"]),
        "output-id": (outputs[1], "id", outputs[0]["id"]), "invalid-ref": (m[0], "ref", "HEAD~1"),
        "output-scope": (outputs[0], "path", "outside.json"), "mode": (edges[-1], "mode", "merge"),
        "unit": (outputs[0], "unit", "phase-99"), "unselected": (edges[-1], "phase", "phase-99"),
    }
    if case in edits:
        obj, key, value = edits[case]
        obj[key] = value
    elif case == "cycle":
        outputs.append({"id": "registry", "from": s.slugs[5], "unit": P3, "path": "registry.json", "proof": "digest"})
        edges.append(dict(to=s.slugs[0], phase=P1, output="registry", mode="base"))
    elif case == "edge":
        edges.append(edges[0])
    elif case == "self":
        edges.append(dict(to=s.slugs[0], phase=P1, output="query", mode="base"))
    elif case == "scope":
        del m[0]["writes"]["close"]
    elif case == "symlink":
        (s.root / "exports").symlink_to(s.planning, target_is_directory=True)
    elif case == "plan-order":
        git(s.writer, "switch", "-q", m[0]["ref"].removeprefix("refs/heads/"))
        plan = s.writer / s.plan(0)
        plan.write_text(plan.read_text().replace("Phase 1 · Example 1", "Phase 7 · Unexpected"))
        s.save("plan order disagrees with declared units")
    elif case == "workflow":
        write(s.root, ".devtools.toml", '[[sync]]\nsource="skills/phase/process-phase"\n')
    malformed = {"utf8": b"\xff", "json": b"{", "duplicate-key": RAW.replace(b'"version":', b'"version":1,"version":')}
    if case == "missing":
        path.unlink()
    else:
        path.write_bytes(malformed.get(case, encoded(s.data)))
    commit(s.root, f"request {case}")
    if case == "missing":
        path.write_bytes(RAW)  # A worktree file cannot supply the missing HEAD blob.
    err = checked(s, capsysbinary, *args, code=2)
    stories = ["ghost", "cycle", "collision", "selection", "run"]
    if case in stories:
        answers = (NOTES / "phase-1-answers/README.md").read_text().split("~~~text\n")[1].split("~~~")[0]
        assert err == answers.splitlines(keepends=True)[stories.index(case)]

@pytest.mark.parametrize("case", ["current", "missing", "unavailable", "stale", "conflict", "active",
                                  "capacity", "path", "pending-close"])
def test_observations(story, capsysbinary, case):
    s = story(drafts=case == "pending-close")
    live = s.observer["live"]
    if case == "pending-close":
        s.start(0, s.project)
        for unit in list(s.items[0]["writes"])[:-1]:
            s.accept(0, unit)
    else:
        s.early()
    scope = s.items[5]["writes"][P1][0]
    if case in ("stale", "unavailable"):
        live["status"] = case
    elif case == "conflict":
        live["active"].append(s.slugs[3])  # Contradictory ownership of one milestone.
    elif case == "active":
        live["active"].append(s.slugs[5])
        live["free"] = 0
    elif case == "capacity":
        live["free"] = 0
    elif case == "path":
        live["paths"] = [scope + "notes/busy.md"]
    write(s.root.parent, ".devtools-grants/ledger.json", PRIVATE)
    out = checked(s, capsysbinary, observer=case != "missing")
    assert "authority=unchecked" in out
    target = row(out, s, 5)
    if case == "current":
        assert target["next"] == "check-authority"
    elif case == "pending-close":
        producer = row(out, s, 0)
        assert producer["current"] == "close" and producer["last"] == "phase-4"
        assert producer["phases"] == "done,done,done,done"
    elif case == "active":
        assert target["worker"] == "active" and target["phases"] == "active,wait,wait"
        assert target["next"] == "observe"
    else:
        assert "eligible" not in target["phases"] and target["waits"] != "-"
        if case in ("missing", "stale", "unavailable"):
            status = "unavailable" if case == "missing" else case
            assert f"live={status} free=?" in out and target["worker"] == "?"
        if case == "path":
            assert scope.rstrip("/") in target["waits"] and target["next"] == "wait-path"
        if case == "capacity":
            assert re.search("capacity|slot", target["waits"])


@pytest.mark.parametrize("path", ["./{scope}notes/busy.md", ".", "/", "a//b", "a/../b", ""])
def test_malformed_current_path_invalidates_live_observation(story, capsysbinary, path):
    s = story()
    s.start(0, s.project)
    s.ready(0)
    scope = s.items[0]["writes"][P1][0]
    s.observer["live"]["paths"] = [path.format(scope=scope)]
    out = checked(s, capsysbinary)
    assert "live=unavailable free=?" in out
    target = row(out, s, 0)
    assert target["worker"] == "?" and target["next"] == "check-live"
    assert "1:live" in target["waits"].split(",") and "eligible" not in target["phases"]


@pytest.mark.parametrize("side", ["dvtp", "dvtm"])
@pytest.mark.parametrize("fault", [None, "no-marker", "missing-inputs", "native-citation"])
def test_installed_native_completion(tmp_path, monkeypatch, capsysbinary, side, fault):
    from test_tools import ProgressProject, commit as commit_progress

    p = ProgressProject(tmp_path, side, "milestone")
    notes = p.prepare()
    p.legacy_start()
    record = p.finish(notes)
    plan = notes / "reader-plan.md"
    result = record.parent / "evidence/phase-1/git.txt"
    output_path = result.relative_to(p.root).as_posix()
    history = result.with_name("inputs.json")
    history.write_bytes(encoded(dict(project=p.project, slug="reader", unit=P1, plan_sha256=digest(plan.read_bytes()),
                                     base=p.project, predecessor=None, links=[])))
    body = dict(inputs=dict(path=history.relative_to(p.root).as_posix(), sha256=digest(history.read_bytes())),
                outputs={"result": dict(path=output_path, sha256=digest(result.read_bytes()))})
    if fault != "no-marker":
        with record.open("ab") as stream:
            stream.write(b"\ndvt-roadmap-record " + encoded(body))
    if fault == "missing-inputs":
        uncommitted = history.read_bytes()
        history.unlink()
    if fault == "native-citation":
        result.write_text("different from the recorded gate output\n")
        body["outputs"]["result"]["sha256"] = digest(result.read_bytes())
        # The roadmap proof by itself now agrees with the changed bytes.
        prefix, _, _ = record.read_bytes().rpartition(b"dvt-roadmap-record ")
        record.write_bytes(prefix + b"dvt-roadmap-record " + encoded(body))
    commit_progress(p.root)
    if fault == "missing-inputs":
        history.write_bytes(uncommitted)

    git(p.root, "branch", "topic/consumer")
    observing = tmp_path / "observer"
    git(p.root, "worktree", "add", "-qb", "observation", observing, "main")
    units = [{"slug": "reader", "ref": "refs/heads/topic/work", "base": {"ref": "refs/heads/main"},
              "writes": {P1: [output_path], P2: ["src/reader.py"], "close": ["report/"]}},
             {"slug": "consumer", "ref": "refs/heads/topic/consumer", "base": {"output": "result"},
              "writes": {P1: ["consumer/"], "close": ["consumer/"]}}]
    manifest = dict(version=1, milestones=units,
                    outputs=[dict(id="result", **{"from": "reader"}, unit=P1, path=output_path, proof="digest")],
                    inputs=[dict(to="consumer", phase=P1, output="result", mode="base")])
    write(observing, "my plans/roadmaps/example.json", json.dumps(manifest))
    commit_progress(observing)
    monkeypatch.chdir(observing)

    def ordinary(slug, unit, tip):
        assert (slug, unit) != ("reader", P1), "native approval requires installed verification"
        return None

    before = feature_snapshot(tmp_path)
    entry = p.plugin / "skills/process-roadmap/scripts/roadmap.py"
    main = runpy.run_path(str(entry))["main"]
    assert main(["example", "--harness", "codex"], observer={"verify": ordinary}) == 0
    out, err = capsysbinary.readouterr()
    assert not err
    _, producer, consumer = out.decode().splitlines()
    if fault:
        assert "current=phase-1 last=-" in producer and "1:record" in producer
        assert "verified=-" in consumer and "1:need-result" in consumer
    else:
        assert "current=phase-2 last=phase-1" in producer and "phases=done,wait" in producer
        assert "verified=result" in consumer
    assert feature_snapshot(tmp_path) == before


@pytest.mark.parametrize("missing", [True, False])
def test_ready_topic_needs_starting_ref(story, capsysbinary, missing):
    s = story()
    s.start(0, s.project)
    s.ready(0)
    if missing:
        git(s.writer, "branch", "-D", "main")
    else:
        git(s.writer, "switch", "-q", "main")
        s.blob("different-base", b"starting ref moved after the topic forked\n")
        s.save("advance the declared starting ref")
    target = row(checked(s, capsysbinary), s, 0)
    assert target["phases"].startswith("wait,") and target["next"] == "reconcile-base"
    assert "1:base" in target["waits"].split(",")


def test_recorded_artifact_needs_committed_copy(story, capsysbinary):
    s = story()
    s.early()
    for i in (3, 4):
        git(s.writer, "switch", "-q", s.items[i]["ref"].removeprefix("refs/heads/"))
        s.finish(i, {"decision": "supported"})
    git(s.writer, "switch", "-q", s.items[5]["ref"].removeprefix("refs/heads/"))
    for unit in (P1, P2, P3):
        s.accept(5, unit)
    target = row(checked(s, capsysbinary), s, 5)
    assert target["last"] == P2 and "3:record" in target["waits"].split(",")


# A snapshot alone misses attempted operations and writes subsequently undone.
# The audit hook is dormant outside the bounded entry call. Git children are
# restricted to local inspection. Keep attempted effects even if main handles an error.
GUARD = None
GIT = {Path(exe).resolve() for exe in (shutil.which("git"), shutil.which("git", path=os.defpath)) if exe}
READ_GIT = {"rev-parse", "rev-list", "cat-file", "ls-tree", "log", "show", "merge-base",
            "for-each-ref", "show-ref", "check-ref-format", "ls-files", "diff-tree",
            "diff", "status", "symbolic-ref", "branch", "worktree", "config", "check-attr"}


def audit(event, args):
    if GUARD is None:
        return
    project, attempted = GUARD
    if event == "open":
        forbidden = args[0] != os.devnull and args[2] & (os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_TRUNC)
    elif event == "subprocess.Popen":
        exe, argv, _, _ = args
        words = list(map(os.fsdecode, argv[1:]))
        while words and words[0] in ("-C", "-c", "--no-replace-objects", "--no-optional-locks",
                                      "--no-pager", "--literal-pathspecs"):
            del words[:2 if words[0] in ("-C", "-c") else 1]
        forbidden = (Path(shutil.which(os.fsdecode(exe)) or "/missing").resolve() not in GIT
                     or not words or words[0] not in READ_GIT
                     or words[0] == "config" and not {"--get", "--list", "--get-all"} & set(words)
                     or words[0] == "branch" and words[1:] != ["--show-current"]
                     or words[0] == "worktree" and words[1:2] != ["list"]
                     or words[0] == "symbolic-ref" and len([w for w in words[1:] if not w.startswith("-")]) != 1
                     or any(w.startswith("--output") or w in ("--filters", "--textconv", "--ext-diff") for w in words))
    elif event == "exec":
        filename = args[0].co_filename
        forbidden = not filename.startswith("<") and Path(filename).absolute().is_relative_to(project)
    else:
        forbidden = event.startswith(("socket.", "os.exec", "os.spawn", "os.posix_spawn")) or event in {
            "os.system", "os.fork", "os.remove", "os.rename", "os.rmdir", "os.mkdir", "os.chmod",
            "os.link", "os.symlink", "os.truncate", "os.utime", "fcntl.flock", "fcntl.lockf"}
    if forbidden:
        attempted.append(event)
        raise AssertionError(f"preview attempted {event}")


def checked(s, cap, *args, **kwargs):
    global GUARD
    if not getattr(audit, "installed", False):
        sys.addaudithook(audit)
        audit.installed = True
    before = feature_snapshot(s.root.parent)
    attempted = []
    GUARD = (s.root.parent, attempted)
    try:
        return invoke(s, cap, *args, **kwargs)
    finally:
        GUARD = None
        assert not attempted
        assert feature_snapshot(s.root.parent) == before


@pytest.mark.parametrize("invalid", [False, True])
def test_no_effects(story, capsysbinary, invalid):
    s = story()
    s.early()
    for root, path in [(s.root, "untracked"), (s.root, "ignored/private"), (s.writer, "ignored/private"),
                       (s.root.parent, ".devtools-grants/ledger.json"), (s.root.parent, "host-calls")]:
        write(root, path, PRIVATE)
    monitor = write(s.root, "monitor", '#!/bin/sh\necho invoked >> "$HOME/host-calls"\n')
    monitor.chmod(0o755)
    git(s.root, "config", "core.fsmonitor", str(monitor))
    write(s.root, "observer.py", "raise RuntimeError('project code executed')\n")
    git(s.root, "-c", "core.fsmonitor=false", "add", "observer.py")
    write(s.root, s.manifest, "uncommitted decoy")
    args = ["run"] if invalid else []
    out = checked(s, capsysbinary, *args, code=2 if invalid else 0)
    assert (s.root.parent / "host-calls").read_text() == PRIVATE
    if invalid:
        assert out == "error unsupported-operation run\n"
    else:
        assert out.encode() == (NOTES / "phase-1-answers/early.txt").read_bytes()


@pytest.fixture
def dispatch_api():
    return SimpleNamespace(**runpy.run_path(str(ENTRY.with_name("dispatch.py"))))


@pytest.fixture
def nonfinal_dispatch(story, dispatch_api, monkeypatch, request):
    from test_process_roadmap_dispatch import Host, seed

    s = story()
    # Publish both contract outputs before the producer's second phase.
    for output in s.data["outputs"]:
        if output["from"] == s.slugs[1]:
            output["unit"] = P1
    s.items[1]["writes"][P1].append("exports/comparison/")
    seed(s, finished=(0,), prefixes={1: [P1]})
    slug = s.slugs[2]
    host = Host(s, (2,), 1)
    monkeypatch.setattr(host, "launch", lambda ticket: ticket)
    ctx = dispatch_api.Context(s.root, NAME, "codex", [slug], 1, host)
    request.addfinalizer(ctx.db.close)

    def admit(ev):
        return dispatch_api.admit((ctx, ev), slug, P1, host=host).handle

    def enter(ticket):
        worker = dispatch_api.Worker(ticket, host)
        request.addfinalizer(worker.ctx.db.close)
        return worker

    def switch(index):
        git(s.writer, "switch", "-q", s.items[index]["ref"].removeprefix("refs/heads/"))

    def progress(label):
        switch(1)
        s.blob("producer-note", label.encode())
        return s.save(label)

    return SimpleNamespace(s=s, ctx=ctx, host=host, slug=slug, admit=admit, enter=enter,
                           switch=switch, progress=progress)


def test_dispatch_r1_nonfinal_progress_through_accept(nonfinal_dispatch, monkeypatch):
    case = nonfinal_dispatch
    s = case.s
    ev = case.ctx.observe()
    case.switch(1)
    s.accept(1, P2)
    reserve = case.host.reserve

    def advance_at_reserve(ticket):
        case.progress("during slot reservation")
        return reserve(ticket)

    monkeypatch.setattr(case.host, "reserve", advance_at_reserve)
    ticket = case.admit(ev)
    case.progress("after launch")
    worker = case.enter(ticket)
    case.progress("during consumer phase")
    assert worker.current() == ticket["tip"]

    with monkeypatch.context() as edits:
        edits.setattr(s, "writer", Path(ticket["checkout"]))
        revision = s.accept(2, P1)
    current = worker.current

    def advance_after_current(**kwargs):
        tip = current(**kwargs)
        monkeypatch.setattr(worker, "current", current)
        case.progress("before receipt replay")
        return tip

    monkeypatch.setattr(worker, "current", advance_after_current)
    receipt = worker.accept()
    assert receipt["revision"] == revision
    owner, = json.loads(case.host.book.read_bytes())["owners"].values()
    assert owner["receipt"] == receipt


@pytest.mark.parametrize("change", ["blob", "record", "plan", "revoked", "rewrite", "transitive",
                                    "during-replay", "consumer", "coordinator", "starting-ref"])
def test_dispatch_r1_changed_sources_hold(nonfinal_dispatch, dispatch_api, monkeypatch, change):
    case = nonfinal_dispatch
    s = case.s
    original = case.progress("first successor of published contract")
    ticket = case.admit(case.ctx.observe())
    worker = case.enter(ticket)
    source = s.proofs["contract"]
    if change == "rewrite":
        # Both tips descend from the accepted record and carry its exact bytes.
        git(s.writer, "reset", "--hard", source["record"]["revision"])
        case.progress("different successor of published contract")
    elif change in ("blob", "record", "plan", "transitive"):
        path = {"blob": source["path"], "record": source["record"]["path"],
                "plan": s.plan(1), "transitive": s.proofs["query"]["path"]}[change]
        case.switch(0 if change == "transitive" else 1)
        s.blob(path, b"replaced\n")
        s.save("change a direct or transitive proof")
    elif change in ("revoked", "during-replay"):
        new = case.progress("request a fresh verification")
        if change == "revoked":
            s.by_tip[new][s.slugs[1], P1]["record"] = None
        else:
            verify = case.host.verify

            def move_during_verify(slug, unit, tip):
                if (slug, unit, tip) == (s.slugs[1], P1, new):
                    git(s.writer, "update-ref", source["ref"], original, new)
                return verify(slug, unit, tip)

            monkeypatch.setattr(case.host, "verify", move_during_verify)
    else:
        ref = {"consumer": ticket["ref"], "coordinator": "HEAD",
               "starting-ref": s.items[0]["base"]["ref"]}[change]
        git(s.root, "update-ref", ref, original)
    with pytest.raises(dispatch_api.Held):
        worker.current()
    owner, = json.loads(case.host.book.read_bytes())["owners"].values()
    assert not owner.get("receipt")


@pytest.mark.parametrize("opening,ambiguous", [
    (b"```code``` note", False), (b"   ````code`span", False),
    (b"```markdown", True), (b"   ~~~info`text", True),
])
def test_dispatch_r1_fence_info(dispatch_api, opening, ambiguous):
    assert dispatch_api.fenced_order(opening + b"\n### Phase 1 - Build\n") is ambiguous


@pytest.mark.parametrize("reason,action", [
    ("need refresh-cache", "verify-inputs"), ("path src/refresh.py", "wait-release"),
    ("path src/need a.py", "wait-release"), ("refresh src/need a.py", "refresh-checkout"),
    ("account capacity", "wait-release"), ("milestone authority", "check-authority"),
])
def test_dispatch_r1_report_action(dispatch_api, monkeypatch, reason, action):
    slug = "refresh-capacity"
    ctx = SimpleNamespace(selected=[slug], grant={"workers": 1},
                          host=SimpleNamespace(binding=lambda _: None),
                          observe=lambda: SimpleNamespace(orders={slug: [P1]}, links={}, records={}),
                          locked=lambda: nullcontext({"owners": {}}))

    def blocked(*args, **kwargs):
        raise dispatch_api.Wait(reason)

    monkeypatch.setitem(dispatch_api.coordinate.__globals__, "admit", blocked)
    assert dispatch_api.coordinate(ctx) == (
        0, f"{slug} {P1} wait {reason} verified=- next={action}\n")


# The cases use the Story fixture above. Import once here for the G2 node IDs.
from test_process_roadmap_dispatch import (
    early_duckdb as test_dispatch_early_duckdb,
    contention as test_dispatch_contention,
    successor as test_dispatch_successor,
    inputs as test_dispatch_inputs,
    authority as test_dispatch_authority,
)
