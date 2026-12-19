# Findings ledger: pr-232-r1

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
| F1 | `check --harness claude` refuses entry when `--trace-root` is the project's own transcript folder: the glob never looks for `<root>/<session>.jsonl`. | yes | hardening | fixed | bf236dc7 | Reproduced at 2f5a4dd6. check no longer searches: it reads the transcript the submit hook recorded. Regression test `test_claude_hook_trace_root_may_be_the_project_transcript_folder`; repro exits 0 at bf236dc7. |
| F2 | The transcript reader fails open: a newer `type: user` row without `promptId`, or a truncated trailing line, leaves the older prompt current and admits a stale open run. | yes | blocking | fixed | bf236dc7 | Reproduced at 2f5a4dd6 (exit 0). The reader now fails closed on a user row without a prompt ID and on a line that does not parse. Regression test `test_claude_check_fails_closed_on_an_unnamed_prompt_or_a_broken_line`; both repros exit 1 at bf236dc7. |
| F3 | The agent running `check` can pass a stale run by supplying a fake `--trace-root` or `DVT_CURRENT_TURN`. | yes | blocking | fixed | bf236dc7 | (a) Fixed: the submit hook records the event's `transcript_path` when it lies under its own trace root, and check reads only that file and no longer accepts `--trace-root`. Regression test `test_claude_check_reads_only_the_transcript_the_hook_recorded`; the fake-root repro exits 2 at bf236dc7. (b) `DVT_CURRENT_TURN` predates this PR and issue 231 keeps it as the trusted launcher's override; still reproduces, out of scope. |
| F4 | `current_turn=""` falls back to the transcript; a truthy invalid `turn_id` shadows `prompt_id`. | no | completeness | rejected | — | (1) By design: an empty `DVT_CURRENT_TURN` is unset, and `milestone_grants` passes `""` when the variable is absent. (2) Not reproduced as stated: a `turn_id` of `"   "` binds that value, not `None`; Claude Code sends no `turn_id`. |
| F5 | Tests miss `--trace-root ~/.claude/projects`, the default root, ambiguous matches and symlinks to outside the root. | yes | completeness | fixed | bf236dc7 | Glob cases removed with the search. Tests added for the project-folder root, a fake root, a transcript outside the hook's root (never recorded) and a recorded transcript replaced by a link to a file outside the root. |
