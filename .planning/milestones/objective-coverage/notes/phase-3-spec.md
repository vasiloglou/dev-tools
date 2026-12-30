# Phase 3 — Preserve pending outcomes through close

## 2. Provenance

Plan amendment 005-plan.md at db03e422, the earlier plan at b609c99a, ruling 002-plan.md, records 003-phase-1.md and 004-phase-2.md and the original request in #323 govern this phase. The owner delegated phase work including repairs under auto=true. No change to the requested scope is delegated.

## 3. Obligations

| Source | Obligation | Delegated decision |
|---|---|---|
| #323 criteria 3 and 4, plan §§0–4 | continuity | Require a separate owner ruling for each change and prove remaining work in both workflows. |
| 003-phase-1.md and the two approval rounds | Authority | Preserve historical anchors and readable clauses, check delegated groups, share readers and reconcile observations. |
| 004-phase-2.md | Evidence | Retain the execution requirement for every remaining outcome and resolve phase-2-r4 F1 for missing or transferred phase branches. |
| Plan §§5–10 | Delivery | Check both packages, guidance and compatibility. Retain the cost question for close. |

## 4. Standing rules

- A script change comes with a test. Exercise cases 1–5 and the installed consumer.
- The plugins are rebuilt, and released under a new version. Use 0.3.22 for this local candidate because the installed release advanced to 0.3.21, regenerate both copies and verify before recording. Publication remains separate.
- A wording change says what prompted it. Explain the simulation in #323.
- Shared skills stay general. Only overlap requests require concurrency.
- Both agents read the same file. Exercise both packages and both public workflows.
- Captures on the site are real output. No new capture.
- The page that describes it is updated too. Update docs/milestone.html and docs/phase.html.


Preserve PR #333 and verify the 2026-12-30 owner amendment through a separate focused end-to-end case invoked by test_scope_at_close. Use real installed intake, review and native phase commands and verified close. Supply only offline responses to reviewer clients. Count and bound every interaction including stalled waits. Prove that rejection, correction and renewed verification require no extra owner input within the grant. Require current proof throughout. Never treat auto intake as authority to change scope.

Wire the same offline check for both providers into automatic macOS Phase checks and exact-candidate release validation. Verify the workflow, runner, checksums and failing controls on beast-3. A missing, skipped or stalled scenario cannot count as success. Keep the full suite manual. Leave hosting and publication untouched.

## 5. Goal

An owner can see every requested outcome at close, with evidence or a specific change the owner authorized. A reviewer cannot waive the request.

## 6. Design

dvt-obligation {"id":"coverage-replay","producer":"phase-3","consumer":"phase-3"}
dvt-obligation {"id":"evidence-replay","producer":"phase-3","consumer":"phase-3"}
dvt-obligation {"id":"continuity","producer":"phase-3","consumer":"phase-3"}
dvt-obligation {"id":"installed-scope","producer":"phase-3","consumer":"phase-3"}

dvt-obligation {"id":"auto-close","producer":"phase-3","consumer":"phase-3"}

dvt-obligation {"id":"standing-check","producer":"phase-3","consumer":"phase-3"}

dvt-proof {"version":1,"rows":[{"id":"coverage-replay","phase":"phase-3","kind":"live-effect","path":"skills/phase/process-phase/scripts/phase_tool.py","requirement":"continuity","command":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_objective_coverage.py::test_scope_at_close","observations":["effect","outputs"]},{"id":"evidence-replay","phase":"phase-3","kind":"live-effect","path":"skills/phase/process-phase/scripts/phase_verification.py","requirement":"continuity","command":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_objective_coverage.py::test_scope_at_close","observations":["effect","outputs"]},{"id":"continuity","phase":"phase-3","kind":"live-effect","path":"skills/phase/process-phase/scripts/milestone_state.py","requirement":"continuity","command":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_objective_coverage.py::test_scope_at_close","observations":["effect","outputs"]},{"id":"installed-scope","phase":"phase-3","kind":"live-effect","path":"skills/phase/process-phase/scripts/phase_tool.py","requirement":"continuity","command":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_objective_coverage.py::test_scope_at_close","observations":["effect","outputs"]},{"id":"auto-close","phase":"phase-3","kind":"live-effect","path":"skills/milestone/process-phase/SKILL.md","requirement":"continuity","command":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_objective_coverage.py::test_scope_at_close","observations":["effect","outputs"]},{"id":"standing-check","phase":"phase-3","kind":"live-effect","path":"devtools/release_plugins.py","requirement":"continuity","command":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_objective_coverage.py::test_scope_at_close","observations":["effect","outputs"]}]}

For each effect invoke the installed gate, check its actual exit and output, then read back the committed or unchanged state and compare with the expected decision. Keep the original live workers and serial controls.

Adapt phase.state and components.rules. Use Incremental. Extend the shipped prerequisite model with scope_change_valid. Feed the real judge facts for each required transition and matching explicit ruling. Test the public consumer with the decision reversed. Keep unrelated rules unchanged.

Trace approved declarations along first-parent history from original approval or explicit migration. Compare successive approvals, including amendments between checkpoints. For each affected outcome require an unambiguous owner_row in the planning root DECISIONS.md with unique DEC-NNN, objective-change, ID, old and replacement plan digests or roadmap plan-set digests, and descriptions of previous and revised scope. Reject missing, stale, ambiguous, unrelated or reused authority. Preserve the first approved clauses and the intermediate chain on replay. Retain existing approval, evidence and review bindings. Require remaining or revised work to have current proof and results. Gate resume, amendment, completion, historical verification and close, including roadmap completion before any deferral shortcut. Keep completed legacy work readable.

## 7. Decisions

Use existing owner labels and committed history. The labels do not authenticate the speaker. Never infer consent from automatic approval, a residual, a reviewer, a clarification or a dependency report. Keep errors specific to the outcome and the missing evidence. Keep the owner in control of actual changes. The positive example uses a disposable fixture.

## 8. Tests and verification selection

Lock phase-3-cases.md. Demonstrate a missing check before implementation. Run focused checks only on beast-3, including installed parity and historical controls. Invoke devtools/auto_close.py for both packaged providers through the continuity selector, the existing macOS job and the exact-candidate release gate. Fail on missing cases, skips, timeouts or incomplete close and count all observed requests for input. Bind the runner and fixture hashes. Keep budgets and owner-only changes explicit.

uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_objective_coverage.py::test_scope_at_close

dvt-verification {"driver":"codex","slow":{"command":"uv run --no-project --python 3.11 python devtools/build_plugins.py --check","trigger":"After regeneration and at close on beast-3","reason":"Verify generated plugin contents against shared source"}}

## 9. Out of scope

No production workload changes, new service, general tracing platform or owner scope decisions.

## 10. Size

dvt-estimate {"source":[500,3500],"tests":[260,1300],"fixtures":[4,170],"generated":[900,6500]}

## 11. Approval instrument

Use the five corpus stories with exact negative controls. The observable inputs settle the contract. Retain independent diff review, refactoring review, measurement and native attestation.
