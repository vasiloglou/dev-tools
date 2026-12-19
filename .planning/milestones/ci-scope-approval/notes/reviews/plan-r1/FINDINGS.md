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
| F1 | No Q1 option for O3 is viable as written: the proposed skip contradicts §0 (each commit judged at itself; fail closed), several digests contradicts O1, §2, §7 and Q2, and changing `scope.json` only in the last commit leaves earlier commits failing. | yes | blocking | open | — | Read against plan bfe07363 L22–23, L30, L32, L39, L73, L85–86: the contradictions are in the text. Needs the owner's ruling on O3 and a plan amendment. | agy | add | O3 | — | — | none |
| F2 | The close dispatch `gh workflow run gates.yml -f pr_number=…` loads the default branch's workflow, so it cannot show the new variable wiring before merge. | yes | blocking | open | — | `gh workflow run` without `--ref` uses the default branch (the #232 manual run used `--ref`). Worse than reported: `gates.yml` L122–128 runs the merge base's `check.py` whenever `.devtools/reachability.json` exists, which it does on main, so a pre-merge run also uses the old `check.py`. The CI proof can only follow the merge; the plan must say so and close on a post-merge run or a local equivalent. | agy | add | O4 | — | — | none |
| F3 | The staged signal from `check.py --staged` to the index reader is unspecified, and its non-staged refusals are untested. | yes | hardening | open | — | Plan L40 names no interface. `components_index.py` already has `changed --staged` / `search --staged` (L3838, L3850); the amendment should use that explicit flag only, never a checkout marker or an inherited environment value, and add tests that `--range` and direct runs still require `HEAD:`. | agy | add | O2 | — | — | none |
| F4 | Environment approval edge cases are unspecified: an unset GitHub variable arrives as `""`; identical local and environment values; the staged hook with the variable set. | yes | completeness | open | — | `${{ vars.X }}` renders an empty string for a missing variable. Amendment: empty means absent; identical values are one approval; the staged hook reads only the clone's configuration. | agy | add | O1 | — | The phase spec cannot fix CI and local behaviour without it. | none |
| F5 | One repository-wide digest breaks `main` and every other open pull request while a release pull request is under review with the variable at the new digest. | yes | blocking | open | — | Follows from L41 and L87 with a single value. Bears on the same choice as F1. | agy | add | O3 | — | — | none |
| F6 | `dvt-mvp` names only O1, omits O3, the dual-source conflict and the `tests/test_tools.py` refusals; Q2 is unruled while the name is used in L9, L30 and L39. | yes | completeness | open | — | Read against L9, L11, L86. Amend the mvp `expected` and requirement after the O3 ruling; Q2 ruling fixes the name. | agy | add | O1 | — | The mvp line is the milestone's first proof and is bound at the plan gate. | none |
