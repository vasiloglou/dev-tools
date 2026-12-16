# Phase 3 — Recover observed counts after restart

## 1. Status

Owner-decided (2026-12-15) by delegated approval with auto=true.

## 2. Provenance

Approved plan d996586a and 001-plan.md at 290f00be for #172. Plan review predates its repairs. ROUTE recorded at 17356537. Retain phase 1 questions at close. The supervisor refuses extra entries inside its state directory. Keep private snapshots in a different location.

## 3. Obligations

| Plan source | Obligation | Discharge |
|---|---|---|
| §§1,3,4,9 O4 COUNTS | “A fresh process reproduces the subtotal and cannot certify a missing driver” | §§6,8 A–F |
| §§2,4,6 O2 O3 | Preserve live proof boundaries and separate authorized producers | §§6,7 |
| §§0,5,6,9 O5 | Isolated installs, privacy and compatibility | §§4,8 |
| §§7,8,10 | Separate authority and state the evidence limits | §§7,9 |

dvt-obligation {"id":"O4","producer":"phase-3","consumer":"phase-3"}

## 4. Standing rules

A script change comes with a test in §8. The plugins are rebuilt, and released under a new version via release_plugins.py bump and build_plugins.py --check. A wording change says what prompted it, here #172. Shared skills stay general across checkouts. Both agents read the same file with installed paths exercised. Captures on the site are real output from a disposable project if needed. The page that describes it is updated too, in docs/coders.html. Every feature ships in both plugins with isolated success and refusal cases. Keep policy independent of freshness and never infer entry or coverage from saved counters.

## 5. Goal

Replay two review launches with 10 and 20 input and zero output. Show the 30 observed input subtotal and two helpers, partial coverage, unverified driver and unavailable phase total.

## 6. Design

Search scope_totals, rollup, merge_capture and summarize in coders.usage. Adapt skills/coders/scripts/usage_accounting.py per-scope rollups only. Keep schema 1 and existing buckets. Add coverage (partial with observations, unavailable if empty), driver (unverified), driver_observations (explicitly bound implementation rows), observed_helpers (distinct bound review runs and identifiable child sessions), observed_input (known fresh, cache read and cache write combined once) and phase_total (null). Preserve per-bucket unknown counts and document subtotal semantics. No new snapshot fields. Use capture_review, annotate and existing import identity suppression. Keep unassigned history unassigned. About 25 source lines. Extend tests/test_usage_capture.py and tests/test_usage_reporting.py with two isolated installs and real private import and replay through subprocesses. Use synthetic data only. Document the selected journal, separate supervisor and review paths, explicit authorization, digest and private examples in skills/coders/SKILL.md and docs/coders.html with related token accounting page. Audit synced paths. Existing plugins.parity probes exercise import and refusal. Add a positive and empty assertion in its usage_accounting probe if appropriate. No new module.

dvt-premises {"claims":{"native":{"kind":"assumption","statement":"Native Desktop delivery remains unverified."}},"depends":[]}
dvt-observations {}

## 7. Decisions

| Decision | Tradeoff | Ruling |
|---|---|---|
| D1 | A replayable observation cannot prove a live entry or complete inventory. | Delegated 2026-12-15 (o) Keep rollups partial and driver verification separate. |
| D2 | Multiple producers can double count. | Delegated 2026-12-15 (o) One authorized journal per snapshot. No joining reports. |
| D3 | A missing field differs from a known zero. | Delegated 2026-12-15 (o) Report known subtotals alongside unknown buckets. |

## 8. Tests and verification selection

Run the paired examples first then tests/test_usage_reporting.py tests/test_usage_accounting.py tests/test_usage_capture.py and affected guide and parity cases. Exercise a second process after original capture becomes unavailable. Require the separate answer key and all final checks to exit 0 including refusal assertions, with no leaked canaries. Run bash devtools/ci_local.sh parity, strict index, generated file checks with merge base, reachability and managed commit checks. Local CI stays on beast-3. Reserve historical replay and the full matrix for close.

## 9. Out of scope

No attempt to bind the original Desktop run, trace search, billing, automatic collection or change to verification authority. Same authorized released single-turn route and scoped literal edit protocol as phase 1 §9. Ordinary phase records. No GitHub writes or release.

## 10. Size

dvt-estimate {"source":[35,550],"tests":[60,310],"fixtures":[0,70],"generated":[50,3500]}

## 11. Approval instrument

Read phase-3-corpus/README.md before expected.md. The supervisor and driver have separate authority. All decisions are implementable within the intake. No optional spec review. Independent diff review and refactoring review after verification.
