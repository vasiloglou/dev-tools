# Delegated usage replay · phase evidence for close

These are synthetic observations from the installed-pair tests at 2167cfd7. See [verification excerpts](phase-2/verification.json), [the combined case](phase-2/cases.json) and [the answer key](phase-2/answers.md). The focused family selection exited 0 on both installations at f4fb0816. The later commit adds reach evidence only.

| Source | Fresh input | Cache reads | Inclusive input | Output |
|---|---:|---:|---:|---:|
| Driver | 80 | 20 | 100 | 12 |
| Native child | 30 | 10 | 40 | 5 |
| Codex helper | 40 | 10 | 50 | 8 |
| Codex review | 8 | 2 | 10 | 3 |
| Observed subtotal | 158 | 42 | 200 | 28 |

In tests/test_usage_capture.py, test_delegated_launch_family delivers native and launch evidence in both orders, repeats imports and moves all three journals offline. The digest-bound snapshot must reproduce the same public report. assert_launch_family compares every subtotal above and checks both the role rows and the phase. Four attempts contribute out of seven. One missing sibling, one unsupported agy review and one interrupted helper keep coverage partial. Two observations lack reasoning counts. The five known reasoning tokens are within output.

## Questions carried to close

- **Which delegated sources had measured usage and which gaps remain?** The table and the three gaps answer the combined case. The separate Claude control in test_delegated_launch_mixed_providers distinguishes unknown output from zero and preserves cache writes. Live hook firing, provider support and completeness outside a closed inventory remain unverified.
- **How did replay resolve conflicting or inclusive observations?** test_delegated_partial_summary_and_detail and test_delegated_exhaustive_detail_and_replay distinguish a child contributing 40 within 150 from complete 100 + 50 detail. In both cases input is 150. test_delegated_launch_history_collision checks redelivery, disagreement and distinct calls. Disputed values stay out of totals. test_delegated_disputed_overlap_keeps_disjoint_buckets preserves independent evidence.
- **What verifies the driver independently of helpers and the controller journal?** The existing completion check reads the bound driver journal. The combined case requires exactly one driver observation. test_delegated_completed_child_with_unmeasured_driver and test_delegated_independent_driver_source cover missing evidence and attempt identity. [Private-run summaries](phase-2/measurements.json) separately report the implementation controller's completion checks.
- **Plan record registration and overlap question.** The [phase 1 ruling](phase-1-gate.md) selects native registration and reconciliation. The [phase 2 ruling](phase-2-gate.md) adds explicit launch scope and persistent receipts. test_delegated_launch_midnight_recovery_and_closure checks that the next window can carry the measurement without counting another launch.
- **Phase 1 carryovers.** The family and mixed-provider cases exercise external calls and reviews under O4, O5 and O7. The [phase 1 record](../002-phase-1.md) retains its native control and repeated trace correction. The gaps above limit what either replay can establish.
