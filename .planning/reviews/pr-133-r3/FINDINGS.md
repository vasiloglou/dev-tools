# Findings ledger: pr-133-r3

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
| F1 | Renumbering an admitted plan to another wave bypasses the wave-start guard | yes | blocking | fixed | e604cf4 | Regression: `test_unadmitted_plan_can_be_amended_and_reapproved[accepted-renumber]` (faa4a0b), red before the fix. Reproduced at f4daa76: accept wave 1 (01-01), change 01-01 to `wave: 2`, gaps_found, `dedup-init --gap-plan 01-01`, approve, `wave-start 01 2` exited 0 admitting 01-01 again with a new digest. Renumbered to wave 3: refused (`missing wave admitted evidence`). The r2 F2 guard searches only the requested wave's folder. Refutes "plans of admitted or accepted waves stay fixed". |
| F2 | A product file named like a test lock qualifies for the owner waiver | yes | hardening | open | | Same as r2 F1, reproduced end-to-end at accca98; code unchanged at f4daa76. Repaired as r2 F1 in 0a1a048 by the other session; not re-checked in this round. |
| F3 | A planning-note symlink lets a product append through `wave_planning_appends` | yes | hardening | open | | By reading at f4daa76: `rel()` resolves symlinks, so `01-INVENTORY.md` → `src/widget/lib.py` yields the product path, which then passes the byte-prefix check. Needs a committed symlink in the phase folder. Not run end-to-end. |
| F4 | A valid amendment can erase another phase's `dedup_moved_overrides` | no | hardening | open | | Same as r2 F3; not reproduced end-to-end. |
| F5 | Admission discovery misses uncommitted, quoted or deleted `admitted.json` | no | hardening | open | | Extends r2 F4. Not reproduced; the deleted-`admitted.json` re-admit case touches the r2 F2 guard (it keys on `admitted.json` only). |
| F6 | One CRLF or legacy plan freezes other unstarted waves | no | hardening | open | | Same as r2 F5; not reproduced. Fails closed. |
| F7 | Two re-locks in turn admit another phase's acceptance test or `tests/unit` | no | hardening | open | | Same as r2 F9; not reproduced. |
| F8 | A re-lock can drop a still-present locked fixture | yes | completeness | open | | By reading at f4daa76: the retention check iterates `prior["files"]` only; `fixtures` entries may be dropped. Claim 6 names files; fixtures lose hash coverage. |
| F9 | Malformed active lock raises INTERNAL; `relocks: [null]` history is carried | yes | hardening | open | | Same as r2 F8 (reproduced) and r2 F10. r2 F8 was repaired in 0a1a048 by the other session; not re-checked in this round. |
| F10 | `DEC_ROW` can join a lone `\|` line with the next line | yes | hardening | open | | By evaluation at f4daa76: `DEC_ROW.findall("\|\nDEC-001 \| incomplete \|\n")` returns `['DEC-001']`; `\s*` crosses the newline. The regex predates the PR (on 365052c); the re-lock use is new. |
| F11 | Nested or heading-bearing fences and `-   ` bullets mislead `plan_reuse_fields` | no | hardening | open | | Same as r2 F6 (partly reproduced, failed closed); r2 F6 was repaired in 0a1a048 by the other session; not re-checked in this round. |
| F12 | A completed plan whose only `searched:` was fenced fails legacy replay | no | hardening | open | | Not reproduced at f4daa76: approved 01-01 with the legacy reader and only a fenced `searched:`, ran wave 1 through `implemented` and `gaps_found`, then approved gap plan 01-02 with the current tool: exited 0. The reviewer's function-level path through the completed-plan branch was not reached by this route. |
| F13 | Unbound receipts: provenance by first add; `"version": true` | yes | hardening | open | | Same as r2 F11/F12 (r1 F3/F6); code unchanged. |
| F14 | Historical lock recognition reads the checkout; phase-id regex unbounded | no | hardening | open | | Same as r2 F13 (r1 F7/F8); code unchanged. |
