# Findings ledger for close-r2

Claude Code checked bebde997 and requested changes. The reviewer read the
six prior repairs and confirmed each by inspection. The implementer ran
the [reproductions](../../../evidence/close/after-r2/README.md) separately.
Artifact and Evidence refer to the reviewed bytes. The new work has no
independent review or owner close ruling.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes | Key | Criterion | Impact | Reproducer | Owner | Target | Artifact | Evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| F1 | Overlapping object alternatives accepted | yes | blocking | fixed | da68ac78 | All five new shapes are refused before launch in both installed inspectors and drive. test_inspect_codex_protocol_close covers the three object unions. Gate exited 0. `uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_controller.py -k inspect_codex_protocol` | tagged-union-overlap | O1 | wrong-answer | Append either F1 alternative to both copies of UserInput as in the untagged and free-tag cases. | #256 implementer | none | skills/coders/scripts/usage_controller.py@e2c8de1a84906e39b8b30adba872090bc05039bbd93dfc65d6b87cbef47ee4f9 | tests/test_usage_controller.py@f06d1e7d04034b21ddbe9f279cfb0acb1de9fed848e7ee63ab022451db26c4d9 |
| F2 | Missing guidance for Node links into other worktrees | yes | hardening | fixed | f88d8312 | test_runtime_guide reads both generated guides. The four corresponding pages name the same exclusion. Direct regression exited 0. `uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_controller.py -k 'inspect_codex_protocol_close or probe_runtime_prefix or runtime_guide' --tb=short` See the controller gate in the final close verification. `uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_controller.py` | runtime-guide | controller | none | Compare the coders guide with the linked-node case in test_probe_runtime_prefix. | dev-tools owner | none | skills/coders/SKILL.md@4e7116275d01258b843904a24d8e4a5b021c66e2ff6e07342fa817305ec8ce16 | skills/coders/scripts/usage_controller.py@e2c8de1a84906e39b8b30adba872090bc05039bbd93dfc65d6b87cbef47ee4f9 |
| F3 | Missing positive baseline in the protocol model challenge | yes | completeness | fixed | da68ac78 | The challenge now exercises P1 and P10 before mutation and after rollback. Both changes were detected by P10. See evidence/close/after-r2/challenges.json. Gate exited 0. `uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_controller.py -k inspect_codex_protocol` | protocol-challenge-baseline | O1 | none | Compare model_challenges[0].baseline.case and negative.case in the reviewed observations. | #256 implementer | none | .planning/milestones/codex-usage-compatibility/evidence/close/r2/observations.json@859afbbb3df75410762cb99779075c5bf509a2149ae53122b5255066b85d54fe | .planning/milestones/codex-usage-compatibility/evidence/close/r2/verification.json@208b1ea2b21cb5599f60fe90fb3428c529ddb3d7baae8e333f5facd607455d5e |

## Review convergence

| Round | Seats | Per-seat counts | Self-inflicted / total | Blocking / total | Severity ceiling | Verdicts |
|---|---|---|---|---|---|---|
| close-r1 | 1 | Claude Code 6 | 0/6 | 4/6 | blocking | CHANGES_REQUESTED |
| close-r2 | 1 | Claude Code 3 | 2/3 | 1/3 | blocking | CHANGES_REQUESTED |

Count F1 conservatively. The missing tag became admissible after the
close-r1 F4 repair. The unconstrained tag was already accepted. F2 arose
from the new runtime exclusion in the F5 repair. F3 predates both rounds.
Two of three findings are at least partly attributable to prior repairs.
Stop here under the convergence rule and the one-round authorization.
