# Findings ledger: phase-2-r1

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
| F1 | Codex skill read missed with shell punctuation, cd or bash -c | yes, by reading prompt.py _codex_skill_command: shlex.split keeps ; \| & ( ) < > on the word | blocking | fixed | phase 2 review-fix commit | test_p2_r1_f1_codex_skill_read_punctuation_cd_and_nested_shell (red before the fix) |
| F2 | A command that only mentions a SKILL.md path records the skill as used | yes, by reading: any token ending in name/SKILL.md counts; T1 uses a nonexistent path | blocking | fixed | phase 2 review-fix commit | test_p2_r1_f2_codex_non_read_or_uninstalled_path_not_used (red before the fix) |
| F3 | Codex declarations refused when CLAUDE_CODE_SESSION_ID is also set | yes, by reading prompt.py: the Claude variable wins regardless of the turn's harness | blocking | fixed | phase 2 review-fix commit | test_p2_r1_f3_codex_declare_selects_session_env_by_harness (red before the fix) |
| F4 | Codex Bash before the declaration still gives routed | yes, by reading verdict | hardening | fixed | phase 2 review-fix commit | test_p2_r1_f4_codex_bash_before_declare_unobservable (red before the fix) |
| F5 | phase-1-r1 F2 control lost | yes, by reading the revised test | completeness | fixed | phase 2 review-fix commit | test_p2_r1_f5_codex_receipt_without_observers_issues_no_token_or_journal (a restored control; passes before and after) |
| F6 | skills.read journaled under its own name | yes, by reading sanitize_tool | completeness | fixed | phase 2 review-fix commit | test_p2_r1_f6_codex_skills_read_journaled_as_other (red before the fix) |
