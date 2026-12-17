# Phase 2 diff review · 2026-12-17

Codex, the driving assistant, performed this review at the owner's direction. It supplies no independent opinion. Both external attempts failed before returning an answer.

I compared the launch and review changes at 2167cfd7 against d3b539d9, the approved spec, fixture answers and beast-3 verification. I looked for ways a duplicate or missing call could change the subtotal, a second writer could change the driver, or a reviewer could lose its answer.

| Challenge | Source and evidence |
|---|---|
| A duplicate key could dispatch a second helper. | register_launch checks the closed inventory, existing claims and pending receipt inside the journal transaction. launch_codex calls it before Popen. test_delegated_launch_duplicate_claim_and_retry covers concurrent claims and distinct retries. |
| Recovery could replay a process or accept a result from a different phase. | settle_receipt checks scope, ID, terminal state and observed progress. It never dispatches. test_delegated_launch_midnight_recovery_and_closure and test_delegated_launch_receipt_requires_current_consent cover the window and consent boundaries. |
| The watcher could reuse a changed scope or write both journals. | The parent binds the scope digest and attempt into the pending launch. reviewer_command refuses scoped setup failure. scoped_agy_command settles unsupported usage separately. The review route, pending binding and failure controls in tests/test_review_tool.py exercise foreground and background paths. |
| Identical token counts could hide two real calls. | reconcile_launch_rows groups by identity. launch_proposals distinguishes provider proof from possible overlap. cumulative_proposals compares membership per bucket. The history collision, ambiguous interval and combined family cases exercise these choices independently of the specific 200 input example. |
| A report could expose attempts or depend on live state. | assert_launch_family checks public omission and the private snapshot separately. test_delegated_launch_family moves journals offline before digest replay. The legacy reader controls cover both previous formats. |

No blocking defect reproduced in this review. Limits include synthetic streams, no observation of live hook firing and no claim that all provider variants expose usable identity. No external reviewer validated the result.

## Refactoring review

Reuse the existing journal transaction and atomic writer. Keep terminal settlement shared between normal completion and recovery. Keep legacy review decoding separate because it lacks scoped progress and receipt semantics. The component search suggested review_packet for review_scope_bytes. Reject that substitution because one validates repository packet files and the other reads a private scope without following links. read_evidence in ontology admission cannot parse streaming counters. ignored_inventory in handoff cannot verify executable parity pins. No further refactor selected.
