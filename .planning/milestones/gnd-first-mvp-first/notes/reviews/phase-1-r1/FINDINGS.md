# Findings ledger: phase-1-r1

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
| F1 | The review ended inside the checkpoint, before product code. | yes | blocking | fixed | d8dfc7a1 | The released helper rebuilt an 11,308,804-byte message. Subtracting the reported missing suffix leaves 191,582 bytes, within the checkpoint. The first devtools diff starts at byte 369,704. No claim of independent product review is supported. Retain this round separately. |

The owner authorized one replacement via compact explicit files. The authored patch matches the Git diff and applies in reverse at a6a26792. All 30 installed digests matched. The helper packed 162,455 bytes, with the final marker at byte 162,434. Gemini returned that marker and evaluated the changed implementation. The incomplete first round earns no product credit.
