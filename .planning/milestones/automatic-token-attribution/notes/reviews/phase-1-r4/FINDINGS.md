# Findings ledger: phase-1-r4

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
| F1 | A trailing emphasis marker hid a command and selected reader | yes | blocking | fixed | f70bf3cd9a866da341bca762522ce7f39512a37d | Both exports routed all four inputs to reader. The first two were residuals. Triple delimiters regressed since 17d6d501. Replace the short paired opener logic with edge stripping. Check r4-F1 and the installed skill matrix. |
| F2 | Prose mentioning a namespace and skill lost branch attribution | yes | hardening | fixed | f70bf3cd9a866da341bca762522ce7f39512a37d | Both exports used to credit reader for Fix the dvtm review-pr skill wording. Restrict unmarked whitespace qualification to leading requests. Check r4-F2 with explicit marker controls. |
| F3 | A second home path turned the first into a command | yes | hardening | fixed | f70bf3cd9a866da341bca762522ce7f39512a37d | Both exports used to credit reader for diff ~/review-pr ~/backup. Replace the global last delimiter heuristic with a bounded lexical check. Compare nearby home paths and a formatted request in r4-F3. |
| F4 | The packaged guidance check omitted the command boundary | yes | completeness | fixed | f70bf3cd9a866da341bca762522ce7f39512a37d | The old test checked mode and role alone. Extend test_automatic_attribution_guidance now because the parser and corresponding boundary wording changed together. |
