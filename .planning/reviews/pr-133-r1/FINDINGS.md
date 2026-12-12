# Findings ledger: pr-133-r1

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
| F1 | Foreign lock's `fixtures` map admits an edit to another phase's acceptance test (`tests/` prefix satisfies `declared_fixture`) | yes | blocking | open | | Reproduced at 1566dc1: variant of `test_supervisor_relock_of_another_phase_after_accepted_waves` edits `p01_scan/test_scan.py` and lists it in the 02 lock's `fixtures`; `advance --to implemented` exited 0. The same edit without the lock entry (`other-phase-test`) exited 1. Contradicts claim 2. |
| F2 | Foreign re-lock may drop a still-present test from `files` | yes | hardening | open | | Reproduced at 1566dc1: 02 lock with `files` emptied, test left in place; `advance` exited 0. `check_testlock` would still flag it later, so the boundary admits a lock the project's own check refuses. |
| F3 | Receipt provenance uses the first commit that added the approval path, not the approval's own bytes | no | hardening | open | | Not reproduced by the reviewer's operator; the reviewer reports an in-memory four-snapshot check. Needs a test that rewrites the approval path. |
| F4 | CRLF gap plan loses its unbound searched receipt at the boundary | yes | hardening | open | | Reproduced at 1566dc1: unbound-receipt route with the 01-02 plan in CRLF; `wave-start` exited 1 `phase branch moved after reviewed integration`, while LF exited 0. Fails closed. |
| F5 | A fenced `searched:` example in `## Reuse` admits an unrelated receipt | yes | hardening | open | | Reproduced at 1566dc1: real `searched:` names the old receipt, a fenced block names the new one; `wave-start` exited 0. Receipt bytes are still bound to the approval commit. |
| F6 | `"version": true` passes the receipt version check | yes | hardening | open | | Reproduced by evaluation: `json.loads('{"version":true}').get("version") == 1` is `True`, the expression at phase_tool.py:3335. An end-to-end variant did not alter the committed receipt, so it is not evidence. |
| F7 | Historical lock recognition depends on the current checkout's phase folders | no | hardening | open | | Not reproduced; `wave_supervisor_locks` calls `pl.phase_dir`, which reads the working tree, as the reviewer says. |
| F8 | Lock-name regex accepts phase ids `norm_phase` rejects (more than four segments) | no | hardening | open | | Not reproduced; by inspection, the regex `\d{2,}(?:\.\d+)*` has no segment limit. |
| F9 | A lock whose JSON is `[]` raises INTERNAL `AttributeError` instead of a wave refusal | yes | hardening | open | | Reproduced at 1566dc1: `advance` exited 1 with `INTERNAL: AttributeError: 'list' object has no attribute 'get'`. Still refused, wrong error. |
