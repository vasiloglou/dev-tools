# Supplement to the reviewed close evidence · 2026-12-14

## Audit identity

Use [audit-comparison.json](audit-comparison.json) for the standalone public comparison. It extends the [reviewed result](reconciliation.json) with the snapshot date, depth, exclusion reason, four individual replay agreements, numbering convention and ownership of the remaining unknowns. The original rows and keys are unchanged. In the question sweep and Phase 2 prose, “checkout 2” means the second public snapshot, repository 2, checkout 1 in JSON. Both repositories have exactly one checkout. No consumer release was inferred from the inspector version.

The coordinator replayed the two original public snapshots at f1b498de and 68a4d8db, without fetching. The target origin/main in each copy remained at that copy's HEAD. The only other roster entry was excluded. The dvtm launcher ran the matched audit.py and inspector with --target origin/main against the original roster and against each of four separate checkout and harness selections. The join used repository key, canonical checkout and client with exact key-set, uniqueness and exclusion checks. Both full feature objects and probes were compared, including unknown version and recovery fields. The redacted projection also matched the frozen JSON. Original keys and raw inputs remain private. Only their holder can repeat the private join.

## Timing after review

The close reviewer correctly identified that G5 measured the 0.2.26 candidate and two pairings. The owner accepted that isolated evidence. Additional offline measurements used the same local Apple M5 Max, macOS 26.6.2 arm64 and Python 3.11.15. The measured startup source, shared commit-check scripts and harness are unchanged between d11ed8d2 and 8075f8e6. [Supplemental results](supplement.json) contain exact invocations, output, exits, missing cases and raw sample digests. No client ran.

| Run in order | Selected cases | Above 300 ms | Highest p95 in ms | Exit |
|---|---:|---:|---:|---:|
| 0.2.28 both clients on dvtp roadmap then dvtm milestone | 20 | 6 | 671.08 | 1 |
| 0.2.28 same scope, reversed plugin order | 20 | 2 | 642.10 | 1 |
| 0.2.28 original Phase 5 scope | 10 | 2 | 435.79 | 1 |
| 0.2.26 archived control, original scope | 10 | 0 | 237.69 | 0 |
| 0.2.28 paired rerun, original scope | 10 | 0 | 236.70 | 0 |

Each case uses an installed command, a cold invocation, five warmups and 100 independent timed processes. All 7,420 outputs and process exits matched expectation. The nearest-rank p95 exceeded 300 ms in different cases on the two expanded runs. Both drift cases then exceeded the limit on the original selection. A back-to-back control and candidate run subsequently met the limit on the original selection. No cause was isolated. Retain all five runs. Neither expanded run met the limit throughout. Do not infer consistent performance across machines or repeated runs.

Carry timing variability with the owner for the next client qualification under T8. Recheck all client and provider pairings with recorded host load before any general latency or live support claim. The 300 ms threshold stays unchanged. The post-review timing and annotations have no independent review opinion.
