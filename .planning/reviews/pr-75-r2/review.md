I reviewed PR #75 at `f7cc0b4` and am requesting changes. The three r1 repairs work for the cases they target. But the re-lock path still blocks a phase on one legal input, and the audit can't run on a product symlink.

All six brief hashes match, so I read the bytes the brief names. Plan mode was on, so I didn't run pytest or create any repository. The only things I ran were in-memory calls and one `git ls-tree` read against this repository.

## 1. Findings

**F1 (hardening, reproduced): a symlink or submodule anywhere in a wave's product changes stops the audit.**
- **Where:** `skills/phase/process-phase/scripts/phase_tool.py:1155` (`dedup_source`), called from `audit_packet` at `:2424`.
- **What's wrong:** `dedup_source` only accepts ordinary files (git modes `100644` and `100755`). `audit_packet` calls it on every changed product path, so a symlink (mode `120000`) or a submodule entry (mode `160000`) raises an error instead of becoming an inventory row.
- **Consequence:** `dedup-audit` exits with "expected ordinary source", and the wave can never be accepted. This is the same kind of failure as r1-F5 (colons). This PR adds such a symlink itself: `skills/phase/process-phase/scripts/review_tool.py`.
- **Reproduce:** I called `dedup_source(repo, "f7cc0b43…", "skills/phase/process-phase/scripts/review_tool.py")`. It raised `ValueError: expected ordinary source: …`. The same call on `docs/phase.html` returned its blob normally.

**F2 (completeness, found by reading): a re-lock that adds a fixture file blocks the phase.**
- **Where:** `phase_tool.py:2747`.
- **What's wrong:** a changed fixture only counts as a supervisor change if it was already in the previous lock (`f in left`) and sits under the literal folder `tests`.
- **Legal input:**
  1. Lock with `--fixture tests/fixtures/data`, as `specify.md:80` shows.
  2. An approved DEC adds `tests/fixtures/data/orders_v2.json`.
  3. Re-lock with the same `--fixture` and commit on the phase branch, as `implement.md:243` instructs.
- **Consequence:** `orders_v2.json` is not counted as a supervisor change, so `wave_unchanged` returns false. Then:
  - `wave-start --restart` refuses with "cannot restart across unreviewed phase changes".
  - The next wave refuses with "broken wave admission sequence".
  - `advance --to implemented` refuses with "phase branch moved after reviewed integration".
- **Also:** a fixture declared outside `tests/` can never be re-locked, even though `fixture_files` accepts any path. The hard-coded `"tests"` also ignores the configurable `acceptance_dir` setting.

**F3 (minor, reproduced): the new drive-letter check rejects a legal path.**
- **Where:** `dedup_path`, `phase_tool.py:1009`.
- **Input:** `dedup_path("x:/y.py")`, a top-level folder named `x:`, which is legal on POSIX.
- **Result:** "invalid repository path". It should be accepted, the same way `docs/a:b.md` now is.

**F4 (hardening, found by reading): a commit after an interrupted acceptance leaves no way forward through the tool. This is a limit on C2.**
- **Where:** `phase_tool.py:2952-2954` and `:2914-2920`.
- **Input:** acceptance moves the phase ref to the candidate, then crashes before `accepted.json` is written. The supervisor then commits the approved re-lock on the phase branch (this commit now allows that) before retrying.
- **Consequence:**
  - `wave-accept` refuses with "phase branch moved before acceptance", because head is no longer the candidate.
  - `--restart` skips the "already installed" check, because `integrations/<head>.json` doesn't exist.
  - It then fails `wave_unchanged`, because the range includes the reviewed product diff.
  - The only way out is resetting the ref by hand.

**Style (no breaking input):**
- The "see the phase sync example" hint at `:2413` is stale, since the example no longer has a line for the helper.
- The DECISIONS check refuses any edit to an existing row, for example filling in DEC-001's "Approved by" in the same commit. That's strict, but probably intended.

## 2. Checked and found true
- **r1-F1 re-lock path:**
  - Restart works after a DEC row plus a re-lock.
  - A new wave can start after one.
  - An unrecorded test edit is still refused.
  - Product paths can't be passed off as test or fixture paths.
  - The re-lock history must only grow and cite DECs in the register.
- **r1-F4 helper delivery:**
  - `sync.desired_files` follows the symlink (`rglob` plus `is_file`), so a directory-only `[[sync]]` gets the helper's real bytes.
  - The `dvt-phase` plugin copy is a regular file, byte-identical to the milestone helper.
  - The helper names no other units, so removing the `declined` line from the example adds no unit reports.
- **r1-F5:** `docs/a:b.md`, `a:b/c.md` and `:top.md` are accepted. The audit's git calls use `:(literal)` pathspecs.
- **C1:** true as worded and documented. New modules get a `<module>` row, added or same-name extra definitions are counted, and non-Python product files get a `<file>` row. Changes inside an existing function body or as assignments can leave the inventory empty, and `docs/phase.html` now says so.
- **C2:** true only while the phase branch is exactly at the installed candidate (see F4).
- **Matchers tried:**

  | Matcher | Inputs | Result |
  |---|---|---|
  | Test-folder regex `^pNN_(?!\d+_)` | `p01_scan`, `p01_2fa`, `p01_1_x`, `p01_10_x`, `p01_` | Agrees with `acceptance_files` on all five |
  | `DEC_ROW` | Template table format | Correct |
  | `dedup_path` | The five paths above | Only `x:/y.py` wrongly refused (F3) |

- **Previous dispositions:** I agree with rejecting r1-F3 and the two style items, given the approved independent-reviewer mechanism and that the prerequisite is now documented. Closing r1-F2 with documentation fits owner ruling 4.

## 3. Not checked
- I didn't run pytest, the full suite or any git fixture: the brief and plan mode forbid writes. F2 and F4 come from reading the code paths, not from running them.
- I didn't do a live reviewer CLI run, and didn't read the PR description on GitHub.

I put the same summary in the plan file. The plan-mode exit tool isn't available here, and nothing was posted to the pull request.

VERDICT: CHANGES_REQUESTED
