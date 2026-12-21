# Independent review of the original Phase 2 implementation

Claude Code reviewed ab58a3cae5900afd20351afa5bf6d438f1b9afc7 from bae01174221a541b8bded012078cc9626d232589. The owner retained those revisions on codex/parallel-roadmap-phases-original-evidence. See the [response](review.md) and [patch](diff.patch). This review predates the corrected prerequisite record.

The supervisor reproduced F1–F3 and F6–F11 on beast-3 in disposable repositories. The two scripts here retain the reproductions. Save each as test_review.py in a separate temporary directory and use the corresponding phase record command from the project root. F4 and F5 concern the test and the design rationale. Inspection of the original patch confirmed both gaps.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | Interrupted second publication | yes | blocking | fixed | c15f9dda4cb2e91268d0c86c86b91d2272d753f3 | The interrupted replay compares the reserved parent before updating the book. Covered by test_selected_phase_recovery_published. |
| F2 | Stale shared writers between runs | yes | blocking | fixed | c15f9dda4cb2e91268d0c86c86b91d2272d753f3 | Only exclusive outputs receive persistent pins. Existing foreign pins remain enforced. Covered by test_selected_phase_integration_next_run. |
| F3 | Reserved slot with no checkout | yes | blocking | fixed | c15f9dda4cb2e91268d0c86c86b91d2272d753f3 | An authenticated settled wait rechecks the absent new checkout and ref under lock. Partial setup or an incomplete inventory stays held. Covered by test_selected_phase_recovery_unused. |
| F4 | Concurrent production path | yes | completeness | fixed | c15f9dda4cb2e91268d0c86c86b91d2272d753f3 | test_selected_phase_dispatch_bound runs the bound scheduler with two outstanding workers and preserves all three outputs. Keep the synthetic matrix for six phases, worker limits and delayed predecessors. |
| F5 | Decision ownership | yes | completeness | fixed | c15f9dda4cb2e91268d0c86c86b91d2272d753f3 | The rationale below traces the three existing model decisions and the procedural checks for Git and host replay. |
| F6 | Shared reservation on rejection | yes | hardening | fixed | c15f9dda4cb2e91268d0c86c86b91d2272d753f3 | A definite rejection before publication narrows shared paths while retaining the owner. Covered by test_selected_phase_integration_rejected. |
| F7 | Observation wait | yes | hardening | fixed | c15f9dda4cb2e91268d0c86c86b91d2272d753f3 | A stale observation at entry returns an ordinary wait. Covered by test_selected_phase_delivery_waits. |
| F8 | Narrow nonbreaking space | yes | hardening | fixed | c15f9dda4cb2e91268d0c86c86b91d2272d753f3 | Unambiguous space separators are allowed in unrelated keys. Covered by test_selected_phase_delivery_metadata. |
| F9 | Saved run lookup through a proxy | yes | hardening | fixed | c15f9dda4cb2e91268d0c86c86b91d2272d753f3 | Bound status recognizes a delegated method. Covered by test_selected_phase_delivery. |
| F10 | Single-parent integration edit | yes | hardening | fixed | c15f9dda4cb2e91268d0c86c86b91d2272d753f3 | An unexpected number of merge parents holds recovery. Covered by test_selected_phase_recovery_direct_commit. |
| F11 | Colon in a scope | yes | hardening | fixed | c15f9dda4cb2e91268d0c86c86b91d2272d753f3 | The scope stays visible and escaped. An unreservable path prevents a slot offer. Covered by test_selected_phase_delivery_waits. |

### Decision ownership

PhaseContext.evaluate calls phase_eligibility on the selected base, the live integration tip and the proposed merge. The pinned operations phase_selection_valid, phase_inputs_ready and phase_slot_available still own the decisions on selection, prerequisites and capacity. The preview and launch use the same slot result. A stale output fails phase_proof or a predecessor pin comparison and supplies a missing verified input to that same model.

The remaining checks are procedural. At publication, integrate_phase compares the proposed Git parents, tree delta, attempt, proof, predecessor pins and completion set with the exact authorized ticket. The host must replay its checks against that candidate before compare-and-swap. On resume, saved_owners compares each host operation with its existing reservation and opaque slot. The host supplies the live or settled state. Recovery either reattaches to that operation, repeats settlement against existing evidence, or keeps the charge if the evidence is uncertain. These checks verify identity and replay the existing host protocol. They grant no alternative path to readiness, discretionary exception to a hold or new approval policy. The comparison cases exercise changed tips, missing setup, rejected publication and interrupted settlement.
