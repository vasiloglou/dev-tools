# Reproduction at e39d5943

The examples reproduced before repair except for the backtick fence inside a quoted nested list. Backticks happened to pair across lines. The equivalent tilde fence exposed the parsing error. All 17 import, boundary and quoted-registration checks exited 0 after repair. The follow-up verification focuses on these inputs and the prior supported workflow regressions.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| 1 | Backticks paired across Markdown blocks | yes | blocking | fixed | 48a5d5f8 | test_pr135_markdown_boundaries preserves existing imports between list items, headings and quoted paragraphs on two consecutive applies. |
| 2 | Container indentation confused examples and actual imports | yes | blocking | fixed | 48a5d5f8 | test_pr135_markdown_boundaries covers indented code after headings, a tab-delimited list and quoted fences inside a numbered list with backticks and tildes. |
| 3 | Double-quoted registration list lost the branch | yes | hardening | fixed | 48a5d5f8 | test_pr135_double_quoted_branches verifies pending writes on a registered branch with double-quoted JSON. |
