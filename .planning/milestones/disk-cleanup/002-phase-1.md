---
milestone: disk-cleanup
station: "phase-1"
skill: process-phase (dvt-milestone 0.1.33)
scope: phase-1
date: 2026-12-04
gates:
  - id: G1
    command: "uv run --no-project --with pytest python -m pytest tests/test_disk_cleanup.py -q"
    exit: 0
    output: "79 passed in 30.34s"
    note: "on ebe8623's bytes"
  - id: G2
    command: "uv run --no-project --with pytest python -m pytest tests/test_plugins.py tests/test_sync.py -q"
    exit: 0
    output: "173 passed in 111.92s (0:01:51)"
    note: "run together with tests/test_own_index.py, on the repaired bytes before cleanup.scan's entry named the new functions"
  - id: G3
    command: "uv run --no-project --with pytest python -m pytest tests/test_from_gsd.py tests/test_tools.py tests/test_review_tool.py tests/test_release_plugins.py tests/test_own_index.py -q"
    exit: 0
    output: "374 passed, 4 skipped in 771.76s (0:12:51)"
    note: "on c2aa3cc's bytes. The repairs after it change none of G3's inputs but the index, and tests/test_own_index.py was run again on the final bytes: 10 passed in 9.00s, exit 0"
  - id: G4
    command: "python3 devtools/build_plugins.py --check"
    exit: 0
  - id: G5
    command: "python3 plugins/dvt-milestone/skills/components/scripts/components_index.py --check --strict"
    exit: 0
  - id: G5
    command: "python3 plugins/dvt-milestone/skills/components/scripts/components_index.py changed --base 2832b2e --strict"
    exit: 0
    output: "changed against 2832b2e (2832b2e): 31 file(s) differ; 0 to fix, 0 warning(s), 0 to reread"
  - id: G8
    command: "time python3 skills/disk-cleanup/scripts/disk_cleanup.py scan --json \"$SCRATCH/scan2.json\""
    exit: 0
    output: "real 3m53.819s"
    note: "by hand, on the owner's machine, with the repaired script; totals below"
slow_cadence:
  command: "uv run --no-project --with pytest python -m pytest tests -q"
  trigger: "milestone close (G10), with the rules_check.py example gates (G11)"
  reason: ".devtools/project.md: the full suite runs once, at the close"
evidence:
  - path: skills/disk-cleanup/scripts/disk_cleanup.py
    sha256: ba9cb1f00a461264efa39541a95d81a5ebf977218c2e7506e2bdac680f0d581f
  - path: skills/disk-cleanup/SKILL.md
    sha256: a63c182468f326d0e41d33726624834cc2f66635e34299df42405bf02384a392
  - path: tests/test_disk_cleanup.py
    sha256: a0c832fb55e079a8cb96cb217f1ec330b77320813add3e509c2f035d385e66ef
  - path: .planning/milestones/disk-cleanup/notes/phase-1-spec.md
    sha256: d11e4b145be99e4592b14a30d5382845dba757aa7ebfb7b77d88b408cbabfe8e
  - path: .planning/milestones/disk-cleanup/notes/reviews/phase-1-r1/BRIEF.md
    sha256: 5914700bdef790e7fa39d27a84e8baadc4a698170d37ada3fc71fd82a19098c2
  - path: .planning/milestones/disk-cleanup/notes/reviews/phase-1-r1/review.md
    sha256: 1e5d14475733faad372c84d6550aef882cf16533d0cad7bde4db60bebe2d5411
  - path: .planning/milestones/disk-cleanup/notes/reviews/phase-1-r1/run.json
    sha256: 6bdced37904afcbbf89748310abd34226a6feea27c18071cde03ebf24a89c21a
  - path: .planning/milestones/disk-cleanup/notes/reviews/phase-1-r1/FINDINGS.md
    sha256: 5832b9d4524bdd7c574716e709c9db0fdafd4677e2ad29623b255388fe3e0475
---

# Claim

Phase 1's selected gates exited 0 on the phase's head. `disk_cleanup.py scan` reports
git worktrees, scratch entries, session history and caches, each in the tier of the
spec's tables with its evidence, writes the version 1 JSON report, changes nothing on the
fixture machine, and exits 2 on a settings file it cannot use. Both plugins (0.1.34) and
both example configs deliver the skill, and its text says it removes nothing yet.

## What shipped

Base `2832b2e`. Four commits: `88f3516` (the tests, red, with the approved spec),
`dffe4d2` (the scan), `c2aa3cc` (delivery), `ebe8623` (the review round's repairs).

- **`skills/disk-cleanup/scripts/disk_cleanup.py`** (1,156 lines; the spec estimated
  about 560, then 620). One command, `scan`, with `--kinds`, `--repos` and `--json`.
  Worktree rows W1 to W10, scratch S1 to S9, history per agent and place, caches X1 to
  X3, as spec 6.4 to 6.7 and the amendments of its implementation findings I6, I12 and
  I13. Every git command it starts, and every one the hand-off script starts under it,
  runs with no optional lock and the file-system monitor off (I1).
- **`tests/test_disk_cleanup.py`**: T1 to T57 except T41 (in `tests/test_sync.py`), and
  14 regression tests of round `phase-1-r1`. Repairs to the red tests are I2 to I5; T9's
  third case changed by the owner's ruling (I12).
- **`skills/disk-cleanup/SKILL.md`** (121 lines) and `agents/openai.yaml`. The text says
  before the first command that the script removes nothing, states the K4 and K14
  boundaries, and names a command only for a `safe` worktree row and for uv and pip rows
  (P1-D3).
- **`devtools/build_plugins.py`**: the skill in both plugins, the rewrite and both
  descriptions. **Plugins** raised from 0.1.33 to 0.1.34 and rebuilt.
- **Both example configs**: a `[[sync]]` entry and the settings table of the five
  defaults, each key commented (I10).
- **`README.md`, `docs/contribute.html`, `docs/adopt.html`**: the sentence and a row; a
  row; the two comment lines (spec 6.10). No capture changed.
- **`.devtools/components/`**: area "Cleaning up after agents", component `cleanup.scan`
  with its search decision; `plugins.build` and `subsystem.release` reread (I9).

## Gate output (verbatim)

    $ uv run --no-project --with pytest python -m pytest tests/test_disk_cleanup.py -q
    79 passed in 30.34s
    $ uv run --no-project --with pytest python -m pytest tests/test_plugins.py tests/test_sync.py tests/test_own_index.py -q
    173 passed in 111.92s (0:01:51)
    $ uv run --no-project --with pytest python -m pytest tests/test_from_gsd.py tests/test_tools.py tests/test_review_tool.py tests/test_release_plugins.py tests/test_own_index.py -q
    374 passed, 4 skipped in 771.76s (0:12:51)
    $ uv run --no-project --with pytest python -m pytest tests/test_own_index.py -q
    10 passed in 9.00s
    $ python3 devtools/build_plugins.py --check
    (no output; exit 0)
    $ python3 plugins/dvt-milestone/skills/components/scripts/components_index.py --check --strict
    (no output; exit 0)
    $ python3 plugins/dvt-milestone/skills/components/scripts/components_index.py changed --base 2832b2e --strict
    search rules: no new findings
    changed against 2832b2e (2832b2e): 31 file(s) differ; 0 to fix, 0 warning(s), 0 to reread

G6 (`check.py --range origin/main..HEAD`) and G9 (`coders_tool.py check --base
2832b2e`) run after this record's commit, the phase's last; their output is in the
report to the owner and is not part of this record. G7, the commit hook, ran at each of
the four commits and exited 0; at the first try of `ebe8623` it exited 1 because
`cleanup.scan` did not name `bare_shape` and `split_index`, and the entry was repaired
before the commit was made.

## The scan on the owner's machine (G8)

Run twice, read-only, from the repository root; no path is pasted. The first run was
with `c2aa3cc`'s script, the second with the repaired script. Both exited 0, with
liveness from `lsof`, 882 rows and every id unique; the second's totals:

| Tier | Kind | Rows | Size |
|---|---|---|---|
| safe | cache | 2 | 0.41 GB |
| safe | scratch | 1 | 0.00 GB |
| review | scratch | 825 | 68.27 GB |
| review | history | 4 | 14.34 GB |
| review | cache | 16 | 10.35 GB |
| review | worktree | 19 | 9.41 GB |
| keep | scratch | 7 | 8.04 GB |
| keep | cache | 5 | 1.11 GB |
| keep | worktree | 3 | 1.03 GB |

- Time: 4m40.4s for the first run, 3m53.8s for the second.
- The scratch rows of the temp folder sum to 76.31 GB; `du -sk /private/tmp`, run once
  after the first scan (1m57.1s, exit 0), gave 75.76 GB, 0.7% less. The difference was
  not traced: the scan counts a hard-linked file once per entry rather than once for the
  folder, and the folder changed between the two commands.
- The two reports hold the same paths; their byte totals differ by 7 MB.
- On this machine, `lsof -a -d cwd -Fn` printed 526 file records, each with a name and
  none written escaped, so the stricter reading of F3 leaves liveness known here.

## Review

Phase review round 1 (`notes/reviews/phase-1-r1`), the review helper with
`--subject phase --base 2832b2e` and the spec and the plan as context; reviewer Codex,
read-only, effort `high`; brief SHA-256
`5914700bdef790e7fa39d27a84e8baadc4a698170d37ada3fc71fd82a19098c2`, 27 files, all
hashes confirmed by the reviewer. `VERDICT: CHANGES_REQUESTED`, 14 findings. All 14 were
reproduced before they were believed (a throwaway repository for F1, F9 and F12; a
regression test red on `c2aa3cc` for every one), classed 3 blocking (F1, F4, F14) and
11 hardening, none completeness, and all fixed at `ebe8623`. Each hardening finding
hardens this phase's own script, which is why it was fixed in-phase. One reviewer is one
reviewer.

- F1 changed an answer the owner had approved (T9's third case). It went back to the
  owner, who ruled "review + blocked" on 2026-12-04 (spec I12).
- F12's test fails on `c2aa3cc` at its first assertion, so its second (a relative
  registration) is not shown red on its own; the reproduction in the ledger is.
- `review.md` was passed through `review_tool.py sanitize`, which replaced 4 absolute
  paths; `run.json` holds the digest of the original,
  `196d85592885016f03ebc6b2b3a0550b5483a0663ee0335b07df7bfe172eec48`. `review.log` is kept
  out of history.
- The reviewer's claim C10 is not a finding: the brief's last claim was stronger than
  D6, which accepts that an old file in an agent's own scratch folder can be `safe`.

`review_tool.py status`, after the ledger named `ebe8623`, reported no problem in the
ledger and these files `unreviewed`, since each changed after the round read it:
`skills/disk-cleanup/scripts/disk_cleanup.py`, `skills/disk-cleanup/SKILL.md`,
`tests/test_disk_cleanup.py`, the spec, `COMPONENTS.md` and `modules/skills.md`, and the
plugin copies. The repairs carry no review opinion. Phase 2's review brief should take
its base at `c2aa3cc`, the commit this round read, so that its reviewer reads them with
phase 2's diff.

## Refactoring review

None needed, argued from what the phase touched. The phase added one module and changed
the build's lists. Three candidates were looked at and left:

- `load_settings`, `settings_error`, `plugin_root` and `checkout_root` are now in four
  scripts. A synced script arrives alone and imports nothing (the reuse table's
  **adapt**), so the copies are the design, not debt.
- `handoff.py` runs git without turning the file-system monitor off (I1). Under the scan
  it gets the scan's environment, so the scan stays read-only; on its own the hand-off
  script does not promise to write nothing. No change is owed by this phase.
- `handoff._rebuilt` judges a path by its name (plan r1 F1). The scan reads it as a hint
  only, and X3 now leaves out a rebuild path that holds a repository (F10).

## Boundary -- what this phase does NOT establish

- Nothing is removed. `remove`, its second look at each entry and the rehearsal are
  phase 2.
- The repaired bytes carry no review opinion (above).
- The full suite and the `rules_check.py` example gates were not run (G10, G11: the
  close). The real `/proc` branch of T30 runs only on Linux, at the close's CI.
- G8 ran on one Mac. Where the agents keep their files on Linux is still inherited (Q2).
- A process that uses a temp entry without sitting in it, and a process of another user,
  are not seen (K4). A tool configured to write a log writes it when the scan asks where
  its cache is (K14).
- A worktree whose index is split is `review` and unread, so the scan cannot say whether
  it is clean.
- The plan's W9 text still reads as before F1; the spec's I12 amends it, and the plan is
  repaired at the close.

## Open questions

- Q1 is answered (spec I7): Claude Code deletes sessions older than `cleanupPeriodDays`,
  30 days by default. Q2 to Q4 of the plan carry to the close sweep.
- Should `remove` in phase 2 offer a worktree that holds another, once the nested one is
  removed first, or leave it to the owner by hand? Owner: phase 2's spec.

## Refuted premises

- "A worktree whose only ignored path is another registered worktree nested in it can be
  removed without loss" (spec W9 and T9, approved at the spec's gate). `git worktree
  remove` on it exited 0 and deleted the nested worktree with a modified and an untracked
  file. Round `phase-1-r1` F1; `notes/reviews/phase-1-r1/review.md`, SHA-256 above.
- "Reading the index with `--no-optional-locks` and the monitor off writes nothing." With
  a split index, `git status` set the shared index's modification time. F9.
- "A git repository is a folder with an entry named `.git`." A bare repository has none.
  F4.
- "The hand-off script's git leaves the repository as it was." With `core.fsmonitor=true`
  it wrote under the worktree's git folder (spec I1).
