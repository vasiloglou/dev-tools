# Reproduction at 2c7d8401

The reviewer verified the six prior repairs. Direct probes confirmed that both 01. and 000000001) lost an active import while 0000000001. correctly remained paragraph text.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| 1 | Zero-padded start value one | yes | hardening | fixed | bc554669 | test_pr135_markdown_boundaries checks both delimiters and the nine-digit limit. |
| 2a | Inline span around routing delimiter | no | completeness | rejected | — | markdown-it-py parses the standalone comment as an HTML block that ends the paragraph. An unmatched delimiter correctly stops setup. |
| 2b | Imports in HTML comments | yes | hardening | open | — | The scanner counts the token. Whether Claude reads imports inside comments needs native verification before changing this behavior. |
