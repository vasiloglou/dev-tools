# Additional close controls for #264

Tested af843b68 on beast-3 using the two installed provider fixtures,
a synthetic App Server and isolated directories. The checks use no live
account. The second checkout changes a policy input while retaining the
version, account and model. The final checkout uses the original policy,
a fresh one-turn ledger and the original branch.

| Case | Expected outcome | Observed in both providers |
|---|---|---|
| Refuse the first qualification authorization | Original proof usable | One work turn, reused match |
| Refuse the second authorization, immediately before dispatch | Original proof usable | No extra qualification dispatched, original checkout blocked on capacity |
| Exit while holding the producer marker before measurement | Clear on another ledger refused | Clear refused without a turn |

Both refusal cases observed the same two initial turn starts and a refused
row in the other checkout. See the [specification](../../notes/phase-1-spec.md)
sections 6.2 to 6.4. These are additional checks beyond the declared gates.
The selected branch and version remained unchanged throughout.

An earlier clear control raised an exception in the Stop hook **after**
receipt of a matching terminal event. The controller had already recorded
a known measurement gap. Clear succeeded for that case, which did not
exercise a pending producer. The corrected control below terminates the
child before measurement. Only that control is used for the pending case.

## Reproduction

Run from the repository root on beast-3. D is a disposable test directory.

```sh
D=$(mktemp -d)
sed -n '/^## Reproduction$/,/^## Observations$/p' .planning/milestones/codex-qualification-reuse/evidence/close/controls.md | sed -n '/^```python$/,/^```$/p' | sed '1d;$d' > "$D/close_cases.py"
uv run --no-project --python 3.11 --with pytest python -m pytest -q "$D/close_cases.py" --tb=short
```

```python
"""Offline #264 close controls using the installed controller fixtures."""
from pathlib import Path
import sys
import multiprocessing
import os
import pytest
sys.path.insert(0, str(Path.cwd() / "tests"))
from test_usage_progress import (
    case, supervised, desktop_route, auto_run, auto_stop, resume_auto, review_attempts,
)


@pytest.mark.parametrize("deny_at", [1, 2])
def test_late_refusal(case, supervised, monkeypatch, deny_at):
    _, host = supervised
    auto_run(case, host)
    api = case.controller
    other = resume_auto(case, host, "other", 2)
    original = other.authorize
    checkout = case.b
    branch = case.route["branch"]
    case.b = case.a
    case.route.update(repo=str(case.b), branch="base")
    monkeypatch.chdir(case.b)
    checks = []

    def revoke(unit_route, selected, unit, stage, request=None):
        if stage == "qualification":
            checks.append(stage)
            if len(checks) == deny_at:
                return False
        return original(unit_route, selected, unit, stage, request)

    with monkeypatch.context() as patch:
        patch.setattr(api, "LOCAL_FEATURES", api.LOCAL_FEATURES - {"credential_masking"})
        patch.setattr(other, "authorize", revoke)
        auto_stop(case, other)
    case.b = checkout
    case.route.update(repo=str(checkout), branch=branch)
    monkeypatch.chdir(checkout)
    assert len(checks) == deny_at
    assert len(case.events("turn/start")) == 2
    assert review_attempts(case)[-1]["status"] == "refused"
    back = resume_auto(case, host, "back", 1)
    try:
        auto_run(case, back)
    except api.Blocked:
        raise AssertionError(("original checkout refused", back.reports)) from None
    assert back.reports == [("reused", "match")]


def test_clear_blocks_after_uncertain_producer(case, supervised, monkeypatch):
    _, host = supervised
    api = case.controller
    def crash():
        api.Admission.measured = lambda *args, **kwargs: os._exit(23)
        auto_run(case, host)

    job = multiprocessing.get_context("fork").Process(target=crash)
    job.start()
    job.join(30)
    assert job.exitcode == 23
    assert not case.events("turn/start")
    waiting = resume_auto(case, host, "waiting", 2)
    try:
        api.clear_qualification(case.route, waiting)
    except api.Blocked:
        pass
    else:
        raise AssertionError("cleared a pending producer")
    assert not case.events("turn/start")
```

## Observations

The command exited 1. Both failures were in the second authorization
case. The assertion and summary lines follow.

```text
E   AssertionError: ('original checkout refused', [('blocked', 'capacity')])
E   AssertionError: ('original checkout refused', [('blocked', 'capacity')])
2 failed, 4 passed in 22.90s
```

## Original ledger after interruption

The original producer exits without unwinding the controller. Reuse the
existing synthetic audit fixture and the original unit with recovery
requested. Compare an exit before measurement with one after receipt
of a matching terminal and persistence of the gap but before the Stop
hook records the measurement. No new measurement may be inferred from
the incomplete turn. The question is whether the original ledger can
establish a known failure and authorize a fresh attempt.

```sh
D=$(mktemp -d)
sed -n '/^## Original ledger after interruption$/,$p' .planning/milestones/codex-qualification-reuse/evidence/close/controls.md | sed -n '/^```python$/,/^```$/p' | sed '1d;$d' > "$D/close_origin.py"
uv run --no-project --python 3.11 --with pytest python -m pytest -q "$D/close_origin.py" --tb=short
```

```python
"""Resume an interrupted qualification on the same ledger."""
from pathlib import Path
import sys
import os
import multiprocessing
import pytest
sys.path.insert(0, str(Path.cwd() / "tests"))
from test_usage_progress import case, supervised, desktop_route, auto_run, review_attempts
from test_usage_controller import review_confirmation, review_settle


@pytest.mark.parametrize("where", ["production", "terminal"])
def test_origin_recovery(case, supervised, where):
    _, host = supervised
    case.route.update(max_turns=6)
    api = case.controller

    def crash():
        if where == "production":
            api.Admission.measured = lambda *args, **kwargs: os._exit(23)
        else:
            original = api.capture.hook

            def interrupt(journal, client, event, root):
                if event["hook_event_name"] == "Stop":
                    os._exit(23)
                return original(journal, client, event, root)

            api.capture.hook = interrupt
        auto_run(case, host)

    job = multiprocessing.get_context("fork").Process(target=crash)
    job.start()
    job.join(30)
    assert job.exitcode == 23
    row, = review_attempts(case)
    assert row["status"] == ("gap" if where == "terminal" else "reserved")
    try:
        review_settle(case, review_confirmation(case), milestone="roadmap.01.1", phase="phase-01")
        audit = "accepted"
    except api.Blocked:
        audit = "refused"
    host.recovery = True
    try:
        auto_run(case, host)
    except api.Blocked:
        raise AssertionError((where, row["status"], audit, host.reports,
                              [a["status"] for a in review_attempts(case)])) from None
    assert [a["status"] for a in review_attempts(case)][-2:] == ["qualified", "completed"]
```

The command exited 1. On both providers the pre-measurement case
recovered. Both exits at the terminal left the originating checkout
unable to proceed with the fixture audit. The original row was a gap.
Settlement refused it and a fresh recovery returned pending. The test
did not clear the store, change a grant or manufacture usage.

```text
E   AssertionError: ('terminal', 'gap', 'refused', [('blocked', 'pending')], ['gap', 'refused'])
E   AssertionError: ('terminal', 'gap', 'refused', [('blocked', 'pending')], ['gap', 'refused'])
2 failed, 2 passed in 10.48s
```
