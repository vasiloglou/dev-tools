# Findings ledger: plan-r1

One row per finding the review returned, under the reviewer's own id. Fill every cell:

- Reproduced: yes or no. A finding is believed only once it is reproduced against the bytes.
- Class: blocking, hardening or completeness, assigned here, not by the reviewer
  (review-convergence.md).
- Disposition: fixed, deferred, rejected or open.
- Repaired at: for a fixed finding, the commit or tag that holds the repaired bytes. Those
  bytes are unreviewed until a later round reads them; `review_tool.py status` says which.
- Notes: the regression test for a fixed finding, the target for a deferred one, the reason
  for a rejected one.

If the review returned no findings, replace the table with the line: No findings.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | Alias leakage and four ownership cases | yes | blocking | fixed | working draft | A and C require sealed cases, frozen candidate, 12 ownership cases and a paired decision comparison. |
| F2 | Comparator option and projection | yes | blocking | fixed | working draft | Reproduced three module hits at limit 3 and a subsystem at limit 5. Spec pins 20 and maps hits to IDs. |
| F3 | Related pairs and negatives | yes | blocking | fixed | working draft | Case schema, hard negatives and relation scoring in phase 1 and Gate C. |
| F4 | Authoring conflated with deterministic replay | yes | blocking | fixed | working draft | Checked the pinned GND procedure. Gate B separates regenerated observations, reviewed meanings and deterministic adapter output. |
| F5 | No executable phase 1 comparisons | yes | hardening | fixed | working draft | A1 and A4 name commands. A2 and A3 name the manual readers and expected judgments. |
| F6 | Labelling independence | yes | hardening | fixed | working draft | Phase 1 specifies custody, exposure, two readers, disagreements and conditions that block freeze. |
| F7 | Unidentified inputs | yes | hardening | fixed | working draft | Fact producer uses HEAD for working-tree export. A1 requires a clean pinned checkout and manifests. |
| F8 | Misattributed obligations | yes | completeness | fixed | working draft | Section 1 attributes new obligations to owner and treats closes as boundaries. |
| F9 | Cost of enforcement | yes | completeness | fixed | working draft | Gate D adds clean and affected denominators, per-change time ceiling and advisory fallback. |
| F10 | GND name | yes | completeness | fixed | working draft | Section 3 names the pinned code route and its two commands. |
