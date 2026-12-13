# Findings ledger for phase-4-r1

Reviewed e48ea3a9. This ledger records the coordinator’s dispositions. The reviewer has given no separate opinion on subsequent changes.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | Invalid predecessor still discharged a dependency | yes | blocking | fixed | d82a4cab | A successor started despite a predecessor missing a ruling. Check original approvals and checkpoints transitively, including stale and cyclic cases. See predecessor, transitive and stale_at_approval. |
| F2 | Valid record metadata prevented completion | yes | blocking | fixed | d82a4cab | The required cadence block caused BAD_RECORD. Check native gate and evidence forms in record_format and literal_evidence. |
| F3 | Earlier red observations blocked completion | yes | completeness | fixed | d82a4cab | A red followed by green still failed. Validate the latest observation for every selected command in latest_selected. |
| F4 | Later authorized amendments invalidated earlier completion | yes | completeness | fixed | d82a4cab | The plan and project bindings shifted on later edits. Use the original revision in amended_plan. |
| F5 | A merge lost the proof needed by the next phase | yes | completeness | fixed | d82a4cab | A merge commit or squash blocked successor verification. Check original history and landed bytes in merge and squash_integrity. |
| F6 | A negative ruling could activate delegated work | yes | blocking | fixed | d82a4cab | Declined delegation and a refused ruling both allowed start. Require explicit positive structured decisions. See decisions, delegated_history and plan_delegation. |
| F7 | A command substring established coverage | yes | hardening | fixed | d82a4cab | The prefix git matched a longer command. Check full commands with exact_command. |
| F8 | A clean CRLF checkout appeared edited | yes | hardening | fixed | d82a4cab | A clean converted PROJECT.md triggered UNCOMMITTED. Check clean line endings and retain edit refusals with crlf. |
| F9 | Interrupted temporary link left no recovery path | yes | hardening | fixed | d82a4cab | Simulated leftover link caused an unexplained refusal. The interrupted_link case now checks targeted guidance. Never remove discovered hard links automatically. |

Regression names use the prefix test_progress_r1_ in tests/test_tools.py. Every finding was reproduced in temporary projects. F9 simulated a leftover hard link. The parser supports the documented subset and rejects ambiguous data. Adoption of older evidence remains explicit. No proof of arbitrary client or platform behavior is inferred.
