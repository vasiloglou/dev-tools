---
milestone: agent-quality
station: "plan gate"
skill: start-milestone (dvt-milestone 0.1.7 installed; the scripts run are the built copies under plugins/, at 0.1.9)
scope: plan
date: 2026-11-29
gate:
  command: "ruling: owner approved .planning/milestones/agent-quality/notes/agent-quality-plan.md sha256 663be9fa21b4c797795626be86ebdff620415338ea89b6240e8b9a2a7ea1e20e"
  exit: "n/a -- ruling"
evidence:
  - path: .planning/milestones/agent-quality/notes/agent-quality-plan.md
    sha256: 663be9fa21b4c797795626be86ebdff620415338ea89b6240e8b9a2a7ea1e20e
  - path: .planning/milestones/agent-quality/notes/phase-1-spec.md
    sha256: 78e439e74dc7a253cc281f943a313116dc33a96666cea377b78b8ac5810fb371
  - path: .planning/milestones/agent-quality/notes/reviews/plan-r1/BRIEF.md
    sha256: 832203d1764ca9a02b539314542ffbbac7b510317527b44eda0c625dfc03c85e
  - path: .planning/milestones/agent-quality/notes/reviews/plan-r1/review.md
    sha256: 0c1817da623ac857859835930bcea64ad37be9007abbe63fc36938df6da0e043
  - path: .planning/milestones/agent-quality/notes/reviews/plan-r1/FINDINGS.md
    sha256: bf270e70a2d8555ca93a7254efd07a952d9f430c46a83558c3f824031063090d
  - path: .planning/milestones/agent-quality/notes/reviews/plan-r2/BRIEF.md
    sha256: 96a42e5e524539af078ed212a3d67083b2f6d94d93ccdf24522ea9707ed334dc
  - path: .planning/milestones/agent-quality/notes/reviews/plan-r2/review.md
    sha256: 54d1599ca5328f100ae177872bf8670067adcb9a07b57d754462ae423fbe35fc
  - path: .planning/milestones/agent-quality/notes/reviews/plan-r2/FINDINGS.md
    sha256: d28ccff05bc032becf5389ad5ebc905f3ccc4fd317fe68670ba815e5b368dff1
---

# Claim

The milestone plan `notes/agent-quality-plan.md`, at the SHA-256 above, is approved by the
owner, with the lane and decisions D1 to D16, D18 and D19 ruled as the plan proposes, and
D17 ruled earlier the same day.

## Gate output (verbatim)

    ruling: owner approved
    artifact: .planning/milestones/agent-quality/notes/agent-quality-plan.md
    sha256: 663be9fa21b4c797795626be86ebdff620415338ea89b6240e8b9a2a7ea1e20e
    date: 2026-11-29
    authorization: the owner, in the session that wrote the plan, answering the question
      "Approve the plan with every open decision as proposed?" with "Approve as proposed"
    scope: the plan of agent-quality and the decisions of its section 10
    not covered: any phase spec (each has its own owner gate, auto=false); a commit, a
      push, a pull request, a merge, a tag, anything posted to GitHub; installing or
      updating an agent; a paid run of a secondary coder
    decisions:
      D1  the evidence lane, as this milestone of six phases          -- as proposed
      D2  the coder's name is a trailer on the commit                  -- as proposed
      D3  a coder is a tool and a model; effort and CLI version attributes -- as proposed
      D4  a new shared skill, coders, with one script, in both plugins -- as proposed
      D5  history before the trailer is unknown; a co-author map is an option -- as proposed
      D6  the check is a gate of the phase record in both workflows    -- as proposed
      D7  a bug is a repair commit: type fix, or a Repairs: trailer    -- as proposed
      D8  a rewrite is a later non-repair commit's replacement, split by who; rounds apart -- as proposed
      D9  no single number per coder                                   -- as proposed
      D10 CLIs and models, every 14 days per machine, at the head of the skills that start work -- as proposed
      D11 versions asks the registry, time-limited, unknown on failure -- as proposed
      D12 the installed CLIs first (qwen, kimi, gemini); the claude route to Z.ai decided in phase 5 -- as proposed
      D13 a trial for one task in every, by a hash, capped by runs, and on request -- as proposed
      D14 trial coders in the developer's local file only; the table is the yes -- as proposed
      D15 a trial gets its first round and at most one follow-up       -- as proposed
      D16 one pull request per phase                                   -- as proposed
      D17 run a plan review before the gate   -- owner, 2026-11-29: "Run the review", then "Run round 2"
      D18 versions rows by role: coder, reviewer, driving tool         -- as proposed
      D19 trials beside Codex only, as a key a project can widen       -- as proposed
    budget: plan review at most r1 and r2, declared in the plan before r1; both run
    review instrument: review_tool.py, reviewer Codex (read-only, its default model,
      effort high), .devtools/project.md "Review instrument"

The owner approved the plan as it stood at SHA-256
`c9956d99493cf04e8b57d37bcb50e590755b8326f85c3bb07a9a785dd1730788`. The bytes this record
binds differ from those in three places, all written to record the ruling: the status
lines, the amendment to the "Authority" paragraph of section 1, and the heading of the
decisions table in section 10. No decision, criterion or rule changed.

## Plan review

The project's plan-review bar is one independent reviewer in a different tool. Two rounds
ran, each with one seat (Codex). One reviewer is one reviewer.

| Round | Brief SHA-256 | Plan as read | Findings | Blocking | Self-inflicted | Verdict |
|---|---|---|---|---|---|---|
| r1 | `832203d1…c85e` | `0df9d9a5…3d0d` | 15 | 13 | 0 / 15 | CHANGES_REQUESTED |
| r2 | `96a42e5e…34dc` | `97f22d4a…99ad` | 17 | 9 | 14 / 17 | CHANGES_REQUESTED |

Every finding of both rounds was reproduced before it was believed; each ledger row says
how. r1: all 15 repaired, marked `(r1 Fn)`. r2: 15 repaired, marked `(r2 Fn)`, and 2
deferred: F9 (a model nobody named) to the owner's ruling on the phase 1 spec's S7, and
F10 (a repair that is a merge) to phase 2's spec, as plan Q8.

**The stop rule of `review-convergence.md` fired on r2.** 14 of its 17 findings attack
text r1's repairs created, which is more than one half, and the same seat's count rose
from 15 to 17 while the blocking share fell. No third round ran, and the declared budget
allowed none. The next instrument is phase 1's corpus and tests.

`review_tool.py status .planning/milestones/agent-quality/notes/reviews` exited 1 when
this record was written, for two reasons:

- It reports the plan and `notes/phase-1-spec.md` as `unreviewed`: both changed after r2
  read them (r2's repairs, and for the plan the ruling marks). **No review opinion covers
  the bytes this record binds.**
- Each of the 30 `fixed` rows has "uncommitted (working tree, 2026-11-29)" under
  "Repaired at", because nothing of this milestone was committed when the rows were
  written. A commit needs the owner's word.

`review.md` of r1 was edited by `review_tool.py sanitize` (two absolute paths replaced),
and says so in its first line; `run.json` keeps the original's digest. r2's needed none.

## Gates run beside the ruling

Not the gate of this record, which is a ruling. Run on 2026-11-29 at `d878631` with only
this milestone's planning files added to the tree:

    $ uv run --no-project --with pytest python -m pytest tests -q
    605 passed, 3 skipped in 1451.62s (0:24:11)
    exit 0

    $ python3 devtools/build_plugins.py --check
    exit 0

    $ python3 plugins/dvt-milestone/skills/components/scripts/components_index.py --check --strict
    exit 0

An earlier run of the suite the same day printed `605 passed, 3 skipped in 587.57s`; its
exit code was not captured, which is why it was run again. The second run took two and a
half times as long because the machine was loaded (a load average above 50 on 18 cores,
from unrelated jobs and from another session running `devtools/ci_local.sh`).

## Boundary -- what this result did NOT establish

- The ruling approves a plan. It establishes nothing about code, which does not exist.
- The phase 1 spec is a draft. Its decisions S1 to S7 are open, and it is not approved.
- Two single-seat rounds are one reviewer's readings, by inspection and read-only
  commands; neither built a fixture repository, ran pytest or ran a coding agent, as each
  review says under what it could not check.
- The bytes this record binds are not the bytes either round read.
- The git behaviour the repairs rely on (`--remerge-diff` on three kinds of merge, the
  trailer reader under pinned settings, numstat against blame) was observed in scratch
  repositories that are not kept. Phase 1's tests are where it is held.
- Whether `qwen` or `kimi` can implement a task brief is not established (plan K7).
- The suite run lives outside history.
- When this record was written, its evidence was not committed. The digests are of the
  working tree's bytes; the commit that carries this record carries those bytes.

## Open questions

- Q1 to Q8 of the plan, section 10, carried to the close sweep; Q8 is owed by phase 2's
  spec.
- S7 of the phase 1 spec (r2 F9), for that spec's owner gate.
- Should the ledgers' "Repaired at" cells be filled with the commit that carries them,
  once there is one? A ledger row may change until its commit; after it, a correction is
  a new record.
