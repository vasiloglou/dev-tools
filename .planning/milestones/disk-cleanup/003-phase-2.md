---
milestone: disk-cleanup
station: "phase-2"
skill: process-phase (dvt-milestone 0.1.33)
scope: phase-2
date: 2026-12-05
gates:
  - id: G1
    command: "uv run --no-project --with pytest python -m pytest tests/test_disk_cleanup.py -q"
    exit: 0
    output: "129 passed in 40.74s"
    note: "on the final bytes, after the rehearsal"
  - id: G2
    command: "uv run --no-project --with pytest python -m pytest tests/test_plugins.py tests/test_sync.py -q"
    exit: 0
    output: "163 passed in 86.63s (0:01:26)"
  - id: G3
    command: "uv run --no-project --with pytest python -m pytest tests/test_release_plugins.py tests/test_own_index.py -q"
    exit: 0
    output: "15 passed in 10.67s"
  - id: G4
    command: "python3 devtools/build_plugins.py --check"
    exit: 0
  - id: G5
    command: "python3 plugins/dvt-milestone/skills/components/scripts/components_index.py --check --strict"
    exit: 0
  - id: G5
    command: "python3 plugins/dvt-milestone/skills/components/scripts/components_index.py changed --base ae696ad --strict"
    exit: 0
    output: "changed against ae696ad (ae696ad): 41 file(s) differ; 0 to fix, 0 warning(s), 1 to reread, 1 of them subsystem(s)"
  - id: G10
    command: "uv run --no-project --with pytest python -m pytest tests/test_disk_cleanup.py -q -k capture"
    exit: 0
    output: "1 passed, 128 deselected in 1.62s"
  - id: G8
    command: "python3 skills/disk-cleanup/scripts/disk_cleanup.py scan --json \"$SCRATCH/rehearsal.json\""
    exit: 0
    output: "3:07.73 total"
    note: "by hand, on the owner's machine, read-only; totals below"
  - id: G8
    command: "python3 skills/disk-cleanup/scripts/disk_cleanup.py remove --plan \"$SCRATCH/rehearsal.json\" --ids \"$IDS\""
    exit: 0
    note: "the dry run of the group the agent proposed; nothing removed"
  - id: G8
    command: "python3 skills/disk-cleanup/scripts/disk_cleanup.py remove --plan \"$SCRATCH/rehearsal.json\" --ids \"$IDS\" --yes"
    exit: 0
    output: "free space: 77.4 GB before, 77.7 GB after"
    note: "run after the owner's \"Yes, remove it\" for that group, 2026-12-05; no --reviewed, the group has no review row"
slow_cadence:
  command: "uv run --no-project --with pytest python -m pytest tests -q"
  trigger: "milestone close (G13), with the rules_check.py example gates"
  reason: ".devtools/project.md: the full suite runs once, at the close"
evidence:
  - path: skills/disk-cleanup/scripts/disk_cleanup.py
    sha256: 9b3147ab242b7ec083994ffd24bb26a184daf1347760356fab377028eb1c21d0
  - path: skills/disk-cleanup/SKILL.md
    sha256: b7cb84e0cfc34a105f4031dfe674be8314673237282df88d2563c9e099770784
  - path: tests/test_disk_cleanup.py
    sha256: 3d357da9ef86cdfc2cea9df7ce61cd447434d14d004d4f459793dfaca106c41c
  - path: docs/cleanup.html
    sha256: e6def85aab05d3f951cda7db7c85c54599a569fee843abaded4a226c615d1b1d
  - path: .planning/milestones/disk-cleanup/notes/phase-2-spec.md
    sha256: 3143b0440686e8e0c466fb0881dd3fe4ff9ce9b5ff0d3444e5749c10cf934ee7
  - path: .planning/milestones/disk-cleanup/notes/reviews/phase-2-r1/BRIEF.md
    sha256: 0e418f9a355d3f0887d7f647cd6341ad98f6e2e6c4146faff51b8500fa73e5b9
  - path: .planning/milestones/disk-cleanup/notes/reviews/phase-2-r1/review.md
    sha256: 0d3fdcb1509a09ed83fad5a215b4cb2c195ec325cc4923481ccee5b4a91aa304
  - path: .planning/milestones/disk-cleanup/notes/reviews/phase-2-r1/run.json
    sha256: 53621ec6c131cc9dbe44bc6967e273e151256a1aa893fd3e8f4befd086bf2e8d
  - path: .planning/milestones/disk-cleanup/notes/reviews/phase-2-r1/FINDINGS.md
    sha256: 2bdbf06b048c4aa495aa3e298a299132ace92ad7809da74d860878f39bb6d6a0
---

# Claim

Phase 2's selected gates exited 0 on the phase's head. `disk_cleanup.py remove` takes a
scan's JSON report and the ids the user names, looks at each row again, and removes it
only when the fresh row matches the scan's: a worktree by `git worktree remove <path>`,
a uv or pip cache by its own tool with a time limit, and anything else by unlinking only
the paths the fresh row lists, inside a folder the machine and the settings give. Without
`--yes` it removes nothing. It exits 0 when every named row was removed (or would be),
1 when any was refused, 2 on a plan or an argument it cannot use. The skill tells the
agent to run a dry run first and `--yes` only on the user's yes, one group at a time.
`docs/cleanup.html` shows the three commands with captures a test builds. On the owner's
machine one approved group of two rows was removed and the free space rose by its size.

## What shipped

Base `ae696ad`. Three commits before this record: `ec7d4a7` (the tests, red, with the
approved spec), `04f692b` (`remove`, the page, the skill and delivery), `ac7495b` (the
review round's repairs).

- **`skills/disk-cleanup/scripts/disk_cleanup.py`** (1,680 lines, 524 more; the spec
  estimated about 330, so 1.6 times). The `remove` command with `--plan`, `--ids`,
  `--reviewed` and `--yes` (spec 6.1 to 6.6). Refusals before any look: a `keep` row, a
  blocked row, a `review` row not in `--reviewed`, an id the scan's key does not give the
  row's path, and a row with nothing in it to remove. Then a second look with the scan's
  own producers, liveness probed again before each row (P2-D3), and a row refused whole
  when anything compared differs (P2-D1). The unlink opens each folder from the root
  down with no link followed, and checks device, inode and owner of every path it
  removes. Three blocked reasons are new in the scan (F5, F6, F7).
- **`tests/test_disk_cleanup.py`** (2,022 lines, 910 more): T58 to T88 and 18 cases of
  round `phase-2-r1`. Repairs to the red tests are I1 to I3; T74's edited row changed by
  I5, its expected answer unchanged.
- **`skills/disk-cleanup/SKILL.md`** (133 lines) and `agents/openai.yaml`: the two
  commands, the refusals, the dry run before `--yes` (P2-D4), and the table of what
  removes each kind of row.
- **`docs/cleanup.html`** (new, 116 lines), its link in every page's navigation, and a
  row in `docs/contribute.html`, `docs/adopt.html` and `README.md`.
- **`devtools/build_plugins.py`**: both plugin descriptions now say the skill also
  removes. **Plugins** stay at 0.1.34, still unreleased, and were rebuilt.
- **`.devtools/components/`**: `cleanup.scan` names `remove` and its helpers;
  `plugins.build` has a reread line for the description change; two search decisions.

## Gate output (verbatim)

    $ uv run --no-project --with pytest python -m pytest tests/test_disk_cleanup.py -q
    129 passed in 40.74s
    $ uv run --no-project --with pytest python -m pytest tests/test_plugins.py tests/test_sync.py -q
    163 passed in 86.63s (0:01:26)
    $ uv run --no-project --with pytest python -m pytest tests/test_release_plugins.py tests/test_own_index.py -q
    15 passed in 10.67s
    $ python3 devtools/build_plugins.py --check
    (no output; exit 0)
    $ python3 plugins/dvt-milestone/skills/components/scripts/components_index.py --check --strict
    (no output; exit 0)
    $ python3 plugins/dvt-milestone/skills/components/scripts/components_index.py changed --base ae696ad --strict
    reread: subsystem.release (entry not edited): its members changed: plugins.build
    changed against ae696ad (ae696ad): 41 file(s) differ; 0 to fix, 0 warning(s), 1 to reread, 1 of them subsystem(s)
    $ uv run --no-project --with pytest python -m pytest tests/test_disk_cleanup.py -q -k capture
    1 passed, 128 deselected in 1.62s

All were run after the rehearsal, on the bytes this record names, since the tests write
into the temp folder the scan reads. The `subsystem.release` line is advice: the phase
changed the two description strings in `plugins.build` and not the release flow, so the
subsystem's entry is unchanged; `plugins.build`'s own reread line says what changed.

G6 (`check.py --range origin/main..HEAD`), G9 (`coders_tool.py check --base ae696ad`)
and G11 (`devtools/ci_local.sh`) run after this record's commit, the phase's last; their
output is in the report to the owner and is not part of this record. G7, the commit hook,
ran at each of the three commits before this record, and each commit was made.

## The rehearsal on the owner's machine (G8)

The spec's three commands, run by hand from the repository root with the script whose
SHA-256 is above; no path is pasted. The scan exited 0 in 3m07.7s, with liveness from
`lsof`, 882 rows and every id unique:

| Tier | Kind | Blocked | Rows | Size |
|---|---|---|---|---|
| safe | cache | no | 2 | 0.38 GB |
| safe | scratch | no | 1 | 0.00 GB |
| review | scratch | no | 741 | 43.04 GB |
| review | scratch | yes | 84 | 20.55 GB |
| review | history | no | 4 | 13.36 GB |
| review | cache | no | 16 | 9.64 GB |
| review | worktree | yes | 9 | 6.17 GB |
| review | worktree | no | 10 | 2.60 GB |
| keep | scratch | no | 7 | 7.49 GB |
| keep | cache | no | 5 | 1.04 GB |
| keep | worktree | yes | 3 | 0.96 GB |

- **The group.** The agent proposed the `safe` tier's two package caches (npm's and
  Homebrew's downloads, 386.6 MB, both unlinked by the script, no `review` row). The dry
  run exited 0, said both would be removed, and removed nothing. The owner answered
  "Yes, remove it" on 2026-12-05.
- **The removal** exited 0: both rows "removed", "by unlinking 1 path" each. Afterwards
  neither folder existed.
- **Free space.** The command printed 77.4 GB before and 77.7 GB after. `df -k` just
  before and just after gave 395,492 KB more available, which is 386.2 MB against the
  rows' 386.6 MB. The free space had been 55.1 GB at the dry run; the 22 GB that came
  free between the two commands came from outside this run and was not traced.
- The proposal message showed the command with one id mistyped (`cache-038d…`); the
  command that ran named the two ids of the scan, which are the group the owner approved
  by name and size.

## Review

Phase review round 1 (`notes/reviews/phase-2-r1`), the review helper with
`--subject phase --base c2aa3cc`, so the round read phase 1's repairs with phase 2's
diff (O19); the spec and the plan as context; reviewer Codex, read-only, effort `high`;
brief SHA-256 `0e418f9a355d3f0887d7f647cd6341ad98f6e2e6c4146faff51b8500fa73e5b9`, all 45
hashes confirmed by the reviewer. `VERDICT: CHANGES_REQUESTED`, 12 findings. All 12 were
reproduced before they were believed, each by a regression test red on `04f692b`, and
classed 6 blocking (F1, F2, F3, F5, F6, F7) and 6 hardening (F4, F8 to F12), none
completeness. All 12 are fixed at `ac7495b`. Each hardening finding hardens this phase's
own script, tests or page, which is why it was fixed in-phase. One reviewer is one
reviewer.

- F4's second interval (a member checked by `stat`, then unlinked by name) is not closed:
  POSIX has no unlink by descriptor. It is in the boundary below.
- F3's repair checks the owner of every path below a member. A file that arrives in a
  folder between the last look and the unlink is still removed with it: the boundary.
- `review.md` equals the digest `run.json` holds of the reviewer's original. `review.log`
  is kept out of history by `.gitignore`.

`review_tool.py status` exited 0 after the ledger named `ac7495b`, and reports these
files `unreviewed`, since each changed after the round read it:
`skills/disk-cleanup/scripts/disk_cleanup.py`, `skills/disk-cleanup/SKILL.md`,
`tests/test_disk_cleanup.py`, `docs/cleanup.html` and the plugin copies of the script
and the skill. The repairs carry no review opinion.

## Refactoring review

Refactors executed, each behaviour-preserving and behind G1:

- `cache_rows` split into `package_row` and `build_row`, so the second look rebuilds one
  cache row with the scan's own code. The 12 cache tests of phase 1 exited 0 before and
  after (I4).
- `history_rows` now maps `history_row`, which the second look calls for one row (F1).
- `id_key` is shared by `row_ids` and `id_fits`, so the scan and `remove` derive an id
  the same way (F2).
- `one_line` is shared by `split_index` and `registration_name`, the two readers F9 found
  stripping a legal name (F9).
- `run_tool` generalizes the scan's `ask`, and `remove` runs uv and pip through it with a
  time limit (I4).
- `shown_path` was factored out of `render` and is shared with `render_removal` (I4).

No refactor was seen and deferred.

## Boundary -- what this phase does NOT establish

- Between the `stat` of a member and its unlink by name, a file put at that name by
  another process is removed (F4). POSIX has no unlink by descriptor.
- A file that arrives in a member folder between the last look and the unlink is removed
  with the folder (F3).
- `remove` must run with the same home and temp folder as the scan: otherwise the ids do
  not fit and every row is refused, which is safe but useless.
- The repairs of round `phase-2-r1` carry no review opinion (above).
- The rehearsal removed one `safe` group of two cache rows on one Mac. No worktree,
  `review`, history or scratch row was removed on a real machine; those paths ran only on
  the fixtures of T58 to T88.
- A process that uses an entry without sitting in it, and a process of another user, are
  not seen (K4); the probe before each row narrows the window, it does not close it.
- The full suite and the `rules_check.py` example gates were not run (G13: the close).
  T82's captures meet a Linux file system only at G11 and the close's CI.

## Open questions

- The plan's text on what `remove` reads from the report, and on the scan's blocked
  reasons, predates F1, F2 and F5 to F7 (spec I5). Owner: the close, which repairs the
  plan, as for phase 1's W9.
- Should the close review read the repaired bytes of both phases, which no round has
  read? Owner: the close.
- Q2 to Q4 of the plan carry to the close sweep.

## Refuted premises

- "A row whose compared facts match the scan's may be acted on as the report writes it."
  For a history row, a gathered scratch row and build output the comparison did not look
  at the action, so an edited report chose the command, and a history row edited to
  `safe` was removed without `--reviewed`. F1; `act` now dispatches on the fresh row.
- "An id unique in the report names the row the owner approved." Two ids swapped in the
  report stayed unique, and naming one removed the other's folder. F2.
- "A row's size measures what its unlink will reach." A walk stopped by the file limit
  left a row unblocked over a subtree it never measured. F5.
- "Build output is always `review`" (the skill and the page). With a process in the
  checkout it is `keep`. F11.
- "Every page marks its own link with `aria-current`" (T83 as written red). Two pages mark
  none and one marks its parent's. I1.
