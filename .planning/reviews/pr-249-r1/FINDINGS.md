# Findings ledger: pr-249-r1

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
| F1 | Line continuations (`\<newline>`) and quoted newlines split one command into several, missing a skill read | yes | blocking | fixed | 8035a661 | Regression test: `tests/test_workflow_routing_turns.py::test_pr249_r1_f1_escaped_and_quoted_line_breaks_do_not_end_a_command` (fails at 562d0b4a, passes at 8035a661). Reproduced at 562d0b4a: `cat \⏎  <rel>` and `sed -n -e '⏎' -e '1,50p' <rel>` give `([], True)`; main at 016de540 credited both. Regression from this PR: the lexer cannot tell an escaped or quoted newline from a command-ending one. |
| F2 | Heredoc bodies are split on line breaks and read as commands, crediting skills never read | yes | blocking | fixed | 8035a661 | Regression test: `tests/test_workflow_routing_turns.py::test_pr249_r1_f2_heredoc_bodies_are_not_commands` (fails at 562d0b4a, passes at 8035a661). Reproduced at 562d0b4a: `tee notes.md <<'EOF'⏎cat <rel>⏎EOF` gives `(['process-phase'], True)`; main gave no skill. Regression from this PR: a false `routed`. |
| F3 | Process substitution, backtick substitution, write redirects and `)>` on a reader drop the Bash row or lose the subshell pop | yes | hardening | fixed | 8035a661 | Regression test: `tests/test_workflow_routing_turns.py::test_pr249_r1_f3_substitutions_and_writes_are_other_commands` (fails at 562d0b4a, passes at 8035a661). Reproduced at 562d0b4a: `cat <rel> <(git commit -m x)`, ``cat <rel> `git commit -m x` `` and `cat <rel> > src/app.py` give `(['process-phase'], False)`; `cat <(echo x) <rel>` and `(cd /tmp)>/dev/null⏎cat <rel>` give `([], True)`. main credited or missed the same inputs, so this gap predates the PR, but it contradicts the PR's third claim. |
| F4 | `_shell_script` misreads attached `-o<name>` (sh, zsh) and unwraps `-n` / `-o noexec` dry runs | yes | blocking | fixed | 8035a661 | Regression test: `tests/test_workflow_routing_turns.py::test_pr249_r1_f4_shell_flags_name_options_and_dry_runs` (fails at 562d0b4a, passes at 8035a661). Reproduced at 562d0b4a: `sh -oerrexit -c '…'` gives `([], True)` (missed on main too); `sh -onoclobber a b c '…'`, `bash -n -c '…'` and `bash -o noexec -c '…'` give `(['process-phase'], False)` where main gave no skill. The false credits are regressions from this PR's flag parsing. |
