# Findings ledger: close-attempt-1

This round ran as close-r1. Its brief also carried a full milestone patch of 115 MB, which the close check does not accept and GitHub cannot store. The patch is left out here and brief.json keeps its SHA-256. The findings stand and are repaired in phase 4 or answered at close.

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
| F1 | The sweep says no gap remains although no tool checked outcome evidence for this milestone | yes | blocking | open | — | The candidate refuses phase 3 and names all six outcomes. The answer in the sweep overstates the result. It follows F2. |
| F2 | The new release reports phases completed under a version 1 proof as pending | yes | blocking | open | — | On 5d230798 and later, released 0.3.26 reports phase 3 complete and the candidate returns EVIDENCE for a missing objective-results.json. The spec says committed version 1 history replays on its original protocol. Needs a repair or an owner ruling. |
| F3 | The observed values are outside the branch and their digests did not reproduce | yes | completeness | open | — | Partly refuted. All six digests in 006-phase-3.md match the SHA-256 of the expected value of each item in the retained file. The values themselves are not in the branch. |
| F4 | The close reviewer is the same tool as the session that wrote the close evidence | yes | completeness | open | — | Codex implemented the product code and is the recorded driver. Claude Code supervised and wrote the close evidence. The owner decides whether that separation is enough. |
| F5 | Gate runs are listed out of time order and Python versions differ between records | yes | completeness | open | — | The attested 1462.44s run came first and the 973.14s run came last. State the order in the close record. |
