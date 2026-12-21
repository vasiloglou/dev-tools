# Findings ledger for close-r1

The reviewer requested changes at 2419a866. The milestone remains open.
Reproducers refer to [the close evidence](../../../evidence/close/README.md).
Artifact and Evidence identify files already tracked at that revision.
Commit 94acf018 retains the original observations and open dispositions.
The owner authorized the repairs, integration of #259 and one more Claude
Code close review. The [second verification](../../../evidence/close/r2/verification.json)
records the reruns. No close ruling has been made.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes | Key | Criterion | Impact | Reproducer | Owner | Target | Artifact | Evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| F1 | Request union root constraints ignored | yes | blocking | fixed | 4e982f8d | check_envelope checks dispatch roots before accepting their members. Both inspectors and drive now reject the one-property request limit and mandatory notification input. Gate exited 0. `uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_controller.py -k inspect_codex_protocol` | request-union-root | O1 | wrong-answer | controls.md request-limit and dispatch.md request-limit | #256 implementer | none | skills/coders/scripts/usage_controller.py@a7a380cb3305f9435cecaabc923ee84a11e3f1b1a41ca2a0f213de16707b368d | tests/fixtures/codex-protocol/0.179.0.json@46316fd838fd66bafdc5c43b54834f7614743549c4c0a8a4d07551aa70828547 |
| F2 | Tool result cannot satisfy the outer object policy | yes | blocking | fixed | 4e982f8d | project refuses restrictive additionalProperties beside a union, including the tool result and the nested initialize capability. The original payloads remain valid. Gate exited 0. `uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_controller.py::test_codex_usage_evidence` | tool-result-outer-object | O3 | wrong-answer | controls.md tool-result and dispatch.md tool-result | #256 implementer | none | skills/coders/scripts/usage_controller.py@a7a380cb3305f9435cecaabc923ee84a11e3f1b1a41ca2a0f213de16707b368d | tests/fixtures/codex-protocol/0.179.0.json@46316fd838fd66bafdc5c43b54834f7614743549c4c0a8a4d07551aa70828547 |
| F3 | Planned gate totals omit contrary supplementary results | yes | blocking | fixed | 4e982f8d | test_inspect_codex_protocol_close covers both installed copies and direct drive. evidence/close/r2/verification.json shows the four earlier mismatches and all eight new outcomes. Direct dispatch refused before reservation. Gate exited 0. `uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_controller.py` | close-control-coverage | controller | missing-evidence | Compare controls.json with verification.json and the member-only controls in test_codex_outbound_constraints | #256 implementer | none | tests/test_usage_controller.py@729692d501475327c0b82436daefd7efe6d2eb305998df2e32597cfff4efa035 | .planning/milestones/codex-usage-compatibility/002-phase-1.md@696346f095ba4573896f015b4694c58cd9c5a0e251b87f5d8eeaed66f35b92e8 |
| F4 | Missing event properties produce the wrong refusal | yes | blocking | fixed | 4e982f8d | Missing completion properties now return P10 without a launch or ledger. Malformed JSON still returns P9. Gate exited 0. `uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_controller.py -k inspect_codex_protocol` | completion-category | O1 | wrong-answer | follow-up.md test_event_category | #256 implementer | none | skills/coders/scripts/usage_controller.py@a7a380cb3305f9435cecaabc923ee84a11e3f1b1a41ca2a0f213de16707b368d | .planning/milestones/codex-usage-compatibility/notes/phase-1-corpus/expected.json@419079f6391346e965b2e02a48639e27c1f16056d69b21981bdbad5bb0de210b |
| F5 | Runtime from another checkout remains selectable | yes | hardening | fixed | 4e982f8d | test_probe_runtime_prefix checks the active checkout, another registered worktree and a runtime link into it. A trusted Git-managed package prefix still works. Direct regression exited 0. `uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_controller.py -k 'inspect_codex_protocol_close or probe_runtime_prefix' --tb=short` Gate exited 0. `uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_controller.py -k inspect_codex_protocol` | runtime-checkout | O1 | none | follow-up.md test_other_worktree_path | #256 implementer | none | skills/coders/scripts/usage_controller.py@a7a380cb3305f9435cecaabc923ee84a11e3f1b1a41ca2a0f213de16707b368d | .planning/milestones/codex-usage-compatibility/notes/phase-1-spec.md@d25b9747179169edd75112ef390325d97832d94291b678645b21e7f184a57308 |
| F6 | Main and the branch both select 0.2.111 | yes | completeness | fixed | acd57873 | Integrated b5a90938 and regenerated both plugins at 0.2.112. Parity, strict index, reach and release inputs were rechecked on the integrated branch. Gate exited 0. `uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base $(git merge-base origin/main HEAD)` | release-collision | build | none | Compare devtools/PLUGIN_VERSION at 2419a866 and b5a90938 | dev-tools owner | none | devtools/PLUGIN_VERSION@6edc125f4bf7b8eb2750da8100c895cab0aba25e028a58d13469065acf3b4e80 | .planning/milestones/codex-usage-compatibility/002-phase-1.md@696346f095ba4573896f015b4694c58cd9c5a0e251b87f5d8eeaed66f35b92e8 |

F1 and F2 reproduced before review. F3 concerns the gap in the original
verification summary. The new tests and summary cover that gap. F4 and F5
reproduced after review. F6 was a separate integration dependency. The gate
in each row cites a command from the plan. The additional targeted
commands, observed categories and effects are in the repair record.

## Review convergence

| Round | Seats | Per-seat counts | Self-inflicted / total | Blocking / total | Severity ceiling | Verdicts |
|---|---|---|---|---|---|---|
| close-r1 | 1 | Claude Code 6 | 0/6 | 4/6 | blocking | CHANGES_REQUESTED |

No earlier close round preceded close-r1. One of six findings is completeness.
The owner authorized one further independent close round. Stop after close-r2
regardless of verdict. In particular, stop if more than half the findings were
caused by the previous close repairs or if the same seat reports flat or
increasing counts for two consecutive rounds with declining severity. A
finding on changed code alone does not prove the repair caused it. Any
outstanding blocker holds close.
