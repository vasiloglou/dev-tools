# Phase 4 review findings

Gemini 4 Neon requested changes on 3562dab7. One reviewer is one reviewer. The coordinator compared the real CONTEXT template, a partial installation and three root spellings on identical bytes.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | A template comment causes an independent roadmap to load the premise reader | yes | blocking | fixed | 7adae06d | test_gate_premise_r1_regression_partial_sync and draft check template prose and unused observations. Real declarations still select the reader. |
| F2 | An unresolved Planning root causes an unsafe-notes refusal | yes | hardening | fixed | 7adae06d | test_gate_premise_r1_regression_root and redirect cover relative roots, aliased ancestors and literal note paths. Check containment before reading. |

| Round | Seat | Findings | Self-inflicted / total | Blocking / total | Severity ceiling | Verdict |
|---|---|---|---|---|---|---|
| 1 | Gemini 4 Neon | 2 | No previous repair | 1/2 | Dependent approval | CHANGES_REQUESTED |

No completeness majority or trend. One focused repair review remains. The packet omitted generated files and parts of the existing helpers. The CLI root example was narrower than the first report. The example path in the response is generic. The existing literal_path already checks the asset path type. Preserve file checks before reading premise notes as part of F2.

The second review confirmed the template and alias repairs and identified the same check missing from later transitions.
