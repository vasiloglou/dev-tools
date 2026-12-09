# Enforce phase token tracking

Plan under review. Completion requires the released milestone workflow to bind a private journal at phase entry and refuse phase completion without observed driver usage for that phase and checkout.

## 0. Binding design rules
Discharge all seven project standing rules in the phase spec. Keep journal contents outside Git.

## 1. Scope, sources and authority
The owner requested default, checked and enforced token tracking in dvtm on December 7, 2026 and delegated plan and spec rulings. Development-token-accounting closed with the historical importer and opt-in live capture. Its phase 3 record established that installing hooks alone does not prove capture. This milestone owns the milestone workflow behavior.

## 2. Product contract
At planning and milestone entry, surface the capture prerequisite. At numbered phase entry bind the current checkout, milestone, numbered phase and implementation role. Require a completed, measured driver turn before implementation, and recheck the binding and a measured turn at phase completion. Native hooks and stream controllers can supply evidence. Return actionable diagnostics on failure. Re-entry for the same phase preserves evidence. Changing phase cannot borrow another phase’s observation. Journal and observations stay private. Partial counters remain visible.

## 3. Dependencies and artifact homes
Reuse coders.capture arm and lifecycle events, coders.usage project identity and existing private-path checks. Product source lives in skills/coders and skills/milestone, generated copies in plugins. Keep tests in tests and user guidance in docs. The existing journal option continues to accept an explicit path.

## 4. Phase and obligations
Phase 1 owns the new default private journal, executable check, workflow calls, release bump and documentation. The CLI must distinguish an armed checkout from observed evidence. Tests cover absent bindings, wrong project/worktree, milestone, phase, review-only, incomplete or unavailable measurements and positive observed driver usage. Re-run after phase switches.

## 5. Documentation and compatibility
Document binding, verification, supported client limitations, phase switching and remediation. Existing journals and explicit journal paths remain supported. Historical imports and upgrade backfills retain their independent opt-in.

## 6. Risks and controls
A saved binding may outlive its phase. Check the current binding and constrain evidence to this activation. Hook trust, missing transcripts and unsupported writers can prevent capture. Refuse with recovery instructions. Record aggregate evidence only in public records.

## 7. Outside scope
Historical backfill, cost estimation, provider adapter expansion and the roadmap workflow are outside this milestone.

## 8. Execution
Plan review by Claude Code, delegated plan and spec rulings, focused negative tests before implementation, independent diff and refactoring reviews. Owner retains commit, publication and merge authority. Close ruling remains with owner.

## 9. Verification
Run unittest discovery for test_usage_capture.py, the usage reporting and accounting regressions, generated plugin check and component index check. Compare outcomes for binding only, unrelated capture, current completed capture, old activation and restart. Verify a real driver turn. Preserve only counts and status in evidence.

## 10. Owner decisions
Evidence lane and auto=true for plan and spec gates granted in this chat. The live verification checkout is armed under a dedicated verification milestone. Hook trust remains controlled by the local client.

### Contract amendment after plan-r1
At entry arm before the implementation driver's prompt. Check an open driver run for the active phase and harness before writing code. At completion require that a measured driver run from the activation finished. A controller can supervise both boundaries during one orchestration turn. A native single-turn driver must cross a real prompt boundary after arming and finish its measured turn before the next prompt can close the phase. If the client cannot do that, refuse and explain the supported stream path. Auto mode cannot waive evidence. A short liveness probe alone cannot certify that every development token was counted. Report the observed subtotal and retain unknown coverage.

Use the same explicit journal option or private default (~/.local/state/dev-tools-usage/journal.json) in arm, hook and check. Supply the harness trace root to the hook. Keep version 1 and add one optional activation timestamp to bindings, copied to runs. A legacy binding begins a new activation on first arm. An observed partial row with at least one known counter qualifies. The verified bundled Codex 0.174.0-alpha.17 is a supported local driver; Homebrew Codex 0.174.0 and Claude 2.1.337 are outside the released allowlist. Terminal trust is independent. Document unsupported versions and refusal explicitly. This intentional behavior change applies to dvtm milestone phases. Existing optional capture outside the workflow remains available.
