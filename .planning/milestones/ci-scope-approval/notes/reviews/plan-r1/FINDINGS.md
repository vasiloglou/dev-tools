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
| F1 | No Q1 option for O3 is viable as written: the proposed skip contradicts §0 (each commit judged at itself; fail closed), several digests contradicts O1, §2, §7 and Q2, and changing `scope.json` only in the last commit leaves earlier commits failing. | yes | blocking | fixed | e5b505d0 | Owner ruled several approved digests (§1 O3, §2): every commit is judged at itself against the list; §0 and §7 amended to match. | agy | add | O3 | — | — | none |
| F2 | The close dispatch `gh workflow run gates.yml -f pr_number=…` loads the default branch's workflow, so it cannot show the new variable wiring before merge. | yes | blocking | fixed | e5b505d0 | §6 and dvt-close: a pre-merge hosted run uses main's gates.yml and the merge base's check.py; close uses a fresh-clone run of the job's steps (fresh_clone_ci_job); the first hosted run after merge is a named residual. | agy | add | O4 | — | — | none |
| F3 | The staged signal from `check.py --staged` to the index reader is unspecified, and its non-staged refusals are untested. | yes | hardening | fixed | e5b505d0 | §2 and §6: only the reader's explicit --staged argument; tests that --range and direct runs with a staged-only scope.json refuse (§9). | agy | add | O2 | — | — | none |
| F4 | Environment approval edge cases are unspecified: an unset GitHub variable arrives as `""`; identical local and environment values; the staged hook with the variable set. | yes | completeness | fixed | e5b505d0 | §2: an empty variable is absent; identical clone and environment values are one approval, differing ones conflict; the staged hook ignores the variable. | agy | add | O1 | — | The phase spec cannot fix CI and local behaviour without it. | none |
| F5 | One repository-wide digest breaks `main` and every other open pull request while a release pull request is under review with the variable at the new digest. | yes | blocking | fixed | e5b505d0 | §2 release steps: add the new digest before dispatch, prune the old after merge, so main and other pull requests keep passing. | agy | add | O3 | — | — | none |
| F6 | `dvt-mvp` names only O1, omits O3, the dual-source conflict and the `tests/test_tools.py` refusals; Q2 is unruled while the name is used in L9, L30 and L39. | yes | completeness | fixed | e5b505d0 | dvt-mvp now selects O3, a two-commit release range, every refusal and both test files; Q2 ruled (§10). | agy | add | O1 | — | The mvp line is the milestone's first proof and is bound at the plan gate. | none |
