# Findings ledger: phase-2-r1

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
| F1 | Comprehension gap yields false clear | yes | blocking | fixed | Pinned tree ff15ead | Retain reached unresolved call reasons. Reproduced comprehension control. |
| F2 | Local publish helper loses ownership evidence | yes | blocking | fixed | Pinned tree ff15ead | Emit unresolved for transfer to a local helper with unmodeled ownership. |
| F3 | Rename and Path publisher silently clear | yes | blocking | fixed | Pinned tree ff15ead | Model os.rename and expose unknown receiver publishing as unresolved. |
| F4 | Annotated alias is dropped | yes | blocking | fixed | Pinned tree ff15ead | Follow AnnAssign and exercise it on an alias used in rename. |
| F5 | Outer except can appear to clean swallowed failure | yes | blocking | fixed | Pinned tree ff15ead | A swallowed inner exception cannot reach an outer handler. Test retained. |
| F6 | Qualified or imported decoder exception misses the handler | yes | hardening | fixed | Pinned tree ff15ead | Exercise both stdlib export paths. |
| F7 | First holdback missed one case, and builtin calls create noise | yes | hardening | fixed | Pinned tree ff15ead | Keep the 3/4 first holdback as observed. Generalize known exception construction and print and grade fresh independently supplied variants against the prior checker pin and repaired tree. |
| F8 | New behaviours need bound results and tests | yes | hardening | fixed | Pinned tree ff15ead | Retain both independent partitions and seven reproducing tests. |
