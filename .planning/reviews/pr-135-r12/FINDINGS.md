# Reproduction at ff25e8a9

Ten setup cases failed before repair. The import and preservation tests exercise repeated application. The two additional probes for ordered siblings and lazy underlines also failed on the initial implementation and were cross-checked with markdown-it-py.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| 1 | Empty item continued across a blank | yes | blocking | fixed | 3c5c9660 | test_pr135_empty_list_preserves_routing_example protects the adopter example. test_pr135_markdown_boundaries covers indented imports and fences after empty markers. |
| 2 | Lazy continuations split paragraphs | yes | blocking | fixed | 3c5c9660 | test_pr135_markdown_boundaries distinguishes multiline spans and active indented imports from sibling items after a list or quote. |
| 3 | Setext underline without paragraph text | yes | blocking | fixed | 3c5c9660 | test_pr135_markdown_boundaries checks standalone equal signs and hyphens, a real underline and a lazy continuation. |
