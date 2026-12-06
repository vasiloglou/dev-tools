---
milestone: disk-cleanup
station: "close"
skill: process-milestone (dvt-milestone 0.1.33)
scope: close
date: 2026-12-05
gates:
  - id: C4
    command: "devtools/ci_local.sh"
    exit: 0
    output: "macos-3.14: exit 0, 1082 passed, 3 skipped; linux-3.11: exit 0, 1076 passed, 9 skipped; linux-3.14: exit 0, 1076 passed, 9 skipped"
    note: "at 3c5b2aa, the last commit that changes code or tests; each job runs uv run --no-project --with pytest python -m pytest tests -q"
  - id: C4
    command: "python3 devtools/build_plugins.py --check"
    exit: 0
  - id: C4
    command: "python3 plugins/dvt-milestone/skills/components/scripts/components_index.py --check --strict"
    exit: 0
  - id: index
    command: "python3 plugins/dvt-milestone/skills/components/scripts/components_index.py changed --base origin/main"
    exit: 0
    output: "changed against origin/main (f945318): 87 file(s) differ; 0 to fix, 0 warning(s), 0 to reread"
  - id: rules
    command: "python3 plugins/dvt-phase/skills/components/scripts/rules_check.py test --handoff --require"
    exit: 0
  - id: rules
    command: "python3 plugins/dvt-phase/skills/components/scripts/rules_check.py test --search --require"
    exit: 0
  - id: rules
    command: "python3 plugins/dvt-phase/skills/components/scripts/rules_check.py test --trials --require"
    exit: 0
  - id: rules
    command: "python3 plugins/dvt-phase/skills/components/scripts/rules_check.py test --branches --require"
    exit: 0
  - id: C8
    command: "ruling: owner approved .planning/milestones/disk-cleanup/notes/disk-cleanup-plan.md sha256 f943eab405a5807592dfc00f4a3ef5fb6920091fa6625925b0f6bd9b4514b960"
    exit: "n/a -- ruling"
evidence:
  - path: .planning/milestones/disk-cleanup/notes/disk-cleanup-plan.md
    sha256: f943eab405a5807592dfc00f4a3ef5fb6920091fa6625925b0f6bd9b4514b960
  - path: .planning/milestones/disk-cleanup/001-plan.md
    sha256: 9ca515a5b53aad427170c91dfd92e49f2c64e4458c836456fc4b363bb095eb3f
  - path: .planning/milestones/disk-cleanup/002-phase-1.md
    sha256: a0aea823372d5ea1fd77690f51b319ab6f6d71fe64bdb781381acc35afa2ed06
  - path: .planning/milestones/disk-cleanup/003-phase-2.md
    sha256: 1b1a74d070c90a9fcc314e71be2ee27b38c4166a5277faa6fa27c7d98c9194c8
  - path: skills/disk-cleanup/scripts/disk_cleanup.py
    sha256: d96552b57909d4ecdbf088c887fcd1571dcfe7eefb24855aafdba3b51772a3d1
  - path: skills/disk-cleanup/SKILL.md
    sha256: b7cb84e0cfc34a105f4031dfe674be8314673237282df88d2563c9e099770784
  - path: tests/test_disk_cleanup.py
    sha256: 7ffeb61d73183684301db3433c8090ffd0fccab3cfee4d93e9147146ac01d111
  - path: docs/cleanup.html
    sha256: e6def85aab05d3f951cda7db7c85c54599a569fee843abaded4a226c615d1b1d
  - path: .planning/milestones/disk-cleanup/notes/reviews/close-r1/BRIEF.md
    sha256: 79ce8901aedaa78c41d8eff04e1fb0baf80b1728568443c88a390bbc0f2c8b8c
  - path: .planning/milestones/disk-cleanup/notes/reviews/close-r1/review.md
    sha256: 3b3f537de011842677408e9a8c99ed87fbf1501b80b2cf5dfc9f07fdced07d0f
  - path: .planning/milestones/disk-cleanup/notes/reviews/close-r1/run.json
    sha256: df73748e4cd7176ca7698b237d76dc790a63caaaaa8c51b0ebb1802fa49d179d
  - path: .planning/milestones/disk-cleanup/notes/reviews/close-r1/FINDINGS.md
    sha256: b1d2189c3f3f27159f398429eeb6aefe728737ff7bb98aa7bb296a97bf369c3d
  - path: .planning/milestones/disk-cleanup/notes/reviews/close-r2/BRIEF.md
    sha256: 04ba5911507d386f87cd898c75485c835fb6cff30e6727f79cc0ff1e982a2c33
  - path: .planning/milestones/disk-cleanup/notes/reviews/close-r2/review.md
    sha256: 75360851972bbb4200fbd6823f8cc40dc253dfecaea835dae95e2e320352020e
  - path: .planning/milestones/disk-cleanup/notes/reviews/close-r2/run.json
    sha256: 2beee5979901526c19c31fc19ead8cc03b3c3871420e8c6bdb9774c4ddcde381
  - path: .planning/milestones/disk-cleanup/notes/reviews/close-r2/FINDINGS.md
    sha256: 0409c5712fcc45aedb80acaadfa20a60687ff60363744429db6decdd461da8ad
---

# Claim

Milestone `disk-cleanup` is closed by the owner's ruling. Both phases have their
records (`002-phase-1.md`, `003-phase-2.md`). The plan's completion predicates C1 to C7
hold as the table below says, each by its own evidence, and C8 is this record. The
close review ran two rounds with one reviewer; their 18 findings are dispositioned and
the repairs are committed, unreviewed. The full suite exited 0 on the three jobs of the
local CI at `3c5b2aa`.

## Phases

| Phase | Record | Commits | Review |
|---|---|---|---|
| Plan | `001-plan.md` | the plan gate, 2026-12-04 | `plan-r1`, `plan-r2` |
| 1, the scan | `002-phase-1.md` | `88f3516` to `ae696ad` | `phase-1-r1`, 14 findings |
| 2, removal, page, rehearsal | `003-phase-2.md` | `ec7d4a7` to `57fc216` | `phase-2-r1`, 12 findings |
| Close | this record | `bf60fc4`, `3c5b2aa`, this record | `close-r1`, 10; `close-r2`, 8 |

Pull requests: phase 1 is #76 into `main`, phase 2 and the close are #77, stacked on
#76 (D12: one per phase; the close rides with phase 2's).

## Completion predicates

| # | Predicate | Evidence | Holds |
|---|---|---|---|
| C1 | The scan on a fixture machine reports every tier-table branch and changes nothing | `tests/test_disk_cleanup.py` (W1 to W10, S1 to S9, history, X1 to X3; T33's before-and-after snapshot), in the full suite at `3c5b2aa`; the tables as amended by A1 and A3 | yes |
| C2 | `remove` removes only a named, confirmed, unchanged row; a changed row is refused with exit 1; keep and dirty worktrees always refused | T58 to T88 and the regression cases of `phase-2-r1`, `close-r1` and `close-r2`, in the full suite | yes |
| C3 | No test reads the real home or temp folder, or deletes outside its own temporary folder | Every fixture under `tmp_path`; `close-r1` F3 and F7 and `close-r2` F4 and F6 closed the routes the reviewer found. The test that runs the real package tools (T50) reads the tools' own installations: the boundary | yes, with the boundary |
| C4 | Full suite, build check, index check exit 0 | The gates above | yes |
| C5 | Both plugins and both example configs deliver the skill; the skill rules pass | `tests/test_plugins.py`, `tests/test_sync.py` (T41); `close-r1`'s reviewer ran `check_skill` on both plugins: `[]` | yes |
| C6 | README and the site describe the skill; every capture is a real fixture run a test compares | `docs/cleanup.html`, T82 and T83; `-k capture` exited 0 on the final bytes | yes |
| C7 | One rehearsal on the owner's machine: a real scan, one approved group removed, free space before and after | `003-phase-2.md`, "The rehearsal": two `safe` cache rows, 386.6 MB, removed on the owner's "Yes, remove it", 77.4 GB before and 77.7 GB after. The script has changed since (`bf60fc4`, `3c5b2aa`); the rehearsal is evidence about `57fc216`'s bytes | yes, for those bytes |
| C8 | A close record after the close review | this record | yes |

## Gate output (verbatim)

    $ devtools/ci_local.sh
    ci_local: head 3c5b2aa, base origin/main f945318
    macos-3.14: exit 0, 1082 passed, 3 skipped in 1586.31s (0:26:26)
    linux-3.11: exit 0, 1076 passed, 9 skipped in 597.62s (0:09:57)
    linux-3.14: exit 0, 1076 passed, 9 skipped in 702.94s (0:11:42)
    $ python3 devtools/build_plugins.py --check
    (no output; exit 0)
    $ python3 plugins/dvt-milestone/skills/components/scripts/components_index.py --check --strict
    (no output; exit 0)
    $ python3 plugins/dvt-milestone/skills/components/scripts/components_index.py changed --base origin/main
    search rules: no new findings
    changed against origin/main (f945318): 87 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
    $ python3 plugins/dvt-phase/skills/components/scripts/rules_check.py test --handoff --require    (exit 0)
    $ python3 plugins/dvt-phase/skills/components/scripts/rules_check.py test --search --require     (exit 0)
    $ python3 plugins/dvt-phase/skills/components/scripts/rules_check.py test --trials --require     (exit 0)
    $ python3 plugins/dvt-phase/skills/components/scripts/rules_check.py test --branches --require   (exit 0)

`ci_local.sh` printed that the uncommitted ledgers were not in its run; they hold no
code. `release_plugins.py status` exited 1 with "0.1.34 is ready: after the merge, run
`release_plugins.py tag` on main": a release is due, which is the owner's.

**The close ruling.** On 2026-12-05 the owner was asked "Do you approve the close of
milestone disk-cleanup on these terms?", the terms being the two rounds' dispositions,
the repairs stated as unreviewed, and the sweep below. The owner answered "Approve the
close". `auto=false` (D14); the ruling is the owner's own.

## Review

Both rounds used the review helper with Codex as reviewer, read-only, effort `high`.
One reviewer is one reviewer.

- **`close-r1`**, `--subject close`, brief SHA-256
  `79ce8901aedaa78c41d8eff04e1fb0baf80b1728568443c88a390bbc0f2c8b8c`, 13 files: the
  amended plan, records 001 to 003, the README, both phase specs, both phase ledgers,
  the script, the skill, the page and the tests, with claims C1 to C7 and A1 to A4.
  `VERDICT: CHANGES_REQUESTED`, 10 findings, all reproduced: 4 blocking (F1, F2, F3,
  F8), 4 hardening, 2 completeness. Fixed at `bf60fc4`: F1 to F3 and F5 to F9; F4
  rejected (removal reaches only the members a report lists, each judged again; A2's
  text corrected); F10 deferred to this record (below).
- **`close-r2`**, `--subject phase --base 57fc216`, so the reviewer read the repair's
  diff with the standing check for code fitted to its examples; brief SHA-256
  `04ba5911507d386f87cd898c75485c835fb6cff30e6727f79cc0ff1e982a2c33`, 14 files.
  `VERDICT: CHANGES_REQUESTED`, 8 findings, all reproduced: 1 blocking (F1), 6
  hardening, 1 completeness. All fixed at `3c5b2aa`.
- Each code repair has a regression test red on the code the round read (`57fc216`,
  then `bf60fc4`); a test-file repair (r1 F3, r2 F4) was shown red by hand.
- Both `review.md` files were passed through `review_tool.py sanitize` (24 and 14
  absolute paths replaced); `run.json` holds the digest of each original. Both
  `review.log` files are kept out of history by `.gitignore`.

**Convergence.**

| Round | Seats | Findings | Self-inflicted / total | Blocking / total | Verdict |
|---|---|---|---|---|---|
| close-r1 | 1 (Codex) | 10 | 2 / 10 (the close amendments) | 4 / 10 | CHANGES_REQUESTED |
| close-r2 | 1 (Codex) | 8 | 7 / 8 (r1's repairs) | 1 / 8 | CHANGES_REQUESTED |

7 of 8 is more than one half: the stop rule of `review-convergence.md`. No third round
is run; the next instrument is use. **The repairs at `bf60fc4` and `3c5b2aa`, and the
plan's amendment text, carry no review opinion.** `review_tool.py status` lists the
script and its two plugin copies, `tests/test_disk_cleanup.py`, `tests/test_sync.py`, the
plan, `COMPONENTS.md` and `modules/skills.md` as unreviewed since `close-r2`.

**Corrections to the phase records** (`close-r1` F10; records are not edited after
their commit):

- `002-phase-1.md` claims its selected gates exited 0 "on the phase's head". Its G3 ran
  at `c2aa3cc`; only `tests/test_own_index.py` ran again on the final bytes. The claim
  holds for G1, G2, G4 and G5 and, for G3, for `c2aa3cc`'s bytes.
- `003-phase-2.md` says the unlink "checks device, inode and owner of every path it
  removes". The listed member's device and inode are compared with the scan's; every
  path below it has its owner checked, not its device and inode.

## Plan repairs

The plan's status names five close amendments, each at its site with the raising
record and the approved wording kept: A1 (W9 and a nested worktree, phase 1 I12), A2
(what `remove` takes from a report, phase 2 I5 and `close-r1` F1, F4,
`close-r2` F2, F3, F8), A3 (the blocked reasons, phase 2 I5 and `close-r1` F2, F5, F8,
`close-r2` F1), A4 (Q1 answered), A5 (the synopsis's two flags, `close-r1` F9). The
amended plan's SHA-256 is the ruling's above.

## Open-questions sweep

Every record in the milestone folder was read again for its open questions.

| Question | Raised in | Disposition |
|---|---|---|
| Q1, does Claude Code remove old sessions itself | plan section 10; `001-plan.md` | Closed: phase 1 spec I7, `002-phase-1.md`; plan A4 |
| Q2, where agents keep their files on Linux | plan section 10; `001-plan.md` | Carried to the owner: no Linux machine was scanned; the Linux CI jobs run the fixtures only |
| Q3, an old temp entry held open without a working directory or a socket | plan section 10; `001-plan.md` | Retired as an accepted residual: K4, stated in the skill ("a `safe` row is never a promise") |
| Q4, the owner's personal skill of the same name | plan section 10; `001-plan.md` | Carried to the owner: the file is outside this repository |
| Should `remove` offer a worktree that holds another | `002-phase-1.md` | Closed: P2-D2, `003-phase-2.md` (refused; a new scan after the nested one goes) |
| The plan's text on `remove` and the blocked reasons | `003-phase-2.md` | Closed: A1 to A3 |
| Should the close review read the unreviewed repairs | `003-phase-2.md` | Closed: `close-r1` read them and found F1, F2, F8 among others |
| `plan-r2` F8, an `lsof` that exits 0 and leaves a process out | `plan-r2` ledger | Retired as a stated boundary (K4), as that ledger says |
| `close-r1` F4, a gathered id does not name its members | `close-r1` ledger | Retired: rejected with its reason; the dry run shows the count |
| The 0.1.34 release | `release_plugins.py status` | Carried to the owner: the tag after the merge |

**Refactoring review.** Phase 1 argued "none needed"; phase 2 executed six refactors and
deferred none. The close's repairs added one shared function, `package_named`, used by
both cache branches of `judge_again`. No refactor is deferred, so no open-questions row
is owed for one.

## Refuted premises

- "The tool a report names for a cache folder is the one that acts on it." With two
  tools naming the same folder, the scan takes the first in its order and the report's
  row named another; the second look took the report's. `close-r1` F1, `close-r2` F2.
- "A cut walk blocks every row that an unlink would reach." It blocked an unlink, not a
  worktree that git removes or a cache its tool cleans, both of which reach what the walk
  never saw. `close-r1` F2, `close-r2` F1.
- "A tool's cache folder is a cache." A tool can name a checkout. `close-r1` F8.
- "A path quoted for the shell prints as itself." `echo` reads backslashes in a quoted
  word; `printf '%s\n'` does not. `close-r2` F4.

## Boundary -- what this close does NOT establish

- The repairs of `close-r1` and `close-r2`, and the plan's amendment text, carry no
  review opinion (the stop rule above).
- The rehearsal (C7) ran with `57fc216`'s script; the removal paths changed since were
  run on fixtures only, in the full suite.
- One reviewer, one model, for every round of the milestone.
- POSIX has no unlink by descriptor: a path replaced between the last look and the
  unlink is removed, and a file that arrives in a folder just before it goes goes with
  it (`003-phase-2.md`).
- A process of another user, or one that holds an old entry open without sitting in
  it, is not seen (K4).
- T50 runs the host's real package tools with a home, a temp folder and config
  switches of its own; what a tool's own installation reads is not controlled.
- No Linux machine was scanned (Q2). The skill's places for Linux are inherited.
- Nothing is merged or released. The merge of #76 and #77 and the 0.1.34 tag are the
  owner's.
