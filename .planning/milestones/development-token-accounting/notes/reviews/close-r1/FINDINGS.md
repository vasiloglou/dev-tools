# Findings ledger: close-r1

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
| F1 | Q6’s dated arithmetic proof does not establish pricing of present native traces | yes | completeness | deferred | future source adapter | Q6’s contractual priced synthetic cases are independently reproduced. Keep comparison of observed development costs open until sources attest model, provider, tier and cache duration. The bundled adapters emit an unavailable estimate. |
| F2 | The interactive Claude contract also leaves output unknown | yes | completeness | fixed | b252c2dc2c25baac18e0420a43425a3e5da248b6 | State the shared adapter boundary for historical and live interactive Claude. Automated reviewer results are a separate result shape. |
| F3 | The measured Codex live witness lacks a reported model | yes | completeness | fixed | b252c2dc2c25baac18e0420a43425a3e5da248b6 | State that all three observed Codex interactive turns lack model evidence, and that mixed-role/model assertions are synthetic. |
| F4 | Verified stream adoption and local terminal-hook scope are unclear | yes | blocking | fixed | b252c2dc2c25baac18e0420a43425a3e5da248b6 | Public docs identify both supported stream routes, link the committed executable witness and describe the event wiring and local readiness limits. The stock TUI hook path remains unverified. |
| F5 | The source summary's writer field is the adapter reference, even for mixed Codex versions | yes | hardening | deferred | future compatible report schema | Preserve the pinned version 1 summary bytes. Clarify the reference versus per-observation writer field, and keep public per-version rollup as a follow-up. |
| F6 | The close amendment edited the approved plan text | yes | hardening | fixed | b252c2dc2c25baac18e0420a43425a3e5da248b6 | Restore the original bytes as an exact prefix. Append the dated source correction. Retain the earlier approved digest and the close digest. |
| F7 | The Phase 1 request-ID census and the Phase 2 response-ID adapter count different fields | yes | completeness | fixed | b252c2dc2c25baac18e0420a43425a3e5da248b6 | The pilot counts request IDs inside cumulative token_count data. The importer uses response_id on token_usage_record. Document both, and include the tracked pilot and source contract in the follow-up. |
| F8 | Gate stdout excerpts omit other successful outputs | yes | hardening | deferred | future record wording | The immutable Phase 1 record preserves exact selected lines. The close packet independently ran the complete synthetic checks. |
