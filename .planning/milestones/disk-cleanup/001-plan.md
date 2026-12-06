---
milestone: disk-cleanup
station: "plan gate"
skill: start-milestone (dvt-milestone 0.1.33)
scope: plan
date: 2026-12-04
gate:
  command: "ruling: owner approved .planning/milestones/disk-cleanup/notes/disk-cleanup-plan.md sha256 dbc3360e1a7f431065efd2e89bbeaf1da2ac2cfd2678cc59ecbdfa5940876e29"
  exit: "n/a -- ruling"
evidence:
  - path: .planning/milestones/disk-cleanup/notes/disk-cleanup-plan.md
    sha256: dbc3360e1a7f431065efd2e89bbeaf1da2ac2cfd2678cc59ecbdfa5940876e29
  - path: .planning/milestones/disk-cleanup/notes/reviews/plan-r1/BRIEF.md
    sha256: bbc531d62d158d223c7420ade90603f26f4cb71f2fb40e11f052cfdd9f3e782d
  - path: .planning/milestones/disk-cleanup/notes/reviews/plan-r1/review.md
    sha256: a0a5bd1a0f0fea0489c8d03dd2c1e963207304909c32a18599f94811b5df79bd
  - path: .planning/milestones/disk-cleanup/notes/reviews/plan-r1/run.json
    sha256: 6b80f330a6e7bf858f1403db7b36cbb860f224fbdb3cdd6cbd361151a5f82f32
  - path: .planning/milestones/disk-cleanup/notes/reviews/plan-r1/FINDINGS.md
    sha256: 62639003601d162d7f82cf01d719260ea24201940ae503e75a6e7b8ff13a436d
  - path: .planning/milestones/disk-cleanup/notes/reviews/plan-r2/BRIEF.md
    sha256: e78a0a83729558218455e40904eaa630835cda72ab8117b7affc39176fae7c19
  - path: .planning/milestones/disk-cleanup/notes/reviews/plan-r2/review.md
    sha256: 2ad67e65a82f60831d9dba04475f815a8c434ba177677ec75d7e74610a8db02d
  - path: .planning/milestones/disk-cleanup/notes/reviews/plan-r2/run.json
    sha256: a7d869d7239014d12e85c0a776d571204599277d1ab09b552f70bd50ccf140ad
  - path: .planning/milestones/disk-cleanup/notes/reviews/plan-r2/FINDINGS.md
    sha256: 2858ecb8a7ec731857b6f7bb5206ecf17094e3e8556cb05875ba0c02d1260280
---

# Claim

The milestone plan `notes/disk-cleanup-plan.md`, at the SHA-256 above, is approved by the
owner, with D1 and D2 ruled by the owner earlier the same day and D3 to D14 ruled as the
plan proposes.

## Gate output (verbatim)

    ruling: owner approved
    artifact: .planning/milestones/disk-cleanup/notes/disk-cleanup-plan.md
    sha256: dbc3360e1a7f431065efd2e89bbeaf1da2ac2cfd2678cc59ecbdfa5940876e29
    date: 2026-12-04
    authorization: the owner, in the session that wrote the plan. To "Do you approve the
      plan with D3 to D14 as proposed, or do you want a different reading of D6 first?",
      asked after round 2's repairs and the stop rule were reported, the owner answered
      "Approve as proposed".
    scope: the plan, and its decisions D3 to D14
    not covered: the phase 1 spec and its decisions P1-D1 to P1-D6; starting a phase; a
      commit, a push, a pull request, merging, tagging, releasing, and anything posted to
      GitHub; the group removed in the rehearsal of C7
    decisions:
      D1  the evidence lane, as this milestone             -- owner, "Milestone (Recommended)"
      D2  the scope: git worktrees, agent scratch folders, agent session
          history, package and build caches                -- owner, all four chosen
      D3  the skill is named disk-cleanup                  -- as proposed
      D4  both plugins and both example configs deliver it -- as proposed
      D5  a scan reads the current repository, those that own a checkout
          in a known worktree folder, and those under --repos or
          repo_dirs                                        -- as proposed
      D6  every temp entry the user owns is listed; an old, unused one is
          safe only in an agent's own scratch folder, and review
          anywhere else                                    -- as proposed (first reading)
      D7  min_age_days is 7                                -- as proposed
      D8  any ignored file makes a worktree review; the hand-off
          script's kind is a hint                          -- as proposed
      D9  remove takes a review row only with --reviewed, and never
          against the owning tool                          -- as proposed
      D10 session history is one review row per agent and place, with
          a cut of 30 days                                 -- as proposed
      D11 a cache is cleaned by its tool at the path the tool reports;
          npm's folder is taken from its documented place, and npm's
          and Homebrew's folders are unlinked; build output in a
          checkout is always review                        -- as proposed
      D12 one pull request per phase                       -- as proposed
      D13 a new page, docs/cleanup.html, in phase 2, with captures from
          a fixture machine                                -- as proposed
      D14 auto=false                                       -- as proposed
    execution: auto=false. Each phase spec and the close stop for the owner.
    budget: plan review at most two rounds, declared in the plan before r1; both run
    review instrument: review_tool.py, reviewer Codex (read-only, effort high),
      .devtools/project.md "Review instrument"
    commits: the owner said "Commit the working tree changes with a sensible message"
      on 2026-12-04. The plan, the phase 1 spec, both review rounds and six
      component-search receipts are in 67558dd on claude/disk-cleanup-skill-f083a2; the
      two findings ledgers and this record are in the commit after it. Nothing is
      pushed.

Every digest in this record is of bytes on disk, computed with `shasum -a 256` after
the last write. The plan, the briefs, the reviews and the `run.json` files are as
committed in `67558dd`; the two ledgers are committed with this record.

## Plan review

The project's plan-review bar is one independent reviewer in a different tool. Two rounds
ran, each on the owner's word ("Yes, run review", "Yes, run round 2"), each with one seat
(Codex). One reviewer is one reviewer.

| Round | Reviewed brief SHA-256 | Plan read at | Spec read at | Findings | Blocking | Self-inflicted | Verdict |
|---|---|---|---|---|---|---|---|
| r1 | `bbc531d6…e782d` | `88d62f70…` | `0d1ccb4d…` | 13 | 8 | 0 / 13 | CHANGES_REQUESTED |
| r2 | `e78a0a83…7c19` | `5c79ffd0…` | `a152928c…` | 15 | 4 | 8 / 15 | CHANGES_REQUESTED |

- Each brief listed 10 files; r1 gave 8 claims to refute and r2 gave 9. The r2 reviewer
  says it confirmed all ten hashes.
- r1: all 13 findings were reproduced before they were believed, 7 by a command and 6
  by walking the plan and the spec, and all 13 are `fixed` at `67558dd`. Three repairs
  changed a proposal the owner had been shown (D6, D8, D11).
- r2: the reviewer called 11 findings blocking; the ledger classes 4 as blocking (F1,
  F2, F3, F5), 6 as hardening and 5 as completeness. The classes are assigned at
  disposition, not by the reviewer. 14 findings were reproduced and are `fixed` at
  `67558dd`. F8 (a partial `lsof` result taken as complete) was not reproduced and is
  `rejected`: it is stated as a boundary (spec 6.2, plan K4).
- The stop rule of `review-convergence.md`: 8 of r2's 15 findings (F1, F3, F4, F7, F9,
  F11, F14, F15) attack text that r1's repairs wrote, which is more than one half. The
  budget of two rounds was also spent. No third round was run.
- The repairs were written before any commit existed, so `67558dd` holds the plan and
  the spec as repaired after both rounds and with the rulings written in. No earlier
  commit holds the bytes either round read: those are known only by the digests in the
  briefs.
- r1's `review.md` was passed through `review_tool.py sanitize`, which replaced 22
  absolute paths of this machine and says so on its first line. The digest above is of
  the sanitized file; `run.json` holds the digest of the reviewer's original,
  `15c760d9565144739df5cab9f0e5fe897601896849c7ba357590d407e3170d87`. `sanitize` found
  nothing to replace in r2's `review.md`. Each `review.log` is kept out of history by
  `.gitignore`.
- The reproduction of each finding is in its ledger row.

`review_tool.py status .planning/milestones/disk-cleanup/notes/reviews`, after the
ledgers named `67558dd`, exited 1 and reported these two files `unreviewed`, since each
changed after r2 read it:

    unreviewed: .planning/milestones/disk-cleanup/notes/disk-cleanup-plan.md (changed since .planning/milestones/disk-cleanup/notes/reviews/plan-r2 read 5c79ffd090ee)
    unreviewed: .planning/milestones/disk-cleanup/notes/phase-1-spec.md (changed since .planning/milestones/disk-cleanup/notes/reviews/plan-r2 read a152928c6685)

The other 8 files of the brief it called `reviewed`. No review opinion covers the
plan's r2 repairs, the rulings written into it, or the phase 1 spec's r2 repairs. The
owner was told so before ruling.

## Boundary -- what this result did NOT establish

- The ruling approves a plan. It establishes nothing about code, which does not exist
  yet.
- It does not approve the phase 1 spec, whose decisions P1-D1 to P1-D6 are open.
- The plan bytes this record binds are not the bytes either round read. Both rounds
  returned `CHANGES_REQUESTED`, and no round returned an approval of any version.
- Two single-seat rounds are one reviewer's reading, twice, under a read-only sandbox.
  By its own account the reviewer could not run the scan, the removal, the packaging
  changes, the capture comparison or the rehearsal, since none of them exists.
- The baseline of section 3 was observed on one Mac. Where the three agents keep their
  files on Linux is inherited, not observed (Q2). `pip cache dir` was not run: `pip` is
  not on this machine's path.
- `lsof` can exit 0 and leave out a process whose working directory it could not read.
  The plan states this and does not remove it (r2 F8, K4).
- Nothing is pushed, and nothing was posted to GitHub.

## Open questions

- Q1 to Q4 of the plan, section 10, carried to the close sweep.

## Refuted premises

Each was a belief of this plan's first or second draft. Each is refuted by a plan
review round and repaired in the plan.

- "When the hand-off script calls every ignored file of a worktree `rebuild`, removing
  the worktree loses nothing." `handoff._rebuilt` judges by name alone: it returns true
  for `.claude/worktrees/` and for a file kept in an ignored `build/` folder. r1 F1:
  `.planning/milestones/disk-cleanup/notes/reviews/plan-r1/review.md`, SHA-256
  `a0a5bd1a0f0fea0489c8d03dd2c1e963207304909c32a18599f94811b5df79bd`.
- "`git status` reads and does not write." A plain `git status` rewrites a stale index;
  `--no-optional-locks` stops that, and `core.fsmonitor` can still start a daemon. r1 F4
  and r2 F7 (`plan-r2/review.md`, SHA-256
  `2ad67e65a82f60831d9dba04475f815a8c434ba177677ec75d7e74610a8db02d`).
- "Asking a tool where its cache is changes nothing." `npm config get cache` writes
  under `.npm/_logs`, and creates `.npm` where there was none. r1 F4.
- "`git worktree remove` refuses whenever work would be lost." With an edited file
  marked assume-unchanged it exits 0 and the edit is gone. r2 F5.
- "A detached worktree with no commit outside every branch, tag and remote holds
  nothing of its own." A commit made there and then reset away is reachable only from
  the worktree's reflog. r2 F6.
- "`brew cleanup -s` cleans only the cache the row shows." It also removes old versions
  of installed formulae. r1 F8.
- "An old, unused entry in the shared temp folder is safe to remove." Of the 71 GB
  observed there, 18 GB are in an agent's own scratch folder; the rest carries task
  names, and age says nothing about whether a file is the only copy. r1 F2, which
  changed D6.
