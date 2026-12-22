# Qualification repairs for #264

The owner requested both fixes, focused checks on beast-3 and a local commit.
The earlier phase record remains the evidence for its original revision.
The base for this repair is af843b68. The branch includes #266. Release
0.2.115 was taken by #267, so both packages were rebuilt at 0.2.116.
This change does not integrate #267 or publish a release.

## Refusal and replacement

The [additional controls](../evidence/close/controls.md) exposed a second
authorization refusal that replaced another checkout's proof before a
turn started. In both installations the original one-turn checkout
then reported blocked capacity. The pending marker now retains the prior
binding and variants. Publication advances the generation only after a
verified replacement. The implementation also reconstructs that generation
when the producer stopped after durable success but before publication.
Unknown outcomes continue to block competing checkouts.

## Recovery from a terminal gap

A crash after a matching terminal but before Stop left an open journal
and a qualification gap that settlement refused. The original supervisor
can now settle the exact automatic qualification after a private audit.
A later discovery refusal with no journal preserves the earlier audit
target. Its own receipt cannot authorize settlement of the original row.
The controller keeps the charge and closes an open run as interrupted.
A fresh authorized measurement is still required to replace missing proof.
An audit alone cannot publish a qualification.

## Focused evidence

The two supplemental commands exited 1 before repair, with two failures
in each. The combined command below ran the same scripts again on beast-3.
D denotes the disposable directory containing the extracted controls.
The remaining selections cover the committed regression tests and their
direct neighbors. No live qualification or independent review was run
for these changes.

```text
uv run --no-project --python 3.11 --with pytest python -m pytest -q "$D/close_cases.py" "$D/close_origin.py" --tb=short
10 passed in 43.15s
exited 0

uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_progress.py -k "qualification_late_refusal or qualification_replacement or refused_invalidation or qualification_binding or qualification_reuse" --tb=short
22 passed, 264 deselected in 117.66s (0:01:57)
exited 0

uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_progress.py -k "qualification_terminal_gap or settle_qualification or qualification_crash or bound_recovery or work_recovery" --tb=short
20 passed, 266 deselected in 72.88s (0:01:12)
exited 0

uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_progress.py -k "qualification_variants or clear_after_drift or qualification_clear_during_prepare or qualification_private_record or qualification_retry_limit" --tb=short
10 passed, 276 deselected in 64.77s (0:01:04)
exited 0

uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_controller.py::test_review_settled_recovery --tb=short
6 passed in 23.49s
exited 0

uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base $(git merge-base origin/main HEAD)
exited 0
```
