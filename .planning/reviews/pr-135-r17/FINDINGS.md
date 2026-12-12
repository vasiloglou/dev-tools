# Reproduction at 97130337

The prior round cases were verified. Seven new tests failed against the reviewed commit. Verification of the repairs is limited to those two findings.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| 1 | Indented routing examples immediately after HTML comments | yes | blocking | fixed | 23cfad62 | test_pr135_empty_list_preserves_routing_example checks consecutive lines, a list and a multiline HTML comment. The example must remain intact across two applies. |
| 2 | Empty quoted gate fields | yes | hardening | fixed | 23cfad62 | test_b5_milestone_revision_and_scope rejects single and double quoted empty strings under both gate and gates. |
