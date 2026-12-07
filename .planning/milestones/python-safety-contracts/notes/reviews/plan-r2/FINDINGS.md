# Findings ledger: plan-r2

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
| F1 | Brief conflates checkout commit and draft bytes | yes | hardening | fixed | Local revision, see SHA-256 below | git ls-files returned zero. Plan and spec clarify source revision and draft provenance. A committed fresh-checkout proof is phase 4 work. |
| F2 | Combined red exit permits a weakened assertion | yes | blocking | fixed | Local revision, see SHA-256 below | The real R1 already exits 2. Bind tests and setup, require separate node-level red results, and retain them at a named path. |
| F3 | C3 and C4 omit required exits | yes | blocking | fixed | Local revision, see SHA-256 below | Compare the original C3 and C4 with §2. Now specify regressions, policy changes and missing equipment, evidence or history. |
| F4 | Mid-phase result cannot be recovered | yes | blocking | fixed | Local revision, see SHA-256 below | Existing phase record is written at completion. Add committed checkpoints and verify recovery before rerun. |
| F5 | A candidate can claim it approved its own weakening | yes | blocking | fixed | Local revision, see SHA-256 below | Original standalone PR had no authorization source. Require a protected base record scoped to exact digests and reject a candidate-only grant. |
| F6 | C2 conflates tuning and held-back results | yes | blocking | fixed | Local revision, see SHA-256 below | Ten of fourteen original cases could be seen while tuning. Set separate thresholds and pin independently checked inputs before tuning. |
| F7 | Liveness and memory outcomes are unfalsifiable | yes | blocking | fixed | Local revision, see SHA-256 below | Original C5 gave only comparison descriptions. Set deadlines, reaping check, batch sizes, object counts and timing comparison. |
| F8 | Legacy receipt case bypasses legacy reporting | yes | hardening | fixed | Local revision, see SHA-256 below | Inspect e8a08fc and current unit_report. Exercise the old receipt with source comparison. |
| F9 | Receipt error handling across callers is underspecified | yes | hardening | fixed | Local revision, see SHA-256 below | Inspect all five reads and unit_marks catch. Exercise survey and compare. Explicitly defer malformed receipt shapes, journal and settings. |
| F10 | Mode and ref side effects are unspecified | yes | hardening | fixed | Local revision, see SHA-256 below | Real disabled-policy CLI confirmed 0600. Source confirms ref moves before file publication. Pin mode and add the ref/file recovery control to phase 4. |
| F11 | Regression run does not select a supported interpreter | yes | hardening | fixed | Local revision, see SHA-256 below | Select Python 3.13 for the focused tests and capture the exact interpreter version in the baseline. |
| F12 | Diagnostics lack stable assertions | yes | hardening | fixed | Local revision, see SHA-256 below | Specify stable error text and file path for both malformed input cases. |

Repairs are local pending owner approval. The helper normally expects a commit or tag in the Repaired at column. The digests below identify the revision submitted for follow-up review.

2b3208905381e576b76e6c442fb13a78a9c95181a94fe6b15037de3275cc3000  .planning/milestones/python-safety-contracts/notes/python-safety-contracts-plan.md
4a85c43a2d66c4856f4b7b7de9b0c5f9c8addade3d4c6e25ab691d7a89b7dd87  .planning/milestones/python-safety-contracts/notes/phase-1-spec.md
