Hashes match; I've checked the review records and the Q6 text. Here is the review.

---

The three files match the brief's SHA-256 values at `3540719c0668`: plan `03ada4a5…`, research `6b983ffb…`, spec `7ae9c053…`.

## 1. Findings

**F1. The plan reopens Q6 without meeting Q6's own condition for reopening.** (`development-token-accounting-plan.md:20`, `:57`; `phase-1-spec.md:83`)
- **What is wrong:** The agent-quality close says Q6 reopens "once comparable billing units and an authoritative source are chosen" (`.planning/milestones/agent-quality/008-close.md:117`). The plan does neither.
  - It names no rate source: line 40 says only "a versioned rate source", and spec D3 hands the rate table to phase 4.
  - It says token units are not comparable across vendors: "vendor tokenizers differ" (`:40`).
  - Yet the phase 1 obligation is "Compare reported token buckets by tool and model" (`:24`), and line 57 says Q6 is "discharged only for supported sources and coverage" without saying what that discharge checks.
- **Consequence:** The owner would approve reopening Q6 at this gate while the comparable unit and the price authority stay unchosen until phase 4. Close then has no stated test for whether Q6 is discharged. Cross-vendor token totals could be presented as comparable even though the plan says they are not.
- **To reproduce:** Read the lines above. This finding comes from reading only.

**F2. C1's checks have nothing to test, so they cannot fail.** (`phase-1-spec.md:87`, `:91–94`, `:101`; plan `:52`, `:86`)
- **What is wrong:** Phase 1 adds no reader, importer or product test (spec lines 87 and 101). Checks F1–F4 compare "hand-calculated bucket counts" with an answer key the same author writes for synthetic inputs.
  - No code turns the inputs into the expected rows.
  - The plan's claims of "fixture liveness" (`:86`) and "Prove which source shapes are safe to import" (`:52`) have no executable subject.
- **Consequence:** F1–F4 come out green whatever the corpus holds. A wrong reading of Codex's inclusive input, or of a resumed Claude session, passes phase 1 and surfaces first in phase 2. The real gate for C1 is the owner reading prose.
- **To reproduce:** Look in the spec for any command or code that consumes `notes/phase-1-corpus/inputs/`. There is none. Reading only.

**F3. The plan and the spec disagree on when the phase 1 commands are fixed.** (plan `:86`; spec `:87`)
- **What is wrong:** The plan says exact commands "will be written into the owner-approved spec before the trial". The spec says "Pin exact read-only commands and the sample bounds before the verification run", which is after its owner gate. The spec under review holds no commands.
- **Consequence:** The owner approves a spec whose verification commands and sample bounds are not yet written. That is the opposite of what the plan's section 9 promises.
- **To reproduce:** Read both lines and search the spec for a command. It has none.

**F4. The pilot cannot be fixed before its outcome is seen, because the outcome is already published.** (spec `:75`; research `:15`)
- **What is wrong:** The spec asks that the pilot's scope be designed and pinned "before examining the selected outcomes". The research note already reports them for the same machine and window: 117 rollouts, 16 of 17 identities, 2,454 snapshots, 4.92 M Claude tokens.
- **Consequence:** F5 ("repeatable in-scope coverage counts") will be measured on a sample whose selection rules can be tuned to the known result. The "pinned before examining" control is not real for this pilot.
- **To reproduce:** Compare the two lines. As a side check, I re-added the Claude subtotal: 156 + 4,632,979 + 219,424 + 69,990 = 4,922,549, which matches the note. More than 94% of it is cache reads.

**F5. C2 can be met with a "cost-to-date" that cannot be defended.** (plan `:5`, `:36`, `:53`, `:57`)
- **What is wrong:**
  - The Goal promises "a defensible cost-to-date".
  - C2 asks for a "bounded dev-tools cost-to-date baseline" but sets no coverage floor and no required denominator.
  - The plan's own rule is that a history without a run inventory has unknown completeness (`:36`), and interactive sessions have no run inventory.
  - The pilot found Claude Code traces only for 5 December and Codex rollouts only for 3–5 December.
  - Tracked review records go back to at least 29 November 2026; one Claude `run.json` finished at `2026-11-29T21:03:45Z`.
- **Consequence:** C2 passes with a report that may cover a few days of a project that spans weeks, labelled "cost-to-date". An owner reading the C2 deliverable would over-read it.
- **What to consider:** Either rename the C2 deliverable to an "observed subtotal with coverage", or require a stated denominator (for example review rounds, phases, or active days with any trace) for every dev-tools figure.
- **To reproduce:** Reading, plus the run.json date above. I did not list trace directories outside the repository.

**F6. C3 can pass with interactive sessions left unattributed.** (plan `:54`, `:103`)
- **What is wrong:** C3 accepts "Report any surface that produces no supported usage". Line 103 leaves open how interactive clients expose phase boundaries. The plan therefore lets C3 close with interactive Claude Code and Codex sessions unsupported.
- **Consequence:** For dev-tools, those sessions carry planning, specs, orchestration and repair, and the research note says a whole-session binding fails when a session spans phases (research `:7`). Without them, per-phase totals for new work could leave out most of the measurable effort, and the gate would still exit clean.
- **What to consider:** The owner should rule at the plan gate whether interactive phase binding is required for C3 or is an accepted residual.
- **To reproduce:** Reading only.

**F7. The list of known-missing runs leaves out the pull-request review rounds.** (research `:17`; plan `:53`)
- **What is wrong:** The research note counts "39 completed Codex milestone reviewer records" launched with `--ephemeral`. That count is right, but tracked `run.json` files hold 50 completed `--ephemeral` Codex runs. The other 11 are pull-request review rounds under `.planning/reviews/` (pr-37 to pr-53). None of the 50 has a `review.log` beside it.
- **Consequence:** If phase 2 builds its "known missing runs" inventory the way the research did, the missing-run denominator is 11 too low (22%). It also has no rule yet for the untracked `.planning/reviews/pr-78*`, `pr-82*` and `pr-85*` rounds.
- **To reproduce:**
  ```
  git ls-files .planning | grep run.json$ | xargs grep -l -- --ephemeral | wc -l   # 50
  …| grep -c milestones                                                            # 39
  ```
  All 50 have `"state": "done"` and `"exit": 0`. `review_tool.py:539` launches `codex exec --ephemeral`, and `.gitignore:7` ignores `.planning/**/review.log`.

**F8. The pinned inputs for replay are not reproducible by anyone except the owner.** (plan `:14`, `:44`, `:89`; spec `:95`)
- **What is wrong:**
  - Phase 4 requires "Replay reproduces the same report from pinned inputs".
  - F5 requires counts that repeat "for the same source snapshot".
  - Raw traces stay local and untracked, Claude Code deletes transcripts on its cleanup period, and Codex moves rollouts to an archive.
  - No phase defines how the snapshot is pinned (for example a manifest of input digests, sizes and paths), where it is kept, or who can re-run it.
- **Consequence:** At the phase and close reviews, the independent reviewer cannot re-run the dev-tools figures. Once the traces age out, the owner cannot either. The "replay" gate then holds only for fixtures.
- **To reproduce:** Reading only.

**F9. Style, no observable consequence.**
- C1 says "provider contracts" in the plan (`:7`) and "source contracts" in the brief. The spec reads as source contracts, which is right.
- The plan never names `review_tool.py` as a capture point for phase 3, although it is the largest Codex surface whose usage is known to be lost. Adding `--json` there would be the obvious first binding.

## 2. Checked and found true

- The SHA-256 of all three files matches the brief.
- The plan's "seven standing design rules" (`:16`) match `.devtools/project.md:92–106`. The spec discharges all seven by name, together with the plan's five section 0 rules (`phase-1-spec.md:19–34`).
- Q6's text and its delegated ruling are quoted correctly as "elapsed time retained" (`008-close.md:117`).
- The research's "39 milestone records with `--ephemeral` and zero `review.log`" holds exactly as scoped (but see F7).
- `review_tool.py:539` uses `codex exec --ephemeral`, and `.gitignore` ignores review logs, as cited.
- The Claude bucket subtotal adds up to 4.92 M.
- Section 0's disjoint buckets, unknown kept as unknown, the unassigned bucket and the separate money bases run through sections 2, 6 and 9 and spec F1–F7 without contradiction.
- Plan-r1 failed (`run.json` exit 1, a 35-byte `review.md`), so the plan's status "Independent plan review has not run" is accurate for these bytes.

## 3. Could not check

- The pilot's Codex and Claude Code observations: 117 rollouts, 16 of 17 identities, 2,454 snapshots, 151 rows into 78 pairs. They live in local traces outside the repository, which can hold private content, and the brief covers the repository only.
- The external documentation behaviour cited in the research note (Codex `exec --json`, the `claude_code.api_request` attributes, `cleanupPeriodDays`, the Codex duplicate-event issue). I did not fetch them.
- Whether Claude Code's `api_request` telemetry can be captured locally without a collector process, which bears on decision D4. This needs a live run.

VERDICT: CHANGES_REQUESTED
