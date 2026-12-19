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
| F1 | Claude readiness refuses the linked-checkout handler view without PostToolUse (`hook_setup.effective_handlers`) | yes: `tests/test_consumer_startup.py` on beast-3 at 0ba249fb, 16 new failures (17 failed, 73 passed; base 596696d3 has 1 known red, `test_t6_silence_never_arms_a_governed_turn`) | blocking | open | | Needs `tests/test_consumer_startup.py` in the approved paths and impact closure (spec amendment). Fixture flattens PostToolUse; the Stop-duplication case duplicates the capture producer only |
| F2 | Receipt and directive issued where no observer is registered (Codex; Claude with observer removed) | yes: `test_r1_f2_no_receipt_without_observer` fails (context carries `turn`) | blocking | open | | Proposed: issue a receipt only when `opt_in(..., observe=True)` binds the harness |
| F3 | Rows after a turn's first Stop become a phantom `no-delivery` turn | yes: `test_r1_f3_second_stop_stays_in_its_turn` gives routed, no-delivery, mismatch | blocking | open | | Proposed: rows bind to the open receipt until the next receipt (spec 6 D as written); Stop marks settled |
| F4 | Sync delivery lists the adopter's own skills in `skills.json` | not yet | hardening | open | | Proposed: under sync, list only skills the `.devtools-receipt.json` inventory says were delivered |
| F5 | `declare` refuses the plugin-qualified name the observer accepts | yes: `test_r1_f5_declare_accepts_plugin_qualified_name` exits 2 | blocking | open | | Proposed: `declare` normalizes the name with the observer's `resolve_skill` rule and records the bare name |
| F6 | Journal unbounded in rows per turn and other worktrees; every prompt re-parses it under the 1.75 s alarm | no (reviewer's in-memory measurement) | hardening | open | | Proposed: defer to phase 2 as an open question with the measured table |
| F7 | Another session's open token is accepted | yes: `test_r1_f7_other_session_token_refused` exits 0 | blocking | open | | Plan 2 and O1 require the refusal. Needs a session input to `declare`: proposed `CLAUDE_CODE_SESSION_ID`, hashed like the receipt (spec amendment) |
| F8 | `skills.json` not bound by the receipt; names unvalidated | no | hardening | open | | Proposed: validate names with the tool-name charset; bind the file's digest in the receipt |
| F9 | No GND rule for `turn-route-verdict` | n/a (process) | completeness | open | | Owner ruling: record that `verdict` is the sole rule owner, or add the rule |
| F10 | No tests for compaction, `report --last`, text rows, `effective_handlers(observer=True)` | yes by reading | completeness | open | | Proposed: add the tests with the fixes |
