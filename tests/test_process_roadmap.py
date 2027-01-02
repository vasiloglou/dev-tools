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
import subprocess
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
        git(self.writer, "config", "maintenance.auto", "false")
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


@pytest.mark.parametrize("side", ["dvtm"])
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


# The cases use the Story fixture above. Import once here for the G2 node IDs.
from test_process_roadmap_dispatch import (
    early_duckdb as test_dispatch_early_duckdb,
    contention as test_dispatch_contention,
    successor as test_dispatch_successor,
    inputs as test_dispatch_inputs,
    authority as test_dispatch_authority,
)


@pytest.mark.parametrize("deny", [None, "controller", "qualification"])
def test_dispatch_qualification_reuse(story, deny):
    from test_process_roadmap_dispatch import Host, seed

    s = seed(story(), finished=(0, 1, 2, 3, 4))
    h = Host(s, (5,), 1)
    slug = s.slugs[5]
    h.faults[slug, "automatic"] = True
    if deny:
        h.denied.add((slug, deny))
    code, report = h.invoke()
    assert not h.errors
    if deny:
        assert code == 0 and deny in report.lower() and not h.seen("effect", slug)
        assert not h.account.active and set(h.answers.values()) == {"wait"}
        assert all(r["status"] == "refused" for r in h.usage(slug))
    else:
        assert code == 0, (report, h.trace[-12:])
        rows = h.usage(slug)
        assert [r["status"] for r in rows].count("qualified") == 1
        assert sum(r["status"] == "completed" for r in rows) >= 2


# G3 ordinary workflow API. Keep the original marker exactly {inputs, outputs}.
# A new numbered record may add exactly one member:
#   supersedes = {"record": old_record_pin, "check": blob_pin, "ruling": blob_pin}
# record_pin = {revision, path, sha256}; blob_pin = {path, sha256}.
# The fresh check binds the old pin, current plan, inputs and outputs; the fresh
# ruling cites that check. Both belong to the same unit. The ordinary host's
# verify(slug, unit, tip) must also return fact["supersedes"] equal to this
# object alongside the exact new record pin, at the record revision and live
# tip. For an already closed milestone require fact["followup"] is True, the
# owner's explicit follow-up authority. These fields never grant native authority.
from test_process_roadmap_dispatch import Host as RefreshHostBase, seed as refresh_seed
from test_process_roadmap_dispatch import checked_result as refresh_result, committed as refresh_bytes
from test_process_roadmap_dispatch import checkout as refresh_checkout, patch_grant as refresh_grant


def refresh_topic(s, i):
    git(s.writer, "switch", "-q", s.items[i]["ref"].removeprefix("refs/heads/"))


def refresh_body(s, pin):
    raw = refresh_bytes(s.root, pin["revision"], pin["path"])
    assert digest(raw) == pin["sha256"]
    line, = [line for line in raw.splitlines() if line.startswith(b"dvt-roadmap-record ")]
    return json.loads(line.removeprefix(b"dvt-roadmap-record "))


def refresh_integrate(s, i, revision):
    refresh_topic(s, i)
    before = s.head()
    git(s.writer, "-c", "user.name=Owner", "-c", "user.email=o@example.invalid",
        "merge", "--no-ff", "-qm", "owner integrates verified revision", revision)
    s.by_tip[s.head()] = deepcopy(s.by_tip[before])


def refresh_successor(s, i, unit, number, *, changes=None, base=None, parent=None, alter=None):
    # The caller selects the topic. Never rewrite a committed record or its
    # inputs manifest when constructing a valid successor.
    slug = s.slugs[i]
    fact = deepcopy(s.by_tip[s.head()][slug, unit])
    old = parent or fact["record"]
    body = refresh_body(s, old)
    history = json.loads(refresh_bytes(s.root, old["revision"], body["inputs"]["path"]))
    history["base"] = base or history["base"]
    for link in history["links"]:
        link.update(s.proofs[link["output"]])
    if history["predecessor"]:
        order = list(s.items[i]["writes"])
        history["predecessor"] = s.by_tip[s.head()][slug, order[order.index(unit)-1]]["record"]
    directory = f"{s.folder(i)}/evidence/{unit}/refresh-{number}"
    body["inputs"] = s.blob(directory + "/inputs.json", history)
    for name, content in (changes or {}).items():
        body["outputs"][name] = s.blob(s.outputs[name]["path"], content)
    evidence = dict(project=s.project, slug=slug, unit=unit, prior=old,
                    plan_sha256=fact["plan_sha256"], inputs=body["inputs"], outputs=body["outputs"])
    check = s.blob(directory + "/check.json", evidence)
    ruling = s.blob(directory + "/ruling.json", dict(check=check, decision="approved"))
    body["supersedes"] = dict(record=deepcopy(old), check=check, ruling=ruling)
    fact["supersedes"] = deepcopy(body["supersedes"])
    if s.by_tip[s.head()].get((slug, "close"), {}).get("record"):
        fact["followup"] = True
    if alter:
        alter(body, fact)
    path = f"{s.folder(i)}/{number:03}-{unit}.md"
    pin = s.blob(path, b"dvt-roadmap-record " + encoded(body))
    tip = s.save(f"ordinary follow-up {number} for {slug} {unit}")
    pin["revision"] = tip
    fact["record"] = pin
    s.by_tip[tip][slug, unit] = fact
    for key, blob in body["outputs"].items():
        s.proofs[key] = dict(ref=s.items[i]["ref"], record=pin, **blob)
    return pin


def refresh_install(s, provider):
    install = runpy.run_path(str(ROOT / "devtools/plugin_parity.py"))["install"]
    plugin = install(s.root.parent, provider)
    return plugin / "skills/process-roadmap/scripts/roadmap.py"


def refresh_evidence(s, entry=ENTRY):
    # Reopen the same evidence reader as admission, with an empty object cache.
    api = SimpleNamespace(**runpy.run_path(str(entry.with_name("dispatch.py"))))
    planning, plugin = api.road.delivery(s.root, "codex")
    db = api.Database(s.root)
    try:
        db.resolve("HEAD")
        manifest = api.road.decode(db.blob(db.tips["HEAD"], s.manifest), selected=None)
        ev = api.RunEvidence(db, manifest, planning, s.observer, plugin)
        ev.evaluate(manifest)
        return ev
    finally:
        db.close()


@pytest.mark.parametrize("provider", ["dvtm"])
def test_refresh_unique_successor_replays_history(story, provider):
    s = refresh_seed(story(), provider=provider)
    entry = refresh_install(s, provider)
    refresh_topic(s, 1)
    key = s.slugs[1], "close"
    a = deepcopy(s.proofs["contract"])
    assert refresh_evidence(s, entry).proofs["contract"] == a
    s.blob(a["path"], {"generation": "B"})
    s.save("publish bytes without a ruling or successor record")
    assert "contract" not in refresh_evidence(s, entry).proofs
    b = refresh_successor(s, 1, "close", 5, changes={"contract": {"generation": "B"}})
    s.blob("notes-unrelated.txt", b"ordinary forward progress\n")
    forward = s.save("unrelated producer commit")
    ev = refresh_evidence(s, entry)
    assert ev.records[key] == b and ev.proofs["contract"] == s.proofs["contract"]
    assert b["revision"] != forward
    assert refresh_body(s, b)["supersedes"]["record"] == a["record"]
    assert digest(refresh_bytes(s.root, a["record"]["revision"], a["path"])) == a["sha256"]
    c = refresh_successor(s, 1, "close", 6, changes={"contract": {"generation": "C"}})
    assert refresh_evidence(s, entry).records[key] == c
    assert refresh_body(s, c)["supersedes"]["record"] == b
    s.blob("notes-unrelated.txt", b"host rechecks the follow-up\n")
    tip = s.save("resample the ordinary decision")
    live = s.by_tip[tip][key]
    permitted = live.pop("supersedes")
    assert key not in refresh_evidence(s, entry).records
    live["supersedes"] = permitted
    assert refresh_evidence(s, entry).records[key] == c


@pytest.mark.parametrize("fault", [
    "no-parent", "wrong-parent", "off-topic-parent", "unverified-parent", "changed-old-record",
    "changed-old-inputs", "wrong-authority", "missing-authority",
    "missing-check", "missing-ruling", "wrong-check-digest", "wrong-ruling-digest",
    "no-followup", "stale-check", "stale-ruling", "fork", "gap",
])
def test_refresh_rejects_unsupported_successor(story, fault):
    s = refresh_seed(story())
    refresh_topic(s, 1)
    slug, unit = s.slugs[1], "close"
    a = deepcopy(s.proofs["contract"]["record"])
    first = refresh_body(s, a)
    # Every case starts from an ordinary, actually accepted proof.
    assert refresh_evidence(s).records[slug, unit] == a
    prior = a
    if fault in ("fork", "stale-check", "stale-ruling"):
        prior = refresh_successor(s, 1, unit, 5, changes={"contract": b"B\n"})
        assert refresh_evidence(s).records[slug, unit] == prior
    if fault == "off-topic-parent":
        sibling = s.sibling(a["revision"])
        refresh_topic(s, 1)
    if fault == "unverified-parent":
        s.blob("forward-note.txt", b"unchanged current ruling\n")
        s.save("retain current ruling while withdrawing historical decision")
        s.by_tip[a["revision"]][slug, unit]["ruling"] = None
    if fault in ("changed-old-record", "changed-old-inputs"):
        path = {"changed-old-record": a["path"], "changed-old-inputs": first["inputs"]["path"]}[fault]
        with (s.writer / path).open("ab") as stream:
            stream.write(b"\nchanged since original ruling\n")

    def alter(body, fact):
        authority = body["supersedes"]
        if fault == "no-parent":
            del body["supersedes"]
            del fact["supersedes"]
            return
        if fault == "gap":
            authority["record"]["path"] = f"{s.folder(1)}/999-close.md"
        if fault == "wrong-parent":
            authority["record"] = deepcopy(first_predecessor)
        if fault == "off-topic-parent":
            authority["record"]["revision"] = sibling
        if fault.startswith("missing-") and fault != "missing-authority":
            del authority[fault.removeprefix("missing-")]
        if fault in ("wrong-check-digest", "wrong-ruling-digest"):
            authority[fault.split("-")[1]]["sha256"] = "0" * 64
        if fault in ("stale-check", "stale-ruling"):
            member = fault.removeprefix("stale-")
            authority[member] = refresh_body(s, prior)["supersedes"][member]
        fact["supersedes"] = deepcopy(authority)
        if fault == "wrong-authority":
            fact["supersedes"]["check"] = deepcopy(fact["review"])
        if fault == "missing-authority":
            del fact["supersedes"]
        if fault == "no-followup":
            fact["followup"] = False

    first_predecessor = s.by_tip[a["revision"]][slug, P2]["record"]
    # A proof fork can exist even on linear Git history. Keep both independent
    # historical decisions intact while the two children name exactly A.
    candidate = refresh_successor(s, 1, unit, 6 if prior != a else 5, changes={"contract": b"C\n"},
                                  parent=a if fault == "fork" else None, alter=alter)
    if fault == "fork":
        for child in (prior, candidate):
            assert refresh_body(s, child)["supersedes"]["record"] == a
            assert s.verify(slug, unit, child["revision"])["record"] == child
    ev = refresh_evidence(s)
    assert (slug, unit) not in ev.records and "contract" not in ev.proofs, (fault, candidate)
    assert ev.records[s.slugs[0], "close"] == s.proofs["query"]["record"]
    assert ev.reasons[slug, unit]


def refresh_consumers(s, prefixes):
    # Make 28's qualified P1 observable while its P2 is in flight. 31 has
    # only the transitive path to the contract. 30 is genuinely independent.
    s.outputs["duckdb"]["unit"] = P1
    s.items[2]["writes"][P1].append(s.outputs["duckdb"]["path"])
    s.items[4]["base"] = dict(ref="refs/heads/main")
    s.data["inputs"] = [e for e in s.data["inputs"]
                        if e["to"] != s.slugs[4] and (e["to"], e["output"]) != (s.slugs[5], "contract")]
    pyrel = s.slugs[3]
    dest = s.folder(3) + "/evidence/phase-1/inputs/contract.json"
    s.items[3]["base"] = {"ref": "refs/heads/main"}
    s.data["inputs"] = [e for e in s.data["inputs"] if (e["to"], e["output"]) != (pyrel, "corpus")]
    edge, = [e for e in s.data["inputs"] if e["to"] == pyrel]
    edge.update(mode="artifact", dest=dest)
    refresh_seed(s, prefixes=prefixes)
    refresh_topic(s, 3)
    a = s.proofs["contract"]
    s.blob(dest, refresh_bytes(s.root, a["record"]["revision"], a["path"]))
    receipt = s.accept(3, P1)
    git(s.writer, "switch", "-q", "--detach")
    return s, dest, receipt


class RefreshHost(RefreshHostBase):
    # Optional ordinary coordinator callback: host.steer(attempt, text) -> bool.
    # Text names the relative artifact, the consumed and current full record
    # revisions, the consuming phase whose comparison changed and the remedy:
    # refresh the base or the named copy destination and rerun. True only
    # acknowledges delivery. False or OSError means missed delivery.
    def steer(self, attempt, message):
        slug = self.tickets[attempt]["slug"]
        assert isinstance(message, str)
        self.log("steer", slug, self.tickets[attempt]["unit"], message)
        if slug == self.s.slugs[2]:
            raise OSError("ordinary message missed")
        self.mail.append((attempt, message))
        return True

    def wait(self, handles):
        if getattr(self, "handled_hint", None) is not None:
            self.log("after-hint", "", None, self.handled_hint)
            self.handled_hint = None
        event = super().wait(handles)
        if event is self.hint:
            self.handled_hint = event["attempt"]
        return event

    def observe_hint(self, slug):
        attempt = self.seen("launch", slug)[0][-1]
        prior = len(self.seen("after-hint"))
        self.hint = dict(kind="receipt", attempt=attempt)
        self.events.put(self.hint)
        self.until(lambda: len(self.seen("after-hint")) > prior)

    def operation(self, ticket, op, *args):
        result = super().operation(ticket, op, *args)
        if op == "stage" and args[0] == "complete":
            # The normal host has committed and attested the record. The child
            # is still inside host.stage and has not yet accepted its receipt.
            self.barrier("after-attestation", ticket["slug"], args[1])
        return result


def test_refresh_installed_workers_steering_and_receipt_race(story):
    s, dest, _ = refresh_consumers(story(), {2: [P1], 4: [P1, P2]})
    entry = refresh_install(s, "dvtm")
    duck, pyrel, independent, descendant = s.slugs[2:]
    h = RefreshHost(s, (2, 3, 4, 5), 3, entry=entry)
    h.hint, h.mail = None, []
    barriers = [("before-gates", duck, P2), ("after-attestation", pyrel, P2),
                ("before-close-review", independent, "close")]
    h.paused.update(barriers)
    a = deepcopy(s.proofs["contract"])
    with h.running() as run:
        h.until(lambda: all(h.seen(*barrier) for barrier in barriers))
        attempts = {slug: h.seen("launch", slug)[0][-1] for slug in (duck, pyrel)}
        for attempt in attempts.values():
            assert h.handles[attempt].poll() is None
            contract, = [p for p in h.tickets[attempt]["sources"] if p["output"] == "contract"]
            assert contract["record"] == a["record"]
        assert h.seen("receipt", pyrel, P2) and not h.seen("launch", descendant)
        # Prepare off-ref and expose a commit only when its verifier decision
        # is available. The first advance changes no proof.
        git(s.writer, "switch", "-q", "--detach", a["record"]["revision"])
        s.blob("ordinary-progress.txt", b"irrelevant producer progress\n")
        last_tip = s.save("advance the topic without changing any proof")
        git(s.root, "update-ref", a["ref"], last_tip, a["record"]["revision"])
        h.observe_hint(pyrel)
        assert not h.seen("steer") and not h.seen("finished")
        revisions = []
        for number, value in ((5, "B"), (6, "C")):
            pin = refresh_successor(s, 1, "close", number, changes={"contract": {"generation": value}})
            git(s.root, "update-ref", a["ref"], pin["revision"], last_tip)
            last_tip = pin["revision"]
            revisions.append(last_tip)
            h.observe_hint(pyrel)
        for slug in attempts:
            for revision in revisions:
                messages = [e[-1].lower() for e in h.seen("steer", slug)
                            if a["path"] in e[-1] and revision in e[-1] and a["record"]["revision"] in e[-1]]
                target = "base" if slug == duck else dest
                assert any(P1 in m and "compar" in m and target in m and "rerun" in m for m in messages), (
                    slug, revision, h.seen("steer", slug))
        assert not h.seen("steer", independent) and not h.seen("steer", descendant)
        # The receiving host delivers its newest message first, then an old
        # one twice. Wake the actual coordinator on each advisory receipt.
        oldest, newest = [next(item for item in h.mail if rev in item[1] and a["path"] in item[1])
                          for rev in revisions]
        for attempt, message in (newest, oldest, oldest):
            assert attempt == attempts[pyrel]
            h.log("delivered", pyrel, P2, message)
            h.observe_hint(pyrel)
            owners = json.loads(h.book.read_bytes())["owners"].values()
            assert {o["attempt"] for o in owners if o["slug"] in attempts and not o.get("receipt")} == set(
                attempts.values())
            assert not h.seen("launch", descendant)
        ev = refresh_evidence(s, entry)
        assert ev.proofs["contract"]["record"]["revision"] == revisions[-1]
        assert "duckdb" not in ev.proofs and not ev.links[descendant, P1]
        assert all((slug, P1) not in ev.records for slug in attempts)
        h.resume(*barriers[2])
        h.until(lambda: h.seen("exited", independent))
        assert not h.seen("launch", descendant)
        for barrier in barriers[:2]:
            h.resume(*barrier)
        report = refresh_result(run, h, 1)
    ev = refresh_evidence(s, entry)
    assert ev.records[independent, "close"]["revision"] == h.seen("receipt", independent, "close")[0][-1]
    assert all((slug, P2) not in ev.records for slug in attempts)
    book = json.loads(h.book.read_bytes())
    for slug in attempts:
        owner, = [o for o in book["owners"].values() if o["slug"] == slug]
        assert owner["state"] == "held" and not owner.get("receipt")
        assert not any(p.startswith(s.folder(s.slugs.index(slug)) + "/") for p in book["accepted"])
        line, = [line for line in report.splitlines() if line.startswith(slug + " ")]
        assert ("held" in line or "wait" in line) and "next=" in line
    assert not h.seen("receipt", duck, P2)
    assert not h.seen("launch", descendant)
    wait_line, = [line for line in report.splitlines() if line.startswith(descendant + " ")]
    assert "duckdb" in wait_line and "wait" in wait_line
    assert set(h.account.active.values()) == set(attempts.values())


def test_refresh_base_copy_and_equal_output_descendant(story):
    s, dest, old_copy = refresh_consumers(story(), {2: [P1], 5: [P1]})
    duck, pyrel, _, descendant = s.slugs[2:]
    a = deepcopy(s.proofs["contract"])
    qualified = deepcopy(s.proofs["duckdb"])
    initial = refresh_evidence(s)
    assert initial.proofs["duckdb"] == qualified
    assert initial.records[pyrel, P1]["revision"] == old_copy
    old_leaf = initial.records[descendant, P1]
    refresh_topic(s, 1)
    b = refresh_successor(s, 1, "close", 5, changes={"contract": {"generation": "B"}})
    blocked = refresh_evidence(s)
    assert blocked.proofs["contract"]["record"] == b
    for slug in (duck, pyrel, descendant):
        assert (slug, P1) not in blocked.records
    assert "duckdb" not in blocked.proofs

    # No stale reservation/launch, even though each old completion is still
    # independently attested at its own immutable revision.
    # Serialize the positive receipts below; 31 reads 28's advancing topic.
    h = RefreshHostBase(s, (2, 3, 5), 1)
    before = {slug: git(refresh_checkout(h, slug), "rev-parse", "HEAD") for slug in h.routes}
    with h.running() as run:
        report = refresh_result(run, h)
    assert not h.seen("launch") and not h.account.debits
    for slug, tip in before.items():
        assert git(refresh_checkout(h, slug), "rev-parse", "HEAD") == tip
        assert any(line.startswith(slug + " ") and "wait" in line for line in report.splitlines())

    # Perform the owner's integrations in the existing linked checkouts.
    from unittest.mock import patch
    new_bytes = refresh_bytes(s.root, b["revision"], a["path"])
    with patch.object(s, "writer", refresh_checkout(h, duck)):
        s.blob(a["path"], new_bytes)
        s.save("copy B without its ancestry")
        assert not refresh_evidence(s).links[duck, P1]
        refresh_integrate(s, 2, b["revision"])
        ev = refresh_evidence(s)
        assert {link["output"] for link in ev.links[duck, P1]} == {"contract", "corpus"}
        assert (duck, P1) not in ev.records and "duckdb" not in ev.proofs
        q = refresh_successor(s, 2, P1, 3, base=b["revision"])
    ev = refresh_evidence(s)
    assert ev.proofs["duckdb"] == dict(qualified, record=q)
    assert q != qualified["record"] and (descendant, P1) not in ev.records
    assert (pyrel, P1) not in ev.records and not ev.links[pyrel, P1]
    with patch.object(s, "writer", refresh_checkout(h, pyrel)):
        assert (s.writer / dest).read_bytes() != new_bytes
        s.blob(dest, new_bytes)
        s.save("owner refreshes only the declared artifact copy")
        ev = refresh_evidence(s)
        link, = ev.links[pyrel, P1]
        assert link == dict(output="contract", mode="artifact", dest=dest, **s.proofs["contract"])
        assert (pyrel, P1) not in ev.records
        copied = refresh_successor(s, 3, P1, 3)
        assert not git(s.writer, "branch", "--contains", b["revision"], "--list", s.items[3]["ref"][11:])
    assert refresh_evidence(s).records[pyrel, P1] == copied
    with patch.object(s, "writer", refresh_checkout(h, descendant)):
        refresh_integrate(s, 5, q["revision"])
        ev = refresh_evidence(s)
        assert (descendant, P1) not in ev.records
        link, = ev.links[descendant, P1]
        assert link["record"] == q and link["sha256"] == qualified["sha256"]
        leaf = refresh_successor(s, 5, P1, 3, base=q["revision"])
    final = refresh_evidence(s)
    assert final.records[descendant, P1] == leaf and refresh_body(s, leaf)["supersedes"]["record"] == old_leaf
    for slug, pin, source in ((duck, q, b), (pyrel, copied, b), (descendant, leaf, q)):
        body = refresh_body(s, pin)
        history = json.loads(refresh_bytes(s.root, pin["revision"], body["inputs"]["path"]))
        assert all(link["record"] == source for link in history["links"]) and history["links"]
        assert final.records[slug, P1] == pin and final.reasons[slug, P2] is None

    # All three units now get exactly one measured P2 receipt. Bound the
    # fixture at that result so later independent roadmap work adds no cost.
    h.grant_check = lambda slug, stage: P2 not in h.completed[slug] or stage == "complete"
    with patch.object(h, "record_path", lambda i, unit: f"{s.folder(i)}/004-{unit}.md"):
        with h.running() as run:
            refresh_result(run, h)
    advanced = refresh_evidence(s)
    for slug, predecessor in ((duck, q), (pyrel, copied), (descendant, leaf)):
        launched, = h.seen("launch", slug, P2)
        receipt, = h.seen("receipt", slug, P2)
        assert h.tickets[launched[-1]]["predecessor"] == predecessor
        pin = advanced.records[slug, P2]
        assert pin["revision"] == receipt[-1]
        body = refresh_body(s, pin)
        history = json.loads(refresh_bytes(s.root, pin["revision"], body["inputs"]["path"]))
        assert history["predecessor"] == predecessor
    assert not h.account.active


def test_refresh_final_receipt_lock_rechecks_observed_successor(nonfinal_dispatch, dispatch_api, monkeypatch):
    case = nonfinal_dispatch
    s = case.s
    ticket = case.admit(case.ctx.observe())
    worker = case.enter(ticket)
    with monkeypatch.context() as edits:
        edits.setattr(s, "writer", Path(ticket["checkout"]))
        local = s.accept(2, P1)
    a = deepcopy(s.proofs["contract"])
    git(s.writer, "switch", "-q", "--detach", a["record"]["revision"])
    b = refresh_successor(s, 1, P1, 3, changes={"contract": b"replacement B\n"})
    # B is a real verified commit waiting to advance the exact producer ref.
    # Publish after acceptance's evidence replay, immediately before its final
    # lock check. The independently attested local commit is still on A.
    assert s.verify(case.slug, P1, local)["record"]["revision"] == local
    moved = []
    original = dispatch_api.verified_refs

    def publish_after_replay(ctx, ticket, ev=None):
        observed = original(ctx, ticket, ev)
        if ev is not None and not moved:
            assert ev.records[case.slug, P1]["revision"] == local
            git(s.root, "update-ref", a["ref"], b["revision"], a["record"]["revision"])
            moved.append(b)
        return observed

    monkeypatch.setitem(worker.accept.__globals__, "verified_refs", publish_after_replay)
    with pytest.raises(dispatch_api.Held):
        worker.accept()
    assert moved == [b] and case.ctx.observe().proofs["contract"]["record"] == b
    book = json.loads(case.host.book.read_bytes())
    owner, = book["owners"].values()
    assert not owner.get("receipt") and not book["accepted"]
    assert len(case.host.account.debits) == len(case.host.account.active) == 1


def test_refresh_amended_plan_requires_ruling_and_grant_keeps_charges(story, monkeypatch):
    side = "dvtp"
    s = refresh_seed(story(), prefixes={4: [P1, P2]}, provider=side)
    entry = refresh_install(s, side)
    h = ResumeHost(s, (3, 4), 2, entry=entry, provider=side)
    pyrel, independent = s.slugs[3:5]
    root = refresh_checkout(h, pyrel)
    # Spend a real measured turn; yield at the first unapproved review.
    independent_grant = h.bindings.pop(independent)
    h.denied.add((pyrel, "diff"))
    with h.running() as run:
        assert "held" in refresh_result(run, h, 1)
    assert h.account.active and h.cost[pyrel, "controller"] == 1
    assert any(r[-1] == "diff" for r in h.seen("check", pyrel))
    assert not h.seen("receipt", pyrel) and not h.seen("launch", independent)
    prior_charges = deepcopy(h.charges)
    prior_debits = list(h.account.debits)
    prior_usage = deepcopy(h.usage(pyrel))
    assert any(r["purpose"] == "implementation" and r["status"] == "completed" for r in prior_usage)
    assert h.cost[pyrel, "capture"] == 1 and not h.cost[pyrel, "review"]
    # Owner preserves the partial work, returning the checkout to its clean
    # pre-phase state. The stopped attempt and its private charges survive.
    archive = h.private / "unaccepted-work"
    for path in (s.folder(3) + "/phase-1-work.txt", s.folder(3) + "/evidence/phase-1/inputs.json"):
        target = archive / path
        target.parent.mkdir(parents=True, exist_ok=True)
        (root / path).rename(target)
    assert not git(root, "status", "--porcelain")
    attempt, = h.account.debits
    h.describe(attempt, state="stopped", settled=True)
    h.recovering = True
    with monkeypatch.context() as edits:
        edits.setattr(h, "reserve", lambda ticket: None)
        assert h.invoke()[0] == 0
    assert not h.account.active and not h.operations
    h.recovering = False
    h.bindings[independent] = independent_grant
    h.denied.remove((pyrel, "diff"))
    credential = h.bindings[pyrel]
    old_grant = credential.read()
    with monkeypatch.context() as edits:
        edits.setattr(s, "writer", root)
        with (root / s.plan(3)).open("ab") as stream:
            stream.write(b"\nOwner amends the comparison criteria for 29 alone.\n")
        amended = s.save("amend only the PyRel plan")
    new_digest = digest((root / s.plan(3)).read_bytes())
    assert old_grant["plan_sha256"] != new_digest
    # Grant alone cannot rule a plan. The independent selection completes
    # while the amended scope remains blocked.
    refresh_grant(credential, plan_sha256=new_digest)
    with h.running() as run:
        report = refresh_result(run, h)
    assert any(line.startswith(pyrel + " ") and "plan" in line for line in report.splitlines())
    assert len(h.seen("launch", pyrel)) == 1
    assert refresh_evidence(s, entry).records[independent, "close"]["revision"] == h.seen(
        "receipt", independent, "close")[0][-1]
    assert h.usage(pyrel) == prior_usage and git(root, "rev-parse", "HEAD") == amended

    credential.issue(old_grant)
    with monkeypatch.context() as edits:
        edits.setattr(s, "writer", root)
        review = s.blob(s.folder(3) + "/notes/amendment-review.md", encoded({"plan": new_digest}))
        ruling = s.blob(s.folder(3) + "/002-plan.md", encoded({"approve": review, "plan": new_digest}))
        ruled = s.save("owner rules on amended plan")
    for unit in s.items[3]["writes"]:
        s.by_tip[ruled][pyrel, unit].update(plan_sha256=new_digest, review=review, ruling=ruling)
    with h.running() as run:
        report = refresh_result(run, h)
    assert any(line.startswith(pyrel + " ") and "plan authority" in line for line in report.splitlines())
    assert h.usage(pyrel) == prior_usage and len(h.seen("launch", pyrel)) == 1
    assert git(root, "rev-parse", "HEAD") == ruled
    for key, value in prior_charges.items():
        assert h.charges[key] == value
    refresh_grant(credential, plan_sha256=new_digest)

    def after_amendment(i, unit):
        number = list(s.items[i]["writes"]).index(unit) + 3
        return f"{s.folder(i)}/{number:03}-{unit}.md"

    monkeypatch.setattr(h, "record_path", after_amendment)
    with h.running() as run:
        refresh_result(run, h)
    ev = refresh_evidence(s, entry)
    for unit in s.items[3]["writes"]:
        pin = ev.records[pyrel, unit]
        assert pin["revision"] == h.seen("receipt", pyrel, unit)[0][-1]
        body = refresh_body(s, pin)
        assert set(body) == {"inputs", "outputs"}
        history = json.loads(refresh_bytes(s.root, pin["revision"], body["inputs"]["path"]))
        assert history["plan_sha256"] == new_digest
    assert h.account.debits[:len(prior_debits)] == prior_debits
    assert h.usage(pyrel)[:len(prior_usage)] == prior_usage
    assert prior_charges.items() <= h.charges.items()
    assert h.cost[pyrel, "controller"] == h.cost[pyrel, "capture"] == 3
    assert len(h.seen("launch", independent)) == 1 and len(h.seen("launch", pyrel)) == 2
    assert not h.account.active


def test_refresh_first_marker_stays_strict(story, monkeypatch):
    s = story()
    target = s.folder(1) + "/004-close.md"
    original = s.blob

    def extra_member(path, content):
        if path == target:
            body = json.loads(content.removeprefix(b"dvt-roadmap-record "))
            content = b"dvt-roadmap-record " + encoded(dict(body, approved=True))
        return original(path, content)

    with monkeypatch.context() as edits:
        edits.setattr(s, "blob", extra_member)
        refresh_seed(s)
    offered = s.proofs["contract"]["record"]
    assert s.verify(s.slugs[1], "close", offered["revision"])["record"] == offered
    assert refresh_body(s, offered)["approved"] is True
    ev = refresh_evidence(s)
    assert (s.slugs[1], "close") not in ev.records and "contract" not in ev.proofs
    assert ev.records[s.slugs[0], "close"] == s.proofs["query"]["record"]


def test_refresh_native_approval_history_refuses_ordinary_followup(tmp_path, monkeypatch, capsysbinary):
    # Reuse the installed native completion control, including its independent
    # positive preview, ordinary callback guard and read-only observer checkout.
    side = "dvtm"
    test_installed_native_completion(tmp_path, monkeypatch, capsysbinary, side, None)
    observer = Path.cwd()
    root = tmp_path / "new project"
    api = runpy.run_path(str(tmp_path / "offline cache" / side / "skills/process-roadmap/scripts/roadmap.py"))
    folder = "my plans/milestones/reader"
    notes = folder + "/notes"
    a = git(root, "rev-parse", "HEAD")
    record = folder + "/002-phase-1.md"
    old = dict(path=record, revision=a, sha256=digest((root / record).read_bytes()))
    body = refresh_body(SimpleNamespace(root=root), old)

    def blob(path, content):
        return Story.blob(SimpleNamespace(writer=root), path, content)

    project = git(root, "rev-list", "--max-parents=0", a)
    plan = digest((root / notes / "reader-plan.md").read_bytes())
    evidence = folder + "/evidence/phase-1/followup"
    body["outputs"]["result"] = blob(body["outputs"]["result"]["path"], b"changed native evidence\n")
    body["inputs"] = blob(evidence + "/inputs.json", (root / body["inputs"]["path"]).read_bytes())
    check = blob(evidence + "/check.json", dict(project=project, slug="reader", unit=P1, prior=old,
                 plan_sha256=plan, inputs=body["inputs"], outputs=body["outputs"]))
    ruling = blob(evidence + "/ruling.json", dict(check=check, decision="approved"))
    body["supersedes"] = dict(record=old, check=check, ruling=ruling)
    pin = blob(folder + "/003-phase-1.md", b"dvt-roadmap-record " + encoded(body))
    (root / notes / "phase-1-approval.json").unlink()
    commit(root, "ordinary follow-up after withdrawn native approval")
    tip = pin["revision"] = git(root, "rev-parse", "HEAD")
    offered = []

    def verify(slug, unit, revision):
        if (slug, unit) == ("reader", P1):
            offered.append(revision)
            return dict(project=project, slug=slug, unit=unit, tip=revision, plan_sha256=plan,
                        review=check, ruling=ruling, record=pin, followup=True, supersedes=body["supersedes"],
                        spec_ruling=dict(ruling, spec_sha256=digest((root / notes / "phase-1-spec.md").read_bytes())))

    out = api["preview"](observer, "example", harness="codex", observer=dict(verify=verify))
    _, producer, consumer = out.splitlines()
    assert "current=phase-1 last=-" in producer and "1:need-result" in consumer
    assert "verified=-" in consumer and tip not in offered and a not in offered


def test_refresh_stale_admission_snapshot_never_launches(nonfinal_dispatch, dispatch_api, monkeypatch):
    case = nonfinal_dispatch
    s, h = case.s, case.host
    old = case.ctx.observe()
    a = deepcopy(old.proofs["contract"])
    assert old.links[case.slug, P1][0]["record"] == a["record"]
    calls = []

    def launch(ticket):
        calls.append(deepcopy(ticket))
        return ticket

    monkeypatch.setattr(h, "launch", launch)
    case.switch(1)
    b = refresh_successor(s, 1, P1, 3, changes={"contract": b"admission B\n"})
    root = refresh_checkout(h, case.slug)
    before = git(root, "rev-parse", "HEAD")
    with pytest.raises((dispatch_api.Wait, dispatch_api.Held)):
        case.admit(old)
    assert not calls and not h.account.debits and git(root, "rev-parse", "HEAD") == before
    assert not git(root, "status", "--porcelain")
    fresh = case.ctx.observe()
    assert fresh.proofs["contract"]["record"] == b
    with pytest.raises((dispatch_api.Wait, dispatch_api.Held)):
        case.admit(fresh)
    assert not calls and not h.account.debits

    # Owner advances this as-yet-unstarted topic to B. The same host grant is
    # still bound to the same checkout, branch and approved plan.
    git(root, "merge", "--ff-only", b["revision"])
    admitted = case.admit(case.ctx.observe())
    assert calls == [admitted] and admitted["tip"] == admitted["base"] == b["revision"]
    assert [link["record"] for link in admitted["inputs"]] == [b, b]
    assert list(h.account.active.values()) == [admitted["attempt"]]


def test_refresh_other_topic_child_cannot_replace_declared_proof(story):
    s = refresh_seed(story())
    refresh_topic(s, 1)
    key = s.slugs[1], "close"
    a = s.proofs["contract"]["record"]
    b = refresh_successor(s, 1, "close", 5, changes={"contract": b"declared B\n"})
    git(s.writer, "switch", "-qc", "alternative/contract", a["revision"])
    other = refresh_successor(s, 1, "close", 5, changes={"contract": b"other B\n"})
    assert other != b and refresh_body(s, other)["supersedes"]["record"] == a
    assert refresh_evidence(s).records[key] == b
    # The other branch carries its own complete record, bytes and ruling. A
    # verifier offering that genuine pin on the declared topic still loses.
    live = s.by_tip[b["revision"]]
    original = live[key]
    live[key] = deepcopy(s.by_tip[other["revision"]][key])
    ev = refresh_evidence(s)
    assert key not in ev.records and "contract" not in ev.proofs
    live[key] = original
    assert refresh_evidence(s).records[key] == b


@pytest.mark.parametrize("parallel", [False, True])
def test_refresh_r1_close_ancestry(story, parallel):
    s = refresh_seed(story(), finished=(0,), prefixes={1: [P1]})
    refresh_topic(s, 1)
    key = s.slugs[1], P1
    fork = s.head()
    successor = refresh_successor(s, 1, P1, 5)
    assert not s.by_tip[s.head()][key].get("followup")
    assert refresh_evidence(s).records[key] == successor

    if parallel:
        git(s.writer, "switch", "-qc", "parallel-close", fork)
    s.accept(1, P2)
    closed = s.accept(1, "close")
    if parallel:
        refresh_integrate(s, 1, closed)
        for unit in (P2, "close"):
            child = s.slugs[1], unit
            s.by_tip[s.head()][child] = deepcopy(s.by_tip[closed][child])
        assert key not in refresh_evidence(s).records
        for tip in (successor["revision"], s.head()):
            s.by_tip[tip][key]["followup"] = True
    assert refresh_evidence(s).records[key] == successor


def test_refresh_r1_rewrite_after_late_approval(story):
    s = refresh_seed(story(), finished=(0,), prefixes={1: [P1, P2]})
    refresh_topic(s, 1)
    key = s.slugs[1], "close"
    approved = s.accept(1, "close", fault="prior-revision")
    original = s.by_tip[approved][key]["record"]
    assert s.by_tip[s.shadow][key]["record"] is None
    assert refresh_evidence(s).records[key] == original

    path = original["path"]
    rewritten = s.blob(path, (s.writer / path).read_bytes() + b"Revised in place.\n")
    tip = s.save("approve different bytes under the same numbered name")
    s.by_tip[tip][key]["record"] = dict(rewritten, revision=tip)
    ev = refresh_evidence(s)
    assert key not in ev.records and "contract" not in ev.proofs
    assert ev.records[s.slugs[0], "close"] == s.proofs["query"]["record"]


# G4 public entry: roadmap.resume(root, name, *, harness, supervisor) returns
# (code, public text), also exposed as "NAME resume --harness codex". No caller
# selection/limit. "status" uses preview's read-only observer and row fields.
# Host.saved_run(name) authenticates the original run grant and returns
# {grant, exclusive, operations}. exclusive=True attests sole coordinator
# ownership for this takeover (including transfer AND original-writer exclusion
# across machines). operations is the COMPLETE durable set of unreleased
# operations, never inferred from a PID, heartbeat, local book or checkout.
# Each entry contains the latest private G2 ticket, raw slot, state ("live",
# "stopped" or "unknown"), and settled (host attests final charges and all external effects accounted for).
# Host.attach(ticket) returns the original verified handle for a live operation.
# All host authority is external to Git. Check the fresh grant, local owner
# generation/binding, checkout/ref, and committed effects before releasing
# any slot. Reuse normal wait/settle after attachment. Hold ambiguous effects.
class ResumeHost(RefreshHostBase):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.saved = self.credential("original-run", self.run_grant())
        self.operations = {}
        self.exclusive = True
        self.recovering = False
        self.failure = None

    def reserve(self, ticket):
        slot = super().reserve(ticket)
        if slot is not None:
            attempt = ticket["attempt"]
            self.operations[attempt] = self.credential("op-" + attempt, dict(
                ticket=ticket, slot=slot, state="unknown", settled=False))
        return slot

    def launch(self, ticket):
        # setup may have advanced the new checkout's ref since reserve().
        self.describe(ticket["attempt"], ticket=ticket)
        return super().launch(ticket)

    def describe(self, attempt, **changes):
        credential = self.operations[attempt]
        credential.issue(dict(credential.read(), **changes))

    def release(self, slot):
        attempt = self.account.active[slot]
        super().release(slot)
        del self.operations[attempt]

    def saved_run(self, name):
        assert name == NAME
        return dict(grant=self.saved.read(), exclusive=self.exclusive,
                    operations=[op.read() for op in self.operations.values()])

    def attach(self, ticket):
        attempt = ticket["attempt"]
        assert self.operations[attempt].read()["ticket"] == ticket
        handle = self.handles[attempt]
        assert handle.poll() is None
        self.log("attach", ticket["slug"], ticket["unit"], attempt)
        return handle

    def invoke(self):
        if not self.recovering:
            return super().invoke()
        api = runpy.run_path(str(self.entry))
        secrets = [PRIVATE, str(self.private), *self.account.debits, *self.account.active]
        code, report = api["resume"](self.coordinator, NAME, harness="codex", supervisor=self)
        assert all(secret not in report for secret in secrets)
        return code, report

    def operation(self, ticket, op, *args):
        if op == "checkpoint_exchange":
            current, = args
            assert current["attempt"] == ticket["attempt"]
            self.describe(current["attempt"], ticket=current)
            return True
        if op == "stage" and args[:2] == ("gates", P1) and ticket["slug"] == self.failure:
            self.barrier("failed-gate", self.failure, P1)
            return False
        return super().operation(ticket, op, *args)


@pytest.mark.parametrize("entry", [ENTRY, ENTRY.with_name("dispatch.py")], ids=["roadmap", "dispatch"])
@pytest.mark.parametrize("name,harness", [("../escape", "codex"), (NAME, "other")])
def test_resume_r1_invalid_invocation_never_calls_host(tmp_path, entry, name, harness):
    from unittest.mock import Mock

    host = Mock()
    resume = runpy.run_path(str(entry))["resume"]
    code, _ = resume(tmp_path, name, harness=harness, supervisor=host)
    assert code == 2
    assert not host.mock_calls


@pytest.mark.parametrize("field", ["selected", "workers"])
def test_resume_r1_incomplete_grant(tmp_path, dispatch_api, field):
    from unittest.mock import Mock

    grant = dict(project="a"*40, common_sha256="b"*64, provider="dvtm",
                 manifest_sha256="c"*64, selected=["example"], workers=1)
    del grant[field]
    host = Mock()
    host.saved_run.return_value = dict(grant=grant, exclusive=True, operations=[])
    host.run_grant.return_value = grant
    code, report = dispatch_api.resume(tmp_path, NAME, harness="codex", supervisor=host)
    assert code == 2 and "saved run grant" in report
    host.reserve.assert_not_called()


def test_resume_standalone_status_and_resume(story, capsysbinary):
    s = refresh_seed(story())
    status = checked(s, capsysbinary, "status", observer=False)
    assert "live=unavailable" in status.splitlines()[0]
    for i in range(6):
        fields = row(status, s, i)
        assert fields["worker"] == "?" and fields["next"]
    reason = checked(s, capsysbinary, "resume", observer=False, code=2)
    assert "supervisor" in reason.lower()


@pytest.mark.parametrize("provider", ["dvtm"])
def test_resume_journey(story, provider, capsysbinary):
    s = refresh_seed(story(), provider=provider)
    entry = refresh_install(s, provider)
    h = ResumeHost(s, (2, 3, 4, 5), 3, entry=entry, provider=provider)
    duck, pyrel, souffle, rules = s.slugs[2:]
    h.failure = pyrel
    h.stop_pending.add(duck)
    h.paused.update(("before-prepare", slug, P1) for slug in (duck, pyrel, souffle))
    with h.running() as run:
        h.until(lambda: all(h.seen("before-prepare", slug, P1) for slug in (duck, pyrel, souffle)))
        assert h.account.peak == 3 and all(p.poll() is None for p in h.handles.values())
        h.resume("before-prepare", pyrel, P1)
        h.until(lambda: h.seen("exited", pyrel))
        failed = h.seen("launch", pyrel)[0][-1]
        assert h.answers[failed] == "held" and h.seen("failed-gate", pyrel, P1)
        assert h.cost[pyrel, "controller"] == 1 and not h.seen("receipt", pyrel)
        h.resume("before-prepare", duck, P1)
        h.until(lambda: h.seen("exited", duck))
        assert len(h.account.active) == 3 and not h.seen("launch", rules)
        h.confirm(duck)
        h.until(lambda: h.seen("exited", rules) and h.seen("receipt", rules, P2)
                and len(h.account.active) == 2)
        assert h.seen("receipt", duck, "close") and failed in h.account.active.values()
        live = h.handles[h.seen("launch", souffle)[0][-1]]
        assert live.poll() is None and not h.seen("before-prepare", rules, P3)
        observer = dict(verify=h.verify, live=dict(status="current", active=[souffle],
                        paths=s.items[4]["writes"][P1], free=h.workers-len(h.account.active)))
        main = runpy.run_path(str(entry))["main"]
        assert main([NAME, "status", "--harness", "codex"], observer=observer) == 0
        out, err = capsysbinary.readouterr()
        assert not err and PRIVATE.encode() not in out
        fields = row(out.decode(), s, 5)
        assert fields["last"] == P2 and fields["current"] == P3
        assert "need-pyrel" in fields["waits"] and "need-souffle" in fields["waits"]
        assert row(out.decode(), s, 4)["worker"] == "active"
        assert observer["live"]["free"] == 1
        held = row(out.decode(), s, 3)
        assert held["worker"] == "held" and held["phases"] == "wait,wait"
        assert "1:held" in held["waits"] and held["next"] == "reconcile-effects"
        h.resume("before-prepare", souffle, P1)
        report = refresh_result(run, h, 1)
    assert pyrel in report and "held" in report and not h.seen("before-prepare", rules, P3)
    assert list(h.account.active.values()) == [failed]
    prefix = deepcopy(h.seen("receipt"))
    spent = deepcopy(h.usage(pyrel))
    assert any(r["status"] == "completed" and r["purpose"] == "implementation" for r in spent)
    charges = deepcopy(h.charges)
    # The owner preserves unaccepted work privately and settles the failed turn.
    checkout = refresh_checkout(h, pyrel)
    for path in [s.folder(3) + "/phase-1-work.txt", s.folder(3) + "/evidence/phase-1/inputs.json"]:
        (checkout / path).rename(h.private / Path(path).name)
    assert not git(checkout, "status", "--porcelain")
    h.failure = None
    h.recovering = True
    h.describe(failed, state="stopped", settled=True)
    h.log("resume", pyrel, P1, git(checkout, "rev-parse", "HEAD"))
    with h.running() as run:
        refresh_result(run, h)
    ev = refresh_evidence(s, entry)
    assert h.usage(pyrel)[:len(spent)] == spent and charges.items() <= h.charges.items()
    assert not h.account.active and h.seen("receipt")[:len(prefix)] == prefix
    for i in range(6):
        slug = s.slugs[i]
        assert [unit for unit in s.items[i]["writes"] if (slug, unit) not in ev.records] == []
        if i < 2:
            assert not h.seen("launch", slug)
            continue
        expected = {duck: [P1], souffle: [P1], pyrel: [P1, P1], rules: [P1, P3]}
        assert [r[2] for r in h.seen("launch", slug)] == expected[slug]
        assert [r[2] for r in h.seen("receipt", slug)] == list(s.items[i]["writes"])
    start, = h.seen("before-prepare", rules, P3)
    assert all(h.trace.index(h.seen("receipt", slug, "close")[0]) < h.trace.index(start)
               for slug in (pyrel, souffle))
    frozen = list(h.account.debits), deepcopy(h.charges), list(h.trace)
    assert main([NAME, "resume", "--harness", "codex"], supervisor=h) == 0
    out, err = capsysbinary.readouterr()
    assert not err and PRIVATE.encode() not in out
    assert (h.account.debits, h.charges, h.trace) == frozen
    # Emit only observed public events. A launch carries its pinned starting
    # revision. Receipts carry the exact revision replayed from the final refs.
    with capsysbinary.disabled():
        for slug in s.slugs[:2]:
            print(provider, "verified", slug, "close", ev.records[slug, "close"]["revision"])
        for r in h.trace:
            event, slug, unit = r[:3]
            if event == "launch":
                revision = h.tickets[r[3]]["tip"]
            elif event == "failed-gate":
                revision = h.tickets[failed]["tip"]
            elif event == "resume":
                revision = r[3]
            elif event == "receipt":
                revision = ev.records[slug, unit]["revision"]
                assert revision == r[3]
            else:
                continue
            print(provider, event, slug, unit, revision)


def resume_interrupted_reservation(story, monkeypatch):
    # Simulate loss of the coordinator just before the host starts a child.
    # Both the local owner and the independent account have reserved a slot.
    s = refresh_seed(story(), prefixes={3: [P1, P2]})
    h = ResumeHost(s, (3,), 1)
    def interrupt(ticket):
        assert h.operations[ticket["attempt"]].read()["ticket"] == ticket
        raise OSError("interrupted before starting the process")
    with monkeypatch.context() as edits:
        edits.setattr(h, "launch", interrupt)
        assert h.invoke()[0] == 1
    attempt, = h.account.debits
    assert not h.handles and list(h.account.active.values()) == [attempt]
    h.recovering = True
    return h, attempt


def test_resume_before_launch_only_after_private_settlement(story, monkeypatch):
    h, attempt = resume_interrupted_reservation(story, monkeypatch)
    h.describe(attempt, state="stopped", settled=False)
    code, report = h.invoke()
    assert code == 1 and "held" in report and h.account.debits == [attempt]
    assert not h.seen("release") and not h.seen("launch")
    h.describe(attempt, settled=True)
    with h.running() as run:
        refresh_result(run, h)
    slug = h.s.slugs[3]
    launched, = h.seen("launch", slug, "close")
    assert launched[-1] != attempt and len(h.account.debits) == 2
    assert h.trace.index(h.seen("release")[0]) < h.trace.index(launched)
    assert len(h.seen("receipt", slug, "close")) == 1 and not h.account.active


@pytest.mark.parametrize("fault", [
    "selection", "limit", "project", "provider", "manifest", "binding", "no-saved-run",
    "unknown", "absent-operation", "extra-operation", "slot", "generation", "ticket-unit",
    "topic-tip", "missing-ref", "checkout", "dirty", "no-exclusion", "lost-attachment",
])
def test_resume_ambiguous_reservation_keeps_charge(story, monkeypatch, fault):
    h, attempt = resume_interrupted_reservation(story, monkeypatch)
    s, slug = h.s, h.s.slugs[3]
    h.describe(attempt, state="stopped", settled=True)
    original = h.operations[attempt].read()
    ticket = original["ticket"]
    tree = Path(ticket["checkout"])
    changes = {"selection": {"selected": s.slugs[2:4]}, "limit": {"workers": 2},
               "project": {"project": "0"*40}, "provider": {"provider": "dvtp"},
               "manifest": {"manifest_sha256": "0"*64}}
    if fault in changes:
        refresh_grant(h.run, **changes[fault])
    elif fault == "binding":
        refresh_grant(h.bindings[slug], auto=True)
    elif fault == "no-saved-run":
        monkeypatch.setattr(h, "saved_run", None)
    elif fault == "lost-attachment":
        h.describe(attempt, state="live")
        monkeypatch.setattr(h, "attach", lambda ticket: h.log("attach", ticket["slug"]))
    elif fault == "no-exclusion":
        h.exclusive = False
    elif fault == "unknown":
        h.describe(attempt, state="unknown")
    elif fault == "absent-operation":
        del h.operations[attempt]
    elif fault == "extra-operation":
        second = dict(ticket, attempt="2"*32)
        h.operations[second["attempt"]] = h.credential("second", dict(original, ticket=second, slot="other"))
    elif fault == "slot":
        h.describe(attempt, slot="another-private-slot")
    elif fault in ("generation", "ticket-unit"):
        field = {"generation": dict(generation=ticket["generation"]+1), "ticket-unit": dict(unit=P2)}
        h.describe(attempt, ticket=dict(ticket, **field[fault]))
    elif fault == "dirty":
        (tree / "unapproved").write_text("unsettled effect\n")
    elif fault == "topic-tip":
        (tree / "unapproved").write_text("unproved forward commit\n")
        commit(tree, "advance without an ordinary receipt")
    elif fault == "checkout":
        git(tree, "switch", "-qc", "other-topic")
    elif fault == "missing-ref":
        git(tree, "switch", "-q", "--detach")
        git(tree, "branch", "-D", ticket["ref"][11:])
    refs = git(s.root, "show-ref")
    code, report = h.invoke()
    expected = 2 if fault == "no-saved-run" else 1
    assert code == expected and ("error" if expected == 2 else "held") in report
    assert h.account.debits == [attempt] and h.account.active == {original["slot"]: attempt}
    assert not h.seen("release") and not h.seen("launch") and git(s.root, "show-ref") == refs
    owner, = json.loads(h.book.read_bytes())["owners"].values()
    assert owner["state"] == "held" and owner["attempt"] == attempt and owner["paths"] == ticket["paths"]
    if fault == "lost-attachment":
        assert len(h.seen("attach", slug)) == 1


def test_resume_independent_clone_needs_exclusive_transfer(story, monkeypatch):
    from copy import copy
    old, attempt = resume_interrupted_reservation(story, monkeypatch)
    s = copy(old.s)
    parent = s.root.parent / "second-machine"
    parent.mkdir()
    git(parent, "clone", "--quiet", "--no-local", s.root, "observer")
    s.root = parent / "observer"
    for ref in ["main", *(m["ref"][11:] for m in s.items[:5])]:
        git(s.root, "branch", ref, "origin/" + ref)
    new = ResumeHost(s, (3,), 1)
    new.recovering = True
    new.exclusive = False
    # Even a locally valid authenticated grant, valid checkout, and empty
    # local account/book cannot prove transfer or fence the original writer.
    assert new.saved.read() == new.run_grant() and not new.book.exists()
    code, report = new.invoke()
    assert code in (1, 2) and ("held" in report or "error" in report)
    assert not new.account.debits and not new.seen("launch")
    assert list(old.account.active.values()) == [attempt] and not old.seen("release")


def test_resume_r1_live_worker_advances_during_attach(story, monkeypatch):
    s = refresh_seed(story(), prefixes={3: [P1]})
    h = ResumeHost(s, (3,), 1)
    slug = s.slugs[3]
    phase = "before-prepare", slug, P2
    close = "before-exit-gates", slug, "close"
    h.paused.update((phase, close))

    def lose_coordinator(handles):
        h.until(lambda: h.seen(*phase))
        raise KeyboardInterrupt

    with monkeypatch.context() as edits:
        edits.setattr(h, "wait", lose_coordinator)
        with pytest.raises(KeyboardInterrupt):
            h.invoke()
    attempt, = h.account.debits
    owner, = json.loads(h.book.read_bytes())["owners"].values()
    assert (owner["attempt"], owner["unit"], owner["state"]) == (attempt, P2, "active")
    attach = h.attach

    def attach_during_exchange(ticket):
        handle = attach(ticket)
        h.resume(*phase)
        h.until(lambda: h.seen(*close))
        return handle

    monkeypatch.setattr(h, "attach", attach_during_exchange)
    h.describe(attempt, state="live")
    h.recovering = True
    with h.running() as run:
        h.until(lambda: h.seen("waiting"))
        assert h.seen("waiting")[-1][-1] == (h.handles[attempt].pid,)
        assert not h.seen("release")
        h.resume(*close)
        refresh_result(run, h)
    assert h.account.debits == [attempt] and not h.account.active
    assert len(h.seen("launch")) == len(h.seen("attach")) == len(h.seen("release")) == 1
    assert [event[2] for event in h.seen("receipt", slug)] == [P2, "close"]


@pytest.mark.parametrize("unit", [P2, "close"])
def test_resume_commit_before_checkpoint_matches_uninterrupted_effects(story, monkeypatch, unit):
    prefixes = {3: [P1] if unit == P2 else [P1, P2]}
    s = refresh_seed(story(), prefixes=prefixes, scopes=[(3, unit, "registry.json")])
    h = ResumeHost(s, (3,), 1)
    slug = s.slugs[3]
    original = h.operation
    def lose_ack(ticket, op, *args):
        result = original(ticket, op, *args)
        if op == "stage" and args[:2] == (("complete", P2) if unit == P2 else ("close", None)):
            return False  # committed and independently attested, before Worker.accept()
        return result
    with monkeypatch.context() as edits:
        edits.setattr(h, "operation", lose_ack)
        with h.running() as run:
            refresh_result(run, h, 1)
    attempt, = h.account.debits
    receipt, = h.seen("receipt", slug, unit)
    owner, = json.loads(h.book.read_bytes())["owners"].values()
    assert not owner.get("receipt") and owner["attempt"] == attempt
    h.describe(attempt, state="stopped", settled=True)
    h.recovering = True
    with h.running() as run:
        refresh_result(run, h)
    assert h.seen("receipt", slug, unit) == [receipt] and len(h.seen("launch", slug, unit)) == 1
    pin = json.loads(h.book.read_bytes())["accepted"]["registry.json"]
    assert pin["revision"] == receipt[-1] and not h.account.active

    # Compare actual stage effects and bounded spend with a separate clean run.
    other = s.root.parent / "uninterrupted"
    other.mkdir()
    baseline = ResumeHost(refresh_seed(Story(other), prefixes=prefixes, scopes=[(3, unit, "registry.json")]),
                          (3,), 1)
    with baseline.running() as run:
        refresh_result(run, baseline)
    expected = baseline.seen("effect")
    if unit == P2:
        # A fresh worker revalidates the plan before starting close.
        close_start = expected.index(("effect", slug, "close", "exit-gates"))
        expected.insert(close_start, ("effect", slug, "close", "plan"))
    assert h.seen("effect") == expected
    assert h.cost == baseline.cost
    assert [r[:3] for r in h.seen("receipt")] == [r[:3] for r in baseline.seen("receipt")]


@pytest.mark.parametrize("fault", ["no-saved-grant", "changed-limit", "changed-selection", "private-operation-only"])
def test_resume_empty_book_never_authorizes_dispatch(story, monkeypatch, fault):
    h, attempt = resume_interrupted_reservation(story, monkeypatch)
    h.book.unlink()
    if fault != "private-operation-only":
        # The host settles the original unlaunched attempt. An empty account
        # and a valid fresh grant still cannot substitute for saved authority.
        h.release(next(iter(h.account.active)))
        if fault == "no-saved-grant":
            monkeypatch.setattr(h, "saved_run", lambda name: dict(grant=None, exclusive=True, operations=[]))
        elif fault == "changed-limit":
            refresh_grant(h.run, workers=2)
        else:
            refresh_grant(h.run, selected=h.s.slugs[3:5])
    before = dict(h.account.active), list(h.account.debits)
    calls = []
    def reserve(ticket):
        calls.append(ticket["slug"])
        return None
    monkeypatch.setattr(h, "reserve", reserve)
    code, report = h.invoke()
    assert any(word in report.lower() for word in ("error", "held", "wait")) and not calls
    if fault == "private-operation-only":
        assert code == 1
    elif fault == "no-saved-grant":
        assert code == 2
    assert (h.account.active, h.account.debits) == before and not h.seen("launch")


@pytest.mark.parametrize("fork", [False, True], ids=["verified-successor", "competing-successors"])
def test_resume_cache_loss_replays_transitive_inputs(story, fork):
    s, _, _ = refresh_consumers(story(), {2: [P1]})
    duck, rules = s.slugs[2], s.slugs[5]
    h = ResumeHost(s, (5,), 1)
    h.denied.add((rules, "admission"))
    with h.running() as run:
        refresh_result(run, h)
    assert h.seen("launch", rules, P1) and not h.seen("receipt")
    assert not h.account.active and h.book.is_file()
    h.book.unlink()
    h.recovering = True
    h.denied.clear()
    original = deepcopy(s.proofs["contract"])
    qualified = deepcopy(s.proofs["duckdb"])
    refresh_topic(s, 1)
    s.blob(original["path"], {"generation": "B"})
    s.save("unruled contract edit")
    charges = list(h.account.debits)
    def blocked():
        with h.running() as run:
            report = refresh_result(run, h)
        line, = [line for line in report.splitlines() if line.startswith(rules + " ")]
        assert "wait" in line and h.account.debits == charges and not h.seen("receipt")
    blocked()
    b = refresh_successor(s, 1, "close", 5, changes={"contract": {"generation": "B"}})
    assert refresh_evidence(s).proofs["contract"]["record"] == b
    blocked()
    refresh_integrate(s, 2, b["revision"])
    q = refresh_successor(s, 2, P1, 3, base=b["revision"])
    assert refresh_evidence(s).proofs["duckdb"] == dict(qualified, record=q)
    git(refresh_checkout(h, rules), "merge", "--ff-only", q["revision"])
    assert [link["record"] for link in refresh_evidence(s).links[rules, P1]] == [q]
    if fork:
        refresh_topic(s, 1)
        competing = refresh_successor(s, 1, "close", 6, parent=original["record"],
                                      changes={"contract": {"generation": "C"}})
        assert refresh_body(s, competing)["supersedes"]["record"] == original["record"]
        assert "contract" not in refresh_evidence(s).proofs
        blocked()
        return
    with h.running() as run:
        refresh_result(run, h)
    result, = h.seen("receipt", rules, P1)
    ev = refresh_evidence(s)
    pin = ev.records[rules, P1]
    assert pin["revision"] == result[-1] and ev.records[duck, P1] == q
    manifest = refresh_body(s, pin)["inputs"]
    history = json.loads(refresh_bytes(s.root, result[-1], manifest["path"]))
    assert [link["record"] for link in history["links"]] == [q]
    old = refresh_body(s, qualified["record"])["inputs"]
    history = json.loads(refresh_bytes(s.root, qualified["record"]["revision"], old["path"]))
    assert original["record"] in [link["record"] for link in history["links"]]


def test_pr190_exchange_sources(dispatch_api):
    api = dispatch_api
    messages = []
    source = dict(output="decision", record=dict(revision="old"), path="artifact",
                  comparisons=[["consumer", P2, "local"]])
    ticket = dict(attempt="a", slug="consumer", project="project", sources=[], generation=1,
                  grant=dict(workers=1), harness="codex", checkout="work", coordinator_pid=1,
                  ref="topic", tip="tip", base="base", account_id="a", binding_id="b", paths=["work"], unit=P1)
    row = api.reservation(dict(ticket, sources=[source], generation=2, unit=P2))
    ctx = SimpleNamespace(host=SimpleNamespace(steer=lambda *args: messages.append(args)),
                          observe=lambda: SimpleNamespace(proofs={"decision": dict(record=dict(revision="new"))}),
                          locked=lambda: nullcontext(dict(owners={"project/consumer": row})))
    active = {"a": SimpleNamespace(ticket=ticket)}
    sent = set()
    for _ in range(2):
        api.steer_changed(ctx, active, sent)
    assert len(messages) == 1 and "old to new" in messages[0][1] and "phase-2" in messages[0][1]


def test_pr190_successor_writer(story, dispatch_api):
    s = refresh_seed(story())
    refresh_topic(s, 1)
    original = s.proofs["contract"]
    path = original["path"]
    prior = original["record"]["revision"]
    successor = refresh_successor(s, 1, "close", 5, changes={"contract": {"generation": "B"}})
    ev = refresh_evidence(s)
    ctx = SimpleNamespace(db=dispatch_api.Database(s.root))
    ticket = dict(tip=s.head(), checkout=str(s.writer), new=False)
    pin = dict(revision=prior, entry=list(ctx.db.entry(prior, path)))
    stale = s.root.parent / "stale"
    git(s.root, "worktree", "add", "-q", "--detach", stale, prior)
    with pytest.raises(dispatch_api.Wait):
        dispatch_api.refresh(ctx, dict(ticket, tip=prior, checkout=str(stale)), path, pin, evidence=ev)
    assert pin["revision"] == prior
    dispatch_api.refresh(ctx, ticket, path, pin, evidence=ev)
    assert pin == dict(revision=successor["revision"], entry=list(ctx.db.entry(s.head(), path)))
    s.blob(path, {"generation": "unauthorized"})
    ticket["tip"] = s.save("unverified later edit")
    with pytest.raises(dispatch_api.Wait):
        dispatch_api.refresh(ctx, ticket, path, pin, evidence=ev)
    ctx.db.close()


def test_pr190_resume_after_child_exchange(story, monkeypatch):
    s = refresh_seed(story(), prefixes={3: [P1]})
    h = ResumeHost(s, (3,), 1)
    slug = s.slugs[3]
    refresh_grant(h.bindings[slug], checkpoint_exchange=True)
    pause = "before-exit-gates", slug, "close"
    h.paused.add(pause)

    def interrupt(handles):
        h.until(lambda: h.seen(*pause))
        raise KeyboardInterrupt

    with monkeypatch.context() as edits:
        edits.setattr(h, "wait", interrupt)
        with pytest.raises(KeyboardInterrupt):
            h.invoke()
    attempt, = h.account.debits
    assert h.operations[attempt].read()["ticket"]["unit"] == "close"
    h.describe(attempt, state="live")
    h.recovering = True
    with h.running() as run:
        h.until(lambda: h.seen("attach"))
        h.resume(*pause)
        refresh_result(run, h)
    assert len(h.seen("launch")) == len(h.seen("attach")) == len(h.seen("release")) == 1
    assert h.account.debits == [attempt] and not h.account.active


def test_pr190_fresh_replaced_directory_writer(story, dispatch_api):
    s = story()
    s.blob("src/foo/bar", b"old")
    refresh_seed(s, scopes=[(2, P1, "src/")])
    refresh_topic(s, 2)
    slug = s.slugs[2]
    old = s.head()
    path = s.writer / "src/foo"
    (path / "bar").unlink()
    path.rmdir()
    path.write_bytes(b"replacement")
    tip = s.accept(2, P1)
    git(s.writer, "switch", "-q", "--detach")
    host = ResumeHost(s, (2,), 1)
    ctx = dispatch_api.Context(s.root, NAME, "codex", [slug], 1, host)
    try:
        ev = ctx.observe()
        ticket = dict(project=s.project, slug=slug, unit=P1, tip=old, checkout=str(s.writer),
                      base=s.bases[2], predecessor=None, paths=s.items[2]["writes"][P1],
                      inputs=ev.links[slug, P1], plan_sha256=ev.plans[slug], new=False,
                      manifest_path=f"{s.folder(2)}/evidence/{P1}/inputs.json")
        _, writers = dispatch_api.Worker.receipt_writers(ctx, ticket, ev, tip)
        with ctx.locked() as book:
            book["accepted"].update(writers)
            ctx.publish(book)
        with ctx.locked() as book:
            assert book["accepted"]["src/foo/bar"]["entry"] is None
            assert book["accepted"]["src/foo"]["entry"] == list(ctx.db.entry(tip, "src/foo"))
        for name in ("src/foo", "src/foo/bar"):
            dispatch_api.refresh(ctx, dict(ticket, tip=tip), name, writers[name])
    finally:
        ctx.db.close()


@pytest.mark.parametrize("fault", ["before-setup", "after-setup", "upstream", "gate", "partial-setup"])
def test_pr190_fresh_stopped_without_effects(story, monkeypatch, fault):
    s = refresh_seed(story())
    slug = s.slugs[2]
    if fault.endswith("setup"):
        git(s.root, "branch", "-D", s.items[2]["ref"][11:])
    h = ResumeHost(s, (2,), 1)
    setup = h.setup

    def interrupt(ticket):
        if fault == "after-setup":
            setup(ticket)
        elif fault == "partial-setup":
            Path(ticket["checkout"]).mkdir()
        raise KeyboardInterrupt

    with monkeypatch.context() as edits:
        edits.setattr(h, "setup" if fault.endswith("setup") else "launch", interrupt)
        with pytest.raises(KeyboardInterrupt):
            h.invoke()
    attempt, = h.account.debits
    h.describe(attempt, state="stopped", settled=True)
    h.recovering = True
    if fault == "gate":
        tip = h.operations[attempt].read()["ticket"]["tip"]
        s.by_tip[tip][slug, P1]["spec_ruling"] = None
    elif fault == "upstream":
        refresh_topic(s, 1)
        refresh_successor(s, 1, "close", 5, changes={"contract": {"generation": "B"}})
    requested = []
    monkeypatch.setattr(h, "reserve", lambda t: requested.append(t))
    for _ in range(2):
        code, report = h.invoke()
        assert not h.seen("launch") and h.account.debits == [attempt]
        if fault == "partial-setup":
            assert code == 1 and h.account.active and not h.seen("release")
        else:
            assert code == 0 and not h.account.active and len(h.seen("release")) == 1
            assert not json.loads(h.book.read_bytes())["owners"]
            if fault in ("upstream", "gate"):
                assert not requested


@pytest.mark.parametrize("progress", ["accept", "finish"])
def test_pr190_fresh_live_finish_race(story, dispatch_api, monkeypatch, progress):
    s = refresh_seed(story())
    h = ResumeHost(s, (2,), 1)
    ctx = dispatch_api.Context(s.root, NAME, "codex", [s.slugs[2]], 1, h)
    monkeypatch.setattr(h, "launch", lambda ticket: "live")
    try:
        launch = dispatch_api.admit((ctx, ctx.observe()), s.slugs[2], P1, host=h)
        h.describe(launch.ticket["attempt"], state="live")
        recover = dispatch_api.recover_owner

        def finish(c, op, row):
            with c.locked() as book:
                owner, = book["owners"].values()
                if progress == "accept":
                    owner["receipt"] = dict(path="record.md", revision="1"*40, sha256="2"*64)
                else:
                    owner.update(state="yielding", result="wait", reason="wait")
                c.publish(book)
            return recover(c, op, row)

        monkeypatch.setitem(dispatch_api.coordinate.__globals__, "recover_owner", finish)
        assert dispatch_api.coordinate(ctx, operations=h.saved_run(NAME)["operations"])[0] == 1
        with ctx.locked() as book:
            owner, = book["owners"].values()
            if progress == "accept":
                assert owner["state"] == "active" and owner["receipt"]["path"] == "record.md"
            else:
                assert owner["state"] == "yielding" and owner["result"] == "wait"
        assert not h.seen("release")
    finally:
        ctx.db.close()


@pytest.mark.parametrize("dirty", [False, True])
def test_pr190_fresh_preinstalled_artifact(story, dispatch_api, dirty):
    s = refresh_seed(story(), finished=(0, 1, 2, 3, 4), prefixes={5: [P1, P2]})
    h = ResumeHost(s, (5,), 1)
    slug = s.slugs[5]
    root = refresh_checkout(h, slug)
    tip = git(root, "rev-parse", "HEAD")
    edge = s.data["inputs"][-1]
    proof = s.proofs[edge["output"]]
    dest = root / edge["dest"]
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(refresh_bytes(s.root, proof["record"]["revision"], proof["path"]))
    commit(root, "install verified input")
    s.by_tip[git(root, "rev-parse", "HEAD")] = deepcopy(s.by_tip[tip])
    ctx = dispatch_api.Context(s.root, NAME, "codex", [slug], 1, h)
    try:
        ev = ctx.observe()
        t = dispatch_api.candidate(ctx, ev, slug, "phase-3")
        worker = runpy.run_path(str(ENTRY.with_name("worker.py")))
        if dirty:
            dest.write_bytes(b"unapproved")
            with pytest.raises(worker["dispatch"].Wait):
                worker["write_inputs"](t, checkout=root, evidence=ev)
            assert not (root / t["manifest_path"]).exists()
        else:
            before = dest.stat()
            pins = worker["write_inputs"](t, checkout=root, evidence=ev)
            assert pins[edge["dest"]] == digest(dest.read_bytes())
            assert os.path.samestat(before, dest.stat()) and before.st_mtime_ns == dest.stat().st_mtime_ns
    finally:
        ctx.db.close()


@pytest.mark.parametrize("stage", ["diff", "complete"])
def test_pr190_round13_unaccepted_effects(story, stage):
    s = refresh_seed(story())
    h = ResumeHost(s, (3,), 1)
    slug = s.slugs[3]
    root = refresh_checkout(h, slug)
    tip = git(root, "rev-parse", "HEAD")
    h.denied.add((slug, stage))
    code, report = h.invoke()
    assert bool(git(root, "status", "--porcelain")) == (stage == "diff")
    assert (git(root, "rev-parse", "HEAD") != tip) == (stage == "complete")
    assert code == 1 and "held" in report and not h.seen("receipt")
    owner, = json.loads(h.book.read_bytes())["owners"].values()
    assert owner["state"] == "held" and owner["attempt"] in h.account.active.values()
    assert not h.seen("release")


def test_pr190_round13_manifest_change(story, monkeypatch):
    h, attempt = resume_interrupted_reservation(story, monkeypatch)
    with (h.s.root / h.s.manifest).open("ab") as stream:
        stream.write(b"\n")
    commit(h.s.root, "change committed manifest after interruption")
    assert h.invoke() == (1, "held saved run authority\n")
    assert list(h.account.active.values()) == [attempt] and not h.seen("launch")


@pytest.mark.parametrize("reason", ["capture", "close-ruling", "debit", "edited", "staged", "replaced"])
def test_pr190_round14_preparation(story, reason):
    close = reason == "close-ruling"
    s = refresh_seed(story(), prefixes={3: [P1, P2]} if close else {})
    h = ResumeHost(s, (3,), 1)
    slug = s.slugs[3]
    root = refresh_checkout(h, slug)
    manifest = root / s.folder(3) / "evidence" / ("close" if close else P1) / "inputs.json"
    grant = h.bindings[slug]
    if reason == "capture":
        refresh_grant(grant, limits=dict(grant.read()["limits"], capture=0))
    elif close:
        refresh_grant(grant, auto=False)
        h.denied.add((slug, reason))
    elif reason == "debit":
        h.cost[slug, "capture"] = grant.read()["limits"]["capture"]
    else:
        def deny_after_change(name, stage):
            if stage != "prepare":
                return True
            if reason == "edited":
                manifest.write_bytes(b"owner changes")
            elif reason == "staged":
                git(root, "add", str(manifest))
            else:
                replacement = manifest.with_suffix(".tmp")
                replacement.write_bytes(manifest.read_bytes())
                replacement.replace(manifest)
            return False
        h.grant_check = deny_after_change
    code, report = h.invoke()
    assert not h.errors and not h.seen("receipt") and not h.cost[slug, "controller"]
    if reason in ("edited", "staged", "replaced"):
        assert code == 1 and h.account.active and manifest.exists()
        assert not h.seen("release")
    else:
        assert code == 0 and "wait " + ("capture" if reason == "debit" else reason) in report
        assert not manifest.exists() and not git(root, "status", "--porcelain")
        assert not h.account.active and len(h.seen("release")) == 1


def test_pr190_round14_base(story):
    from test_process_roadmap_dispatch import replay
    s = story()
    s.items[2]["base"] = {"ref": "refs/heads/main"}
    refresh_seed(s)
    git(s.root, "branch", "-f", s.items[2]["ref"][11:], s.proofs["contract"]["record"]["revision"])
    h = ResumeHost(s, (2,), 1)
    preview = replay(h, s.slugs[2])
    assert preview["phases"].startswith("wait,") and preview["next"] == "reconcile-base"
    code, report = h.invoke()
    assert code == 0 and "wait base" in report and "next=reconcile-base" in report and not h.seen("launch")


def test_pr190_round14_preinstalled_artifact(story):
    s = refresh_seed(story(), finished=(0, 1, 2, 3, 4), prefixes={5: [P1, P2]})
    h = ResumeHost(s, (5,), 1)
    slug = s.slugs[5]
    root = refresh_checkout(h, slug)
    before = git(root, "rev-parse", "HEAD")
    installed, copied = s.data["inputs"][-2:]
    proof = s.proofs[installed["output"]]
    dest = root / installed["dest"]
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(refresh_bytes(s.root, proof["record"]["revision"], proof["path"]))
    commit(root, "install verified input before launch")
    s.by_tip[git(root, "rev-parse", "HEAD")] = deepcopy(s.by_tip[before])
    original = dest.stat()
    h.denied.add((slug, "prepare"))
    code, report = h.invoke()
    assert code == 0 and "wait prepare" in report and not h.account.active
    assert os.path.samestat(original, dest.stat()) and not (root / copied["dest"]).exists()
    assert not git(root, "status", "--porcelain")


@pytest.mark.parametrize("case", ["noop", "partial"])
def test_pr190_round17_refusal(story, case):
    s = refresh_seed(story())
    h = ResumeHost(s, (3,), 1)
    slug = s.slugs[3]
    refresh_checkout(h, slug)
    grant = h.bindings[slug]
    if case == "partial":
        h.cost[slug, "controller"] = grant.read()["limits"]["controller"]
    else:
        refresh_grant(grant, limits=dict(capture=1, controller=1, repair=0, review=1, commit=1))
        h.faults[slug, "ask-repair"] = True
        peer = h.peer
        h.peer = lambda slug, unit=None, file=None: peer(slug, unit=unit, file=None)
    code, report = h.invoke()
    assert code == 1 and "held" in report and h.account.active
    assert h.cost[slug, "capture"] == 1
    assert any(r["status"] == "completed" for r in h.usage(slug)) == (case == "noop")
    charges = deepcopy(h.charges)
    assert h.invoke()[0] == 1
    assert h.charges == charges and len(h.account.debits) == 1
    assert not h.errors and not h.seen("receipt") and not h.seen("release")


@pytest.mark.parametrize("case", ["held", "overlap", "duplicate", "invalid"])
def test_pr190_round19_status(story, capsysbinary, case):
    s = story()
    s.early()
    live = s.observer["live"]
    slug = s.slugs[5]
    live["held"] = dict(held=[slug], overlap=[s.slugs[3]], duplicate=[slug, slug], invalid=slug)[case]
    out = checked(s, capsysbinary, "status")
    fields = row(out, s, 5)
    if case == "held":
        assert fields["worker"] == "held" and "1:held" in fields["waits"]
        assert fields["next"] == "reconcile-effects"
    else:
        assert "live=unavailable" in out and fields["worker"] == "?"


@pytest.mark.parametrize("flag", ["--help", "-h"])
def test_help_prints_usage_without_reading_a_roadmap(tmp_path, flag):
    import subprocess
    result = subprocess.run([sys.executable, "-I", "-B", str(ENTRY), flag], cwd=tmp_path,
                            capture_output=True, text=True)
    assert result.returncode == 0, result.stderr
    assert result.stderr == ""
    assert result.stdout.startswith("usage: roadmap.py NAME [preview|status|run|resume]")
    assert "--harness" in result.stdout and "--select" in result.stdout and "--workers" in result.stdout


def test_a_help_flag_after_the_name_is_still_an_invalid_option(tmp_path, capsys):
    main = runpy.run_path(str(ENTRY))["main"]
    os.chdir(tmp_path)
    assert main([NAME, "--help"]) == 2
    assert capsys.readouterr().err == "error invalid-option\n"


# Issue 248, P01–P02. The project and expected rows are independent of milestone files.
NUMBERED = tuple(f"17.{i}" for i in range(1, 7))
PHASE_LIST = ",".join(NUMBERED)
BASE_PHASE = "16.5"


def phase_block(key, deps, title="Example", slug=None, status="not_started"):
    return (f"\n## Phase {key}: {title}\n\n- **Slug:** {slug or 'example-' + key.split('.')[-1]}\n"
            f"- **Status:** {status}\n- **Depends on:** {deps}\n")


def phase_proof(s, path):
    return dict(kind="ordinary", transition=s.head, revision=s.head,
                report_sha256=digest(s.roadmap.read_bytes()),
                outputs={path: ["100644", git(s.root, "rev-parse", f"{s.head}:{path}")]})


@pytest.fixture
def numbered(tmp_path, monkeypatch, story, capsysbinary):
    def build(provider="dvtp", harness="codex", planning=".planning", variant=None):
        root = tmp_path / "home/project"
        root.mkdir(parents=True)
        monkeypatch.setenv("HOME", str(root.parent))
        monkeypatch.chdir(root)
        git(root, "init", "--template=", "-qb", "main")
        git(root, "config", "gc.auto", "0")
        git(root, "config", "maintenance.auto", "false")
        route = dict(version=1, workflow="phase", providers={harness: provider},
                     delivery={k: "plugin" if k == harness else "disabled" for k in ("codex", "claude")})
        config = write(root, ".devtools/workflow-routing.json", json.dumps(route))
        write(root, ".devtools/phase_tool.settings.json", json.dumps(dict(planning_dir=planning)))
        deps = (BASE_PHASE, BASE_PHASE, "17.2", BASE_PHASE, BASE_PHASE, ", ".join(NUMBERED[:5]))
        body = "# Roadmap\n" + phase_block(BASE_PHASE, "none", "Baseline", "baseline")
        roadmap = write(root, f"{planning}/ROADMAP.md", body + "".join(map(phase_block, NUMBERED, deps)))
        state = write(root, f"{planning}/STATE.md", '---\ncompleted_phases: ""\ncurrent_phase: 17.1\n'
                      'phase_status: not_started\nbase_branch: main\n---\n')
        native = variant in ("native", "governed")
        removed = write(root, "src/removed.py", "old") if variant == "deleted" else None
        if variant != "root":
            commit(root, "before baseline")
            project = git(root, "rev-parse", "HEAD")
        if removed:
            removed.unlink()
        roadmap_text, state_text = roadmap.read_text(), state.read_text()
        write(root, "src/base.py", "base\n")
        if variant == "draft":
            draft_catalog(root, provider)
        if native:
            # The observer replays the checks. Retain their public Git bindings here.
            unit = dict(project=project, planning_dir=planning, phase=BASE_PHASE)
            marker = write(roadmap.parent, "16.5-DVT-VERIFICATION.json",
                           json.dumps(dict(unit, format="roadmap-verification/1")))
            roadmap.write_text(roadmap_text.replace("not_started", "verified", 1))
            state.write_text(state_text.replace("17.1", BASE_PHASE).replace("not_started", "verified"))
            if variant == "governed":
                write(root, ".devtools/governed-completion.json", "{}\n")
            commit(root, "verify baseline")
            parent = git(root, "rev-parse", "HEAD")
            report = dict(unit, format="phase-verification/1", scope="phase-16.5", revision=parent,
                          approval_sha256=digest(marker.read_bytes()))
            receipt = write(roadmap.parent, "phases/16.5-baseline/16.5-EVIDENCE/attestation.json",
                            json.dumps(report))
            if variant == "governed":
                write(roadmap.parent, "16.5-DVT-COMPLETION.json", json.dumps(dict(
                    format="governed-completion/1", revision=parent, attestation_sha256=digest(receipt.read_bytes()))))
        roadmap.write_text(roadmap_text.replace("not_started", "complete", 1))
        state.write_text(state_text.replace('""', BASE_PHASE))
        commit(root, "complete baseline")
        if variant == "root":
            project = git(root, "rev-parse", "HEAD")
        s = SimpleNamespace(root=root, project=project, head=git(root, "rev-parse", "HEAD"),
                            roadmap=roadmap, state=state, config=config, harness=harness, cap=capsysbinary)
        s.entry = refresh_install(SimpleNamespace(root=root.parent), provider)
        s.api = runpy.run_path(str(s.entry))
        proofs = {BASE_PHASE: phase_proof(s, "src/base.py")}
        if native:
            s.marker, s.receipt = marker, receipt
            proofs[BASE_PHASE].update(kind="native", revision=parent, report_sha256=digest(receipt.read_bytes()))

        # The verifier binds an ordinary approval to the root commit, phase, transition and observation tip.
        def verify(phase, transition, tip):
            if phase in proofs and tip == s.head and proofs[phase]["transition"] == transition:
                return dict(project=project, phase=phase, transition=transition, tip=tip, decision="approved")

        s.host = dict(head=s.head, proofs=proofs, verify=verify, gates=dict.fromkeys(NUMBERED, "clear"),
                      scopes={key: [f"src/p{i}/"] for i, key in enumerate(NUMBERED, 1)},
                      live=dict(status="current", free=4, active=[], held=[], paths=[]))
        return s
    return build


def phase_call(s, *args, selection=PHASE_LIST, host=None, error=None, prefix=(), launcher=False):
    global GUARD
    import subprocess
    from unittest.mock import Mock

    argv = [*prefix, "--phases", selection, *args, "--harness", s.harness]
    before = feature_snapshot(s.root.parent)
    attempted, supervisor = [], Mock()
    if not getattr(audit, "installed", False):
        sys.addaudithook(audit)
        audit.installed = True
    try:
        if launcher:
            result = subprocess.run([s.entry.parents[3] / "bin/dvt-python", "-I", "-B", s.entry, *argv],
                                    capture_output=True, env=dict(os.environ, DVT_PYTHON=sys.executable))
            code, out, err = result.returncode, result.stdout, result.stderr
        else:
            GUARD = (s.root.parent, attempted)
            code = s.api["main"](argv, observer=host, supervisor=supervisor)
            out, err = s.cap.readouterr()
    finally:
        GUARD = None
        assert not attempted and not supervisor.mock_calls
        assert feature_snapshot(s.root.parent) == before
    assert PRIVATE.encode() not in out + err and b"../escape" not in out + err
    assert (code, err) == ((2, f"error {error}\n".encode()) if error else (0, b"")), out
    assert not error or not out
    return out.decode()


@pytest.mark.parametrize("provider", ["dvtm"])
@pytest.mark.parametrize("harness", ["codex", "claude"])
def test_selected_phase_preview(numbered, provider, harness):
    s = numbered(provider, harness)
    header = f"preview phases={PHASE_LIST} head={s.head} live=unavailable free=? authority=unchecked\n"
    root = "state=not_started graph=eligible recorded=16.5 verified=- waiting=-"
    wait = "state=not_started graph=waiting recorded=- verified=- waiting="
    unknown = " scope=? conflict=- slot=? worker=? holds="
    early = root + unknown + "proof,scope,capacity next=verify\n"
    late = unknown + "dependency,scope,capacity next=wait\n"
    ordinary = (header + f"17.1 {early}17.2 {early}17.3 {wait}17.2{late}17.4 {early}17.5 {early}"
                f"17.6 {wait}17.1,17.2,17.3,17.4,17.5{late}")
    assert phase_call(s, "preview", launcher=True) == ordinary
    assert phase_call(s, "preview") == phase_call(s) == ordinary
    assert phase_call(s, "status") == ordinary.replace("preview", "status", 1)

    def offer(n, slot):
        return (f"17.{n} state=not_started graph=eligible recorded=16.5 verified=16.5@{s.head} waiting=- "
                f"scope=src/p{n}/ conflict=- slot={slot} worker=idle holds=- next=request-authority\n")

    current = header.replace("unavailable free=?", "current free=4")
    blocked = " conflict=- slot=- worker=idle holds=dependency next=wait\n"
    third = f"17.3 {wait}17.2 scope=src/p3/{blocked}"
    last = f"17.6 {wait}17.1,17.2,17.3,17.4,17.5 scope=src/p6/{blocked}"
    expected = current + offer(1, 1) + offer(2, 2) + third + offer(4, 3) + offer(5, 4) + last
    assert phase_call(s, host=s.host) == expected
    assert phase_call(s, "status", host=s.host) == expected.replace("preview", "status", 1)
    for ids in (PHASE_LIST, ",".join(reversed(NUMBERED))):
        assert phase_call(s, "preview", selection=ids, host=s.host) == expected
    assert phase_call(s, "preview", selection="17.3,17.2", host=s.host) == (
        current.replace(PHASE_LIST, "17.2,17.3") + offer(2, 1) + third)


def phase_rows(output):
    return {key: dict(field.split("=", 1) for field in fields)
            for key, *fields in (line.split() for line in output.splitlines()[1:])}


def phase_save(s, message):
    commit(s.root, message)
    s.host["head"] = s.head = git(s.root, "rev-parse", "HEAD")


def numbered_supervisor(s, api, keys=NUMBERED[:1]):
    from test_usage_controller import MODEL

    git(s.root, "branch", "integration")
    graph = [(BASE_PHASE, []), *zip(NUMBERED, [[BASE_PHASE], [BASE_PHASE], ["17.2"],
                                             [BASE_PHASE], [BASE_PHASE], list(NUMBERED[:5])])]
    common = digest(os.fsencode((s.root / ".git").resolve()))
    provider = json.loads(s.config.read_text())["providers"][s.harness]
    grant = dict(workflow="phase", project=s.project, common_sha256=common, base=s.head,
                 provider=provider, harness=s.harness, selected=list(keys), workers=1, auto=True,
                 run_id="run-248", integration_ref="refs/heads/integration", graph_sha256=api.fingerprint(graph),
                 schedule={})
    bindings, schedules, operations = {}, {}, []
    for key in keys:
        tree = str(s.root.parent / f"worker-{key}")
        branch = f"phase/{key}-example"
        route = dict(repo=tree, branch=branch, producer="controller", state=tree + "-state",
                     trace_root=tree + "-traces", executable=sys.executable, version="0.177.4",
                     model=MODEL, reviews=2, max_turns=4, timeout=30)
        selection = dict(scope="roadmap", phase=key, phases=[key], milestone=None, provider=provider,
                         harness=s.harness, verification=dict(native=True, capture=True, review=True, refactoring=True))
        bindings[key] = dict(project=s.project, common_sha256=common, phase=key, run_id=grant["run_id"],
                             agent="worker-" + key, account="fixture", enforce_paths=True, create=True, checkout=tree,
                             ref="refs/heads/" + branch, paths=s.host["scopes"][key], route=route, selection=selection,
                             folder=f".planning/phases/{key}-example-{key[-1]}",
                             limits=dict(capture=1, controller=1, repair=0, review=1, commit=1))
        schedules[key] = dict(requirements={"fixture": "focus " + key},
                              regression="full" if key == NUMBERED[-1] else "regression " + key)
        grant["schedule"][key] = api.fingerprint(schedules[key])

    def setup(ticket):
        git(s.root, "worktree", "add", "-qb", ticket["ref"][11:], ticket["checkout"], ticket["tip"])
        return True

    def execute(operation="run"):
        options = dict(workers=grant["workers"], auto=True) if operation == "run" else dict(run_id=grant["run_id"])
        return api.execute_phases(s.root, ",".join(keys), harness=s.harness, operation=operation,
                                  supervisor=host, **options)

    def unexpected(*args):
        pytest.fail("unexpected phase effect")

    host = SimpleNamespace(run_grant=lambda: grant, binding=bindings.get, execute=execute,
                           schedules=schedules, operations=operations,
                           verify=s.host["verify"], phase_observation=lambda head: s.host,
                           saved_run=lambda name: dict(grant=grant, exclusive=True, operations=operations),
                           reserve=unexpected, setup=setup, launch=unexpected, attach=unexpected,
                           wait=lambda handles: dict(attempt=handles[0]), stopped=lambda handle: True,
                           replay=lambda ticket, commits, live: not commits and not live,
                           completion=lambda t: dict(attempt=t["attempt"], settled=True, result="wait", reason="review"),
                           release=unexpected, prepare_integration=unexpected, verify_integration=unexpected)
    return host


@pytest.mark.parametrize("known", [True, False])
def test_selected_phase_ownership(numbered, dispatch_api, known):
    s = numbered()
    host = numbered_supervisor(s, dispatch_api)
    def book():
        return dispatch_api.companions()[1].roadmap_book(s.root / ".git")

    events = []
    owner = s.project + "/roadmap-phase-17-1"

    def reserve(ticket):
        row = book()["owners"][owner]
        assert row["state"] == "reserved" and row["unit"] == "phase-1"
        assert ticket["pins"][BASE_PHASE] == s.host["proofs"][BASE_PHASE]
        assert ticket["phase"] == "17.1" and ticket["grant"]["run_id"] == "run-248"
        assert ".planning/STATE.md" in ticket["shared"] and ".planning/STATE.md" not in row["paths"]
        events.append("reserve")
        return "slot"

    def launch(ticket):
        assert book()["owners"][owner]["state"] == "active"
        events.append("launch")
        return ticket["attempt"]

    host.reserve, host.launch, host.release = reserve, launch, events.append
    host.stopped = lambda handle: True if known else None
    main = runpy.run_path(str(ENTRY))["main"]
    code = main(["--phases", "17.1", "run", "--auto", "--workers", "1", "--harness", "codex"], supervisor=host)
    assert code == (0 if known else 1), s.cap.readouterr()
    assert events == ["reserve", "launch"] + (["slot"] if known else [])
    if known:
        assert not book()["owners"]
    else:
        assert book()["owners"][owner]["state"] == "held"
    assert git(s.root, "rev-parse", "integration") == s.head


def phase_marker(s, host, key):
    binding = host.binding(key)
    verify = binding["selection"]["verification"]
    return dict(project=s.project, phase=key, planning_dir=".planning", **host.schedules[key],
                format="roadmap-verification/1", driver="codex", branch=binding["route"]["branch"],
                base=s.head, base_branch="main", capture=verify["capture"], review=verify["review"],
                refactoring=verify["refactoring"], dec="DEC-000", context_sha256=digest(b"fixture"))


def numbered_integration(s, api, keys=NUMBERED[:1], *, reverse=False):
    host = numbered_supervisor(s, api, keys)
    host.accepted, host.released, host.tickets = {}, [], []
    host.reserve, host.release = lambda t: t["phase"], host.released.append
    host.replay = lambda ticket, commits, live: len(commits) == 2 and not live
    host.phase_observation = lambda head: dict(s.host, head=head, accepted=host.accepted)

    def complete(root, key):
        roadmap, state = root / ".planning/ROADMAP.md", root / ".planning/STATE.md"
        body = roadmap.read_text()
        start = body.index(f"## Phase {key}:")
        roadmap.write_text(body[:start] + body[start:].replace("not_started", "complete", 1))
        state.write_text(state.read_text().replace(BASE_PHASE, f"{BASE_PHASE},{key}"))

    def launch(ticket):
        host.tickets.append(ticket)
        key, root = ticket["phase"], Path(ticket["checkout"])
        product = f"src/p{key[-1]}/out"
        unit = dict(project=s.project, phase=key, planning_dir=".planning")
        approval = write(root, f".planning/{key}-DVT-VERIFICATION.json", json.dumps(dict(phase_marker(s, host, key), dec=ticket["dec"])))
        with (root / ".planning/DECISIONS.md").open("a") as register:
            register.write(f"| {ticket['dec']} | today | verification {key} {digest(approval.read_bytes())} | ok | owner approved |\n")
        write(root, product, key)
        commit(root, "tested revision")
        tested = git(root, "rev-parse", "HEAD")
        def finish():
            report = dict(unit, format="phase-verification/1", scope="phase-" + key, revision=tested,
                          approval_sha256=digest(approval.read_bytes()))
            folder = host.binding(key)["folder"]
            receipt = write(root, f"{folder}/{key}-EVIDENCE/attestation.json", json.dumps(report))
            complete(root, key)
            commit(root, "native completion")
            s.host["proofs"][key] = dict(kind="native", transition=git(root, "rev-parse", "HEAD"), revision=tested,
                                        report_sha256=digest(receipt.read_bytes()),
                                        outputs={product: ["100644", git(root, "rev-parse", "HEAD:" + product)]})
        if getattr(host, "pause_testing", False):
            host.finish_testing = finish
        else:
            finish()
        return ticket["attempt"]

    def prepare(ticket, parent, proof):
        topic = proof["transition"]
        tree = topic + "^{tree}"
        if parent != ticket["tip"]:
            # Bring just this sibling's product and evidence onto the live parent.
            key = ticket["phase"]
            root = s.root.parent / ("merge-" + key)
            git(s.root, "worktree", "add", "-q", "--detach", root, parent)
            git(root, "checkout", topic, "--", *proof["outputs"], host.binding(key)["folder"],
                f".planning/{key}-DVT-VERIFICATION.json")
            decisions = ".planning/DECISIONS.md"
            with (root / decisions).open("a") as register:
                register.write(git(root, "show", topic + ":" + decisions).splitlines()[-1] + "\n")
            complete(root, key)
            git(root, "add", ".planning")
            tree = git(root, "write-tree")
        left, right = (topic, parent) if reverse else (parent, topic)
        merge = git(s.root, "-c", "user.name=t", "-c", "user.email=t@example.com", "commit-tree",
                    tree, "-p", left, "-p", right, "-m", "integrate")
        host.accepted[ticket["phase"]] = dict(merge=merge, proof=proof, pins=ticket["pins"],
                                              start=ticket["tip"], attempt=ticket["attempt"])
        return merge

    def verify(phase, transition, tip):
        proof = s.host["proofs"][phase]
        return dict(phase=phase, project=s.project, transition=transition, tip=tip,
                    decision="replayed" if phase in keys else "approved", report_sha256=proof["report_sha256"])

    host.launch, host.prepare_integration, host.verify = launch, prepare, verify
    host.verify_integration = lambda t, parent, topic, merge: host.accepted[t["phase"]]["merge"] == merge
    host.completion = lambda ticket: s.host["proofs"][ticket["phase"]]
    return host


@pytest.mark.parametrize("reverse", [False, True])
def test_selected_phase_integration(numbered, dispatch_api, reverse):
    s = numbered()
    host = numbered_integration(s, dispatch_api, reverse=reverse)
    code, report = host.execute()
    assert "17.1" in host.accepted and code == int(reverse), report
    assert host.released == ([] if reverse else ["17.1"])
    assert git(s.root, "rev-parse", "integration") == (s.head if reverse else host.accepted["17.1"]["merge"])
    assert git(s.root, "rev-parse", "main") == s.head


@pytest.mark.parametrize("valid", [True, False])
def test_selected_phase_integrated_regression(numbered, dispatch_api, valid):
    s = numbered()
    a, b = NUMBERED[:2]
    host = numbered_integration(s, dispatch_api, (a, b))
    host.run_grant().update(workers=2, integrated_regression="full suite")
    calls = []
    host.preflight = lambda t, revision: revision == host.accepted[b]["merge"]

    def run(request, *, replay):
        calls.append((request, replay))
        return dict(request, exit=0, revision=request["revision"] if valid else s.head)

    host.integrated_regression = run
    code, report = host.execute()
    assert code == int(not valid), report
    assert calls == [(dict(run_id=host.run_grant()["run_id"], revision=host.accepted[b]["merge"],
                           command="full suite"), False)]
    assert git(s.root, "rev-parse", "integration") == host.accepted[b if valid else a]["merge"]


DRAFT_CHECKS = dict(procedural="fixture", skip=dict.fromkeys(("ontology", "broader-tests", "extra-review"),
                    dict(reason="focused fixture", risk="local coverage only")), query="read note", test_files=["src/base.py"], red="wrong note", test=[sys.executable, "-I", "-c",
                    "from pathlib import Path; assert Path('note.txt').read_text() == 'measured', 'wrong note'"])


def draft_catalog(root, provider, workflow="phase"):
    index = ROOT / "plugins" / provider / "skills/components/scripts/components_index.py"
    write(root, "docs/components/COMPONENTS.md",
          "### core.reader\n- does: Read the note.\n- verbs: read note\n- status: canonical\n- modules: src/\n")
    subprocess.run([sys.executable, index, "write"], cwd=root, check=True)
    from test_commit_install import install
    installed = install(root, "--prepare-manual", script=index.parents[2] / "commit-checks/scripts/install.py")
    assert installed.returncode == 0, installed.stderr
    git(root, "add", ".")
    probes = dict(version=1, cases=[dict(component="core.reader", positive="read note", negative="unrelated")])
    subprocess.run([sys.executable, index, "workflow-check", "--workflow", workflow, "--target", "draft",
                    "--scope-from-index", "--verify-stdin"], cwd=root, check=True, input=json.dumps(probes).encode())


def resume_draft(api, ctx, producer, draft):
    class Attached(BaseException):
        pass

    def poll(handles, timeout):
        assert sorted(handles) == sorted([producer.handle, draft.handle])
        raise Attached

    ctx.host.attach = lambda ticket: ticket["attempt"]
    ctx.host.regression_stopped = lambda ticket: False
    ctx.host.poll_workers = poll
    ops = [dict(ticket=producer.ticket, slot=producer.slot, state="stopped", settled=True, detached=True),
           dict(ticket=draft.ticket, slot=draft.slot, state="live")]
    with pytest.raises(Attached):
        api.coordinate(ctx, operations=ops)
    del ctx.host.poll_workers  # The reattachment-only poll stub raises Attached.
    ctx.host.regression_stopped = lambda ticket: True


def run_draft(t, host, provider, monkeypatch):
    child = t["draft"]["target"]
    route = host.binding(child)["route"]
    private = Path(route["executable"]).parent
    scratch = Path(t["checkout"])
    from test_usage_progress import AutomaticSupervisor
    for module in ("usage_controller", "usage_accounting", "usage_capture"):
        monkeypatch.delitem(sys.modules, module, raising=False)
    worker = runpy.run_path(str(ROOT / "plugins" / provider / "skills/process-roadmap/scripts/worker.py"))
    controller = worker["controller"]()
    monkeypatch.setattr(controller, "qualification_root", lambda: private / "proofs")
    monkeypatch.chdir(scratch)
    write(scratch, "note.txt", "before")
    for name, folder in t["draft"]["storage"].items():
        assert folder != route[name]
        Path(folder).mkdir(mode=0o700)
    config = dict(route, repo=str(scratch), branch=t["ref"][11:], **t["draft"]["storage"])
    write(private, "peer.json", json.dumps(dict(config, automatic=True, edit=False, account=PRIVATE,
          private=PRIVATE, log=str(private / "rpc"), fault="", edit_path="note.txt", text="measured")))
    walk = AutomaticSupervisor(SimpleNamespace(route=config), host.binding(child)["selection"])
    milestone, phase = ("roadmap." + child, "phase-17") if "phase" == t["grant"].get("workflow") else (child, P1)
    walk.work = lambda *args: dict(milestone=milestone, phase=phase, purpose="implementation",
                                   files=["note.txt"], reviews=0, prompt=PRIVATE + (" core.reader" if "reuse" in checks else ""))
    for name in ("state", "receipt", "reconcile", "preview_work", "qualification_status", "work"):
        setattr(host, name, getattr(walk, name))
    checks, charges = [], []
    host.authorize = lambda *args: True
    def stage(name, unit, data):
        if name == "tools":
            assert data["ontology"]["risk"] == "local coverage only" and data["green"] == "verified"
        checks.append(name)
        if name == "reuse":
            assert "core.reader" in data
        if name == "brief":
            assert "core.reader" in data["prompt"]
        return True
    host.stage = stage
    host.debit = lambda *args: charges.append(args) is None
    supervisor = worker["DraftSupervisor"](t, None, None, host, controller)
    result = supervisor.run()
    assert result["result"] == "draft" and (scratch / "note.txt").read_text() == "measured"
    assert checks == ["reuse", "prepare", "ready", "gates", "tools"]
    assert [a[2] for a in charges] == ["capture", "controller"] * 2
    assert len({a[-1] for a in charges}) == 4
    assert all(a[1] == t["phase"] for a in charges)
    assert not git(scratch, "diff", "--cached", "--name-only")
    assert supervisor.pins["src/base.py"] == digest((scratch / "src/base.py").read_bytes())
    tools = controller.Checks(SimpleNamespace(route=config, host=host, authorize=lambda *a: True), child, DRAFT_CHECKS)
    with pytest.raises(controller.Blocked, match="red"):
        tools.test(red=True)
    write(scratch, "note.txt", "wrong")
    with pytest.raises(controller.Blocked, match="green"):
        tools.test()
    write(scratch, "note.txt", "measured")
    return result


@pytest.mark.parametrize("provider", ["dvtm"])
def test_downstream_draft(numbered, dispatch_api, provider, monkeypatch):
    from test_process_roadmap_dispatch import make_peer

    # The source dispatcher and installed workers run in separate processes in production.
    for name in ("usage_controller", "usage_accounting", "usage_capture"):
        monkeypatch.delitem(sys.modules, name, raising=False)
    s = numbered(provider=provider, variant="draft")
    parent, child = NUMBERED[1:3]
    s.host["scopes"][child] = ["note.txt"]
    host = numbered_integration(s, dispatch_api, NUMBERED)
    host.pause_testing = True
    host.run_grant().update(workers=2, provider=provider)
    for phase in NUMBERED:
        host.binding(phase)["selection"]["provider"] = provider
    private = s.root.parent
    host.binding(child)["checks"] = DRAFT_CHECKS
    host.binding(child)["limits"].update(capture=4, controller=4)
    route = host.binding(child)["route"]
    peer = Path(make_peer(private))
    peer.write_text(peer.read_text().replace("signal.alarm(12)", 'signal.alarm(options["timeout"])'))
    route.update(executable=str(peer), timeout=120)
    for name in ("state", "trace_root"):
        Path(route[name]).mkdir(mode=0o700)
    host.reserve = lambda t: t["phase"]
    start = host.launch
    host.launch = lambda t: start(t) if t["phase"] == parent else t["attempt"]
    host.replay = lambda t, history, live: len(history) in (1, 2) and not live
    ctx = dispatch_api.PhaseContext(s.root, s.harness, ",".join(NUMBERED), 2, host)
    ctx.bind(host.run_grant(), starting=True)
    slug = next(slug for slug, phase in ctx.selected.items() if phase == parent)
    launch = ctx.admit(ctx.observe(), slug, P1)
    ticket = launch.ticket
    root = Path(ticket["checkout"])
    tip = git(root, "rev-parse", "HEAD")
    active, retained, sent = {ticket["attempt"]: launch}, [], set()
    host.poll_workers = lambda handles, timeout: None
    host.progress = lambda handle: dict(stage="local-close", revision=tip, idle_seconds=0,
                                        mvp=dict(case="read note", expected="measured", observed="measured"),
                                        implementation_seconds=60, elapsed_seconds=130)
    host.intervene = lambda *args: None
    host.retain_draft = lambda t, keep: retained.append(keep) is None
    host.release = lambda slot: True
    lookup = host.binding
    assigned = False
    pins = []
    host.binding = lambda key: lookup(key) if assigned or key != child else None

    def prepare(source, slug, key, pin):
        nonlocal assigned
        pins.append(pin)
        if len(pins) == 1:
            return "pending"
        assigned = key == child and pin == tip and s.host["gates"][child] == "clear"
        return assigned

    host.saved_draft = lambda *a: None
    host.prepare_draft = prepare
    for gate, free, count in (("blocked", 4, 1), ("clear", 0, 1), ("clear", 4, 1),
                              ("clear", 4, 2), ("clear", 4, 2)):
        s.host["gates"][child] = gate
        s.host["live"]["free"] = free
        queue = []
        dispatch_api.wait_event(ctx, active, sent, queue)
        for source, revision in queue:
            dispatch_api.start_downstream(ctx, source, revision, active, sent)
        assert len(active) == count
    assert pins == [tip, tip]
    draft = list(active.values())[-1]
    t = draft.ticket
    scratch = Path(t["checkout"])
    assert (scratch / "src/p2/out").read_text() == parent
    resume_draft(dispatch_api, ctx, launch, draft)
    with monkeypatch.context() as child_process:
        result = run_draft(t, host, provider, child_process)
    host.completion = lambda t: result
    saved = []
    host.retain_draft = lambda d, keep: (saved.append((d, result)), retained.append(keep))[-1] is None
    host.finish_testing()  # producer closes before private settlement
    dispatch_api.check_draft(ctx, t)
    dispatch_api.finish_draft(ctx, draft.ticket, draft.slot)
    assert retained == [True]
    assert git(s.root, "rev-parse", "integration") == s.head
    assert not Path(host.binding(child)["checkout"]).exists()
    host.saved_draft = lambda *args: saved[0]
    host.completion = lambda t: s.host["proofs"][parent]
    ctx.finish(ticket, launch.slot)
    successor = next(slug for slug, phase in ctx.selected.items() if phase == child)
    normal = ctx.admit(ctx.observe(), successor, P1)
    assert dispatch_api.offer_draft(ctx, normal.ticket)
    parked = Path(saved[0][0]["checkout"])
    write(parked, "note.txt", "changed after checks")
    assert not dispatch_api.offer_draft(ctx, normal.ticket)
    write(parked, "note.txt", "measured")
    with monkeypatch.context() as child_process:
        for name in ("usage_controller", "usage_accounting", "usage_capture"):
            child_process.delitem(sys.modules, name, raising=False)
        w = runpy.run_path(str(ROOT / "plugins" / provider / "skills/process-roadmap/scripts/worker.py"))
        child_process.chdir(normal.ticket["checkout"])
        from test_usage_progress import AutomaticSupervisor
        binding = host.binding(child)
        target = Path(normal.ticket["checkout"])
        host.replay = lambda t, history, live: True
        walk = AutomaticSupervisor(SimpleNamespace(route=route), binding["selection"])
        host.state, host.receipt, host.review = walk.state, walk.receipt, walk.review
        host.preview_work = lambda *a: pytest.fail("second coding turn")
        charges, accepted = [], []
        host.debit = lambda *args: charges.append(args[2]) is None
        def stage(name, unit, proof):
            if name == "tools":
                assert proof["commit checks"] == proof["dedup search"] == "verified"
                assert any("component index exited 0" in line for line in proof["policy"])
            if name == "ready":
                write(target, binding["folder"] + f"/{child}-01-PLAN.md", "<tasks>\n### build\n- **files:** note.txt\n</tasks>\n")
                write(target, f".planning/{child}-DVT-VERIFICATION.json", json.dumps(dict(phase_marker(s, host, child), dec=normal.ticket["dec"])))
                commit(target, "approved plan")
            if name == "gates":
                assert Path("note.txt").read_text() == "measured"
                commit(target, "tested revision")
            if name == "attest":
                accepted.append(proof)
            if name == "local-close":
                write(target, binding["folder"] + "/result.md", "done")
                commit(target, "local close")
                return walk.stage(name, unit)
            return True
        host.stage = stage
        adapter = w["PhaseSupervisor"](normal.ticket, route, binding["selection"], host, w["controller"]())
        ranges = []
        original = adapter.api.Checks.commits
        def traced(self, base, tip):
            ranges.append((base, tip))
            return original(self, base, tip)
        child_process.setattr(adapter.api.Checks, "commits", traced)
        adapter.api._Progress(route, adapter.selection, adapter).run()
        head = git(target, "rev-parse", "HEAD")
        tested = git(target, "rev-parse", "HEAD^")
        assert ranges == [(normal.ticket["tip"], tested), (tested, head)]
        resumed = adapter.api.Checks(SimpleNamespace(host=adapter, route=route, authorize=lambda *a: True), child, DRAFT_CHECKS)
        assert resumed.base == normal.ticket["tip"] != head
        assert accepted == [result["proof"]] and charges == ["review", "commit"]
    write(root, "src/p2/out", "changed")
    commit(root, "changed input")
    assert not dispatch_api.offer_draft(ctx, dict(normal.ticket, tip=git(root, "rev-parse", "HEAD")))


@pytest.mark.parametrize("provider", ["dvtm"])
@pytest.mark.parametrize("adopt", [False, True], ids=["crash", "adopt"])
def test_named_draft(story, dispatch_api, provider, monkeypatch, adopt):
    from test_process_roadmap_dispatch import Host, seed

    s = story()
    write(s.writer, "src/base.py", "base\n")
    s.blob(".devtools/workflow-routing.json", dict(version=1, workflow="milestone",
           providers={"codex": provider}, delivery={"codex": "plugin", "claude": "disabled"}))
    write(s.writer, "src/producer.py", "VALUE = 0\n")
    draft_catalog(s.writer, provider, "milestone")
    a, b = s.slugs[1:3]
    for output in s.data["outputs"]:
        if output["from"] == a:
            output["unit"] = P1
    s.items[2]["base"] = {"ref": "refs/heads/main"}
    if adopt:
        # One real consumer phase followed by its normal milestone close.
        for unit in (P2, P3):
            del s.items[2]["writes"][unit]
        write(s.writer, s.plan(2), f"# {b}\n\n### Phase 1 · Example 1\n")
        for edge in s.data["inputs"]:
            if edge["to"] == b:
                edge.update(mode="artifact", dest=f"{s.folder(2)}/incoming/{edge['output']}.json")
                s.blob(edge["dest"], {"fixture": edge["output"]})
    seed(s, provider=provider, finished=(0,), scopes=[
        (1, P1, "exports/comparison/"), (1, P1, "src/producer.py"),
        (1, P1, "docs/components/verification.json"), (2, P1, "note.txt")])
    host = Host(s, (1, 2), 2, provider=provider)
    # Only the supervisor's unused checkout is eligible for a private launch.
    git(s.root, "worktree", "remove", host.binding(b)["checkout"])
    for slug in (a, b):
        host.bindings[slug].issue(dict(host.binding(slug), auto=True, create=True, checks=DRAFT_CHECKS))
    host.launch = lambda t: t["attempt"]
    host.saved_draft = host.completion = lambda *a: None
    host.prepare_draft = host.retain_draft = lambda *args: True
    ctx = dispatch_api.Context(s.root, NAME, "codex", [a, b], 2, host)
    launch = dispatch_api.admit((ctx, ctx.observe()), a, P1, host=host)
    t = launch.ticket
    prepared = []
    host.prepare_draft = lambda source, slug, unit, pin: prepared.append((slug, unit, pin)) or True
    dispatch_api.prepare_successors(ctx, ctx.observe(), t, set())
    assert prepared == [(b, P1, None)]
    root = Path(t["checkout"])
    for output in t["outputs"]:
        write(root, output["path"], encoded({"fixture": output["id"]}).decode())
    commit(root, "initial outputs")
    active = {t["attempt"]: launch}
    notices = set()
    first = git(root, "rev-parse", "HEAD")
    host.prepare_draft = lambda source, slug, unit, pin: prepared.append((slug, unit, pin)) or pin != first
    for _ in range(2):
        dispatch_api.start_downstream(ctx, t, first, active, notices)
    assert prepared == [(b, P1, None), (b, P1, first)] and len(active) == 1
    write(root, "src/producer.py", "VALUE = 1\n")
    draft_catalog(root, provider, "milestone")
    commit(root, "revised candidate")
    tip = git(root, "rev-parse", "HEAD")
    dispatch_api.start_downstream(ctx, t, tip, active, notices)
    assert len(active) == 2
    draft = list(active.values())[-1]
    assert draft.ticket["paths"] == ["note.txt"]
    resume_draft(dispatch_api, ctx, launch, draft)
    with monkeypatch.context() as child_process:
        result = run_draft(draft.ticket, host, provider, child_process)
    host.stopped = lambda handle: True
    # An unrelated producer edit must not erase a matching consumer patch.
    host.saved_draft = lambda *args: (draft.ticket, result)
    successor = dict(draft.ticket, tip=draft.ticket["draft"]["consumer"],
                     inputs=[dict(dest=o["path"], sha256=digest((root / o["path"]).read_bytes()), mode="artifact")
                             for o in t["outputs"]])
    assert dispatch_api.offer_draft(ctx, successor)
    successor["inputs"][0]["sha256"] = "0" * 64
    assert not dispatch_api.offer_draft(ctx, successor)
    if adopt:
        saved = []
        host.completion = lambda d: result
        host.retain_draft = lambda d, keep: saved.append((d, result)) if keep else pytest.fail("discard")
        dispatch_api.finish_draft(ctx, draft.ticket, draft.slot)
        host.saved_draft = lambda *args: saved[0]
        s.by_tip[tip] = deepcopy(s.by_tip[t["tip"]])
        s.writer = root
        s.accept(1, P1)
        with ctx.locked() as book:
            dispatch_api.match(book, t).update(state="yielding", result="wait", reason="review")
            ctx.publish(book)
        ctx.settle(launch, dict(attempt=t["attempt"]))
        target = Path(host.binding(b)["checkout"])
        git(s.root, "worktree", "add", "-q", target, host.binding(b)["ref"][11:])
        normal = ctx.admit(ctx.observe(), b, P1)
        ticket = normal.ticket
        for name in ("usage_controller", "usage_accounting", "usage_capture"):
            monkeypatch.delitem(sys.modules, name, raising=False)
        w = runpy.run_path(str(ROOT / "plugins" / provider / "skills/process-roadmap/scripts/worker.py"))
        monkeypatch.chdir(target)
        callbacks = SimpleNamespace(saved_draft=host.saved_draft, work=host.work)
        for name in ("authorize", "reconcile", "state", "receipt", "record_path", "review", "debit"):
            setattr(callbacks, name, lambda *args, op=name: host.operation(ticket, op, *args))
        callbacks.preview_work = lambda *args: pytest.fail("second coding turn")
        def stage(name, unit, data):
            if name == "attest":
                assert data == result["proof"]
                return True
            return host.operation(ticket, "stage", name, unit, data)
        callbacks.stage = stage
        owner = w["dispatch"].Worker(ticket, host)
        api = w["controller"]()
        adapter = w["Supervisor"](owner, host.routes[b], host.selections[b], callbacks, api)
        api._Progress(adapter.route, adapter.selection, adapter).run()
        assert owner.accepted and host.completed[b] == [P1, "close"]
        assert not host.cost[b, "controller"] and (target / "note.txt").read_text() == "measured"
        assert owner.finish("completed") == "completed"
        assert ctx.settle(normal, dict(attempt=ticket["attempt"]))["result"] == "completed"
        assert not host.account.active
        return
    host.completion = lambda d: dict(result, result="held")
    kept = []
    host.retain_draft = lambda d, keep: kept.append(keep) is None
    # The draft exited while the coordinator was down. Only the producer needs a handle.
    host.regression_stopped = lambda ticket: False
    attached = []
    host.attach = lambda ticket: attached.append(ticket["attempt"]) or ticket["attempt"]

    def stopped(handles, timeout):
        assert handles == [launch.handle] and kept == [False]
        with ctx.locked() as book:
            dispatch_api.match(book, t).update(state="yielding", result="wait", reason="review")
            ctx.publish(book)
        return dict(attempt=t["attempt"])

    host.poll_workers = stopped
    code, report = dispatch_api.coordinate(ctx, operations=[
        dict(ticket=t, slot=launch.slot, state="stopped", settled=True, detached=True),
        dict(ticket=draft.ticket, slot=draft.slot, state="stopped", settled=False)])
    assert code == 0 and attached == [t["attempt"]] and not host.account.active, report


def test_active_preparation_and_storage(dispatch_api, monkeypatch, tmp_path):
    api = dispatch_api
    times = iter(["0:01", "0:02", "0:02"])
    monkeypatch.setattr(subprocess, "run", lambda *a, **kw:
                        SimpleNamespace(stdout=f"77 42 {next(times)}\n88 12 0:18\n"))
    launch = SimpleNamespace(handle=SimpleNamespace(pid=42))
    sample = dict(stage="preparation", idle_seconds=1210, elapsed_seconds=1400)
    api.preparation_activity(launch, sample)
    live = api.preparation_activity(launch, sample)
    assert api.intervention(live, None) == "preparation-budget"
    launch.last_activity -= 1201
    assert api.intervention(api.preparation_activity(launch, sample), None) == "stalled"
    assert api.intervention(sample, None) == "stalled"

    # Model the 19.1 layout with a persistent checkout and a disposable ledger.
    stable = Path.home().resolve()
    ctx = SimpleNamespace(root=stable, common=stable, host=SimpleNamespace(run_dir=tmp_path))
    binding = dict(checkout=stable, route=dict(state=stable, trace_root=stable))
    with pytest.raises(api.Integration, match="persistent"):
        api.durable_storage(ctx, binding)
    ctx.host.run_dir = stable
    api.durable_storage(ctx, binding)
    binding["route"]["state"] = tmp_path
    with pytest.raises(api.Integration, match="persistent"):
        api.durable_storage(ctx, binding)


@pytest.mark.parametrize("provider", ["dvtm"])
def test_prepare_while_only_worker_busy(numbered, provider, dispatch_api):
    s = numbered(provider=provider)
    api = dispatch_api
    parent, child = NUMBERED[1:3]
    host = numbered_integration(s, api, (parent, child))
    host.run_grant().update(workers=1, auto=True, provider=provider)
    for key in (parent, child):
        host.binding(key)["selection"]["provider"] = provider
    seen = []
    host.prepare_draft = lambda t, slug, key, rev: seen.append((t["phase"], key, rev, len(host.tickets)))
    code, report = host.execute()
    assert code == 0, report
    assert seen == [(parent, child, None, 1)]
    assert [t["phase"] for t in host.tickets] == [parent, child]
    db = api.Database(s.root)
    try:
        assert "STATE.md" in api.road.phase_children(db, s.head, ".planning")
    finally:
        db.close()


def test_worker_intervention(dispatch_api):
    p = dict(stage="preparation", elapsed_seconds=1200, idle_seconds=0)
    alerts = []
    host = SimpleNamespace(poll_workers=lambda handles, timeout: None, progress=lambda handle: p,
                           intervene=lambda ticket, reason, progress: alerts.append(reason))
    ctx = SimpleNamespace(host=host, db=SimpleNamespace(resolve=lambda *a, **kw: "new"))
    active = {"a": SimpleNamespace(handle=1, ticket=dict(ref="topic"))}
    sent = set()
    for change in ({}, {}, dict(stage="verification", implementation_seconds=600),
                   dict(elapsed_seconds=1201), dict(idle_seconds=600),
                   dict(stage="regression", revision="old")):
        p.update(change)
        dispatch_api.wait_event(ctx, active, sent, [])
    p["idle_seconds"] = 1200
    host.poll_workers = lambda handles, timeout: dict(attempt="a")
    host.stopped = lambda handle: False
    assert dispatch_api.wait_event(ctx, active, sent, []) == (None, "a")
    assert alerts == ["preparation-budget", "verification-budget", "stalled", "obsolete-regression"]
    host.poll_workers = lambda *a: None
    p.update(stage="verification", revision="new", idle_seconds=0,
             mvp=dict(case="first comparison", expected=1, observed=0))
    ready = []
    for _ in range(2):
        dispatch_api.wait_event(ctx, active, sent, ready)
    assert not ready and alerts.count("mvp-miss") == 1
    p["mvp"]["observed"] = 1
    dispatch_api.wait_event(ctx, active, sent, ready)
    assert ready == [(active["a"].ticket, "new")]
    host.poll_workers = lambda *a: dict(attempt="a")
    active["draft"] = SimpleNamespace(handle=2, ticket=dict(draft=True))
    host.stopped = lambda handle: handle == 1
    host.progress = lambda handle: pytest.fail("dequeued completion must be settled first")
    assert dispatch_api.wait_event(ctx, active, sent, []) == (dict(attempt="a"), None)
    del active["a"]
    host.poll_workers = lambda *a: None
    host.progress = lambda handle: 1 / 0
    for _ in range(2):
        assert dispatch_api.wait_event(ctx, active, sent, []) == (None, None)
    assert alerts[-1] == "mvp-miss"
    active["draft"].missing_since -= 1201
    for _ in range(2):
        assert dispatch_api.wait_event(ctx, active, sent, []) == (None, None)
    assert alerts[-1] == "stalled"
    host.stopped = lambda handle: True
    assert dispatch_api.wait_event(ctx, active, sent, []) == (dict(attempt="draft"), None)


@pytest.mark.parametrize("provider", ["dvtm"])
def test_four_digit_decisions(numbered, provider):
    s = numbered(provider)
    api = SimpleNamespace(**runpy.run_path(str(s.entry.with_name("dispatch.py"))))
    register = s.roadmap.with_name("DECISIONS.md")
    history = "".join(f"| DEC-{i:03d} | original |\n" for i in range(1000))
    history += "".join(f"| DEC-{i:03d} | historical reuse |\n" for i in range(64))
    register.write_text(history)
    phase_save(s, "fill three-digit register")
    assert phase_call(s, "preview").count("state=not_started") == 6
    host = numbered_integration(s, api, NUMBERED)
    host.run_grant()["workers"] = 2
    host.wait = lambda handles: dict(attempt=handles[-1])
    from unittest.mock import patch
    with patch.dict(sys.modules):
        for name in ("usage_controller", "usage_capture", "usage_accounting"):
            sys.modules.pop(name, None)
        code, report = host.execute()
    assert code == 0, report
    assert host.tickets[0]["tip"] == host.tickets[1]["tip"]
    ids = [t["dec"] for t in host.tickets]
    assert ids == [f"DEC-{i}" for i in range(1000, 1006)]
    merged = git(s.root, "show", "integration:.planning/DECISIONS.md")
    assert merged.startswith(history)
    reader = api.road.phase_reader(True)
    assigned = {t["phase"]: t["dec"] for t in host.tickets}
    assert reader.DEC_ROW.findall(merged[len(history):]) == [assigned[k] for k in host.released]
    assert reader.DEC_ID.fullmatch("DEC-9999")
    for bad in ("DEC-01", "DEC-0001", "DEC-10000", "DEC-1000x", "DEC-１２３"):
        assert not reader.DEC_ID.fullmatch(bad)
    write(s.root, ".planning/17.1-DVT-VERIFICATION.json", json.dumps(dict(dec="DEC-001")))
    phase_save(s, "ambiguous verification")
    phase_call(s, "preview", error="invalid-decision")


@pytest.mark.parametrize("provider", ["dvtm"])
def test_decision_boundaries(numbered, provider):
    s = numbered(provider)
    api = SimpleNamespace(**runpy.run_path(str(s.entry.with_name("dispatch.py"))))
    reader = api.road.phase_reader(True)
    native = api.companions()[0]
    marker = "verification 17.1 " + digest(b"selection")
    row = f"| DEC-9999 | today | {marker} | ok | owner approved |"
    assert native.Milestone.owner_row(reader, row.encode(), "DEC-9999", marker) == row
    with pytest.raises(native.Refusal):
        native.Milestone.owner_row(reader, (row + "\n" + row).encode(), "DEC-9999", marker)
    register = "".join(f"| DEC-{i:03d} | taken |\n" for i in range(9999))
    files = {".planning/DECISIONS.md": register.encode()}
    ctx = SimpleNamespace(reader=reader, planning=".planning", head=s.head,
                          db=SimpleNamespace(blob=lambda revision, path: files.get(path)))
    ticket = dict(tip=s.head, phase="17.1")
    assert api.reserve_decision(ctx, dict(owners={}), ticket) == "DEC-9999"
    with pytest.raises(api.Wait):
        api.reserve_decision(ctx, dict(owners={"sibling": dict(dec="DEC-9999")}), ticket)
    files[".planning/DECISIONS.md"] += row.encode()
    assert api.road.decision_shortage(ctx, NUMBERED) == "decision IDs needed=6 free=0"
    files[".planning/17.1-DVT-VERIFICATION.json"] = b'{"dec":"DEC-0999"}'
    with pytest.raises(api.road.Invalid, match="invalid-decision"):
        api.road.decision_shortage(ctx, NUMBERED)


def test_selected_phase_dispatch_bound(numbered, dispatch_api):
    s = numbered()
    a, b, c = NUMBERED[:3]
    host = numbered_integration(s, dispatch_api, (a, b, c))
    host.run_grant()["workers"] = 2
    outstanding = []

    def wait(handles):
        outstanding.append([t["phase"] for t in host.tickets if t["attempt"] in handles])
        return dict(attempt=handles[-1])

    host.wait = wait
    code, report = host.execute()
    assert code == 0 and outstanding == [[a, b], [a, c], [a]], report
    assert [t["tip"] for t in host.tickets] == [s.head, s.head, host.accepted[b]["merge"]]
    assert host.released == [b, c, a]
    assert git(s.root, "rev-parse", "integration") == host.accepted[a]["merge"]
    book = dispatch_api.companions()[1].roadmap_book(s.root / ".git")
    assert not book["owners"] and not set(host.tickets[0]["shared"]).intersection(book["accepted"])
    for key in (a, b, c):
        path = f"src/p{key[-1]}/out"
        assert git(s.root, "show", "integration:" + path) == key
        assert book["accepted"][path]["revision"] == host.accepted[key]["merge"]


def test_selected_phase_integration_next_run(numbered, dispatch_api):
    s = numbered()
    assert numbered_integration(s, dispatch_api).execute()[0] == 0
    git(s.root, "merge", "--ff-only", "integration")
    git(s.root, "branch", "-m", "integration", "integration-1")
    s.state.write_text(s.state.read_text().replace("base_branch:", "team: x\nbase_branch:"))
    phase_save(s, "other work")
    host = numbered_integration(s, dispatch_api, ("17.2",))
    git(s.root, "branch", "-m", "integration", "integration-2")
    host.run_grant().update(run_id="run-249", integration_ref="refs/heads/integration-2")
    host.binding("17.2").update(run_id="run-249")
    code, report = host.execute()
    assert code == 0 and host.released == ["17.2"], report
    assert git(s.root, "rev-parse", "integration-2") == host.accepted["17.2"]["merge"]


@pytest.mark.parametrize("duplicate", ["DEC-294", "DEC-1000"])
def test_new_decision_collision(numbered, dispatch_api, duplicate):
    s = numbered()
    write(s.root, ".planning/DECISIONS.md", "| DEC-294 | old |\n| DEC-294 | legacy |\n")
    phase_save(s, "historical collision")
    host = numbered_integration(s, dispatch_api)
    launch = host.launch

    def collide(ticket):
        with (Path(ticket["checkout"]) / ".planning/DECISIONS.md").open("a") as register:
            register.write(f"| {duplicate} | unauthorized |\n")
            if duplicate == "DEC-1000":
                register.write(f"| {duplicate} | repeated |\n")
        return launch(ticket)

    host.launch = collide
    assert host.execute()[0] == 1
    assert git(s.root, "rev-parse", "integration") == s.head


def test_selected_phase_integration_rejected(numbered, dispatch_api):
    s = numbered()
    host = numbered_integration(s, dispatch_api, NUMBERED[:2])
    host.run_grant()["workers"] = 2
    host.verify_integration = lambda t, *args: t["phase"] != "17.1"
    code, report = host.execute()
    assert code == 1 and host.released == ["17.2"], report
    row, = dispatch_api.companions()[1].roadmap_book(s.root / ".git")["owners"].values()
    assert row["state"] == "held" and row["paths"] == host.tickets[0]["paths"]


@pytest.mark.parametrize("state", ["stopped", "live"])
def test_selected_phase_recovery(numbered, dispatch_api, state):
    s = numbered("dvtm" if state == "live" else "dvtp")
    write(s.root, ".planning/DECISIONS.md", "| DEC-001 | legacy |\n| DEC-1005 | approved |\n")
    write(s.root, ".planning/17.1-DVT-VERIFICATION.json", json.dumps(dict(dec="DEC-1005")))
    phase_save(s, "resume approved decision")
    host = numbered_supervisor(s, dispatch_api)
    events = []

    def reserve(t):
        events.append(("reserve", t["attempt"]))
        return "slot"

    def launch(t):
        host.operations.append(dict(ticket=t, slot="slot", state="unknown", settled=False))
        events.append(("launch", t["attempt"]))
        return t["attempt"]

    def attach(t):
        events.append(("attach", t["attempt"]))
        return t["attempt"]

    host.reserve, host.launch, host.attach = reserve, launch, attach
    host.release = lambda slot: events.append(("release", slot))
    host.stopped = lambda handle: None
    assert host.execute()[0] == 1
    op, = host.operations
    attempt = op["ticket"]["attempt"]
    assert host.execute("resume")[0] == 1
    book = dispatch_api.companions()[1].roadmap_book
    row, = book(s.root / ".git")["owners"].values()
    assert row["state"] == "held" and row["attempt"] == attempt
    assert row["dec"] == op["ticket"]["dec"] == "DEC-1005"
    op.update(state="stopped", settled=True, slot="wrong")
    assert host.execute("resume")[0] == 1
    assert events == [("reserve", attempt), ("launch", attempt)]

    op.update(state=state, settled=state == "stopped", slot="slot")
    host.stopped = lambda handle: handle == attempt
    code, report = host.execute("resume")
    assert code == 0 and "wait review" in report, report
    expected = [("reserve", attempt), ("launch", attempt)]
    if state == "live":
        expected.append(("attach", attempt))
    assert events == expected + [("release", "slot")]
    assert not book(s.root / ".git")["owners"]


def test_selected_phase_recovery_checkpoint(numbered, dispatch_api):
    s = numbered()
    host = numbered_integration(s, dispatch_api)
    complete = host.launch

    def interrupt(t):
        tree = Path(t["checkout"])
        write(tree, "src/p1/out", "checkpoint")
        commit(tree, "partial work")
        host.operations.append(dict(ticket=t, slot=t["phase"], state="stopped", settled=True,
                                    restart_at=git(tree, "rev-parse", "HEAD")))
        return t["attempt"]

    host.launch, host.stopped = interrupt, lambda handle: None
    assert host.execute()[0] == 1
    op, = host.operations
    original = op["ticket"]
    saved = host.saved_run("run-248")
    del host.saved_run, host.attach  # Older host, no live handles.

    def resume():
        return dispatch_api.execute_phases(s.root, "17.1", harness=s.harness, operation="resume",
                                           run_id="run-248", supervisor=host, takeover=saved)

    def save_restart(ticket):
        assert ticket["attempt"] == original["attempt"] and ticket["generation"] > original["generation"]
        assert git(Path(ticket["checkout"]), "rev-parse", "HEAD") == ticket["restart_at"] == op["restart_at"]
        return True

    def restart(ticket):
        worker = runpy.run_path(str(ENTRY.with_name("worker.py")))
        adapter = worker["PhaseSupervisor"](ticket, binding["route"], binding["selection"], host, worker["controller"]())
        charges = []
        host.debit = lambda attempt, unit, action, key: charges.append(key) is None
        adapter.debit("implementation", ["controller"])
        adapter.debit("implementation", ["controller"])
        old = dispatch_api.fingerprint([ticket["attempt"], "17.1", "implementation", "controller"])
        assert len(charges) == 1 and old not in charges
        return complete(ticket)

    host.save_restart, host.launch, host.stopped = save_restart, restart, lambda handle: True
    host.replay = lambda t, history, live: not live and history[0]["revision"] == op["restart_at"]
    host.regression_stopped = lambda t: False
    assert "regression still running" in resume()[1]
    host.regression_stopped = lambda t: True
    binding = host.binding("17.1")
    op["previous_binding"] = deepcopy(binding)
    binding["catalog"] = ["unrelated"]
    assert "repair binding" in resume()[1]
    assert not host.released and not host.tickets
    del binding["catalog"]
    binding["limits"]["repair"] += 1
    code, report = resume()
    assert code == 0 and host.released == ["17.1"], report
    assert git(s.root, "rev-parse", "integration") == host.accepted["17.1"]["merge"]
    assert resume()[0] == 1 and len(host.tickets) == 1


def test_selected_phase_recovery_unused(numbered, dispatch_api):
    s = numbered()
    host = numbered_supervisor(s, dispatch_api)
    tickets, released = [], []
    host.reserve = lambda t: tickets.append(t) or "slot"
    host.setup = lambda t: False
    host.release = released.append
    assert host.execute()[0] == 1
    ticket, = tickets
    assert host.execute("resume")[0] == 1  # Missing operation authority.
    host.operations.append(dict(ticket=ticket, slot="slot", state="stopped", settled=True))
    tree = Path(ticket["checkout"])
    tree.mkdir()
    assert host.execute("resume")[0] == 1
    tree.rmdir()
    branch = ticket["ref"][11:]
    git(s.root, "branch", branch)
    assert host.execute("resume")[0] == 1 and not released
    git(s.root, "branch", "-d", branch)
    code, report = host.execute("resume")
    assert code == 0 and "wait review" in report, report
    assert tickets == [ticket] and released == ["slot"]
    assert not dispatch_api.companions()[1].roadmap_book(s.root / ".git")["owners"]


@pytest.mark.parametrize("released", [True, False])
def test_selected_phase_recovery_published(numbered, dispatch_api, monkeypatch, released):
    s = numbered()
    keys = NUMBERED[:1] if released else NUMBERED[1:3]
    host = numbered_integration(s, dispatch_api, keys)
    key = keys[-1]

    def disconnect(slot):
        host.released.append(slot)
        raise OSError("lost release acknowledgement")

    if not released:
        # A prior writer pinned a deletion. The new merge recreates this path.
        ctx = dispatch_api.PhaseContext(s.root, s.harness, ",".join(keys), 1, host)
        with ctx.locked() as book:
            book["accepted"]["src/p3/out"] = dict(revision=s.head, entry=None)
            ctx.publish(book)
    check = dispatch_api.PhaseContext.check_tip

    def interrupt(ctx, expected):
        if expected == host.accepted.get(key, {}).get("merge"):
            raise dispatch_api.Held("after CAS")
        check(ctx, expected)

    with monkeypatch.context() as patch:
        if released:
            host.release = disconnect
        else:
            patch.setattr(dispatch_api.PhaseContext, "check_tip", interrupt)
        assert host.execute()[0] == 1
    ticket = host.tickets[-1]
    merge = host.accepted[key]["merge"]
    assert git(s.root, "rev-parse", "integration") == merge
    host.operations.append(dict(ticket=ticket, slot=key, state="stopped", settled=True, released=released))
    host.prepare_integration = host.attach  # Any second preparation fails the test.
    code, report = host.execute("resume")
    assert code == 0 and f"{key} completed" in report, report
    assert host.released == list(keys) == [t["phase"] for t in host.tickets]
    assert git(s.root, "rev-parse", "integration") == merge
    assert not dispatch_api.companions()[1].roadmap_book(s.root / ".git")["owners"]


def numbered_ticket(s, dispatch_api, host):
    host.reserve, host.launch = lambda t: "slot", lambda t: t["attempt"]
    ctx = dispatch_api.PhaseContext(s.root, s.harness, "17.1", 1, host)
    ctx.bind(host.run_grant(), starting=True)
    ticket = ctx.admit(ctx.observe(), next(iter(ctx.selected)), P1).ticket
    return ctx, ticket


def test_selected_phase_ownership_contention(numbered, dispatch_api):
    s = numbered()
    host = numbered_supervisor(s, dispatch_api)
    ctx, ticket = numbered_ticket(s, dispatch_api, host)
    # Check the shared book independently of the host's free-slot observation.
    other = dict(ticket, slug="roadmap-phase-17-2", ref="refs/heads/second", checkout=ticket["checkout"] + "-2")
    with ctx.locked() as book:
        for contender, reason in ((ticket, "reserved milestone"), (other, "path src/p1/"),
                                  (dict(other, paths=["src/p2/"]), "capacity")):
            with pytest.raises(dispatch_api.Wait, match=reason):
                dispatch_api.available(ctx, book, contender, evidence=None)
        book["accepted"][".planning/STATE.md"] = dict(revision=s.project, entry=None)
        combined = dict(ticket, paths=ticket["paths"] + ticket["shared"])
        with pytest.raises(dispatch_api.Wait, match="refresh .planning/STATE.md"):
            dispatch_api.available(ctx, book, combined, evidence=None, exchange=ticket)


def test_selected_phase_history(numbered, dispatch_api):
    s = numbered()
    host = numbered_supervisor(s, dispatch_api)
    host.replay = lambda t, commits, live: True
    ctx, ticket = numbered_ticket(s, dispatch_api, host)
    root = Path(ticket["checkout"])
    write(root, "src/p1/out", "allowed")
    commit(root, "approved checkpoint")
    tip = dispatch_api.audit_phase(ctx, ticket, clean=True)
    git(root, "switch", "-qc", "other")
    with pytest.raises(dispatch_api.Wait, match="checkout branch"):
        dispatch_api.audit_phase(ctx, ticket)
    git(root, "switch", "-q", ticket["ref"][11:])
    old = root / "src/p1/out"
    other = old.rename(root / "src/other")
    commit(root, "rename outside grant")
    other.rename(old)
    commit(root, "restore original name")
    assert not git(root, "diff", "--name-only", tip, "HEAD")
    with pytest.raises(dispatch_api.Held, match="phase commit scope"):
        dispatch_api.audit_phase(ctx, ticket, clean=True)


def test_selected_phase_regression(numbered, dispatch_api):
    s = numbered()
    host = numbered_supervisor(s, dispatch_api)
    host.run_grant()["integrated_regression"] = "combined"
    key = "17.1"
    host.replay = lambda t, commits, live: True
    ctx, ticket = numbered_ticket(s, dispatch_api, host)
    root = Path(ticket["checkout"])
    marker = phase_marker(s, host, key)
    approval = write(root, ".planning/17.1-DVT-VERIFICATION.json", json.dumps(marker))
    commit(root, "approved regression")
    tested = git(root, "rev-parse", "HEAD")
    worker = runpy.run_path(str(ENTRY.with_name("worker.py")))
    binding, effects = host.binding(key), []
    host.authorize = lambda *args: True
    host.stage = lambda stage, unit, proof: effects.append(stage) is None
    adapter = worker["PhaseSupervisor"](ticket, binding["route"], binding["selection"], host, worker["controller"]())
    with pytest.raises(worker["dispatch"].Held, match="phase work scope"):
        adapter.authorize(binding["route"], binding["selection"], key, "implementation",
                          dict(milestone="roadmap.17.1", phase="phase-17", files=["src/p2/out"]))
    host.preflight = lambda t, rev: False
    with pytest.raises(worker["dispatch"].Held, match="regression preflight"):
        adapter.stage("regression", key, None)
    host.preflight = lambda t, rev: rev == tested
    adapter.stage("regression", key, None)
    write(root, "src/p1/change", "after regression")
    commit(root, "untested change")
    with pytest.raises(worker["dispatch"].Held, match="untested phase revision"):
        adapter.stage("local-close", key, None)
    approval.write_text(json.dumps(dict(marker, regression="unapproved")))
    with pytest.raises(worker["dispatch"].Held, match="changed verification schedule"):
        adapter.stage("gates", key, None)
    assert effects == ["regression"]
    commit(root, "replace command")
    dispatch_api.phase_schedule(ctx, ticket, tested)
    with pytest.raises(dispatch_api.Held, match="verification schedule"):
        dispatch_api.phase_schedule(ctx, ticket, git(root, "rev-parse", "HEAD"))

    # Even an exact grant cannot turn a requirement into the final regression.
    schedule = host.schedules[key]
    schedule["regression"] = schedule["requirements"]["fixture"]
    host.run_grant()["schedule"][key] = dispatch_api.fingerprint(schedule)
    ctx.bind(host.run_grant())
    approval.write_text(json.dumps(phase_marker(s, host, key)))
    commit(root, "reuse requirement")
    with pytest.raises(dispatch_api.Held, match="verification schedule"):
        dispatch_api.phase_schedule(ctx, ticket, git(root, "rev-parse", "HEAD"))


@pytest.mark.parametrize("automatic", [False, True])
def test_selected_phase_regression_worker(numbered, dispatch_api, monkeypatch, automatic):
    from test_process_roadmap_dispatch import make_peer
    from test_usage_progress import AutomaticSupervisor, Supervisor

    s = numbered()
    key = "17.1"
    s.host["scopes"][key] = ["note.txt"]
    host = numbered_supervisor(s, dispatch_api)
    binding = host.binding(key)
    route, selection = binding["route"], binding["selection"]
    private = s.root.parent
    # Bound both the controller and this peer's own alarm around the Git checks.
    peer_path = Path(make_peer(private))
    peer_path.write_text(peer_path.read_text().replace("signal.alarm(12)", 'signal.alarm(options["timeout"])'))
    route.update(executable=str(peer_path), timeout=120)
    for name in ("state", "trace_root"):
        Path(route[name]).mkdir(mode=0o700)
    ctx, ticket = numbered_ticket(s, dispatch_api, host)
    root = Path(ticket["checkout"])
    monkeypatch.chdir(root)
    worker = runpy.run_path(str(ENTRY.with_name("worker.py")))
    advance, controller = worker["advance_worker"], worker["controller"]()
    # Run the checkout child in this process, keeping the real controller and peer.
    child_os = SimpleNamespace(**vars(os))
    child_os.getpid = os.getppid
    monkeypatch.setitem(advance.__globals__, "os", child_os)
    peer = dict(route, account=PRIVATE, private=PRIVATE, log=str(private / "rpc"), fault="",
                edit=False, edit_path="note.txt", text="measured")
    config = write(private, "peer.json", json.dumps(peer))
    write(root, "note.txt", "before")
    work = dict(milestone="roadmap.17.1", phase="phase-17", purpose="implementation",
                files=["note.txt"], reviews=0, prompt=PRIVATE)
    if automatic:
        monkeypatch.setattr(controller, "qualification_root", lambda: private / "proofs")
        config.write_text(json.dumps(dict(peer, automatic=True)))
        walk = AutomaticSupervisor(SimpleNamespace(route=route), selection)
        host.preview_work, host.qualification_status = walk.preview_work, walk.qualification_status
    else:
        controller.drive(route, dict(work, purpose="qualification", files=[]), lambda *_: True)
        config.write_text(json.dumps(dict(peer, edit=True)))
        walk = Supervisor(SimpleNamespace(route=route), selection)
    walk.work = lambda unit, stage: work
    host.state, host.receipt, host.reconcile = walk.state, walk.receipt, walk.reconcile

    def authorize(route, selected, unit, stage, request=None):
        if stage in ("capture", "controller") and request and request["purpose"] == "qualification":
            assert request == dict(work, purpose="qualification", files=[], prompt="Reply ready without editing.")
            return True
        return walk.authorize(route, selected, unit, stage, request)

    host.work, host.authorize, host.review = walk.work, authorize, walk.review
    host.replay = lambda t, commits, live: True
    charges, checks = [], []

    def stage(stage, unit, proof):
        assert os.environ["DVT_ROADMAP_PHASES"] == ",".join(ticket["grant"]["selected"])
        if stage == "ready":
            write(root, binding["folder"] + "/17.1-01-PLAN.md", "<tasks>\n### build\n- **files:** note.txt\n</tasks>\n")
            write(root, ".planning/17.1-DVT-VERIFICATION.json", json.dumps(phase_marker(s, host, key)))
            commit(root, "approved plan")
        if stage == "gates":
            commit(root, "tested revision")
        if stage in ("regression", "attest"):
            checks.append((stage, git(root, "rev-parse", "HEAD"), (root / "note.txt").read_text()))
        if stage == "attest":
            return bool(proof["completed"])
        if stage == "local-close":
            return walk.stage(stage, unit)
        return True

    host.stage = stage
    host.debit = lambda *args: charges.append(args) is None
    before = os.environ.get("DVT_ROADMAP_PHASES")
    assert advance(ticket, route=route, selection=selection, supervisor=host) == "completed", (walk.decisions[-4:], getattr(walk, "reports", []))
    assert os.environ.get("DVT_ROADMAP_PHASES") == before
    tested = ctx.db.resolve(ticket["ref"], fresh=True)
    assert checks == [(stage, tested, "measured") for stage in ("regression", "attest")]
    if automatic:
        assert walk.reports == [("performed", "first-use")]
    actions = ["capture", "controller"] * (2 if automatic else 1) + ["review", "commit"]
    assert [(a, u, op) for a, u, op, _ in charges] == [
        (ticket["attempt"], key, op) for op in actions]
    assert len({charge[-1] for charge in charges}) == len(actions)


@pytest.mark.parametrize("active", [False, True])
def test_selected_phase_stale(numbered, dispatch_api, active):
    s = numbered()
    b, c = NUMBERED[1:3]
    host = numbered_integration(s, dispatch_api, (b, c))
    proofs = s.host["proofs"]

    def invalidate():
        # A different authenticated set of outputs at the same revision.
        proofs[BASE_PHASE] = phase_proof(s, ".devtools/workflow-routing.json")

    if active:
        def stopped(handle):
            if len(host.tickets) == 1:
                return True
            if not host.operations:
                invalidate()
                host.operations.append(dict(ticket=host.tickets[-1], slot=c, state="live", settled=False))
                return False
            pytest.fail("continued waiting on stale work")

        host.stopped = stopped
        assert host.execute()[0] == 1
    else:
        code, report = host.execute()
        assert code == 0 and "17.3 completed" in report, report
        assert phase_rows(host.execute("status")[1])[c]["next"] == "done"
        invalidate()

    assert [t["phase"] for t in host.tickets] == [b, c]
    assert host.tickets[1]["tip"] == host.accepted[b]["merge"]
    head = git(s.root, "rev-parse", "integration")
    for operation in ("status", "resume", "status"):
        code, report = host.execute(operation)
        if operation == "status":
            assert code == 0, report
            row = phase_rows(report)[c]
            assert "proof" in row["holds"] and row["next"] == "verify" and row["slot"] == "-"
        else:
            assert code == 1 and "17.2 held stale completion" in report, report
            assert ("17.3 phase-1 held" if active else "17.3 held stale completion") in report
    assert len(host.tickets) == 2 and host.released == ([b] if active else [b, c])
    assert git(s.root, "rev-parse", "integration") == head


def test_selected_phase_delivery_routes(numbered, dispatch_api):
    s = numbered()
    a, b = NUMBERED[:2]
    host = numbered_supervisor(s, dispatch_api, (a, b))
    host.run_grant()["workers"] = 2
    second = host.binding(b)
    before = feature_snapshot(s.root.parent)
    for fields, key, value in ((second, "agent", host.binding(a)["agent"]),
                               (second["route"], "timeout", 0),
                               (second["route"], "state", host.binding(a)["route"]["trace_root"])):
        saved = fields[key]
        fields[key] = value
        assert host.execute()[0] == 2
        fields[key] = saved
    assert feature_snapshot(s.root.parent) == before


def test_selected_phase_delivery_metadata(numbered):
    s = numbered()
    s.api = runpy.run_path(str(ENTRY))
    state = s.state.read_text().replace("base_branch:", "team\u00a0lead: x\nproject\u202flead: y\nbase_branch:")
    s.state.write_text(state)
    phase_save(s, "unrelated metadata")
    assert phase_rows(phase_call(s, host=s.host))["17.1"]["slot"] == "1"
    body = s.roadmap.read_text()
    s.roadmap.write_text(body + "\n## Phase16.5: scratch\n")
    phase_save(s, "ambiguous completion heading")
    phase_call(s, error="invalid-roadmap")
    s.roadmap.write_text(body)
    phase_save(s, "remove alias")
    assert "proof" in phase_rows(phase_call(s, host=s.host))["17.1"]["holds"]
    s.state.write_text(state.replace("base_branch:", "completed_phases\u00a0: 16.5\nbase_branch:"))
    phase_save(s, "ambiguous reserved key")
    phase_call(s, error="invalid-roadmap")


def test_selected_phase_delivery_packages(numbered, dispatch_api):
    from unittest.mock import patch

    provider = "dvtm"
    s = numbered(provider)
    main = s.api["main"]
    host = numbered_integration(s, dispatch_api)
    host.run_grant()["provider"] = host.binding("17.1")["selection"]["provider"] = provider
    args = ["--phases", "17.1", "run", "--workers", "1", "--auto", "--harness", "codex"]
    s.cap.readouterr()
    before = feature_snapshot(s.root.parent)
    assert main(args) == 2
    assert b"supervisor" in s.cap.readouterr().err
    assert feature_snapshot(s.root.parent) == before
    # The plugin must load its own controller and both companions.
    with patch.dict(sys.modules):
        for name in ("usage_controller", "usage_capture", "usage_accounting"):
            sys.modules.pop(name, None)
        assert main(args, supervisor=host) == 0, s.cap.readouterr()
    assert host.released == ["17.1"]
    assert git(s.root, "rev-parse", "integration") == host.accepted["17.1"]["merge"]


def test_selected_phase_delivery(numbered, dispatch_api):
    s = numbered()
    host = numbered_supervisor(s, dispatch_api)
    main = runpy.run_path(str(ENTRY))["main"]
    before = feature_snapshot(s.root.parent)
    args = ["--phases", "17.1"]
    harness = ["--harness", "codex"]
    assert main(args + ["run", "--workers", "1", "--auto"] + harness) == 2
    assert b"supervisor" in s.cap.readouterr().err
    bound = ["--run-id", "run-248", *harness]

    class Proxy:
        def __getattr__(self, name):
            return getattr(host, name)

    assert main(args + ["status", *bound], supervisor=host) == 0
    assert b"run-id=run-248" in s.cap.readouterr().out
    assert main(args + ["status", *bound], supervisor=Proxy()) == 0
    assert main(["--phases", "17.2", "resume", *bound], supervisor=host) == 2
    assert main(args + ["resume", "--run-id", "another", *harness], supervisor=host) == 2
    assert feature_snapshot(s.root.parent) == before


def test_selected_phase_delivery_waits(numbered, dispatch_api):
    s = numbered()
    s.api = runpy.run_path(str(ENTRY))
    s.host["scopes"]["17.1"] = ["src/a:b/"]
    row = phase_rows(phase_call(s, host=s.host))["17.1"]
    assert (row["scope"], row["slot"], row["holds"]) == ("src/a%3Ab/", "-", "scope")
    host = numbered_supervisor(s, dispatch_api)
    code, report = host.execute()
    assert code == 0 and "wait scope" in report, report
    host.phase_observation = lambda head: dict(s.host, head=s.project)
    assert host.execute() == (0, "wait stale phase observation\n")


def test_selected_phase_recovery_direct_commit(numbered, dispatch_api):
    s = numbered()
    host = numbered_integration(s, dispatch_api)
    other = git(s.root, "-c", "user.name=t", "-c", "user.email=t@example.com", "commit-tree",
                "HEAD^{tree}", "-p", "HEAD", "-m", "direct")
    git(s.root, "update-ref", "refs/heads/integration", other, s.head)
    assert host.execute("resume") == (1, "held unrecognized integration\n")


@pytest.mark.parametrize("workers,delayed", [
    (1, None), (2, None), (4, None), *((4, key) for key in NUMBERED[:5]),
])
def test_selected_phase_dispatch(numbered, dispatch_api, monkeypatch, workers, delayed):
    """Use HEAD for the cheap capacity and join matrix. The bound case exercises publication."""
    s = numbered()
    a, b, c, d, e, join = NUMBERED
    live, proofs = s.host["live"], s.host["proofs"]
    active = live["active"]
    starts, integrated = [], []

    def integrate(*keys):
        body = s.roadmap.read_text()
        for key in keys:
            start = body.index(f"## Phase {key}:")
            body = body[:start] + body[start:].replace("not_started", "complete", 1)
            write(s.root, f"src/p{key[-1]}/out", key)
        s.roadmap.write_text(body)
        integrated.extend(keys)
        done = ",".join([BASE_PHASE, *integrated])
        s.state.write_text(re.sub("completed_phases: .*", f'completed_phases: "{done}"', s.state.read_text()))
        phase_save(s, "integrate " + ", ".join(keys))
        for key in keys:
            proofs[key] = phase_proof(s, f"src/p{key[-1]}/out")

    def wait(handles):
        first = next((t for t in handles if t["phase"] == b), handles[0])
        return dict(attempt=first["attempt"])

    class Controlled(dispatch_api.PhaseContext):
        def phase_observation(self):
            return s.host

        def launch(self, ticket):
            key = ticket["phase"]
            active.append(key)
            live["free"] -= 1
            starts.append((key, tuple(integrated), tuple(active)))
            return SimpleNamespace(ticket=ticket, handle=ticket)

        def settle(self, launch, event):
            key = launch.ticket["phase"]
            integrate(key)
            active.remove(key)
            live["free"] += 1
            return dict(result="completed")

    def run():
        host = SimpleNamespace(binding=lambda _: dict(enforce_paths=True), wait=wait)
        ctx = Controlled(s.root, s.harness, PHASE_LIST, workers, host)
        code, report = dispatch_api.coordinate(ctx)
        assert code == 0, report
        assert not active

    if delayed:
        # All five are recorded and pinned, but one current approval is still pending.
        integrate(*NUMBERED[:5])
        verify = s.host["verify"]
        with monkeypatch.context() as patch:
            patch.setitem(s.host, "verify", lambda key, rev, tip: None if key == delayed else verify(key, rev, tip))
            run()
            assert not starts
        run()
        assert [key for key, _, _ in starts] == [join]
        return

    run()
    assert sorted(integrated) == list(NUMBERED)
    assert max(len(busy) for _, _, busy in starts) == workers
    assert [key for key, done, _ in starts if not done] == [a, b, d, e][:workers]
    assert [key for key, _, _ in starts].count(c) == 1
    assert all(b in done for key, done, _ in starts if key == c)
    if workers == 4:
        assert starts[4] == (c, (b,), (a, d, e, c))
    key, done, busy = starts[-1]
    assert key == join and set(done) == set(NUMBERED[:5]) and busy == (join,)


@pytest.mark.parametrize("case", "merge side root stale reset opt-in".split())
def test_selected_phase_review_history(numbered, case):
    s = numbered(variant=case)
    proofs = s.host["proofs"]
    topic = s.head
    if case != "root":
        if case == "opt-in":
            marker = write(s.root, ".devtools/governed-completion.json", "{}")
            phase_save(s, "opt in on the topic")
        git(s.root, "switch", "-qc", "landing", s.project)
        if case == "reset":
            git(s.root, "restore", "--source", topic, "--", ".")
            phase_save(s, "already complete on first parent")
        git(s.root, "-c", "user.name=t", "-c", "user.email=t@example.com",
            "merge", "--no-ff", "--no-commit", "main")
        if case == "opt-in":
            marker.unlink()
        phase_save(s, "land baseline")
        if case in ("merge", "reset", "opt-in"):
            proofs[BASE_PHASE] = phase_proof(s, "src/base.py")
        if case == "stale":
            # The first parent stays complete. The merged branch reopens and restores.
            git(s.root, "switch", "-qc", "retry")
            for revision in (s.project, topic):
                git(s.root, "restore", "--source", revision, "--", ".planning")
                phase_save(s, "change baseline status")
            git(s.root, "switch", "-q", "landing")
            git(s.root, "-c", "user.name=t", "-c", "user.email=t@example.com",
                "merge", "--no-ff", "-qm", "merge restored baseline", "retry")
            s.host["head"] = s.head = git(s.root, "rev-parse", "HEAD")

    rows = phase_rows(phase_call(s, host=s.host))
    ready = [rows[k] for k in ("17.1", "17.2", "17.4", "17.5")]
    if case in ("stale", "reset", "opt-in"):
        assert all((r["verified"], r["holds"], r["slot"]) == ("-", "proof", "-") for r in ready)
        return
    revision = s.head if case == "merge" else topic
    assert [r["slot"] for r in ready] == ["1", "2", "3", "4"]
    assert all(r["verified"] == f"{BASE_PHASE}@{revision}" for r in ready)
    if case == "root":
        proofs[BASE_PHASE]["outputs"]["src/absent"] = None
        assert phase_rows(phase_call(s, host=s.host))["17.1"]["holds"] == "proof"


@pytest.mark.parametrize("case", ["selection", "dependencies", "nested", "relocated", "unrelated"])
def test_selected_phase_graph(numbered, case):
    s = numbered(planning=".gnd-planning" if case == "relocated" else ".planning")
    body = s.roadmap.read_text()
    if case == "selection":  # P10–P11
        for ids in ("17.3", "17.1,17.2,17.3,17.4,17.6"):
            phase_call(s, selection=ids, error="missing-prerequisite")
        for ids in ("", "17.1,", "17.1,,17.2", "-1", "1.2.3.4.5", "17.1,17.1", "17.1,017.01"):
            phase_call(s, selection=ids, error="invalid-selection")
        phase_call(s, "--phases", "17.1", error="invalid-option")
        phase_call(s, selection="17.9", error="unknown-phase")
        s.harness = "other"
        phase_call(s, error="invalid-harness")
        s.harness = "codex"
        s.roadmap.write_text("# Roadmap\n\n" + body[body.index("## Phase 17.1:"):])
        phase_save(s, "remove predecessor")
        phase_call(s, error="unknown-phase")
    elif case == "dependencies":  # P12
        for dep in ("17.3", "17.2", "19.1", "16.5, 016.05", "16.5\n- **Depends on:** 16.5",
                    "17.1 through 17.5", "16.5\n- **Status:** not_started", "16.5" + phase_block("017.02", "none")):
            s.roadmap.write_text(body.replace(phase_block("17.2", "16.5"), phase_block("17.2", dep)))
            phase_save(s, "change dependency declaration")
            code = {"17.3": "cycle", "17.2": "cycle", "19.1": "unknown-phase"}.get(dep, "invalid-roadmap")
            phase_call(s, error=code)
    else:  # P13, P18
        if case == "unrelated":
            body = "# Release\n" + phase_block("02", "none", "Seed", status="complete")
            body += phase_block("03.2.1", "02", "Compile", "compile") + phase_block("04", "03.2.1", "Ship")
            s.state.write_text(s.state.read_text().replace("16.5", '"02"').replace("17.1", "03.2.1"))
            ids, order, base = "04,3.2.1", ["03.2.1", "04"], "02"
        else:
            body += phase_block("17.10", "16.5") + phase_block("17.10.1", "17.10", slug="child")
            body = body.replace("Example", "Packaging" if case == "relocated" else "Example")
            ids, order, base = "17.10.1,17.10,17.1", ["17.1", "17.10", "17.10.1"], "16.5"
        s.roadmap.write_text(body)
        phase_save(s, "select nested phases")
        rows = phase_rows(phase_call(s, selection=ids))
        assert list(rows) == order
        assert all(rows[k]["graph"] == "eligible" and rows[k]["recorded"] == base for k in order[:-1])
        assert rows[order[-1]]["graph"] == "waiting" and rows[order[-1]]["waiting"] == order[-2]


@pytest.mark.parametrize("case", ("capacity paths owners scopes one-done five-done reopened native governed "
                                  "foreign deleted unverified").split())
def test_selected_phase_readiness(numbered, case):
    s = numbered(variant=case)
    host, proofs, scopes = s.host, s.host["proofs"], s.host["scopes"]
    a, b, c, d, e, f = NUMBERED

    def observe(*slots, **changes):
        sample = deepcopy(host)
        for name, value in changes.items():
            sample[name] = {**sample[name], **value} if isinstance(value, dict) else value
        output = phase_call(s, host=sample)
        rows = phase_rows(output)
        assert list(rows) == list(NUMBERED)
        if rows[a]["slot"] == "?":
            assert " free=? " in output.splitlines()[0]
        assert {k: r["slot"] for k, r in rows.items() if r["slot"] not in ("?", "-")} == {
            k: str(i) for i, k in enumerate(slots, 1)}
        return rows

    def complete(*keys):
        body = s.roadmap.read_text()
        for k in keys:
            start = body.index(f"## Phase {k}:")
            body = body[:start] + body[start:].replace("not_started", "complete", 1)
            write(s.root, f"src/p{k[-1]}/out", k)
        s.roadmap.write_text(body)
        done = ",".join([*proofs, *keys])
        s.state.write_text(re.sub("completed_phases: .*", f'completed_phases: "{done}"', s.state.read_text()))
        phase_save(s, "complete " + done)
        proofs.update({k: phase_proof(s, f"src/p{k[-1]}/out") for k in keys})

    if case == "capacity":  # P03, P17
        for slots in ([a], []):
            rows = observe(*slots, live=dict(free=len(slots)))
            assert all(rows[k]["holds"] == "capacity" for k in (a, b, d, e) if k not in slots)
        for change in (dict(live=dict(status="stale")), dict(live=dict(free=True)),
                       dict(live=dict(paths=["../escape"])), dict(head=s.project)):
            rows = observe(**change)
            assert all(rows[k]["slot"] == "?" and "capacity" in rows[k]["holds"] for k in (a, b, d, e))
    elif case == "paths":  # P04
        for first, second in (("src/p1/", "src/P1/unit.py"), ("src/café/", "src/cafe\u0301/unit.py")):
            row = observe(a, d, e, scopes={a: [first], b: [second]})[b]
            assert (row["holds"], row["conflict"]) == ("conflict", f"{a}:{first}")
        observe(a, b, d, e, scopes={b: ["src/p10/"]})
    elif case == "owners":  # P05, P17
        row = observe(b, d, e, live=dict(active=["other"], paths=["src/p1/a.py"]))[a]
        assert (row["holds"], row["conflict"]) == ("conflict", "other:src/p1/a.py")
        nested = "src/p1/nested.py"
        for role in ("active", "held"):
            busy = {role: [e], "paths": []}
            rows = observe(b, d, live=busy, scopes={e: [nested]})
            assert (rows[a]["holds"], rows[a]["conflict"]) == ("conflict", f"{e}:{nested}")
            assert rows[e]["worker"] == role
            sample = dict(host, live=dict(host["live"], **busy), scopes={**scopes, e: [nested]})
            for paths in ([], [nested]):
                sample["live"]["paths"] = paths
                row = phase_rows(phase_call(s, selection=a, host=sample))[a]
                assert (row["slot"], row["conflict"]) == ("-", f"{e}:{nested}")
            assert observe(live=busy, scopes={e: None})[a]["slot"] == "?"
        assert observe(live=dict(active=["other"]))[a]["slot"] == "?"
        row = observe(a, d, e, live=dict(held=[b]))[b]
        assert (row["holds"], row["worker"]) == ("worker", "held")
        row = observe(a, b, e, gates={d: "pending"})[d]
        assert (row["holds"], row["next"], row["verified"]) == ("gate", "request-gate", f"16.5@{s.head}")
        observe(a, b, d, e, diagnostic=PRIVATE)
    elif case == "scopes":  # P06
        del scopes[a]
        assert observe(b, d, e)[a]["holds"] == "scope"
        assert observe(b, d, e, scopes={a: ["../escape"]})[a]["holds"] == "scope"
        write(s.roadmap.parent, "phases/17.1-example-1/17.1-01-PLAN.md",
              "<tasks>\n### build\n- **files:** src/p1/\n- **unit_tests:** tests/p1.py\n</tasks>\n")
        for path in (s.roadmap, s.state):
            path.write_text(path.read_text().replace("not_started", "plan_approved", 1))
        phase_save(s, "approve scope")
        assert observe(a, b, d, e)[a]["scope"] == "src/p1/,tests/p1.py"
        assert observe(b, d, e, scopes={a: ["src/p1/"]})[a]["holds"] == "scope"
        plan = s.roadmap.parent / "phases/17.1-example-1/17.1-01-PLAN.md"
        tasks = plan.read_text()
        plan.write_text("---\nphase: 17.1\nphase: 17.1\nplan: 17.1-01\nwave: 1\n---\n" + tasks)
        phase_save(s, "duplicate plan header")
        assert observe(b, d, e)[a]["holds"] == "scope"
        plan.write_text(tasks)
        for path in (s.roadmap, s.state):
            path.write_text(path.read_text().replace("plan_approved", "gaps_found"))
        phase_save(s, "gap plan awaiting approval")
        assert observe(b, d, e)[a]["scope"] == "?"
    elif case == "one-done":  # P07
        complete(b)
        host["live"]["active"] = [a]
        rows = observe(c, d, e)
        assert rows[a]["worker"] == "active" and rows[b]["graph"] == "complete"
        assert rows[c]["verified"] == f"{b}@{s.head}" and rows[f]["waiting"] == "17.1,17.3,17.4,17.5"
        fact = proofs.pop(b)
        missing = observe(d, e)[c]
        proofs[b] = fact
        write(s.root, "src/p2/out", "changed")
        phase_save(s, "change completed output")
        for row in (missing, observe(d, e)[c]):
            assert (row["graph"], row["recorded"], row["verified"], row["holds"]) == ("eligible", b, "-", "proof")
    elif case == "five-done":  # P08
        complete(*NUMBERED[:5])
        assert observe(f)[f]["graph"] == "eligible"
        for key in NUMBERED[:5]:
            fact = proofs.pop(key)
            row = observe()[f]
            assert row["holds"] == "proof" and row["recorded"] == ",".join(NUMBERED[:5])
            assert row["verified"] == ",".join(f"{k}@{s.head}" for k in NUMBERED[:5] if k != key)
            proofs[key] = fact
        complete(f)
        assert all(r["graph"] == "complete" and r["holds"] == "-" and r["next"] == "done" for r in observe().values())
    elif case == "reopened":
        roadmap, state = s.roadmap.read_text(), s.state.read_text()
        s.roadmap.write_text(roadmap.replace("complete", "not_started", 1))
        s.state.write_text(state.replace(BASE_PHASE, '""'))
        phase_save(s, "reopen baseline")
        s.roadmap.write_text(roadmap)
        s.state.write_text(state)
        phase_save(s, "complete baseline again")
        rows = observe()
        assert all(rows[k]["holds"] == "proof" and rows[k]["verified"] == "-" for k in (a, b, d, e))
    elif case in ("native", "governed"):  # P09
        approved = host["verify"]
        proof = proofs[BASE_PHASE]
        replay = dict(decision="replayed", report_sha256=proof["report_sha256"], governed=case == "governed")

        def verify(*args):
            return dict(approved(*args), **replay)

        host["verify"] = verify
        assert observe(a, b, d, e)[a]["verified"] == f"16.5@{proof['revision']}"
        ordinary = phase_proof(s, "src/base.py")
        assert observe(verify=approved, proofs={BASE_PHASE: ordinary})[a]["holds"] == "proof"
        for wrong in (dict(report_sha256="0" * 64), dict(transition=s.project), dict(decision="approved")):
            assert observe(verify=lambda *args: {**verify(*args), **wrong})[a]["holds"] == "proof"
        target = s.receipt
        if case == "governed":
            assert observe(verify=lambda *args: dict(verify(*args), governed=False))[a]["holds"] == "proof"
            target = s.roadmap.parent / "16.5-DVT-COMPLETION.json"
        original = target.read_bytes()
        target.write_bytes(original + b"\n")
        phase_save(s, "change retained evidence")
        assert observe()[a]["holds"] == "proof"
        target.write_bytes(original)
        phase_save(s, "restore changed evidence")
        assert observe()[a]["holds"] == "proof"
        target.unlink()
        phase_save(s, "remove retained evidence")
        assert all(observe()[k]["holds"] == "proof" for k in (a, b, d, e))
        s.marker.unlink()
        phase_save(s, "strip opt-in")
        assert observe(verify=approved, proofs={BASE_PHASE: ordinary})[a]["holds"] == "proof"
    else:  # P17 unbound or unusable proof
        if case == "foreign":
            git(s.root, "switch", "-qc", "foreign", s.project)
            git(s.root, "restore", "--source", s.head, "--", ".")
            commit(s.root, "unrelated transition")
            proofs[BASE_PHASE]["revision"] = git(s.root, "rev-parse", "HEAD")
            git(s.root, "switch", "-q", "main")
        elif case == "deleted":
            proofs[BASE_PHASE]["outputs"]["src/removed.py"] = None
            assert observe(a, b, d, e)[a]["holds"] == "-"
            write(s.root, "src/removed.py", "back")
            phase_save(s, "restore deleted output")
        elif case == "unverified":
            del host["verify"]
        rows = observe()
        assert all(rows[k]["graph"] == "eligible" and rows[k]["holds"] == "proof" for k in (a, b, d, e))


@pytest.mark.parametrize("case", ["options", "workflow", "provider", "mixed", "local", "once", "twice",
                                  "symlink", "missing", "duplicate", "contradiction"])
def test_selected_phase_effects(numbered, case, monkeypatch):
    s = numbered()
    if case == "options":  # P14
        phase_call(s, prefix=(NAME,), error="invalid-option")
        for args in ("--select name", "--workers 2", "--auto", "run", "resume", "status --run-id id"):
            phase_call(s, *args.split(), error="invalid-option")
    elif case in ("workflow", "provider", "mixed"):
        if case == "mixed":
            s.config.unlink()
            write(s.roadmap.parent, "milestones/topic/001-plan.md", "# Plan\n")
        else:
            old, new = ("phase", "milestone") if case == "workflow" else ("dvtp", "dvtm")
            s.config.write_text(s.config.read_text().replace(old, new))
        phase_save(s, case)
        phase_call(s, error="workflow-conflict")
    elif case == "local":  # P15
        before = phase_call(s)
        s.roadmap.write_text(s.roadmap.read_text().replace("on:** 17.2", "on:** none"))
        assert phase_call(s) == before
        git(s.root, "add", s.roadmap.relative_to(s.root))
        assert phase_call(s) == before
    elif case in ("once", "twice"):
        # Feed real committed tips at the pin and recheck boundaries without allowing Git writes.
        advances = 1 if case == "once" else 2
        for _ in range(advances):
            s.roadmap.write_text(s.roadmap.read_text().replace("on:** 17.2", "on:** 16.5") + "\n")
            commit(s.root, "advance")
        snapshot = s.api["Snapshot"]
        read = snapshot.git

        def moving(db, *args, fresh=False):
            nonlocal advances
            if args[-1] == "HEAD^{commit}":
                advances = max(0, advances - int(fresh))
                args = (*args[:-1], f"HEAD~{advances}^{{commit}}")
            return read(db, *args, fresh=fresh)

        monkeypatch.setattr(snapshot, "git", moving)
        out = phase_call(s, host=s.host, error="moving-ref" if case == "twice" else None)
        assert not advances
        if case == "once":
            assert f"head={git(s.root, 'rev-parse', 'HEAD')} live=stale free=?" in out
            rows = phase_rows(out)
            assert rows["17.3"]["graph"] == "eligible" and all(r["slot"] == "?" for r in rows.values())
    else:
        if case == "missing":
            s.state.unlink()
        elif case == "symlink":
            s.state.rename(s.state.with_name("target"))
            s.state.symlink_to("target")
        else:
            value = '""' if case == "contradiction" else "16.5\ncompleted_phases: 16.5"
            s.state.write_text(s.state.read_text().replace("16.5", value))
        phase_save(s, case)
        phase_call(s, error="invalid-roadmap")


@pytest.mark.parametrize("provider", ["dvtm"])
def test_selected_phase_model(numbered, provider):
    s = numbered(provider)
    first, last = "03.2.1", "04"
    body = "# Release\n" + phase_block("02", "none", "Seed")
    body += phase_block(first, "02", "Compile", "compile") + phase_block(last, first, "Ship")
    s.roadmap.write_text(body)
    state = s.state.read_text().replace(BASE_PHASE, '""').replace("17.1", first)
    s.state.write_text(state)
    phase_save(s, "define release phases")
    s.roadmap.write_text(body.replace("not_started", "complete", 1))
    s.state.write_text(state.replace('""', '"02"'))
    write(s.root, "src/seed", "seed\n")
    phase_save(s, "complete seed")
    s.host["proofs"]["02"] = phase_proof(s, "src/seed")
    s.host.update(scopes={first: ["src/compiler"], last: ["dist/"]}, gates={first: "clear", last: "clear"})
    s.host["live"]["free"] = 1
    path = s.entry.parents[1] / "phase-preview/model.orm.json"
    model = json.loads(path.read_bytes())

    def preview(control, error=None, host=s.host):
        path.write_bytes(encoded(control))
        return phase_rows(phase_call(s, selection="04,3.2.1", host=host, error=error))

    rows = preview(model)
    assert list(rows) == [first, last]
    assert (rows[first]["graph"], rows[first]["verified"], rows[first]["slot"]) == ("eligible", f"02@{s.head}", "1")
    assert (rows[last]["graph"], rows[last]["waiting"], rows[last]["slot"]) == ("waiting", first, "-")
    assert preview(model, host=None)[first]["slot"] == "?"
    assert preview(model, host=dict(s.host, proofs={}))[first]["holds"] == "proof"
    assert preview(model, host=dict(s.host, gates={}))[first]["holds"] == "gate"

    # No slot has been asserted when any of the three operations runs.
    for index, operation in enumerate(model["operations"]):
        control = deepcopy(model)
        terms = control["operations"][index]["preconditions"][0]["require"]
        terms.append(dict(fact_type="slot_available", bind={"phase": "$phase"}))
        if operation["id"] == "phase_selection_valid":
            preview(control, "invalid-selection")
        else:
            row = preview(control)[first]
            assert (row["graph"], row["slot"]) == ("eligible", "-")
            assert (row["holds"], row["next"]) == ("model", "inspect-model")
        for term in range(len(terms) - 1):
            weakened = deepcopy(model)
            del weakened["operations"][index]["preconditions"][0]["require"][term]
            preview(weakened, "invalid-model", host=None)
    for change in (dict(fact_type="unknown"), dict(bind={"phase": "$other"})):
        bad = deepcopy(model)
        bad["operations"][0]["preconditions"][0]["require"][0].update(change)
        preview(bad, "invalid-model")
    for change in (dict(effects=[]), dict(status="draft"), dict(preconditions=[None])):
        bad = deepcopy(model)
        bad["operations"][1].update(change)
        preview(bad, "invalid-model")
    assert preview(model) == rows
    rule = s.api["phase_model"]()["phase_selection_valid"]
    for facts in ({"unknown": True}, {"definitions_known": 1}):
        with pytest.raises(s.api["Invalid"], match="invalid-model"):
            s.api["phase_decide"](rule, facts)


@pytest.mark.parametrize("old,new", [
    ("## Phase 17.1:", "##  Phase 17.1: Alias\n## Phase 17.1:"),
    ("- **Status:** complete", "- **Status:** complete\n- **Status**: complete"),
    ("- **Status:** complete", "- **Status:** unsupported"),
    ("phase_status: not_started", "phase_status: invalid"),
    ("completed_phases: 16.5", "completed_phases: 16.5\n'completed_phases': 16.5"),
])
def test_selected_phase_graph_headers(numbered, old, new):
    s = numbered()
    path = s.roadmap if old.startswith(("#", "-")) else s.state
    path.write_text(path.read_text().replace(old, new, 1))
    phase_save(s, "malformed phase declaration")
    phase_call(s, error="invalid-roadmap")


@pytest.mark.parametrize("case", ["draft", "reopened", "alias", "duplicate-status", "list", "prose", "notes"])
def test_selected_phase_review_round(numbered, case):
    s = numbered()
    body, state, transition = s.roadmap.read_text(), s.state.read_text(), s.head
    message = case
    if case == "list":
        extension = "blocked_on:\n- reason: vendor reply\n- reason: legal review\nbase_branch:"
        s.state.write_text(state.replace("base_branch:", extension))
    elif case == "prose":
        s.roadmap.write_text(body + "\n## Phase notes: draft\n")
    elif case == "notes":
        s.roadmap.write_text(body.replace("not_started", "plan_approved", 1))
        s.state.write_text(state.replace("not_started", "plan_approved", 1))
        write(s.roadmap.parent, "phases/17.1-example-1/17.1-01-PLAN.md",
              "<tasks>\n### build\n- **files:** src/p1/\n</tasks>\n")
        write(s.roadmap.parent, "phases/17.1-NOTES.md", "x")
    else:
        draft = body + phase_block("18.1", "17.1 through 17.5", "Draft", "draft")
        if case == "reopened":
            draft = draft.replace("complete", "not_started", 1)
            s.state.write_text(state.replace(BASE_PHASE, '""'))
        elif case == "alias":
            draft += phase_block("016.05", "none", status="complete")
        elif case == "duplicate-status":
            draft = draft.replace("complete", "complete\n- **Status:** not_started", 1)
        s.roadmap.write_text(draft)
        phase_save(s, "draft")
        phase_call(s, host=s.host, error="invalid-roadmap")
        s.roadmap.write_text(body)
        s.state.write_text(state)
        message = "remove draft"
    phase_save(s, message)
    row = phase_rows(phase_call(s, host=s.host))["17.1"]
    if case in ("reopened", "alias", "duplicate-status"):
        assert (row["verified"], row["holds"], row["slot"]) == ("-", "proof", "-")
    else:
        assert (row["verified"], row["scope"], row["slot"]) == (f"{BASE_PHASE}@{transition}", "src/p1/", "1")


@pytest.mark.parametrize("case", ["prose", "history", "symlink"])
def test_selected_phase_review_residual(numbered, case):
    s = numbered()
    body, transition = s.roadmap.read_text(), s.head
    if case == "prose":
        s.roadmap.write_text(body + "\n## Phase-out\n## Phase Überblick\n## Phase (optional)\n## Phase\n")
        s.state.write_text(s.state.read_text().replace("base_branch:", "'notes': draft\nbase_branch:"))
    elif case == "history":
        s.roadmap.write_text(body + "\n## Phase 18.1 - Draft\n## Phase 18a: Draft\n")
        phase_save(s, "unrelated draft headings")
        phase_call(s, host=s.host, error="invalid-roadmap")
        s.roadmap.write_text(body)
    else:
        for path in (s.roadmap, s.state):
            path.write_text(path.read_text().replace("not_started", "plan_approved", 1))
        write(s.roadmap.parent, "phases/17.1-example-1/17.1-01-PLAN.md",
              "<tasks>\n### build\n- **files:** src/p1/\n</tasks>\n")
        (s.roadmap.parent / "phases/17.1-alias").symlink_to("17.1-example-1")
    phase_save(s, case)
    row = phase_rows(phase_call(s, host=s.host))["17.1"]
    assert row["verified"] == f"{BASE_PHASE}@{transition}"
    if case == "symlink":
        assert (row["scope"], row["holds"], row["slot"]) == ("?", "scope", "-")
    else:
        assert (row["scope"], row["holds"], row["slot"]) == ("src/p1/", "-", "1")


@pytest.mark.parametrize("case", "sync historical state fields history checkpoint pattern flat bound".split())
def test_selected_phase_review_compat(numbered, case):
    s = numbered()
    a, b, _, d, e, _ = NUMBERED
    host = s.host
    body = s.roadmap.read_text()

    def rows():
        return phase_rows(phase_call(s, host=host))

    if case == "sync":
        def sync_example(skill):
            guide = (skill / "references/preview.md").read_text()
            return guide.split("For sync, map", 1)[1].split("Read committed", 1)[0]

        assert sync_example(s.entry.parents[1]) == sync_example(ROOT / "skills/milestone/process-roadmap")
    elif case == "historical":
        s.state.write_text(s.state.read_text().replace(BASE_PHASE, '"15, 16.5"'))
        phase_save(s, "retain an unrelated completion")
        assert rows()[a]["slot"] == "1"
        s.roadmap.write_text(body.replace("Depends on:** 16.5", "Depends on:** 15", 1))
        phase_save(s, "depend on the missing definition")
        phase_call(s, host=host, error="unknown-phase")
    elif case in ("state", "fields", "history"):
        if case == "state":
            extension = "blocked_on:\n  - vendor reply\n  - reason: pending\nbase_branch:"
            s.state.write_text(s.state.read_text().replace("base_branch:", extension))
        elif case == "fields":
            annotated = body.replace("Status:** complete", "Status (recorded):** `complete`", 1)
            annotated = annotated.replace("Depends on:**", "Depends on (IDs):**", 1)
            nested = "example-1\n- **Delivers:**\n  - **Status page:** uptime"
            s.roadmap.write_text(annotated.replace("example-1", nested, 1))
        else:
            s.roadmap.write_text(body + "\n## Phase notes\n")
            phase_save(s, "retain prose in history")
            s.roadmap.write_text(body)
        phase_save(s, case)
        assert rows()[a]["slot"] == "1"
        if case == "fields":
            s.roadmap.write_text(body.replace("complete", "complete\n- **Status (old):** complete", 1))
            phase_save(s, "duplicate annotated status")
            phase_call(s, error="invalid-roadmap")
    elif case in ("checkpoint", "pattern"):
        for path in (s.roadmap, s.state):
            path.write_text(path.read_text().replace("not_started", "plan_approved", 1))
        plan = "phases/17.1-example-1/17.1-01-PLAN.md"

        def approve(files, extra=""):
            write(s.roadmap.parent, plan, f"<tasks>\n### build\n- **files:** {files}\n{extra}</tasks>\n")
            phase_save(s, "approve " + files)
            return rows()[a]

        if case == "checkpoint":
            for kind in ("human-verify", "decision"):
                assert approve("src/p1/", f"### confirm\n- **type:** checkpoint:{kind}\n")["slot"] == "1"
            assert approve("src/p1/", "### missing\n")["holds"] == "scope"
        else:
            assert approve("src/p1/*.py")["slot"] == "1"
            host["scopes"][b] = ["src/p1/data.txt"]
            assert approve("src/p1/mod*/test.py")["scope"] == "src/p1/"
            assert rows()[b]["conflict"] == f"{a}:src/p1/"
            host["scopes"][a] = ["src/p1/mod1/"]
            assert rows()[a]["holds"] == "scope"
            del host["scopes"][a]
            for unsafe in ("*.py", "src/p1/*/../bad", "src/p1/*/.git/config"):
                assert approve(unsafe)["holds"] == "scope"
    else:
        live = host["live"]
        live.update(active=["x"], held=["y"], paths=["src/p4/a.py", "src/p1/b.py"])
        if case == "flat":
            assert rows()[a]["conflict"] == "?:src/p1/b.py"
            live["paths"].append("src/p1/c.py")
            result = rows()
            assert result[a]["conflict"] == "?:src/p1/b.py,?:src/p1/c.py"
            assert result[d]["holds"] == "conflict" and result[b]["slot"] == "1"
            live["paths"].clear()
            assert all(row["slot"] == "?" for row in rows().values())
        else:
            host["scopes"].update(x=["src/p1/", "src/p4/"], y=["src/p5/"])
            result = rows()
            assert result[a]["conflict"] == "x:src/p1/b.py,x:src/p1/"
            assert result[e]["conflict"] == "y:src/p5/"
            host["scopes"]["y"].append("src/p1/")
            assert rows()[a]["conflict"] == "?:src/p1/b.py,x:src/p1/,y:src/p1/"


def test_phase_entry_before_reservation(numbered, dispatch_api):
    s = numbered()
    host = numbered_supervisor(s, dispatch_api)
    s.host["proofs"].clear()
    route = host.binding("17.1")["route"]
    route["executable"] = str(s.root / "missing")
    route["branch"] = "topic"
    host.binding("17.1")["ref"] = "refs/heads/topic"
    code, report = host.execute()
    assert code == 2 and "register phase branch" in report and "controller unavailable" in report
    assert "verify predecessor history" in report
    assert not (s.root / ".git/dvt-roadmap-reservations.json").exists()


def test_phase_focused_baseline(dispatch_api):
    calls = []
    def focused(base, environment, ids):
        calls.append(ids)
        return dict(revision=base, environment=environment, results=dict.fromkeys(ids, "old"))

    host = SimpleNamespace(baseline_cache={}, focused_baseline=focused)
    for rev in ("candidate-1", "candidate-2"):
        result = dict(revision=rev, environment="same", failures={"case1": "old", "case2": "new"})
        assert dispatch_api.regression_failures(host, "base", rev, result) == dict(
            base="base", inherited=["case1"], unresolved=["case2"])
    assert calls == [["case1", "case2"]]
    with pytest.raises(dispatch_api.Held):
        dispatch_api.regression_failures(host, "base", "other", result)


def test_phase_manifest_live_parent(numbered, dispatch_api):
    s = numbered()
    api = dispatch_api
    ctx = SimpleNamespace(root=s.root, reader=SimpleNamespace(SETTINGS={"shared_files": ["tools.sha256"]}))
    ticket = dict(product=["src/a"], shared=["tools.sha256"])
    def revision(names):
        rows = []
        for name in names:
            write(s.root, "src/" + name, name)
            rows.append(api.checksum(name.encode()) + "  src/" + name)
        write(s.root, "tools.sha256", "\n".join(rows) + "\n")
        git(s.root, "add", "src", "tools.sha256")
        return git(s.root, "write-tree").strip()

    ticket["tip"] = revision("a")
    parent = revision("ab")
    stale = revision("a")
    api.verify_manifests(ctx, ticket, parent, parent=parent)
    with pytest.raises(api.Held, match="regenerate"):
        api.verify_manifests(ctx, ticket, stale, parent=parent)


def test_installed_prerequisites_and_light(tmp_path, monkeypatch):
    """Reach a real spec through both independent evidence readers. Recheck on drift."""
    from test_tools import ProgressProject, FOCUSED, VERIFICATION
    from test_review_tool import registerable_light_bundle, plan_selection, plan_row, plan_ledger, commit as save

    p = ProgressProject(tmp_path, "dvtm", "milestone", objectives=True)
    sample = p.root / "sample"
    sample.mkdir()
    (sample / "row").write_bytes(b"observation")
    revision = save(p.root, "pinned input")
    tree = digest(json.dumps([["row", digest(b"observation")]], separators=(",", ":")).encode())
    source = dict(path="sample", revision=revision, sha256=tree)
    selection = dict(version=1, outcome="Read Git state", input=source, command=FOCUSED, edges=[])
    folder = None

    def review(plan, driver):
        nonlocal folder
        plan.write_text(plan.read_text() + plan_selection(driver) +
                        "dvt-prerequisites " + json.dumps(selection) + "\n")
        api, root, path, folder, grant = registerable_light_bundle(
            tmp_path, monkeypatch, p.root, plan, "reader", "dvtm")
        receipt = api["register_light_plan"](root, path, folder, grant, write=True)
        ledger = plan.parent / "reviews/plan-r1/FINDINGS.md"
        ledger.parent.mkdir(parents=True)
        ledger.write_text(receipt["marker"] + "\n" + plan_ledger(plan_row("kimi")))
        save(p.root, "classify existing review")

    monkeypatch.setattr(p, "review_plan", review)
    p.prepare(verification=VERIFICATION)
    module = runpy.run_path(str(p.plugin / "skills/process-roadmap/scripts/roadmap.py"))
    db = module["Snapshot"](p.root)
    tip = git(p.root, "rev-parse", "HEAD")
    args = db, p.plugin, "my plans", "reader", P1, tip, "refs/heads/topic/work"
    # The checkout cannot configure the program invoked for a snapshot.
    (p.root / ".devtools/rules_check.settings.json").write_text('{"gnd_command":"false"}')
    before = feature_snapshot(tmp_path)
    fact = module["installed_fact"](*args)
    assert fact and fact["tip"] == tip and "wait" not in fact
    assert feature_snapshot(tmp_path) == before
    with monkeypatch.context() as isolated:
        isolated.setenv("PATH", str(p.root))
        assert module["installed_fact"](*args) is None
    (folder / "synthesis.json").write_text("{}")
    assert module["installed_fact"](*args) is None


@pytest.mark.parametrize("side", ["dvtm", "dvtp"])
def test_application_controller(tmp_path, monkeypatch, side):
    """The installed reader inspects a real multi-decision plan, without creating Boolean rules."""
    from test_tools import ProgressProject, FOCUSED, VERIFICATION
    from test_review_tool import commit as save

    p = ProgressProject(tmp_path, side, "milestone", objectives=True)
    (p.root / ".devtools/gnd-adoption.json").unlink()
    (p.root / "sample").mkdir()
    (p.root / "sample/row").write_bytes(b"observation")
    revision = save(p.root, "pin sample")
    tree = digest(json.dumps([["row", digest(b"observation")]], separators=(",", ":")).encode())
    decisions = ["row-complete", "joint-witness"]
    selection = dict(version=1, outcome="Read Git state",
                     input=dict(path="sample", revision=revision, sha256=tree), command=FOCUSED, edges=[],
                     adoption=dict(mode="incremental", decisions=decisions, application="first",
                                   consumer="example.Reader.inspect"))
    original = p.review_plan

    def review(plan, driver):
        plan.write_text(plan.read_text() + "dvt-prerequisites " + json.dumps(selection) + "\n")
        original(plan, driver)

    monkeypatch.setattr(p, "review_plan", review)
    p.prepare(verification=VERIFICATION)
    for name in ("usage_accounting", "usage_capture", "usage_controller"):
        monkeypatch.delitem(sys.modules, name, raising=False)
    scripts = p.plugin / "skills/process-roadmap/scripts"
    api = runpy.run_path(str(scripts / "dispatch.py"))["controller"]()
    for name in ("usage_accounting", "usage_capture", "usage_controller"):
        monkeypatch.setitem(sys.modules, name, sys.modules.pop(name))
    supervisor = runpy.run_path(str(scripts / "worker.py"))["Supervisor"]
    host = object.__new__(supervisor)
    host.host = SimpleNamespace()
    walk = SimpleNamespace(route=dict(repo=str(p.root), timeout=40), host=host, roadmap=False,
                           phases=[P1, P2], selection=dict(milestone="reader"), authorize=lambda *a: True)
    tool = p.plugin / "skills/process-roadmap-phase/scripts/phase_tool.py"
    result = json.loads(subprocess.check_output(
        [sys.executable, "-I", "-B", tool, "adoption", "--permit", "first", "--milestone", "reader",
         "--route-only", "--format", "json"], cwd=p.root))
    pin = result["data"]["prerequisites_sha256"]
    app = dict(permit="first", prerequisites_sha256=pin, coverage={P1: decisions, P2: decisions[1:]})
    config = dict(DRAFT_CHECKS, application=app)
    del config["procedural"]
    config["base"] = revision

    def verify(request):
        assert request["route"] == result["data"]["route"]
        assert request["unit"] == P1 and request["subject"] == ["--milestone", "reader"]
        assert request["revision"] == git(p.root, "rev-parse", "HEAD")
        assert request["decisions"] == decisions and request["prerequisites_sha256"] == pin
        def observation(x, limit):
            value = digest(json.dumps(x <= limit).encode())
            return dict(input_sha256=digest(str(x).encode()), model_sha256=digest(str(limit).encode()),
                        expected_sha256=value, actual_sha256=value)
        return dict(request_sha256=api.history.digest(api.history.serialize(request)),
                    observations={key: dict(baseline=observation(i, i), changed_input=observation(i+1, i),
                                            changed_model=observation(i, i-1))
                                  for i, key in enumerate(decisions)})

    host.host.verify_application = verify
    checks = api.Checks(walk, P1, config)
    assert "adoption" not in checks.report and not (p.root / ".devtools/gnd-decisions").exists()
    # Exercise the completion boundary including both authority checks.
    reports = []
    host.stage = lambda stage, unit, report: reports.append((stage, unit, report)) is None
    monkeypatch.setattr(checks, "commits", lambda *args: None)
    run = checks.run
    monkeypatch.setattr(checks, "run", lambda name, *a: "" if name == "dedup search" else run(name, *a))
    checks.finish(False)
    assert reports == [("tools", P1, checks.report)]
    assert checks.report["application"]["decisions"] == decisions
    previous = checks.report["application"]
    for change in (dict(procedural="wrong"), dict(adoption=["--rule"]),
                   dict(application=dict(app, coverage={P1: decisions[:1]})),
                   dict(application=dict(app, prerequisites_sha256="f"*64))):
        with pytest.raises(api.Blocked):
            api.Checks(walk, P1, dict(config, **change))
    for fault in ("missing", "model", "same", "mismatch", "replay", "true", "dirty"):
        def broken(request):
            reply = verify(request)
            rows = reply["observations"]
            tests = rows[decisions[0]]
            if fault == "missing":
                del rows[decisions[1]]
            elif fault == "model":
                tests["changed_model"] = tests["changed_input"]
            elif fault == "same":
                tests["changed_input"].update({k: tests["baseline"][k] for k in ("expected_sha256", "actual_sha256")})
            elif fault == "mismatch":
                tests["changed_model"]["actual_sha256"] = tests["baseline"]["actual_sha256"]
            elif fault == "replay":
                reply["request_sha256"] = previous["request_sha256"]
            elif fault == "true":
                return True
            else:
                (p.root / "extra").write_text("uncommitted")
            return reply
        host.host.verify_application = broken
        with pytest.raises(api.Blocked):
            checks.finish(False)
        assert len(reports) == 1 and "application" not in checks.report
    (p.root / "extra").unlink()
    del host.host.verify_application
    with pytest.raises(api.Blocked):
        api.Checks(walk, P1, config)

@pytest.mark.parametrize("repair", [False, True])
def test_native_worker_checkpoints(tmp_path, repair):
    """Exercise the installed worker's live boundaries and stopped-worker replay."""
    script = ROOT / "plugins/dvtm/skills/process-roadmap/scripts/worker.py"
    api = runpy.run_path(str(script))
    dispatch = api["dispatch"]
    git(tmp_path, "init", "-q")
    write(tmp_path, "src/task", "initial")
    commit(tmp_path, "approval")
    home = "my plans/milestones/reader"
    folder = home + "/evidence/phase-1"
    manifest = folder + "/inputs.json"
    record = home + "/002-phase-1.md"

    def head(**kwargs):
        return git(tmp_path, "rev-parse", "HEAD")

    ticket = dict(native=True, tip=head(), paths=[home + "/", "src/task"], checkout=str(tmp_path),
                  manifest_path=manifest, inputs=[], outputs=[], unit=P1, attempt="owner")
    charges = []
    db = dispatch.Database(tmp_path)
    supervisor = api["Supervisor"]
    worker = object.__new__(supervisor)
    worker.t, worker.root = ticket, tmp_path
    worker.ctx = SimpleNamespace(db=db)
    worker.owner = SimpleNamespace(ctx=worker.ctx, current=head, audit=lambda **kw: (set(), set()), scope=lambda files: True)
    worker.route = dict(state=str(tmp_path))
    worker.selection = {}
    worker.limits, worker.charged = dict(commit=5), set()
    worker.reset()
    worker.record = record

    def stage(name, unit, proof):
        if name == "prepare":
            write(tmp_path, manifest, "{}")
            worker.pins[manifest] = digest(b"{}")
            write(tmp_path, home + "/notes/phase-1-progress.json", "start")
        elif name == "gates":
            write(tmp_path, "src/task", "tested")
        elif name == "affected-gates":
            write(tmp_path, "src/task", "repaired")
        elif name == "attest":
            write(tmp_path, home + "/notes/reviews/phase-1-r1/brief.json", "brief")
            write(tmp_path, folder + "/verification.json", "verified")
        elif name == "record":
            write(tmp_path, folder + "/attestation.json", "attested")
            write(tmp_path, record, "phase")
            return True
        else:
            assert name == "commit"
        commit(tmp_path, name)
        return True

    worker.host = SimpleNamespace(authorize=lambda *a: True, stage=stage,
                                  debit=lambda *args: charges.append(args[-1]) is None)
    try:
        for name in ["prepare", "gates"] + (["affected-gates"] if repair else []) + ["attest", "record", "commit"]:
            assert worker.stage(name, P1, None)
        worker.verify_commit()
        assert len(set(charges)) == 4 + repair
        assert "src/task" in dispatch.unit_writes(db, ticket, head())
        with pytest.raises(dispatch.Held, match="ancestry"):
            dispatch.unit_writes(db, dict(ticket, native=False), head())
        with pytest.raises(dispatch.Held, match="undeclared"):
            dispatch.unit_writes(db, dict(ticket, paths=[home + "/"]), head())
        write(tmp_path, "src/task", "late")
        commit(tmp_path, "unexpected")
        with pytest.raises(dispatch.Held, match="changed native"):
            worker.current()
        with pytest.raises(dispatch.Held):
            dispatch.unit_writes(db, ticket, head())
    finally:
        db.close()


@pytest.mark.parametrize("tested, fault", [(False, None), (True, None), (False, "archive"), (True, "replacement")])
def test_resume_native_retry(tmp_path, dispatch_api, monkeypatch, tested, fault):
    """Preserve the stopped checkout, re-admit from its approval, never credit its work."""
    d = dispatch_api
    coordinator = tmp_path / "main"
    coordinator.mkdir()
    git(coordinator, "init", "-q")
    write(coordinator, "src/task", "initial")
    commit(coordinator, "approval")
    tip = git(coordinator, "rev-parse", "HEAD")
    tree, archive = tmp_path / "worker", tmp_path / "archive"
    git(coordinator, "worktree", "add", "-b", "topic", str(tree), tip)
    home = "my plans/milestones/reader"
    manifest = home + "/evidence/phase-1/inputs.json"
    write(tree, manifest, "{}")
    write(tree, home + "/notes/phase-1-progress.json", "start")
    commit(tree, "start")
    checkpoints = [git(tree, "rev-parse", "HEAD")]
    write(tree, "src/task", "draft")
    if tested:
        commit(tree, "implementation")
        checkpoints.append(git(tree, "rev-parse", "HEAD"))
    ref = "refs/heads/topic"
    db = d.Database(coordinator)
    grant = dict(provider="dvtm", common_sha256=d.checksum(os.fsencode(coordinator / ".git")))
    binding = dict(checkout=str(tree), ref=ref, enforce_paths=True)
    ticket = dict(native=True, project=tip, slug="reader", tip=tip, base=tip, ref=ref, unit=P1,
                  paths=[home + "/", "src/task"], root=str(coordinator), checkout=str(tree), head=tip,
                  manifest_path=manifest, inputs=[], sources=[], predecessor=None, grant=grant,
                  pins={ref: tip}, attempt="owner", generation=1, binding_id=d.fingerprint(binding),
                  plan_sha256="plan", order=[P1, "close"], gate_id=d.fingerprint({}), new=False)
    retry = dict(checkpoints=checkpoints, files={} if tested else {"src/task": ["100644", digest(b"draft")]},
                 checkout=str(archive), ref="refs/heads/retained")
    op = dict(state="stopped", settled=True, slot="slot", ticket=ticket, native_retry=retry)
    saved = dict(ticket, state="held")
    book = dict(owners={d.owner_key(ticket): deepcopy(saved)}, accepted={})
    effects = []

    def preserve(t, request):
        effects.append("archive")
        git(tree, "branch", "-m", "retained")
        git(coordinator, "worktree", "move", str(tree), str(archive))
        git(coordinator, "worktree", "add", "-b", "topic", str(tree), tip)
        if fault:
            write(archive if fault == "archive" else tree, "src/task", "drift")
        return True

    host = SimpleNamespace(binding=lambda slug: binding, archive_native=preserve,
                           release=lambda slot: effects.append(slot) is None)
    ev = SimpleNamespace(orders={"reader": ticket["order"]}, native={("reader", P1, tip)},
                         records={}, plans={"reader": "plan"}, fact=lambda *a: {},
                         items={"reader": dict(ref=ref, writes={P1: ticket["paths"]}, base={})},
                         outputs={}, links={("reader", P1): []}, inputs={("reader", P1): []},
                         db=SimpleNamespace(tips={ref: checkpoints[-1], "HEAD": tip}))
    ctx = SimpleNamespace(host=host, db=db, root=coordinator, harness="codex", grant=grant,
                          observe=lambda: ev, locked=lambda: nullcontext(book), publish=lambda b: None,
                          provider=lambda tree: "dvtm", planning="my plans", plugin="installed",
                          run_authority=lambda: None, routing_files={})
    monkeypatch.setitem(d.authorize.__globals__, "route_files", lambda *a: {})
    monkeypatch.setattr(d.road, "delivery", lambda *a: ("my plans", "installed"))
    try:
        for change in (dict(settled=False), dict(native_retry=dict(retry, checkpoints=[tip])),
                       dict(native_retry=dict(retry, files={"src/task": ["100644", digest(b"changed")]}))):
            with pytest.raises(d.Held):
                d.recover_owner(ctx, dict(op, **change), saved)
            assert not effects and book["owners"]
        git(tree, "add", "src/task")
        if not tested:
            with pytest.raises(d.Held):
                d.recover_owner(ctx, op, saved)
            git(tree, "restore", "--staged", "src/task")
        if fault:
            with pytest.raises((d.Held, d.Wait)):
                d.recover_owner(ctx, op, saved)
            assert effects == ["archive"] and book["owners"] and not book["accepted"]
            return
        assert d.recover_owner(ctx, op, saved) is None
        assert effects == ["archive", "slot"] and not book["owners"] and not book["accepted"]
        assert git(tree, "rev-parse", "HEAD") == tip and not git(tree, "status", "--porcelain")
        assert git(archive, "rev-parse", "HEAD") == checkpoints[-1]
        assert (archive / "src/task").read_text() == "draft"
    finally:
        db.close()
