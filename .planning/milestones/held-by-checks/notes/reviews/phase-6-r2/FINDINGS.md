# Findings ledger for phase-6-r2

Claude Code read `5beb714` with read-only tools. The driver verified the seven findings with public commands and regression tests. The repaired bytes follow the independent review.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | Existing hooks make example sync fail and doctor cannot recognize the documented manual route. | yes | blocking | fixed | 6dc71ba | Both examples exited 4 with a pre-existing hook. Explicit install retains its conflict exit. Sync now preserves the existing hooks, explains integration and allows adoption to finish. The manual route is exercised by a real commit. |
| F2 | A project relying on a shared plugin lacks portable companion equipment in its Git tree. | yes | blocking | fixed | 6dc71ba | The plugin fixture reproduced a missing checker. Direct plugin adoption now supplies durable equipment in the project so staged checks and fresh-clone replay can use it. |
| F3 | PR replay dropped strict change checks for retired callers and unanswered component edits. | yes | blocking | fixed | 6dc71ba | The old changed --strict refused both fixtures while the reviewed runner accepted them. The repaired tests require the ordinary change judgment at the staged and PR boundaries. |
| F4 | An unrelated change can be refused solely for legacy unassigned modules. | yes | hardening | fixed | 6dc71ba | A README-only commit in a partially indexed project reproduced the refusal. The change check now holds newly affected paths and the old module fixture can accept the unrelated commit. |
| F5 | A GND wrapper’s stderr and version suffixes interfere with readiness detection. | yes | hardening | fixed | 6dc71ba | The review’s wrapper fixture produced a valid version and an informational stderr line. The current probe uses the version response and tests the minimum supported version. |
| F6 | The first acceptance control can succeed because equipment is missing. | yes | completeness | fixed | 6dc71ba | Both examples returned a missing-index diagnostic while the old control claimed success. The corpus now commits equipment, checks the specific no-component diagnostic and unchanged HEAD, assigns the module, and verifies that the same real commit succeeds. |
| F7 | Doctor shows a custom hook destination as failing even when installed. | yes | completeness | fixed | 6dc71ba | The public custom-destination fixture exercises an installed hook. The doctor can inspect its configuration while takeover avoids running a checkout-selected helper. |
