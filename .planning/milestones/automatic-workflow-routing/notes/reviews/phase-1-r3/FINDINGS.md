# Phase 1, round 3 findings

The independent review returned CHANGES_REQUESTED. It replayed the third batch and confirmed 32 observations and zero unmet checks. Repair locations below describe local worktree changes following that review.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | Codex-only synced rules used a Claude phase-tool path | yes | blocking | fixed | worktree, rules_check.py | Flat and nested Codex-only installations now resolve the sibling reader. Explicit settings retain precedence. |
| F2 | Several approved corpus cases were absent | yes | completeness | fixed | worktree, test_workflow_routing_setup.py | Added executable conflicts for malformed sections, competing skills, policy divergence and concurrent edits, namespace rejection, invoking-root controls and the inspection tool list. |
| F3 | An unclosed fence caused repeated writes | yes | blocking | fixed | worktree, setup.py | Preview/apply refuse the unclosed fence. Tests preserve all original bytes for either instruction file. |
| F4 | Print-mode permissions were undocumented | yes | completeness | fixed | worktree, README.md and docs/adopt.html | Documents exact sync permissions and plugin substitutions. The live observations apply under the fixture's grants. |
| F5 | Third-batch record omitted harness changes and commands | yes | completeness | fixed | evidence/phase-1/third-batch/results.md | Commands, scoped grants, failed-read credit, applicability and authority are recorded. |
| F6 | Collector recognizes a limited set of reads and delegation spellings | yes | hardening | open | — | Reviewer inspected every invocation in this batch and found no affected observation. Resolve broader trace coverage before reusing the collector for a different corpus. |
| F7 | Setup duplicated a list-indented Claude import | yes | hardening | fixed | worktree, setup.py | A continuation under a list item is recognized while standalone indented code stays excluded. |

The measured implementation-turn requirement remains open. Repairs after the review require fresh verification under the approved plan.
