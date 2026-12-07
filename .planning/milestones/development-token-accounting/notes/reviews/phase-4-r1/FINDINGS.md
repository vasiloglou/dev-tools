# Findings ledger: phase-4-r1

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
| F1 | Approved corpus digest and revised test file differ | yes | hardening | fixed | Phase 4 record | The corpus commit pins the original answer key. The delegated amendment pins the additive cases and corrected provider identifier. Independent amounts stay at their original values. |
| F2 | Packet used synthetic copies and omitted generated artifacts | yes | completeness | fixed | Phase 4 record | Follow-up includes both generated copies, manifests, version, updated index and public arithmetic. Test copies the actual built scripts into an isolated temporary directory to execute them. |
| F3 | Replay rejects valid explicit timezone forms | yes | hardening | fixed | Phase 4 record | Check that timestamps resolve within the UTC window without requiring their text to match a UTC formatter. Privacy schema still refuses unknown shapes. |
| F4 | Example used the Claude display version separator and cache duration spellings missed equivalent rates | yes | blocking | fixed | Phase 4 record | Use official direct model ID, keep vendor-qualified variants unpriced, and match equivalent TTLs by duration. |
| F5 | All-unpriced output displays zero | yes | blocking | fixed | Phase 4 record | A scope without priced evidence has an unavailable estimate. Also show unpriced token subtotals. |
| F6 | Synthetic-only version accepted by product | yes | hardening | fixed | Phase 4 record | Use supported version strings in synthetic fixtures and remove the special case. |
| F7 | Inconsistent scope and provider/model can be accepted | yes | hardening | fixed | Phase 4 record | Validate scope labels and require direct vendor/model consistency before pricing. Preserve usage evidence even where price provenance conflicts. |
