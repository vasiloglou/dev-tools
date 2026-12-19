# Findings ledger: plan-r1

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

Keep every Seat and Id. Classify before repair. Use add, simplify, cut, defer or reject.
For add cite an Obligation. Name the Target for defer. Explain Why now for immediate completeness.
Prior repair is none or the previous fixed row, e.g. plan-r1/claude/F1.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes | Seat | Action | Obligation | Target | Why now | Prior repair |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| F1 | `continued` and `read-only` verdicts rest on the declaration alone; `clarify` and `none` have no verdict; no precedence between verdicts | yes | blocking | fixed | fdbd5b78 | §2 lists read-only and continued as verdicts with no observation behind them | agy | add | O1 |  |  | none |
| F2 | The first result feeds no `route.py declare`, so a §2 report would give `unrouted`, not `routed` | yes | blocking | fixed | fdbd5b78 | dvt-mvp and the opening paragraph omit the declaration | agy | simplify | O1 |  |  | none |
| F3 | `no-delivery` per turn cannot be seen when no hook fires at all or on pre-upgrade installs | yes | blocking | fixed | fdbd5b78 | Only a partial delivery leaves a journal row; total silence leaves none | agy | simplify | O3 |  |  | none |
| F4 | `declare --turn N` cannot bind to one session's receipt in a shared journal; an aborted turn leaves a stale open receipt | yes | blocking | fixed | fdbd5b78 | Every session has turn 1; declare has no hook stdin | agy | add | O1 |  |  | none |
| F5 | `declare` cannot check an explicit request without any request token in the receipt; O6 drops conversation context and owner gates; no explicit-request live scenario | yes | hardening | fixed | fdbd5b78 | Receipt schema holds no request token | agy | add | O6 |  |  | none |
| F6 | The 8-byte prompt scan fails on prompts that name a skill; Skill tool input is not limited to installed names | yes | hardening | fixed | fdbd5b78 | `handle-issue` is 12 bytes and appears in both | agy | simplify | O2 |  |  | none |
| F7 | Nothing observes a non-read tool call before the declaration, so `before task work` and the close question cannot be judged | yes | blocking | fixed | fdbd5b78 | Partly rejected: the write guard already covers Claude Write and Edit at the base (prompt.py TOOLS); the C1 residual is installed live proof, not a missing guard | agy | add | O7 |  |  | none |
| F8 | 42 live turns undercounts multi-turn scenarios | yes | completeness | fixed | fdbd5b78 | Continuation, approval, topic change and follow-up need two turns or more | agy | simplify | O8 |  | The owner rules on spend from this number at the plan gate | none |
| F9 | The O1 checkpoint needs O2 and O3; no check refutes claim 4 (routing writes no ruling) | yes | hardening | fixed | fdbd5b78 | dvt-mvp expected names no-delivery and the byte scan; §9 has no gate-state check | agy | add | O7 |  |  | none |
