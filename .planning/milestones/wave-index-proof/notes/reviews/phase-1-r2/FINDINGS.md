# Findings ledger: phase-1-r2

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
| F1 | Undeclared files under the index folder can land when there is no catalog | no: refused. `graph.md`, `modules/extra.md` and `verification.json` were each refused in the named fixture, which does have a catalog. With no catalog, `workflow-check` exits 3, `missing_catalog` | blocking | rejected | | The reviewer's packet was cut before `workflow_index`. |
| F2 | Pages of a nested source folder, and a `docs_dir` with a trailing slash, cannot land | nested: yes, `SCOPE` on `modules/tools/sub.md`. Trailing slash: no, the index refuses it as `unsafe_path` before any wave | hardening | fixed | this change | `modules/` now matches nested pages. A nested page no source generates is refused, `stale_output`. |
| F3 | A skipped external page or an extra page can carry any text | no: refused. Extra pages under `external/` and `modules/` were refused. `workflow-check` exits 2, `missing_dependency`, when a page cannot be reproduced, and 3 when it differs | blocking | rejected | | The reviewer's packet was cut before `external_skips`. |
| F4 | The regeneration in a track's check also repairs `COMPONENTS.md` and leaves a cache folder in the checked tree | yes, both. Nothing wrong could land, because the combined check still refused it | hardening | fixed | this change | The catalog keeps the track's bytes, and both commands run with `--no-cache`. |
| F5 | A `workflow-check` that stops without JSON is reported as `invalid JSON` | yes | hardening | fixed | this change | The message now gives the exit code, the commit and the last error line. |
