# Findings ledger: pr-190-r4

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
| F1 | Bold headings can hide a finding or reject a complete ledger | yes | blocking | fixed | 7f0b28b3 | On beast-3 both installed check_ledger functions accepted only F1 after a plain first heading and a bold-wrapped second number. A bold section yielded no IDs. Two bold titles after plain numbers failed as ambiguous in declarations, before the alleged double count. The missing row is the blocker. test_plan_triage_numbered_markdown_sections covers missing and complete ledgers for bold headings in both plugins. |
| F2 | Nonstandard second headings go uncounted | yes | hardening | open | | Both helpers accepted only F1 with the deeper heading and all three malformed separators. The published contract counts direct dot-space headings only. A refusal for ambiguous lookalikes would harden that boundary. |
| F3 | Section boundaries and qualifiers can assign spurious findings | yes | blocking | fixed | 7f0b28b3 | Both helpers required F2 after the Setext Checks heading and F1 under Findings (None) on an approval. Closing hashes hid the section or counted an empty heading. The valid Setext section alone blocks a complete ledger. test_plan_triage_numbered_markdown_sections covers Setext boundaries, closing hashes, empty qualifiers and an intervening thematic break. |
| F4 | Malformed labels leak into secondary diagnostics | yes | hardening | open | | Both installed helpers rejected 03 with the intended numbering error and also requested missing F03. No malformed approval succeeded. |
| F5 | Command hint omits status and resume | yes | completeness | open | | Source and both installed SKILL.md headers list only preview and run. The body documents status and resume. No live client UI was exercised. |
