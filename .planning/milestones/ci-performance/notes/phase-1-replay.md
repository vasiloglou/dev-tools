# Phase 1 · Parity replay repair

The owner authorized a direct repair after the six measured turns. The [earlier record](phase-1-progress.md) describes the timed implementation. This repair keeps the four workers, independent catalog and original test assignments. Its verification used focused checks on beast-3. The existing full suite was already running at `d0ea3819`. No new full run or external review was started.

## What failed

Against `31a88c74`, the cumulative check at `e2c0eff3` found ten base arms and seven obligations for the enlarged scheduler. The pinned replay environment includes Python sources but omits the workflow and case catalog. A call to the scheduler therefore stops before submitting any work. The gate and its runtime inputs remain unchanged.

## Evidence

The runner now calls `verified_probe_paths` for complete provider results, cross-provider equality and independent expected observations. The same function replayed all 56 previously recorded pairs in request order without access to the workflow or case catalog. The new regression failed before extraction. It also rejects an integer replaced by a boolean on one or both sides.

The cumulative checker now classifies ten obligations. The new rows in `.devtools/reach-evidence.json` run the configured build check at both revisions. All ten passed. The seven original growth obligations no longer appear in that classification. To check their behavior separately, a trace of the real runner recorded the following executed lines.

| Original ID prefix | Operation | Line in devtools/plugin_parity.py |
|---|---|---:|
| cdaacaf0 | Scheduler invokes result validation | 3057 |
| d56fc8a2 | Enumerate provider futures | 3053 |
| 93011557 | Consume results in route order | 3061 |
| 63bee8c3 | Cancel outstanding futures | 3072 |
| 945f6091 | Enumerate lanes | 3053 |
| 148e57c8 | Enumerate pending route futures | 3053 |
| 506ed966 | Verify each provider's paths | 3032 |

Tool and route observations matched the pinned baseline after JSON normalization. Only the workflow and runner input digests differed. The first diagnostic script compared in-memory tuples to decoded JSON lists. Normalizing both sides fixed the diagnostic comparison without changing the product.

## Checks

The new runner SHA-256 is `c0ca96bf23803b93ddde57f164fb482256172acfd047337e9cb0725cb9f3ea7c`. Both callers pin it. The live runner and release preflight produced the same summary. The timing comparison in the earlier record covers its named commits only.

```text
17 passed, 284 deselected in 0.87s
19 passed, 114 deselected in 30.57s
enforced cumulative: 10 obligations, 0 missing
plugin parity: 8 solo, 12 dual, 196 paths, 56 executable pairs, 0 skipped, sha256=0ff7bbaffda6c62aa8e903a388acc8f344ccdf25de9c9d371d64f78aa26fd460
```
