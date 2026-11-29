---
milestone: held-by-checks
station: "plan gate"
skill: start-milestone (dvt-milestone 0.1.7 as installed; the scripts run were the tree's, 0.1.9)
scope: plan
date: 2026-11-29
gate:
  command: "ruling: owner approved .planning/milestones/held-by-checks/notes/held-by-checks-plan.md sha256 7e1a2de5d1af2487d3e133b5904e09718c62c0eda0f7159064a18ce594c97723"
  exit: "n/a -- ruling"
evidence:
  - path: .planning/milestones/held-by-checks/notes/held-by-checks-plan.md
    sha256: 7e1a2de5d1af2487d3e133b5904e09718c62c0eda0f7159064a18ce594c97723
  - path: .planning/milestones/held-by-checks/notes/issues-2026-11-28.md
    sha256: 93f918bb2f981322b4a7ec39d329468369b028da647e543735170c36d4293536
  - path: .planning/milestones/held-by-checks/notes/reviews/plan-r1/BRIEF.md
    sha256: d51426a8b33b1707c39f3465715b1004df5e71a503d491c56681b3fbf41ea942
  - path: .planning/milestones/held-by-checks/notes/reviews/plan-r1/review.md
    sha256: 7635bde9a667772998fe465adf5cdf09d6f43a4bb7d147e0e6763e289d772c45
  - path: .planning/milestones/held-by-checks/notes/reviews/plan-r1/run.json
    sha256: 3560b935c8688c2e7e0daa3dc7d7110fac18f30a3a49ac0152e16b8ac437f60c
  - path: .planning/milestones/held-by-checks/notes/reviews/plan-r1/FINDINGS.md
    sha256: 04b4824f798b7333b64a8b4211704846435a98b4e1fdba9f0d28be6b855b13a1
  - path: .planning/milestones/held-by-checks/notes/reviews/plan-r2/BRIEF.md
    sha256: 78820919afc2c8dcfee19582e6b08439fe06b60912d7255accf58170b5e7e122
  - path: .planning/milestones/held-by-checks/notes/reviews/plan-r2/review.md
    sha256: 5e4058fa2285afe758af6e3c5286c90b680b81595e076ef5612a6d2a3176ed0a
  - path: .planning/milestones/held-by-checks/notes/reviews/plan-r2/run.json
    sha256: 658c192c0f42003795fc659db68c58b08e63d06554a551de105c316385931acf
  - path: .planning/milestones/held-by-checks/notes/reviews/plan-r2/FINDINGS.md
    sha256: 5c9d2c26a37d1d9b2c549ead4d92789321a980c74ec49b1f71677b91b513f5df
  - path: .planning/milestones/held-by-checks/notes/reviews/plan-r3/BRIEF.md
    sha256: 9d4c605b4ce5b2dc367e103f1410138c902e179aadac3a360f5485aa560203b9
  - path: .planning/milestones/held-by-checks/notes/reviews/plan-r3/review.md
    sha256: 05821bca7c2935a825bc108eabafe20f26bafee4c93abd3ef0108ca4beaea363
  - path: .planning/milestones/held-by-checks/notes/reviews/plan-r3/run.json
    sha256: 87e9e62f01030adaa2f8f35b04a23d07e64df5bff07b6dc59efacd71b7a7a9ac
  - path: .planning/milestones/held-by-checks/notes/reviews/plan-r3/FINDINGS.md
    sha256: 3aa0948306692a305066f6a0a1f5ae27b77069b0f72a99e048375391cc711b23
---

# Claim

The milestone plan `notes/held-by-checks-plan.md`, at the SHA-256 above, is approved by
the owner. D1, D2, D16, D18 and D26 were ruled by the owner before the gate; D3 to D15,
D17 and D19 to D25 are ruled at it, each as the plan proposes.

## Gate output (verbatim)

    ruling: owner approved
    artifact: .planning/milestones/held-by-checks/notes/held-by-checks-plan.md
    sha256: 7e1a2de5d1af2487d3e133b5904e09718c62c0eda0f7159064a18ce594c97723
    date: 2026-11-29
    authorization: the owner, in the session that wrote the plan. Offered "Go to plan
      gate" beside "Run round 4", the owner chose "Go to plan gate". To "Do you approve
      the plan with all twenty-one as proposed, or do you want to change any of them?"
      the owner answered "approve".
    scope: the plan, and its decisions D3 to D15, D17 and D19 to D25
    not covered: the phase 1 spec and its decisions D1 to D8; starting a phase;
      pushing, a pull request, merging, tagging, releasing, and anything posted to
      GitHub
    decisions:
      D1  the four issues (39, 40, 54, 55), in one milestone        -- owner, the request
      D2  the evidence lane, as this milestone                      -- owner, the request
      D3  the name: held-by-checks                                  -- as proposed
      D4  one pull request per phase                                -- as proposed
      D5  one plugin version per pull request                       -- as proposed
      D6  the brief guard in the coder's command line, the commit
          check behind it; no Claude Code hook                      -- as proposed
      D7  receipts and decision records committed, under the
          index's folder                                            -- as proposed
      D8  an override is a committed record naming the files and a
          reason; with the phase workflow, also a decision id       -- as proposed
      D9  hooks for new adoptions by default; both examples take
          the index and the pull-request job                        -- as proposed
      D10 the spend check is held by a probe, on request, per mode;
          the transition into Verify asks for a recorded pass       -- as proposed
      D11 a note with no facts file: not ready; a count only where
          the note states one                                       -- as proposed
      D12 the snapshot names the facts file's SHA-256; a mismatch,
          or none named, reads as not ready                         -- as proposed
      D13 the milestone workflow gets the component checks and
          wording; no reader of the spec's reuse table              -- as proposed
      D14 loads made from test files are left out                   -- as proposed
      D15 dev-tools takes its own hooks and require_search          -- as proposed
      D16 registration is a phase-tool command, with the prove
          step's text and a pointer line; the agent registers       -- owner, 2026-11-28
      D17 any number of trials at no cost, each logged; a paid
          trial only with a decision id                             -- as proposed
      D18 a trial is a folder; a branch only on request, in its row -- owner, 2026-11-28
      D19 a receipt lists the modules of the searched checkout; an
          added module must not be among them                       -- as proposed
      D20 overrides for a missing search, a missing rehearsal and
          a project's own command at a commit; none elsewhere       -- as proposed
      D21 the branch check is a setting, off by default, on in the
          phase example                                             -- as proposed
      D22 GND judges every requirement phases 2 to 5 add; required
          only where a requirement is on; a check that cannot run
          refuses                                                   -- as proposed
      D23 takeover reaches its own verdict without GND, on Python
          3.9; the rules where GND is                               -- as proposed
      D24 two kinds of prose fact, verified and bound, shown and
          never deciding ready; the inventory never extracted       -- as proposed
      D25 a trial is a GND experiment and the phase tool's row;
          with no GND, the row alone, marked                        -- as proposed
      D26 the latest GND tag on GitHub, pinned per phase after a
          run (v0.5.2 today)                                        -- owner, 2026-11-29
    execution: auto=false. Each phase spec and the close stop for the owner.
    budget: plan review at most r1 and r2, declared in the plan before r1; both run.
      r3 was run on the owner's word ("Run round 3"), outside that budget. r4 was
      offered beside the gate and not run.
    review instrument: review_tool.py, reviewer Codex (read-only, effort high),
      .devtools/project.md "Review instrument"
    commits: after the ruling the owner said "Commit the working tree changes with a
      sensible message." The plan, the issues as read, the phase 1 spec and the briefs,
      reviews and run files of the three rounds are at 771928b on
      claude/open-issues-bf5deb. The ledgers, which name that commit, the README and
      this record are in the commit after it. Nothing is pushed.

## Plan review

The project's plan-review bar is one independent reviewer in a different tool. Three
rounds ran, each with one seat (Codex). One reviewer is one reviewer.

| Round | Reviewed brief SHA-256 | Plan it read (SHA-256) | Findings | Blocking | Verdict |
|---|---|---|---|---|---|
| r1 | `d51426a8…a942` | `133d3326901c0694…` | 20 | 13 | CHANGES_REQUESTED |
| r2 | `78820919…e122` | `c5f32479d27cbb0b…` | 17 | 6 | CHANGES_REQUESTED |
| r3 | `9d4c605b…03b9` | `53f9bf2f9b9f64bc…` | 16 | 11 | CHANGES_REQUESTED |

- Every finding of every round was reproduced before it was believed and is disposed
  `fixed` in its round's ledger, with the reproduction. The classes were assigned at
  disposition, not by the reviewer: r1, 13 blocking, 4 hardening, 3 completeness; r2, 6,
  6 and 5; r3, 11, 4 and 1.
- All 53 rows name `771928b` under "Repaired at": the one commit that holds the plan
  and the spec as approved, with the repairs of all three rounds. The repairs were made
  in the working tree on 2026-11-28 and 2026-11-29 and were not committed round by
  round, so no commit holds the bytes as any one round left them.
- Between r2 and r3 the plan was amended on the owner's direction to have GND judge the
  checks of phases 2 to 5. r3's question was narrowed to that amendment. Fourteen of
  its 16 findings attack text the amendment wrote; two (F13, F16) attack text a repair
  after r1 or r2 wrote. The self-inflicted ratio of r2 was not counted.
- r3 built nine rules of its own and had the installed GND judge them, and reported no
  check the plan assigns to a GND rule that the rule language cannot express.
- r2's F7 and r3's F5 were each reproduced in part: the part not run here is said in
  the ledger row.
- Each `review.md` was passed through `review_tool.py sanitize`, which replaced absolute
  paths of this machine and says so on its first line. The digests above are of the
  sanitized files; each `run.json` holds the digest of the reviewer's original
  (`a139ad57…3186`, `f46e39e7…5b0c`, `b25b1df8…301a`). `review.log` is kept out of
  history by `.gitignore`.

`review_tool.py status .planning/milestones/held-by-checks/notes/reviews`, after the
ledgers named `771928b`, exited 1 with no ledger problem and reported these three files `unreviewed`,
since each changed after r3 read it:

    unreviewed: .planning/milestones/held-by-checks/README.md (changed since .planning/milestones/held-by-checks/notes/reviews/plan-r3 read 7b2c7d571ce9)
    unreviewed: .planning/milestones/held-by-checks/notes/held-by-checks-plan.md (changed since .planning/milestones/held-by-checks/notes/reviews/plan-r3 read 53f9bf2f9b9f)
    unreviewed: .planning/milestones/held-by-checks/notes/phase-1-spec.md (changed since .planning/milestones/held-by-checks/notes/reviews/plan-r3 read 8abfa3d42d98)

No review opinion covers the repairs made after r3, the ruling on the GND version (D26),
the changed rows D20, D24 and D25, or the rulings written into the plan.

## Boundary -- what this result did NOT establish

- The ruling approves a plan. It establishes nothing about code, which does not exist.
- It does not approve the phase 1 spec (`notes/phase-1-spec.md`, at
  `0152eb3f5a7fe369a3804b4c0c39e4311f208fbb9b16baa21e3129f5526eeac5` when this was
  written), whose decisions D1 to D8 are open. Phases 2 to 6 are outlines.
- The plan bytes this record binds are not the bytes any round read.
- Three single-seat rounds are one reviewer's readings, under a read-only sandbox. By
  its own account r3 could not run the full suite, `ci_local.sh`, a new adoption or the
  generated-filename round trips, and could not replay the three trials.
- The trials of the plan's section 3 ran on hand-made facts and a throwaway checkout in
  the session's scratch folder. Their files are not in the repository and no phase may
  cite them. The first went through `judge` without diagnostics; through
  `rules_check.py check` an `any_of` rule is refused at GND 0.5.1 and 0.5.2 until the
  script reads report version 17.
- How well an agent extracts a note's prose is unmeasured (plan Q7).
- The baseline suite run (605 passed, 3 skipped, exit 0, at `d878631`) lives outside
  history.
- One thing was posted to GitHub, on the owner's word: GR-D13, vasiloglou/gnd-public
  issue 357. Nothing was posted to vasiloglou/dev-tools; no issue there was commented
  on, labelled or closed. Nothing is pushed.
- The full test suite and `devtools/ci_local.sh` were not run for these two commits,
  which add files under `.planning/` only. They are due before a push.

## Open questions

- Q1 to Q3 and Q5 to Q10 of the plan, section 10, carried to the close sweep. Among
  them: what becomes of GR-D13 (Q6), and whether the checks dev-tools already has
  should move to rules (Q9).
- The component index lists 2 of its 12 entries as older than their code
  (`handoff.notes`, `sync.copies`). Phase 2 rereads the first; a review of the index
  stays offered and not taken up.

## Refuted premises

- "GND judges facts and does not gather them" (the agent, at the first plan gate,
  2026-11-28). Refuted by the owner and by GND's own `gnd-extract` skill; a hand-off
  note's prose was then read into facts and verified (plan section 3, second trial).
- "The leaving side extracts the note, with no new inventory format" (the agent's
  outline of 2026-11-29). Refuted by the plan's own S0.7 and by issue 40: what a script
  rendered is not read back by an agent (plan X9, S0.8).
- "The phase 3 check runs on GND as tried" (the first trial's result as first
  reported). Refuted in part by review `plan-r3`, F1:
  `.planning/milestones/held-by-checks/notes/reviews/plan-r3/review.md`, SHA-256
  `05821bca7c2935a825bc108eabafe20f26bafee4c93abd3ef0108ca4beaea363`. The rules judge as
  expected through `judge`; the shipped `check` command refuses the report.
- "A hand-off or a trial closes with `gnd exp`'s defaults." Refuted by `plan-r3`, F11:
  the default kind, `codegen`, does not close without a conformance file.
- "The five loads of issue 39's table can be read under the issue's own rule, a path
  built from literals." Three of the five build the path from a setting (plan X1 and
  section 3, baseline).
