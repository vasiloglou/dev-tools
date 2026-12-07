# Findings ledger: phase-4-r2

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
| F1 | Import with journal may refuse valid native coverage on replay | yes | blocking | fixed | f125ed2 | Reproduced with the actual import and report executables. Capture may inherit allowlisted native issue names. The end-to-end test checks byte equality. |
| F2 | Packet omits the synthetic reviewer-test dependency | yes | completeness | fixed | b252c2dc2c25baac18e0420a43425a3e5da248b6 | Retain the failed command in the reviewed packet. The complete local test exits 0. Include the tracked reviewer helper in the close packet. |
| F3 | Shipped data producers lack complete pricing attestation | yes | completeness | deferred | future source adapter | Document that current native captures and imports leave prices unavailable. Report consumes normalized inputs with complete attestation, and current source limitations remain explicit. |
| F4 | Qualified model variants can be entered as direct rates and the displayed arithmetic lacks provenance | yes | hardening | fixed | f125ed2 | Exclude provider-specific suffixes for Anthropic direct pricing. Public arithmetic is transcribed from the tracked Phase 4 witness and the original answer key, which agree. |
