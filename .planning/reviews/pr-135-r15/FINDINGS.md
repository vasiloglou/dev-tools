# Reproduction at f961d26c

Direct probes ran on git show versions of setup.py and prompt.py. Synthetic Claude Code 2.1.322 fixture requests went to loopback only. The native reader skipped the attached punctuation and inline link examples, the multiline and escaped reference examples, and the indented import after a list and HTML comment. It loaded the standalone import in the adjacent comment example. This is offline parsing evidence only.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| 1 | Unclosed inline opener | yes | blocking | fixed | b1becb97 | test_pr135_markdown_boundaries checks that both unclosed examples still skip the code span. |
| 2 | Block comment tail | yes | blocking | fixed | b1becb97 | Keep the tail inline. The adjacent comment case follows native behavior. A later standalone unmatched fence still triggers the existing unclosed fence conflict. |
| 3 | Multiline definitions | yes | blocking | fixed | b1becb97 | Cover a split label, escaped quotes and a multiline title. |
| 4 | List exit at an HTML comment | yes | blocking | fixed | b1becb97 | A comment at column zero terminates the list before indented code. |
| 5 | Quoted gate and branch values | yes | blocking | fixed | b1becb97 | test_b5_milestone_revision_and_scope and test_pr135_quoted_frontmatter cover list hashes, escaped apostrophes and missing separation before comments. |
| 6 | Punctuation and links | yes | hardening | fixed | b1becb97 | Test attached comma, colon, question mark, parentheses and inline link targets against native observations. |
