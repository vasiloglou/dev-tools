# Phase 5 pilot observations

Platform `macOS-26.6.2-arm64-arm-64bit-Mach-O`, interpreter `Python 3.13.15`. The first invocation pair for each selection was recorded separately. The two-case pair followed the no-selection measurement and could reuse warmed caches. Operating-system caches were not flushed. The table uses the median added time from five warm paired runs.

| Project | No cases selected | Two cases replayed | Seeded first trial / enforced comparison |
|---|---:|---:|---|
| dev-tools | 0.032 s | 1.629 s | Exit 0 with one violation / exit 1 with one violation |
| independent | 0.028 s | 0.343 s | Exit 0 with one violation / exit 1 with one violation |

Both projects met the proposed 5-second and 30-second targets for these workloads.

The 2-second deadline run observed the normal direct child exiting 0 and the stalled direct child reaped with exit -9. The recipe assumes the child starts no descendants.
The growing registry contained [60, 80, 100, 120, 140] objects. The bounded registry contained [20, 20, 20, 20, 20]. The raw results record process-wide allocation deltas. The bounded control also shows small increasing deltas from the measuring process and does not establish whole-process retention.

Each pilot has one seeded regression, exercised in trial and enforced mode. The pilot asserted four outcomes across two seeded regressions, with one trial and one enforced result per project. The two seeded regressions were independently reviewed and confirmed, with zero dismissed or unresolved. The healthy controls exited 0. Separately, the journal crash known from Phase 1 was rechecked and confirmed. The fixture records time spent running the command. Field candidates reviewed, confirmed, dismissed and unresolved were all 0. Field precision and median triage time are unavailable.

## Proposed rollout ruling

- Keep both static queries advisory. This pilot did not exercise the static queries. Phase 2’s reviewed evidence contains a ten-case tuning set, an initial 3/4 holdback and a fresh 4/4 holdback after correction. Those small, deliberately selected samples support keeping the queries advisory.
- Offer required replay per contract after a project’s trial and explicit enablement. The dev-tools pilot ran in a disposable clone. This milestone adds no required safety policy to dev-tools itself.
- Ship runnable deadline and retention example scripts. Their workload thresholds are example-specific.

Raw timing and workload observations are in [phase-5-pilot.json](phase-5-pilot.json). The [natural finding](phase-5-natural.json) retains its fixture and invocation.
