# Phase 1 amendment · 2026-12-15

The owner approved direct local work on slow tests after the scheduling changes left PR feedback slow. This extends §0 and §7 of the [plan](ci-performance-plan.md) and §§6 and 9 of the [spec](phase-1-spec.md) for this phase only. The earlier rulings and their hashes stay intact.

Use the selected Apple Git executable directly in isolated parity and tool tests when the system dispatcher is active. Preserve custom Git paths and leave product commands and checks unchanged.

Delegated approval (auto=true) covers focused before/after measurements, regression checks and one local commit on this branch. No further controller, external review, full suite, publication or merge. Existing reviews predate this amendment. Preserve test identities, assertions and platform coverage. Compare the same selected cases, check failure detection and retain the original hosted targets for close. The previous timing results apply to their measured revisions only.

## Focused measurements

On beast-3 with Python 3.11 and the pinned GND, the following pytest calls retained identical test IDs and results against `a1578056`. We ran the first pair baseline first and the second pair candidate first. The existing full run continued separately. The pilot changed the parent shell's search path for one command. The patch only affects the test subprocesses.

| Case | Before (s) | After (s) |
|---|---:|---:|
| Offline parity | 49.43 | 54.14 |
| Acceptance inventory, dvtm | 38.64 | 28.96 |
| Serial and parallel recovery, dvtp | 107.43 | 80.61 |
| Both providers with a foreign Claude listing | 49.90 | 44.44 |

The tool cases took 146.07 s combined before and 109.57 s after. Parity was mixed. The two parity calls changed from 99.33 s to 98.58 s combined. Concurrent host work limits the comparison. Thirty Git revision lookups took a median 0.293 s through the dispatcher and 0.149 s directly over three alternating pairs. A machine already using another Git keeps its original search path. These samples establish no hosted or full-suite gain.

The two files retained all 1,228 original test IDs and added one path selection regression. The new test failed before the helper existed. Four focused checks covered path selection, a Git warning, background maintenance and replay isolation. They exited 0 after the final path guards. The build and export check against the pinned base also exited 0. The only shared helper lives under tests. Scoped paths preserve the launch environment outside the fixture.
