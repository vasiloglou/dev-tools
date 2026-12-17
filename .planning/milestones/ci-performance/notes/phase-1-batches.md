# Phase 1 amendment · 2026-12-15 · Parity

The owner approved one additional direct optimization and local commit if supported by measurements. This amends §2 of the [plan](ci-performance-plan.md) and §6 of the [spec](phase-1-spec.md). Delegated approval under auto covers grouping the same probes by their declared workflow within each provider. Keep four workers, independent installations and private projects. Retain sequential execution within each group and keep the staged mismatch last in its project. No full suite, additional review, push or merge. Earlier rulings and their hashes stay intact.

A trace at `1da5c728` on beast-3 put route completion at 22.87 s and the last provider at 49.79 s. Grouping by the existing catalog mode separates the phase, milestone and shared work without hard-coding costs. Accept only if real observations and rejection checks agree, exact coverage holds and focused measurements support the change.

## Focused evidence

Three alternating pairs of `bash devtools/ci_local.sh parity` on beast-3 compared `1da5c728` with the grouped runner. Both used the same packages and cache conditions.

| Run order | Previous (s) | Grouped (s) |
|---|---:|---:|
| Previous first | 48.47 | 38.90 |
| Grouped first | 49.62 | 38.84 |
| Previous first | 48.04 | 39.58 |

Median wall time fell from 48.47 to 38.90 seconds (19.7%). Median user plus system CPU time rose from 129.02 to 135.82 seconds (5.3%). The extra installations trade more CPU time for shorter elapsed time. Other work ran on the host. These samples support keeping the local change. The idle-host target and hosted matrix results remain unverified.

All six runs exited 0 with 196 paths, 56 executable pairs, 8 solo and 12 dual routes and zero skips. Each evidence digest matched the complete observations from `31a88c74` after accounting for the runner and workflow input hashes. Only the runner changed in this amendment. CI and release now pin the same runner. The catalog pin stayed fixed.

The cross-group regression reproduced an extra result hidden by a later merge. The corrected runner rejects it before merging. Eighteen focused tests exited 0, covering replay, provider failures, missing and substituted results, completion order, route failure, interrupts and timeout cleanup.

The change reuses the requests, isolated installations and independent observation checks in `plugins.parity`. The index suggestions concerned planning approval and ignored files during hand-off. Neither handles scheduling or result collection. The release change only refreshes the runner digest. The strict index check, export check against the pinned base and cumulative reach check exited 0 with all ten obligations covered.

Another 22 focused cases exited 0, including a broken installed route and rejection checks in the CI and release callers. The release behavior check on the staged runner and packages matched the same observation digest. No tag was created.
