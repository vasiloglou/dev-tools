# Findings ledger: plan-r3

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
| F1 | Phase 1 did not require evidence for C3 capture paths | yes | blocking | fixed | 985ed24 | C1 and F9 require installed-path witnesses for both assistants, with an explicit downstream block for an unresolved C3 capability. |
| F2 | Fixture rows could hide wrong event attribution or missing flags | yes | blocking | fixed | 985ed24 | Rows now include identities, time, source version, evidence grade and issues. F3 and F4 compare identity-specific results. |
| F3 | A stored-output runner could pass the negative control | yes | blocking | fixed | 985ed24 | F8 mutates input against a fixed independently calculated key. F6 asserts pricing outcomes and F7 verifies the actual pilot output allowlist. |
| F4 | Gate-ready status and required commands did not agree | yes | hardening | fixed | 985ed24 | The phase 1 spec is explicitly a planning draft. The exact commands, sample bounds and witnesses must be pinned before its separate owner gate. The plan now refers to all phase 1 checks. |
| F5 | Historical replay lacked a storage and reviewer access contract | yes | blocking | fixed | 985ed24 | The plan names a private directory outside the checkout, retention through close, the phase 4 replay reader, and fixture versus private replay evidence. |
| F6 | C3 verification omitted required paths and review compatibility | yes | blocking | fixed | 985ed24 | The plan verifies both interactive and reviewer paths, recovery and concurrent worktrees, and protects existing review content and digest semantics. |
| F7 | The plan gate decision did not expressly reopen Q6 | yes | hardening | fixed | 985ed24 | D3 now explicitly names reopening, USD API-equivalent scenarios, and both direct-vendor pricing authorities. |
| F8 | The inventory omitted Claude reviewer coverage | yes | hardening | fixed | 985ed24 | Git metadata confirmed 61 completed and two failed Claude reviewer records. The plan requires both harnesses and both review locations, with no unsupported trace matching claims. |
| F9 | Local configuration, wording, check order and fresh-checkout detail | no | completeness | rejected | — | The local reviewer override was temporary and is gone. The draft now states the fresh-checkout control and clarifies the subtotal wording. |
