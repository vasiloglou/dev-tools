# Phase 2 — Hand off a measured roadmap phase

## 1. Status

Owner-decided (2026-12-15) by delegated approval with auto=true.

## 2. Provenance

Approved plan d996586a and 001-plan.md at 290f00be for #172. Plan review predates its repairs. ENTRY is recorded at 4f556ecc. No repair to the plan. Keep the two parity and decision grammar questions for close.

## 3. Obligations

| Plan source | Obligation | Discharge |
|---|---|---|
| §§1–4 O1 O2 | Act on readiness and verify the actual driver | §§6,8 A–C |
| §§1,4,9 O3 ROUTE | “Ordered synthetic qualification, entry, edit and stop. Zero edits on refusal and zero launches when optional and skipped” | §§6,8 A–E |
| §§0,5,6,9 O5 | Isolated installs, privacy and compatibility | §§4,8 |
| §§7,8,10 | Separate authority and state the evidence limits | §§7,9 |

dvt-obligation {"id":"O3","producer":"phase-2","consumer":"phase-2"}

## 4. Standing rules

A script change comes with a test in §8. The plugins are rebuilt, and released under a new version via release_plugins.py bump and build_plugins.py --check. A wording change says what prompted it, here #172. Shared skills stay general across checkouts. Both agents read the same file with installed paths exercised. Captures on the site are real output from a disposable project if needed. The page that describes it is updated too, in docs/coders.html. Every feature ships in both plugins with isolated success and refusal cases. Keep policy independent of freshness and never infer entry or coverage from saved counters.

## 5. Goal

Show how an owner can opt in and run one approved phase through an existing supervisor. Explain missing DVT_CURRENT_TURN.

## 6. Design

Searches advance and usage_controller found coders.controller. Reuse drive, advance and check_phase unchanged. Searches plugin_parity and installed found plugins.parity. Extend tests/test_usage_progress.py using its Supervisor and test_usage_controller.case for both solo installations, about 100 lines. Exercise the guide contract first. In skills/coders/SKILL.md add inspection and a concrete qualification and 01.1 selection example calling the existing supervisor with saved authority. Link the installed roadmap SKILL.md and docs/coders.html with the same boundary, about 65 lines. Audit verify.md, milestone guidance and synced paths. Preserve existing CLI and manifests. Never synthesize a Desktop turn or replace governed entry.

dvt-premises {"claims":{"native":{"kind":"assumption","statement":"Native Desktop delivery remains unverified."}},"depends":[]}
dvt-observations {}

## 7. Decisions

| Decision | Tradeoff | Ruling |
|---|---|---|
| D1 | A controller can launch measured work only through the authorized host. | Delegated 2026-12-15 (o) Document the supported external hand-off only. |
| D2 | A saved selection conveys no permission to launch. | Delegated 2026-12-15 (o) Require separate launch and private data consent. |

## 8. Tests and verification selection

Add paired ROUTE cases first. Run tests/test_usage_controller.py and tests/test_usage_progress.py in full, plus affected documentation checks. Check order, one phase scope, absence on refusal and private identifiers in both streams. Require the separate answer key and all final checks to exit 0 including refusal assertions, with no leaked canaries. Run bash devtools/ci_local.sh parity, strict index, generated file checks with merge base, reachability and managed commit checks. Local CI stays on beast-3. Reserve historical replay and the full matrix for close.

## 9. Out of scope

No new launcher, native hook qualification, inventory drift investigation or accounting changes. Same authorized released single-turn route and scoped literal edit protocol as phase 1 §9. Ordinary phase records. No GitHub writes or release.

## 10. Size

dvt-estimate {"source":[35,400],"tests":[40,230],"fixtures":[0,70],"generated":[65,4000]}

## 11. Approval instrument

Read phase-2-corpus/README.md before expected.md. The supervisor and driver have separate authority. All decisions are implementable within the intake. No optional spec review. Independent diff review and refactoring review after verification.
