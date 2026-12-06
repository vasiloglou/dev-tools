# Close review findings

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | A branch rename allowed begin to replace the original phase start | yes | blocking | fixed | close repair commit | The regression against ccb0fd3 failed because re-begin succeeded. Key the retained ref on the repository-relative phase path. A previous committed start refuses recreation. The restored original still exposes the local deletion. |
| F2 | The sync integration test only extracted a single-line workflow command | yes | blocking | fixed | close repair commit | Both adopting workflows failed at ccb0fd3. Each now executes the delivered shell block with the PR environment and checks both good and bad histories. |

The close review also verified the real adoption and the advisory policy boundary. The build root produced three controlled non-hits. Retain the original start commit on hand-off when upstream history is rewritten. Missing Git objects refuse the comparison.
