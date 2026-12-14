# Findings ledger for phase-4-r1

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | A pair changed the identity of the same repair | yes | blocking | fixed | 2d179cbc | Pair and null gave one verified statement instead of two. Duplicate event rows yielded two voted repairs. Test the three-field key and reject repetition. |
| F2 | A project alias hid a repeated wave | yes | blocking | fixed | 2d179cbc | Reusing the first input in place of the tenth gave measured status. Bind repeats to stable evidence, including canonical phase identity. |
| F3 | No live recommendation control | yes | completeness | fixed | 2d179cbc | Local test data tagged as live reached seek_owner_review only when both rules qualified. Add both branches to the tests. There were no live observations. |
| F4 | A comment counted as a working link | yes | hardening | fixed | 2d179cbc | Replacing the skill's actual link with a comment escaped both package controls. Check the link itself. |
| F5 | Multi-line explanations prevented sealing | yes | hardening | fixed | 2d179cbc | A two-line reason failed. Treat explanations separately from the strict matching fields. |
| F6 | Lost calls retained definitive event totals | yes | hardening | fixed | 2d179cbc | Two matching submissions and a failed third left numeric forecast and incremental events. Make incomplete results explicit. |
