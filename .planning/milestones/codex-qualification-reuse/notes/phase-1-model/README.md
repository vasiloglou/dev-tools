# Policy replay

The recovery snapshot uses the approved entry revision. The additive qualification model keeps the earlier protocol, route and usage decisions intact. The two changed models are negative controls. The test reads the same typed requirements as the shipped bindings, substitutes each decision in an isolated installation, applies the original and changed input and then restores the original. The bypass must disagree with the independent expected refusal. A1 holds a single work turn after a real synthetic qualification. B3 reads the head after durable local success. C4 changes the peer inventory on the second ledger. B4 substitutes an empty observation list only at publication after a completed synthetic turn. Each changed input must reach and fail its named decision. The native zero-observation and missing-identity cases run separately in the controller suite. The crash test separately checks replay of a stranded producer.

Run from a disposable project root on the test host with both providers rebuilt. The following command extracts the fixture to a temporary directory. The case files and replay results are regenerated under evidence/phase-1.

```sh
scratch=$(mktemp -d)
sed -n '/^```python$/,/^```$/p' .planning/milestones/codex-qualification-reuse/notes/phase-1-model/README.md | sed '1d;$d' > "$scratch/replay.py"
uv run --no-project --python 3.11 --with pytest python -m pytest -q "$scratch/replay.py"
```

```python
"""Offline model challenges. Run with the focused pytest command in README.md."""
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import sys

import pytest

ROOT = Path.cwd().resolve()
NOTES = ROOT / ".planning/milestones/codex-qualification-reuse/notes/phase-1-model"
OUT = NOTES.parents[1] / "evidence/phase-1"
sys.path.insert(0, str(ROOT / "tests"))

from test_usage_progress import case, supervised, desktop_route, auto_run, resume_auto


def pin(path):
    return dict(path=str(path.relative_to(ROOT)), sha256=hashlib.sha256(path.read_bytes()).hexdigest())


def save(name, data):
    path = OUT / (name + ".json")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2) + "\n")
    return pin(path)


def bindings(model):
    return {op["id"]: {group["id"]: {item["bind"]["signal"]: item["bind"]["reading"]
                                     for item in group["require"]}
                       for group in op["preconditions"]} for op in model["operations"]}


def trial(case, host, reuse, change, monkeypatch):
    if reuse:
        # Seed only a measured qualification under the selected policy. Withhold
        # work even on the original so the second ledger is the only work test.
        host.denied = ("01.1", "implementation")
        with pytest.raises(case.controller.Blocked):
            auto_run(case, host)
        assert host.reports[0] == ("performed", "first-use")
        assert len(case.events("turn/start")) == 1
        host = resume_auto(case, host, "candidate")
        if change:
            case.fault = "mcp-disabled"
    elif change:
        api = case.controller
        publish = api.publish_qualification
        read = api.history.read_capture_state

        def empty(path):
            journal = deepcopy(read(path))
            journal["runs"][-1]["observations"] = []
            return journal

        def challenge(*args, **kwargs):
            with monkeypatch.context() as scoped:
                scoped.setattr(api.history, "read_capture_state", empty)
                return publish(*args, **kwargs)

        monkeypatch.setattr(api, "publish_qualification", challenge)
    try:
        auto_run(case, host)
        completed = True
    except case.controller.Blocked:
        completed = False
    if reuse:
        return completed and host.reports == [("reused", "match")]
    # The durable head, not a successful stop or the work result, proves publication.
    directory = case.base / "proofs"
    head, = directory.glob("*.head")
    path = head.with_suffix("." + head.read_text().split()[0] + ".json")
    return bool(json.loads(path.read_bytes())["variants"])


@pytest.mark.parametrize("reuse", [True, False], ids=["reuse", "publication"])
@pytest.mark.parametrize("challenge", ["original", "changed_input", "changed_model", "bypass", "restored"])
def test_effect(case, supervised, reuse, challenge, monkeypatch):
    _, host = supervised
    api = case.controller
    op = api.REUSE if reuse else api.PUBLICATION
    original = NOTES / "qualification/model.orm.yaml"
    model = json.loads(original.read_bytes())
    for name, groups in bindings(model).items():
        assert api.DECISIONS[name] == groups
    changed = deepcopy(model)
    group, signal, value = ("reuse", "inventory", "changed") if reuse else ("publish", "minimum_observations", "2")
    edge, = [req["bind"] for item in changed["operations"] if item["id"] == op
             for rule in item["preconditions"] if rule["id"] == group
             for req in rule["require"] if req["bind"]["signal"] == signal]
    edge["reading"] = value
    changed_path = NOTES / (op + ".orm.yaml")
    changed_path.write_text(json.dumps(changed, indent=2) + "\n")
    mutation = challenge in ("changed_model", "bypass")
    if mutation:
        monkeypatch.setitem(api.DECISIONS, op, bindings(changed)[op])
    if challenge == "bypass":
        decide = api.admits
        monkeypatch.setattr(api, "admits", lambda name, action, **facts:
                            (name, action) == (op, group) or decide(name, action, **facts))
    change = challenge == "changed_input"
    seen = []
    decide_case = api.admits

    def observe(name, action, **facts):
        allowed = decide_case(name, action, **facts)
        if (name, action) == (op, group):
            seen.append((facts[signal], allowed))
        return allowed

    monkeypatch.setattr(api, "admits", observe)
    result = trial(case, host, reuse, change, monkeypatch)
    if change:
        assert ("changed" if reuse else 0, False) in seen
    else:
        assert ("match" if reuse else 1, challenge != "changed_model") in seen
    expected = challenge in ("original", "restored")
    assert (result != expected) == (challenge == "bypass")
    scenario = ("C4" if change else "A1") if reuse else ("B4" if change else "B3")
    inp = save(op + "-" + scenario, dict(story=scenario, changed_inventory=reuse and change,
                                         empty_at_publication=not reuse and change))
    rule = pin(changed_path if mutation else original)
    outcome = dict(exit=int(not result), output=result)
    save(op + "-" + challenge + "-" + host.selected["provider"],
         dict(decision=op, challenge=challenge, input=inp["sha256"], model=rule["sha256"], result=outcome))


def test_packet():
    decisions = []
    for choice, invariant, stories in (
        ("reuse", "One work slot suffices only on an exact inventory match.", ("A1", "C4")),
        ("publication", "Durable success requires positive observed native usage.", ("B3", "B4")),
    ):
        name = "codex_qualification_" + choice
        cases = {}
        for label in ("original", "changed_input", "changed_model"):
            paths = [OUT / (name + "-" + label + "-" + side + ".json") for side in ("dvtm", "dvtp")]
            assert paths[0].read_bytes() == paths[1].read_bytes()
            input_path = OUT / (name + "-" + stories[int(label == "changed_input")] + ".json")
            model = NOTES / (name + ".orm.yaml" if label == "changed_model" else "qualification/model.orm.yaml")
            expected = dict(exit=int(label != "original"), output=label == "original")
            cases[label] = dict(input=pin(input_path), model=pin(model), expected=expected, replay=pin(paths[0]))
        decisions.append(dict(id=name, invariant=invariant, owner=name,
                              reuse=dict(choice="adapt", component="coders.controller",
                                         evidence=pin(NOTES / "qualification/bindings.txt")),
                              observations=save(name + "-cases", dict(decision=name, cases=cases))))
    save("repair", dict(version=1, decisions=decisions))
```
