# Phase 5 · First review

Gemini 4 Neon high identified tests/test_plugins.py as the final test file. The reviewed spec and authored changes cover 2e8174a5 through c5e964a7. The static review excludes generated copies, component records, reach evidence and unchanged dependencies. Regression commit 677ca27b added 42 cases. The focused selection with three controls exited 1 with 17 failures and 28 successes. F1–F5 follow the main list and F6–F10 follow the potential gaps. Test references omit test_r1_.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | Managed startup upgrade | yes | blocking | fixed | d11ed8d2 | startup_migration exercises timeout and bootstrap changes. Preserve ownership and reject forged definitions. |
| F2 | Effective producer multiplicity | yes | blocking | fixed | d11ed8d2 | inherited_handlers exposed seven silent cases including lost duplicate counts and inherited routing or guard commands. |
| F3 | Interpreter selection | no | hardening | rejected | — | timing_interpreter confirms all 80 smoke launches used DVT_PYTHON with Python 3.11.15. The shared fixture sets sys.executable. A shim and PATH fallback were also tested. |
| F4 | Approval omitted inputs | yes | blocking | fixed | d11ed8d2 | setup_inputs showed phase settings and committed governance already invalidate approval. Uncommitted governance did not change the offer. A removed catalog page changed the reviewed facts without invalidating approval. |
| F5 | Sync entry without saved route | yes | blocking | fixed | d11ed8d2 | sync_entry_without_route exposed exit 2 for both workflows on current, conflicting and upgraded requests. |
| F6 | Provider selection and local permission | yes | hardening | rejected | — | provider_and_permission confirms the warned selector remains usable under a local refusal. Reading settings would violate that choice. Mandatory entry still requires separate verification. Wrong public bindings and observed disabled providers refuse. |
| F7 | Unknown inherited capture | yes | blocking | fixed | d11ed8d2 | capture_evidence exposed silence after decline with opaque and foreign producers. |
| F8 | Missing operator paths | yes | blocking | fixed | d11ed8d2 | claude_local exposed an unrecognized local startup command. Additional controls cover doctor, mixed sync, dual releases, interrupted updates, settings read traps, checkout recreation and sync timing. |
| F9 | Permission diagnostics | yes | hardening | fixed | d11ed8d2 | permission_damaged and decline_during_upgrade exposed misleading advice. sync_upgrade_source confirmed relative and symlinked sources work. |
| F10 | Size estimate | yes | completeness | rejected | — | The estimate was advisory. Before repair the feature added 493 implementation lines, 672 test lines and 145 guidance lines apart from parity and packaging. |

Six accepted blocking rows and one hardening row. The estimate deviation carries no behavioral defect. No earlier review repair produced these findings. Two-call gate and sixteen-call overall ceilings. Stop on a majority caused by repairs, majority completeness or two flat or rising counts with declining severity. Resolve disputed runtime claims with executable controls. Repaired bytes have no independent opinion.

| Round | Seats | Per-seat counts | Self-inflicted / total | Blocking / total | Severity ceiling | Verdicts |
|---|---|---|---|---|---|---|
| 1 | Gemini | 10 | 0/10 | 6/10 | blocking | CHANGES_REQUESTED |
