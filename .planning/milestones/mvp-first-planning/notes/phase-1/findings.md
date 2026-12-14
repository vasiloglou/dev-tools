# Phase 1 spec findings · December 14, 2026

This companion preserves the approved spec and the hashes of the ruling. The working base for the new test and product diff is e8223ecc. The earlier reachability anchor 44ba0b73 also covers intake and the plan evidence.

## Implementation findings

- A scanner can exit 0 and still omit a file. The [initial failures](red.md) show that the previous workflow admitted a filter after an incomplete listing. The [first focused result](first-result.md) established the distinction on the small case. The full current-format path also exercises the original listing after adding the filter.
- Adding the project pin changed the digest under active approvals. Compare with the original receipt at the pin and accept only a project change that removes to exactly the old bytes. An unrelated project edit must still fail. Replaying a historical command and accepting its proof for a changed command are separate questions.
- The close reader in phase_verification.py also needed the physical-line parser and proof check. Reuse phase.state there. A valid three-phase core with no middle proof exposed a potential lookup before refusal. The missing-middle successor requires DEPENDENCY on check and start. The physical-lines successor distinguishes Unicode separators inside strings from physical line endings and rejects duplicate keys, booleans and collection-only checks.
- In a development run on beast-3, 132 checks succeeded. Four fresh unmarked approvals were refused but reported a missing plan record. Comparing the pair before looking up a historical ruling supplies the expected legacy explanation. The control remains strict.
- The parity probe now tries the installed setup, coverage with LIST, and coverage without the completed core. Its mutation suppresses a refusal in one installation. The export inventory, aliases, provider choices and transitional maps stay unchanged. The catalog and its two callers pin the new observations.
- The changed capabilities check suggested four comparisons. Reject project_route for route_observations because the former reads the saved route and the latter asserts the observed installation answer. Reject ignored_inventory for check_behavior because classifying ignored files cannot validate a committed runner digest. Reject plan_reuse_fields for declaration because it reads a fenced Markdown section rather than physical JSON records. Reject wave_searched_receipts for approval_at because it admits gap-plan component receipts rather than checking the original project and phase approval. Adapt the existing milestone and parity readers identified by the spec.

## Review scope and budget

Review the shared source, generated copies, delivery controls and direct tests together. Use Gemini 4 Neon for one independent phase diff round and at most one focused repair round. Stop when clear. Apply the released [convergence rule](../../../../../skills/milestone/process-phase/references/review-convergence.md#the-stop-rule) and its MVP triage before repairs. Review has no authority to expand the plan. A changed implementation after review needs evidence on its own bytes.

## Downstream checks

The first packaging selection exited 1 with 299 successes and two failures. The invocation check compared the entire current canonical protocol with wording frozen at the plugin migration. It rejected the approved checkpoint guidance in each installation. The historical first-transition comparison must remain byte exact. The current invocation check must also keep independent expected bytes and all routing, permission and alias assertions.

The first reachability check on the candidate identified ten branch comparisons in both views. Three concern setup, one concerns the shared declaration reader and six in observe retain the same behavior after a new conditional. The [proposed evidence delta](p1-answers.diff) carries all ten dispositions and both build replays. A temporary index alone could not verify it because the file in the checkout must match. Verify the applied delta on disk. Keep this exact delta with the product in the review packet and apply it to the historical evidence file for the range gate. This avoids sending the entire unrelated history of the build checks.

The standalone paired_invocation control reproduced both failures. After the canonical invocation substitution, the differences below the historical protocol boundary comprised seven new lines on proof and recovery and two revised lines on spec timing. The updated test requires the complete reviewed suffix by digest and a unique boundary. Its two cases exited 0. The first-transition test still reads the original commits. The applied build evidence exited 0 with zero of ten obligations missing in both comparisons.

The phase 1 selection on the final scanner fixtures exited 0 (106 cases). The 30 historical controls exited 0. A subsequent test-only change reorganized the invalid-input loop and reused the scanner setup. None of the historical controls uses the new cases or fixture. The packaging comparison correction is confined to tests/test_plugins.py.
