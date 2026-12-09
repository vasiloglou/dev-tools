# Phase 4 findings

The reviewer received only the authorized code diff and spec. The round exited 0 with CHANGES_REQUESTED. Post-review changes were verified locally.

| Finding | Disposition |
|---|---|
| F1. Hook-local Git settings | Fixed. The selected checkout and exporter run without ambient Git-local environment overrides. The real Git-hook regression preserves the staged tree. |
| F2. View selection | The existing runner already isolates each judged checkout, so the proposed live-worktree counterexamples do not describe that runner. Hardened anyway. Configured checks explicitly receive staged/range and selected tip, and the verifier reports its view and base. |
| F3. Consultation binding | Fixed for malformed enhanced bindings, empty query and snapshot revision mismatch. Positive tests include a real synced component search in the adopter smoke. Legacy empty result lists remain valid search observations. |
| F4. Ancestor check | Rejected. The common snapshot path checks ancestry before reading mappings, including an empty preceding mapping set. |
| F5. Live files | Fixed for in-repository exporter and snapshot paths. The selected checkout supplies a tracked exporter, and HEAD supplies an in-repository prior snapshot. An explicit external baseline remains an operator-provided artifact. Authentication is a Phase 5 obligation. |
| F6. Withdrawal | Constrained to the previous assertion, source evidence and endpoints. The modified review must bind the exact withdrawal under maintenance. The regression proves that an otherwise correctly bound withdrawal with a changed assertion refuses, and that the exact previously reviewed assertion can be withdrawn with a distinct review. |
| F7. Execution coverage | Added diagnostics and a real Git hook regression. The six independently labelled mechanical cells and real synced adopter smoke are separate evidence. Full workflow route observations and separately issued semantic fixture rulings are still missing. |
| F8. Review format | Documented the JSON binding and canonical bytes. Signer authority is outside the current verifier. |
| F9. Diagnostics | Reports include selected mode and base. Unused consultation input fails closed. Staged reports use a reproducible ephemeral view ID and the actual index tree identity. |
