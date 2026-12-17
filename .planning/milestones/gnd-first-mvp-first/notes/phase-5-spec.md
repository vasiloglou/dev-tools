# Phase 5 — Adopt renewal in an existing library

## 1. Status

Delegated (auto=true). Bind the [ruling](phase-5-gate.md) to this spec and the [frozen cases](phase-5/corpus.md). Verify private measured entry before edits.

## 2. Provenance

Keep the [plan](gnd-first-mvp-first-plan.md), [ruling](../002-plan.md), [intake](auto-intake.md), private measured controller, installed dvtm 0.2.45 and [compact review authorization](phase-1/review-authority.md). One high-effort Gemini diff review. Check receipt, reproduce findings, record dispositions and review refactoring. No optional spec round. No publication. The [entry](phase-5/entry.md) at 5478bf36 follows [phase 4](../006-phase-4.md). Preserve earlier rulings and evidence.

## 3. Obligations

C5 and O5 require the ordinary planning path to first adoption, equivalence before policy change, a single model owner and demonstrated rollback. O6 requires both installations and offline sync. Plan review F9 requires a full restored inventory and the existing contrary-model controls.

## 4. Standing rules

GND-first assigns renewal to GND. Existing typed Boolean facts describe a current and unreserved loan. The host validates input, translates public verdicts and displays the result. MVP-first starts with a real current reserved loan, a successful renewal on the baseline and a permission check at T1. Hold evolution on a mismatch. Structured inputs use the existing JSON loader, plan reader and typed observations. General repairs vary permission, model, reservation and overdue independently. Reuse first follows §6. Executable evidence pairs the positive routes with refusals, an independent model mutation and a residual path.

A script change comes with a test. Extend the test driver with the installed selection and rollback checks. No new product command. The plugins are rebuilt, and released under a new version locally for changed guidance. A wording change says what prompted it. Existing instructions need to distinguish reverting a prospective selection from restoring an applied tree. Shared skills stay general. Keep library specifics in the example. Both agents read the same file. Inspect the two installed instructions, explicit invocation and synced paths without live calls. Captures on the site are real output. Add no simulated capture. The page that describes it is updated too. Update docs/gnd-application.html and the fixture README. Preserve both empty transitional maps and verify pins.

## 5. Goal

An offline consumer can select one decision, recover its behavior, approve a narrow policy change, refuse unsafe application and restore the complete original application.

## 6. Design

Reuse the phase tool and sync.copies to feed the existing adoption_trial. The [entry](phase-5/entry.md) records the capability limits. Search receipts 8cf9b564c5154a7aa0a31a03179a0a6a and 6d60dc7d681648c693262fe3a7d33345 cover sync and installed parity. Adapt only the inventory and runner digests in devtools/plugin_parity.py and devtools/release_plugins.py and their CI caller. Retain the setup and release contracts.

dvt-premises {"claims":{"existing":{"kind":"measured","statement":"The six existing installation and policy controls exit 0 before the change.","observation":"baseline","input":{"revision":"c62a5edd5961c803658fad277ac2b53fbdc0495f"},"command":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_gnd_application_adoption.py -k 'installed_adoption or test_policy_model_owns_decision'","expected":"......                                                                   [100%]\n6 passed, 103 deselected in 67.22s (0:01:07)\n"}},"depends":["existing"]}
dvt-observations {"baseline":{"claim":"existing","statement":"The six existing installation and policy controls exit 0 before the change.","input":{"revision":"c62a5edd5961c803658fad277ac2b53fbdc0495f"},"command":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_gnd_application_adoption.py -k 'installed_adoption or test_policy_model_owns_decision'","actual":"......                                                                   [100%]\n6 passed, 103 deselected in 67.22s (0:01:07)\n","authorized":true,"artifact":{"path":".planning/milestones/gnd-first-mvp-first/notes/phase-5/baseline.txt","sha256":"3a50ab07687c19740e3b7041f4629417abdac819012b719ee70c87fe6f9f7590"}}}

1. Use ordinary Incremental planning on the unmodeled library. Run the delivered phase reader with real plan or CONTEXT data, a bound input and evidence, explicit first permission and no application writes. Require the route to identify the existing application skill, renewal and its consumer. Withhold permission or change the action and verify refusal. Keep permission separate from the project setting.
2. Exercise isolated copies of both plugins, milestone and roadmap, Claude Code and Codex path selection, and real offline sync. Bind each replay to the delivered route and instructions. The same frozen input and identical application evidence can be shared across equivalent routes. Require a full application replay in each plugin and offline sync. Check that a missing rollback instruction in a delivered copy is detected.
3. Reuse the library baseline and adoption driver. Require L1–L5 agreement before evolving policy, then compare public results and legacy caller, refusal writer counts, applied tree and extension repeat. Run contrary, absent and broken model controls. Keep model generation and checking on pinned GND.
4. Demonstrate rollback in a disposable, known applied tree. Restore the baseline adapter, remove only the new model tree and verify every directory and file by relative path, type, mode and digest. Detect an unexpected residual. Check the original commands again. Keep unrelated changes out of scope. Revert the prospective setting separately. No general deletion tool.
5. Keep installed evidence for this milestone separate from historical captures. Review the changed instructions and refresh rendered hashes and caller pins through the existing tools.

## 7. Decisions

- D1 · delegated. Reuse the evidenced first adoption on disposable trees. Read the route before application. Explicit permission in a fixture grants no live application authority.
- D2 · delegated. The evolution gate is exact equivalence on the frozen cases. Only current reserved changes to exit 1 and `denied reserved`. Overdue wins. A summary regression or occupied destination blocks the write.
- D3 · delegated. Hold on missing proof, required skip, failed model control, unexpected residual or unexplained difference.

## 8. Tests and verification selection

Use T1–T5 in the corpus. Exercise the new tests against earlier guidance, then the delivered guidance. Require the final selections on beast-3 with no required skips.

uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_gnd_application_adoption.py -k gnd_first_adoption

uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_gnd_application_adoption.py -k 'installed_adoption or test_policy_model_owns_decision'

uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py tests/test_plugin_parity.py -k 'gnd_first_selection_T4 or gnd_first_selection_independent_adoption'

bash devtools/ci_local.sh parity

Require build, merge-base comparison, strict and changed index, rule examples, release status, staged, replay and branch checks. Retain commands, results, cases and limits.

dvt-verification {"driver":"codex","slow":{"command":"uv run --no-project --python 3.11 --with pytest python -m pytest tests -q","trigger":"Once at milestone close on beast-3","reason":"Keep the first result and each addition focused"}}

## 9. Out of scope

No live consumer, automatic migration, permission changes, historical rewrites or policy beyond the approved denial.

## 10. Size

dvt-estimate {"source":[20,1500],"tests":[60,520],"fixtures":[1,140],"generated":[20,1300]}

## 11. Approval instrument

Use the [corpus](phase-5/corpus.md) and this spec. Keep private usage evidence outside Git. Amend before changing scope or judgment.
