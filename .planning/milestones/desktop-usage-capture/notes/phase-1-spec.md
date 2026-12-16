# Phase 1 — Explain capture readiness

## 1. Status

Owner-decided (2026-12-15) by delegated approval with auto=true.

## 2. Provenance

Plan §§0–10 at d996586a and 001-plan.md at 290f00be. Gemini reviewed the earlier f20b77f9 draft. The approved repairs and this spec have no separate review. No predecessor phase. The issue reports an active Git hook with unknown capture and missing turn evidence.

## 3. Obligations

| Plan source | Obligation | Discharge |
|---|---|---|
| §§1–4 O1 | Show policy, binding, verification and action separately from Git | §§6,8 A–D,F |
| §§0,2,4 O2 | Preserve fresh entry and observed stop, no downgrade or stale reuse | §§6,8 E |
| §§5,6 O5 | Paired installations, canaries, docs, compatibility | §§4,8 |
| §9 ENTRY | “Assert the public decision matrix and stale-entry refusal” | §8 all cases |
| §§7,10 and original boundary | No implicit setup or proof about native Desktop firing | §§7,9 |

dvt-obligation {"id":"O1","producer":"phase-1","consumer":"phase-1"}
dvt-obligation {"id":"O2","producer":"phase-1","consumer":"phase-1"}
dvt-obligation {"id":"O5","producer":"phase-1","consumer":"phase-1"}

## 4. Standing rules

A script change comes with a test in §8. The plugins are rebuilt, and released under a new version via release_plugins.py bump and build_plugins.py --check. A wording change says what prompted it, here #172. Shared skills stay general across checkouts. Both agents read the same file, with installed roots and synced paths exercised. Captures on the site are real output from a disposable project if needed. The page that describes it is updated too, in docs/phase.html and related guidance. Every feature ships in both plugins with isolated success and refusal cases. Plan §0 binds policy separation, independent freshness and passive privacy to A–F.

## 5. Goal

The exact ENTRY command exits 0 and demonstrates a managed Git hook alongside optional capture and a missing binding without reading a journal. First checkpoint within 45 minutes of measured entry.

## 6. Design

| Capability | Searches with components_index.py | Decision |
|---|---|---|
| Full status | cmd_status, phase_readiness | Adapt phase.state and reuse commits.check |
| Scoped policy | roadmap_selection, decision_map | Reuse authority checks, separate entry from final verification |
| Live validation | check_phase, usage_capture | Reuse coders.capture unchanged |
| Installed cases | plugin_parity, installed | Adapt plugins.parity and exercise both packages |

In skills/phase/process-phase/scripts/phase_tool.py adapt cmd_status(pl, args) after brief return. Add a private usage status reader taking the planning object and normalized phase. Reuse render_md(env). The sole normative mapping is plan §2, in data.usage with exactly policy, binding, verification and action. Use committed evidence first, reject divergence from disk, reject ambiguity and deletions, then derive presence only. Reuse phase_verification.py and governed.py where valid before verification. Do not execute project settings. Allow approximately 130 source lines for policy and status. The roadmap SKILL.md and references/verify.md own entry and resume instructions and safe live outcomes, about 25 lines with site guidance. Preserve existing private CLI results. Test both installed paths and their refusal or absence through the paired tests and parity gate. No new module.

No prediction of Desktop behavior is necessary. Test variable presence and lifecycle events independently with synthetic inputs.

dvt-premises {"claims":{"native":{"kind":"assumption","statement":"Native Desktop events may be unavailable."}},"depends":[]}
dvt-observations {}

## 7. Decisions

| Decision | Tradeoff | Ruling |
|---|---|---|
| D1 | A missing variable can be ordinary. Blocking all roadmaps would change policy. | Delegated 2026-12-15 (o) Keep capture optional unless required. Never silently downgrade. |
| D2 | Final validators require verified work. Calling them before entry could block legitimate starts. | Delegated 2026-12-15 (o) Validate entry evidence independently of final phase state. |
| D3 | Reporting identifiers would reveal private evidence. | Delegated 2026-12-15 (o) Expose fixed labels only. |

## 8. Tests and verification selection

Run the plan's exact ENTRY command for tests/test_tools.py::test_desktop_usage_status first. Expand tests/test_tools.py for A–D and F. Use tests/test_usage_capture.py and tests/test_governed_completion.py for E and governing decisions. Require all focused pytest commands to exit 0 after a red demonstration. Each case and CLI exit in the separate answer key is binding. Check journal nonaccess and private canaries, unchanged brief and Git states. Run paired tests from solo plugin installs, bash devtools/ci_local.sh parity, generated plugin and strict index checks, reachability and commit checks, each expected exit 0. Check the installed instructions and public page. Keep local CI on beast-3. Exclude unrelated broad historical replay and reserve the full matrix for close.

## 9. Out of scope

No controller or accounting changes, live Desktop setup, changes to completion requirements or GitHub actions. Use released single-turn supervised capture for implementation under ordinary phase records. For large files the measured driver supplies exact scoped change sets via dvt_write. The supervisor checks paths and unique anchors, materializes only those edits, regenerates derived files and verifies independently.

## 10. Size

dvt-estimate {"source":[75,260],"tests":[65,300],"fixtures":[0,65],"generated":[150,6500]}

## 11. Approval instrument

Corpus first, phase-1-corpus/README.md with expected.md kept separate. No optional spec review. All decisions have feasible controls without relying on a client integration. The approved plan requires independent review of the actual diff.
