# Findings ledger · phase-3-r1

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | Pending findings at close and invalid recovery flags could allow further effects | yes | blocking | fixed | 50c7c9bc | A close review reporting repair still reached close. Recovery on an ordinary roadmap ran ordinary work. test_review3_pending_flags_before_first_effect and test_review3_findings_stop_dependent_effect stop stale or contradictory states while preserving measured repair. |
| F2 | The controller trusted the host alone to reject a different installed provider | yes | hardening | fixed | 50c7c9bc | The dvtp installation accepted dvtm with a permissive host. test_review3_installed_manifest_even_at_renamed_root and test_review3_opposite_provider_mutation exercise the installed manifest, resolver and guide under both names. |
| F3 | A malformed route reached authorization and unknown route and state keys advanced | yes | hardening | fixed | 50c7c9bc | The malformed route yielded one callback. Unknown keys allowed local close. test_review3_route_rejected_before_callbacks and test_review3_unknown_state_field verify refusal before dependent effects. |
| F4 | A refused close reconciliation reported the prior completion or admission boundary | yes | completeness | fixed | 50c7c9bc | test_review3_close_reconciliation_boundary. The preceding receipts were correct. All close reconciliation variants now identify the actual pending stage. |

The supervisor reproduced the issues against 772baf59. All 34 final regression cases failed there. One independent review only. The model reported a truncated packet. It read part of the diff including the controller changes, without an independent view of the full source, tests, inventory or generated trees. The repair has no separate opinion.
