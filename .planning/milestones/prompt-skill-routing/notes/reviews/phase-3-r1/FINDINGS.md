# Findings ledger: phase-3-r1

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
| F1a | A Claude /name prompt is credited under plugin delivery, where Claude Code may need /plugin:name | yes, then refuted live | completeness | rejected | -- | Live claude -p run with the dvt plugins installed: a bare /components prompt expanded to /dvtp:components and loaded the plugin skill (command-name in the transcript). The bare name is a real load. |
| F1b | Stacked skills (/a /b ...) credit only the first | yes (reviewer's in-memory probe, read) | completeness | deferred | -- | Close question sweep, then #246; the UserPromptExpansion hook event would give the typed fact. |
| F1c | claude --disable-slash-commands still credits a /name prompt | no (not run) | hardening | deferred | -- | Named in the phase 3 record's boundary; a UserPromptExpansion observer would close it. Target: #246. |
| F1d | Mixed delivery: a Codex-only skill is credited on a Claude /name prompt | yes (read: skills.json is the union) | hardening | deferred | -- | Close question sweep, then #246: per-harness skill lists. |
| F2 | The directive names the interpreter unquoted, so a path with spaces splits in bash and sh | yes (reviewer's beast-3 run; test red on e358657a) | hardening | fixed | phase 3 review-fix commit | test_directive_requires_every_turn_and_uses_dvt_python now pins the quoted form; 2 failed on e358657a, 2 passed after. |
| F3 | SKILL.md does not describe the new behaviour | yes (read) | completeness | fixed | phase 3 review-fix commit | SKILL.md now says a Claude /skill prompt counts as use, every turn declares, and Codex needs approval for declare. |
