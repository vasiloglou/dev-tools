No hash differs: all three files match the brief's SHA-256 values at `4ab142d04690`. The plan is close, but phase 1 as specified does not yet deliver what the plan assigns to it, so the verdict is changes requested.

## 1. Findings

**F1. Phase 1 does not resolve the questions the plan hands it, and C3 depends on them.** (plan `:38`, `:54`, `:105`; spec `:11–17`, `:77`, `:91–100`)
- **What is wrong:** Plan `:105` says phase 1 resolves which installed paths preserve request and model identity, how interactive clients expose phase boundaries, and which fields survive failed and resumed runs. Plan `:38` makes the choice of capture mechanism depend on what "phase 1 demonstrates". The spec's obligations table carries none of these, no check F1–F8 covers them, and the pilot is limited to read-only metadata with no live run (`:77`).
- **Consequence:** Phase 1 can close with C1 met while no live usage event or interactive phase boundary has been observed. C3's "one named, working interactive path for each assistant" then has no named path until the phase 3 spec, and its feasibility is first tested there.
- **To reproduce:** Search the spec for "interactive", "boundary" or "resume" outside the F2 fixture row. Reading only.

**F2. The expected-row shape cannot express the results F3 and F4 require.** (spec `:53–73`, `:95–96`; plan `:11`)
- **What is wrong:** F3 expects jumps to be "flagged", and F4 expects a binding to be "local to the matching event" across two simultaneous runs. The row shape has no flag or status field, and no run, session or event identity. It also lacks the source version, evidence grade and timestamp that plan `:11` says must be preserved.
- **Consequence:** The answer key can only hold token sums and three basis fields. A runner that sums correctly but flags nothing, or assigns usage to the wrong run with the same totals, matches the key.
- **To reproduce:** Compare the JSON at `:53–71` with the expected results at `:95–96`. Reading only.

**F3. The negative control tests the comparison, not the derivation.** (spec `:75`, `:99`; plan `:52`)
- **What is wrong:** F8 alters the expected output and expects exit 1. A runner that emits a stored table and ignores the inputs passes F1–F4 and F8. Nothing says how the key is "independently" computed when the same author writes both.
- **Further gap:** F5–F7 sit outside the runner. F6's "verified formula" has no verifier. F7's sentinel exists only in synthetic inputs, so it cannot show that pilot output from real traces is clean.
- **Consequence:** Claim C1 ("measures executable source contracts") holds for the F1–F4 token sums only, and only as far as the comparator.
- **What to consider:** Add a control that mutates an input and expects a mismatch, and an allowlist check on pilot output fields.
- **To reproduce:** Reading only; the corpus and runner do not exist yet.

**F4. The spec submitted for its owner gate lacks the commands it says it must contain.** (spec `:3`, `:89`; plan `:86`)
- **What is wrong:** Both documents require exact commands, sample bounds and expected results "in the submitted spec". The spec's status is "Awaiting owner review" and it holds none of them. Plan `:86` also names "F1–F7", while the spec has F1–F8 and the liveness control C1 requires is F8.
- **Consequence:** The spec cannot be approved as it stands. The bytes that add the commands and the pilot window will be unreviewed, and the plan's review budget (`:103`) ends with this round.
- **To reproduce:** Search the spec for a command. There is none.

**F5. The replay inputs have no named home, retention rule or reader.** (plan `:44`, `:46`, `:89`)
- **What is wrong:** Replay depends on "retained allowlisted normalized observations" that are private and untracked. No phase says where they are kept, how long, or whether the close reviewer may read them. The shared report holds only aggregates and a manifest digest.
- **Consequence:** Claim C4's replay can be run only on the machine that holds the records. The close reviewer can confirm a digest but not a total, and removing the worktree would lose the evidence.
- **To reproduce:** Reading only.

**F6. Section 9 does not verify what C3 requires.** (plan `:54`, `:88`; `review_tool.py:539–547`, `:758`)
- **What is wrong:** The criterion requires an interactive path per assistant, a phase-crossing session, the reviewer launch path, failure, interruption, resume and two concurrent worktrees. The verification row tests "normal supported entry points" and names none of these.
- **Reviewer path:** The Claude reviewer's stdout is `review.md`, whose hash the helper pins. The Codex reviewer runs with `--ephemeral` and its log is ignored by `.gitignore:7`. Capturing reviewer usage therefore changes the review helper's record format and needs a plugin release; the plan does not say so.
- **Consequence:** Phase 3 can show its section 9 evidence without exercising the cases that make claim C3 true.
- **To reproduce:** Read `:54` against `:88`, and the helper lines above.

**F7. The Q6 choice is not in the decisions the owner rules on.** (plan `:20`, `:40`, `:95–101`; `agent-quality/008-close.md:117`)
- **What is wrong:** Q6 reopens "once comparable billing units and an authoritative source are chosen". Sections 1 and 2 propose both, but D3 says only "optional dated API-equivalent amounts".
- **Consequence:** A ruling recorded against D1–D5 does not expressly record the unit, the two price authorities or the reopening itself.
- **To reproduce:** Reading only.

**F8. The inventory of known-missing runs covers Codex reviewers only.** (research `:15`, `:17`; plan `:53`)
- **What is wrong:** There are 113 tracked `run.json` files. 50 are the Codex `--ephemeral` runs the note counts; the other 63 name the Claude reviewer. The note's Claude scan read only the primary checkout's project directory, where three traces survive, while its Codex scan also matched worktrees.
- **Consequence:** If phase 2 builds its denominator the way the research did, Claude reviewer runs with expired transcripts are missing from both the usage and the gap count.
- **To reproduce:** `git ls-files .planning | grep 'run.json$' | wc -l` gives 113; adding `| xargs grep -l '"reviewer": "claude"' | wc -l` gives 63. I did not check the states of those 63.

**F9. Style, no observable consequence on the plan.**
- `.devtools/project.md:85–86` says there is no `.devtools/review_tool.settings.json`. An untracked one now exists and sets the Claude model for this round.
- Plan `:27` still words the obligation as "cost of work to date", although C2 and the Goal now say observed subtotal.
- The spec lists F8 before F7.
- C2's "fresh checkout" intake has no stated expected result. Traces are matched by working directory, so a fresh checkout matches none.

## 2. Checked and found true

- **C2 as written:** plan `:53` requires dates, hosts, labelled roots, observed and inventory-backed counts, unknown completeness, and both review locations.
- **Ephemeral census:** 50 tracked completed Codex runs with `--ephemeral` (39 milestone, 11 pull-request), all `done` with exit 0, none with a sibling `review.log`.
- **Helper citations:** `review_tool.py:539` launches `codex exec --ephemeral`, and `.gitignore:7` ignores review logs.
- **C3 as written:** plan `:54` requires both interactive paths and the reviewer path, and makes any reduction an owner ruling.
- **Pricing basis:** plan `:40` names the unit, both vendor schedules and the stored fields. All 14 cited URLs return HTTP 200; I did not read their content.
- **Component claims:** the five named components exist. Searches for `usage`, `telemetry` and `token` find no token importer, and `git grep` for the five field names under `skills`, `devtools` and `tests` returns nothing. The index check with `--check --strict` exits 0.
- **Standing rules:** the spec discharges the seven rules and the plan's five section 0 rules by name.
- **Arithmetic:** the Claude subtotal adds up to 4,922,549.
- **Review budget:** it is declared in the plan's own bytes (`:103`), as the convergence rule requires.
- **Prior findings:** plan-r2's F1–F8 each have a corresponding change in these bytes.

## 3. Could not check

- The pilot's trace counts (117 rollouts, 16 of 17 identities, 2,454 snapshots, 151 rows into 78 pairs). They come from local traces outside the repository that may hold private content.
- Whether the cited documentation supports the behaviour claimed for it. I checked only that the pages respond.
- Whether Claude Code request telemetry can be captured locally without a collector process, which bears on D4 and on F1. This needs a live run.
- Whether the staleness the plan reports for the `coders.attribution` description is real. I did not compare it with its source.

VERDICT: CHANGES_REQUESTED
