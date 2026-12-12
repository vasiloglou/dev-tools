# Findings ledger for phase-3-r1

The reviewer returned APPROVE. Local checks on the frozen implementation at 740fdde5 confirmed that the observations below do not change the result. IDs follow report order.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | The optional Markdown wrapper accepts only a narrow fence spelling | yes | hardening | rejected | — | Uppercase JSON and indented closing fences gave invalid_json on an otherwise valid object. The actual contract requires a single JSON object. All twelve recorded answers scored correctly. CommonMark support is outside this one-turn experiment. |
| F2 | Codex launcher discovery assumes a single native candidate under the package | yes | hardening | rejected | — | Simulated missing and multiple candidates both stopped with use_native_codex_path. The CLI accepts an explicit executable and the actual pinned installation had one candidate. Selecting an arbitrary binary would weaken the freeze. |
| F3 | Source exceeded the estimate | yes | completeness | rejected | — | The estimate was planning guidance. The 1,037 runner lines and 455 test lines included isolated clients and audit controls. Both files are retired after the decision. |
| F4 | Optional negative-history test missing | yes | completeness | rejected | — | Exercised compare independently with synthetic 19.5% pooled savings and one negative history median. It returned reject_threshold. No frozen code was changed. |

The byte differences are confirmed. The observation about a theoretical upper bound on token savings does not follow from bytes alone. Tokenization and generated output can vary independently. The decision uses the measured 1.342047% only. No extension of the retired one-use runner is planned.
