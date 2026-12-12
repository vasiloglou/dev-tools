# Findings ledger: pr-133-r2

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
| F1 | Owner waiver treats any path named `NN-TESTLOCK.json` as a test lock, so a product edit can be waived | yes | hardening | open | | Reproduced at accca98: after waves 1 and 2, committing `src/widget/01-TESTLOCK.json` and running `advance --to implemented --override DEC-001` exited 0 with `moved_override`; `src/widget/lib.py` stayed hard. Refutes claim 1, but needs a product file with a lock's name plus an owner DEC. The reviewer's `p1_demo` and source-root cases not reproduced. |
| F2 | An accepted wave 1 can be admitted again under an amended, re-approved plan | yes | blocking | open | | Reproduced at accca98: accept wave 1, amend 01-01, `dedup-init --gap-plan 01-01`, approve, `wave-start 01 1` exited 0. Without the amendment the same start exited 1 `wave already admitted at another base`. Refutes claim 3 ("plans of admitted or accepted waves stay fixed"); the PR's test covers wave 2 only. |
| F3 | A plan amendment can erase `dedup_moved_overrides` from STATE | no | hardening | open | | Not reproduced: my end-to-end setup was refused even without the erasure, so it does not test the claim. Reviewer reports a function-level reproduction. |
| F4 | Amendment check reads admissions only from the committed tree; a failed `ls-tree` or quoted path admits | no | hardening | open | | Not reproduced. |
| F5 | One CRLF plan marks other unstarted plans immutable; a `legacy` contract entry does too | no | hardening | open | | Not reproduced. |
| F6 | Nested or heading-bearing Markdown fences mislead `plan_reuse_fields` | yes | hardening | open | | Partly reproduced at accca98: a `~~~~` fence holding a `~~~` line misparses, and approval refuses the plan (`missing external: line`), so it fails closed. Admission of the example receipt not reproduced end-to-end. |
| F7 | Plans approved before this PR with a fenced `searched:` example block later gap-plan approval | yes | hardening | open | | Reproduced at accca98: 01-01 approved with origin/main's phase_tool.py (require_search on, fenced `searched:` naming a second real receipt); after switching to the head tool, approving gap plan 01-02 refused `dedup: plan ## Reuse: conflicting accepted plan evidence`. An upgrade regression for that input. |
| F8 | Malformed active-phase lock (`[]`, `"files": null`) raises INTERNAL in `check_testlock` | yes | hardening | open | | Reproduced at accca98: `advance` exited 1 with INTERNAL AttributeError / TypeError. `check_testlock` is the active lock's reader, likely predating this PR (not checked on main). |
| F9 | Two re-locks in turn can bring another phase's test (or `tests/unit`) under a foreign lock's fixtures | no | hardening | open | | Not reproduced; reviewer reports function-level reproduction. |
| F10 | Malformed prior relocks history (`[null]`) is carried forward | no | hardening | open | | Not reproduced. |
| F11 | Round-1 F3 persists: receipt provenance by first add of the approval path | no | hardening | open | | Code unchanged at `--diff-filter=A` lookup. |
| F12 | Round-1 F6 persists: `"version": true` equals 1 | yes | hardening | open | | By evaluation, as in round 1; the comparison is unchanged. |
| F13 | Round-1 F7 and F8 persist: lock recognition reads the working tree; phase-id regex unbounded | no | hardening | open | | Code unchanged in `wave_supervisor_locks`. |
