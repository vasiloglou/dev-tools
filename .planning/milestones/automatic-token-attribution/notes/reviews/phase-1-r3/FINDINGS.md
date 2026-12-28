# Findings ledger: phase-1-r3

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
| F1 | Checked and labelled items inherited topic credit | yes | blocking | fixed | 1ac627064a3dc39f59d67ebebcf648bea551c66a | Both e8b34ba4 and 17d6d501 credited reader for a checked item, a lettered item and a bracketed number. Replace the first-word assumption with explicit command recognition. The planning gate covers marked commands after decoration and ordinary bare mentions as a control. |
| F2 | Malformed separators leaked credit | yes | blocking | fixed | 1ac627064a3dc39f59d67ebebcf648bea551c66a | Both plugins at e8b34ba4 refused all five inputs. At 17d6d501 a colon after a command discarded its name and a missing namespace colon admitted prose. Retain the token identity across these separators. Check the planning gate and ordinary colon controls. |
| F3 | A leading bare workflow name is ambiguous in a sentence | yes | completeness | fixed | 1ac627064a3dc39f59d67ebebcf648bea551c66a | Both revisions reserved phase-tests and review-pr in the initial command position. Keep the conservative §6.2 rule against extra arguments. Document it now because the same change specifies when the new guard applies. Ordinary noun phrases and prose that merely discusses an unmarked command remain branch candidates. |
| F4 | Dropping a model requirement caused KeyError | yes | hardening | fixed | 1ac627064a3dc39f59d67ebebcf648bea551c66a | Dropping request in a disposable table caused a hook error on both providers. Preserve project credit and exercise the negative control under model. |
