# Findings ledger: phase-1-r1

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
| F1 | A case alias manufactured a separate milestone label | yes | blocking | fixed | f8da7211b550bbd4b5b648832040cd50d41c334e | Planning regression F1. Both packages previously returned OTHER for other. Reject aliases for the milestone and evidence. |
| F2 | Invisible and Markdown prefixes let malformed requests take branch credit | yes | blocking | fixed | f8da7211b550bbd4b5b648832040cd50d41c334e | Planning regression F2. A BOM before a slash command selected reader. Decorated requests now stay at project level. |
| F3 | The broad prefix guard swallowed prose | yes | completeness | fixed | f8da7211b550bbd4b5b648832040cd50d41c334e | Planning regression F3. Note, paths, URLs and a sentence about components now use eligible branch context. |
| F4 | Invalid native phase numbers earned credit | yes | hardening | fixed | f8da7211b550bbd4b5b648832040cd50d41c334e | Planning regression F4. A leading zero previously selected other. Match native NAME and PHASE. |
| F5 | Missing-spec policy lived outside GND and several facts were constants | yes | completeness | fixed | f8da7211b550bbd4b5b648832040cd50d41c334e | Model regression F5. Reversing the old terminal signal could not admit a skipped phase. Keep eligibility inputs separate from defensive candidate filtering. Reversing the new spec fact now grants a pre-spec phase and restoring removes it. |
| F6 | An absent synced companion failed to contribute the default root | yes | blocking | fixed | f8da7211b550bbd4b5b648832040cd50d41c334e | Planning regression F6. A conflicting project root previously selected third. Apply the synced default when its companion is missing. |
| F7 | Foreign project approval qualified | yes | blocking | fixed | f8da7211b550bbd4b5b648832040cd50d41c334e | Branch regression F7. An all-zero foreign root previously selected reader. Verify the unique root and progress identity. |
