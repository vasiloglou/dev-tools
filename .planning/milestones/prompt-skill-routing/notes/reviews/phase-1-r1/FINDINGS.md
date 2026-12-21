# Findings ledger: phase-1-r1

One row per finding the review returned, under the reviewer's own id. Fill every cell:

- Reproduced: yes or no. A finding is believed only once it is reproduced against the bytes.
- Class: blocking, hardening or completeness, assigned here, not by the reviewer
  (review-convergence.md).
- Disposition: fixed, deferred, rejected or open.
- Repaired at: for a fixed finding, the commit or tag that holds the repaired bytes. Those
  bytes are unreviewed until a later round reads them; `review_tool.py status` says which.
- Notes: the regression test for a fixed finding, the target for a deferred one, the reason
  for a rejected one.

If the review returned no findings, replace the table with the line: No findings.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | Claude readiness refuses the linked-checkout handler view without PostToolUse (`hook_setup.effective_handlers`) | yes: `tests/test_consumer_startup.py` on beast-3 at 0ba249fb, 16 new failures (17 failed, 73 passed; base 596696d3 has 1 known red, `test_t6_silence_never_arms_a_governed_turn`) | blocking | fixed | 23aea64c | Needs `tests/test_consumer_startup.py` in the approved paths and impact closure (spec amendment). Fixture flattens PostToolUse; the Stop-duplication case duplicates the capture producer only. Disposition: test_consumer_startup.py fixture flattens PostToolUse; its Stop duplication duplicates the capture producer only; test_t1_setup_scope expects the observer events |
| F2 | Receipt and directive issued where no observer is registered (Codex; Claude with observer removed) | yes: `test_r1_f2_no_receipt_without_observer` fails (context carries `turn`) | blocking | fixed | 23aea64c | Proposed: issue a receipt only when `opt_in(..., observe=True)` binds the harness. Disposition: regression test test_r1_f2_no_receipt_without_observer |
| F3 | Rows after a turn's first Stop become a phantom `no-delivery` turn | yes: `test_r1_f3_second_stop_stays_in_its_turn` gives routed, no-delivery, mismatch | blocking | fixed | 23aea64c | Proposed: rows bind to the open receipt until the next receipt (spec 6 D as written); Stop marks settled. Disposition: regression test test_r1_f3_second_stop_stays_in_its_turn |
| F4 | Sync delivery lists the adopter's own skills in `skills.json` | not yet | hardening | fixed | 23aea64c | Proposed: under sync, list only skills the `.devtools-receipt.json` inventory says were delivered. Disposition: reproduced by test_skill_observer at 23aea64c: an adopter skill under .claude/skills stays out of skills.json |
| F5 | `declare` refuses the plugin-qualified name the observer accepts | yes: `test_r1_f5_declare_accepts_plugin_qualified_name` exits 2 | blocking | fixed | 23aea64c | Proposed: `declare` normalizes the name with the observer's `resolve_skill` rule and records the bare name. Disposition: regression test test_r1_f5_declare_accepts_plugin_qualified_name |
| F6 | Journal unbounded in rows per turn and other worktrees; every prompt re-parses it under the 1.75 s alarm | no (reviewer's in-memory measurement) | hardening | deferred |  | Proposed: defer to phase 2 as an open question with the measured table. Disposition: target: phase 2 open question (spec section 12 R6) |
| F7 | Another session's open token is accepted | yes: `test_r1_f7_other_session_token_refused` exits 0 | blocking | fixed | 23aea64c | Plan 2 and O1 require the refusal. Needs a session input to `declare`: proposed `CLAUDE_CODE_SESSION_ID`, hashed like the receipt (spec amendment). Disposition: regression tests test_r1_f7_other_session_token_refused and test_r1_f7_missing_session_refused |
| F8 | `skills.json` not bound by the receipt; names unvalidated | no | hardening | fixed | 23aea64c | Proposed: validate names with the tool-name charset; bind the file's digest in the receipt. Disposition: regression test test_r1_f8_unbound_skills_file_is_no_vocabulary; test_skill_observer checks skills_sha256 |
| F9 | No GND rule for `turn-route-verdict` | n/a (process) | completeness | rejected |  | Owner ruling: record that `verdict` is the sole rule owner, or add the rule. Disposition: owner ruling 2026-12-19: no GND model rule; verdict in prompt.py is the sole owner (spec section 4) |
| F10 | No tests for compaction, `report --last`, text rows, `effective_handlers(observer=True)` | yes by reading | completeness | fixed | 23aea64c | Proposed: add the tests with the fixes. Disposition: test_r1_f10_compaction_keeps_the_last_thousand, test_r1_f10_report_last_and_text; effective_handlers(observer=True) through test_consumer_startup.py |
