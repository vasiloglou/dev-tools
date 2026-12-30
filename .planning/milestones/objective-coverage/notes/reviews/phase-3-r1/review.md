All 211 SHA-256 values in the brief match the files I read. Nothing under review was executed: every finding below comes from reading the code and needs a confirming run on `beast-3`. The only commands I ran were `shasum`, read-only `git`, and one independent hash recomputation.

## Findings

F1. **Blocker, by reading. A scope-changing plan ruling committed without its DEC row can never be superseded.** `skills/phase/process-phase/scripts/milestone_state.py:1037-1042` and `:986-995`.
- **What is wrong:** `objective_history` replays `scope_transition` for every earlier eligible ruling, not only the latest. The DEC row must already exist in the first parent of that ruling's commit, so it cannot be added afterwards.
- **Breaking input:** ruling 1 approves declaration A. Ruling 2 is reviewed and drops `comparisons` with no DEC row. Ruling 3 is reviewed and restores declaration A.
- **Returned:** `setup` at ruling 3 still refuses with `pending comparisons: restore the original approved objective declaration or restore committed scope rulings`, raised from the replay of ruling 2.
- **Expected:** acceptance, since the original scope is back in force and nothing completed under ruling 2. The message's own first remedy is exactly what was done.
- **Baseline:** at `3a1c0da0` the loop compared only the first anchor with the current declaration, so ruling 3 recovered.
- **Consequence:** one mistaken delegated ruling, the failure #323 is about, leaves the milestone refusable only by rewriting Git history. `amend_comparisons` hides this because every negative case ends in `git reset --hard` (`tests/test_objective_coverage.py:1026,1032,1039`).
- **Reproduce:** in `amend_comparisons`, after the first refused `rule(delegated)`, skip the reset, restore the original declaration, run `triage_round(p, 3)` and `p.rule(3)`, then `p.unit("setup")`.

F2. **Blocker, by reading. A historical ruling with any review fault other than a missing round now blocks every later ruling.** `skills/phase/process-phase/scripts/milestone_state.py:919-925`.
- **What is wrong:** `reviewed_objective_ruling` skips a ruling only when the message is exactly `plan review: missing plan-r1`. Every other `PLAN_REVIEW` text is re-raised. The baseline skipped all but three Git and system messages.
- **Breaking input:** ruling 1 carries a `dvt-objectives` line and a `plan-r1` review, but the plan was edited after review and ruled without `dvt-plan-delta`. Ruling 2 follows a `plan-r2` review of the current plan.
- **Returned:** `setup` at ruling 2 refuses with `plan review: account for reviewed and ruled digests with dvt-plan-delta`, which is ruling 1's fault.
- **Expected:** `plan_approved`, as `test_new_ruling_can_supply_missing_review` already expects for the missing-round case.
- **Consequence:** case 5 asks to "distinguish a genuinely unapproved correction". The code distinguishes only "no review at all". Records are never edited after commit, so there is no recovery.
- **Standing check:** this is a branch on one literal message this project renders itself (`review_tool.py:4089` and `:4018` both produce it).
- **Reproduce:** copy `test_first_valid_ruling_anchors_corrected_plan`, make the first ruling a reviewed plan edited after review with no delta, then add a second reviewed ruling.

F3. **Blocker against spec §4, by reading. The offline journey never launches a review through the grant.** `tests/test_auto_close.py:76,193,247`, `tests/test_auto_close_runner.py:96-100,118`, `tests/test_review_tool.py:3336-3360`.
- **What is wrong:** all four reviews come from `fixture_round`, whose docstring says "never dispatch". It renders a real brief, then writes `review.md`, `FINDINGS.md` and `run.json` itself.
- **No action is invoked:** `Owner.ready` asserts `not self.lab.log.exists()` at every stage, so no permissioned review, capture or commit runs in the whole journey.
- **The coverage assert is circular:** `ready` reads review subjects and `calls` from `self.lab.terms`, which the test set at `:74-76`. It does not read anything the installation returned.
- **The two tracks never meet:** `auto-intake.md` is hand-written by `plan()` and `AutoProject.decide`. The recorded intake receipt is never appended to it.
- **Consequence:** a second prompt, an exhausted review budget or a stall in a required review launch cannot fail `devtools/auto_close.py`. The summary line "1 prompt each, 4 reviews each" means one intake question and four fixture-written folders accepted by native gates.
- **Why it is avoidable:** `test_a1_fresh_delegation_and_real_actions` already launches an offline review under a grant with `lab.packet`, `lab.authorize` and `lab.invoke`, and sees the balance fall.
- **Reproduce:** set the review budget in `Owner.__init__` to `calls=1`. Expected: the journey fails at the second review. Predicted: only the test's own `>= len(REVIEWS)` assert notices.

F4. **Blocker against spec §4 and §8, by reading. Case 5 and two bindings of case 4 have no executed case.** `tests/test_objective_coverage.py:1181-1193`.
- **What is wrong:** `test_scope_at_close` calls only `roadmap_scope`, `milestone_scope` and the runner. `tests/test_objective_repairs.py` is unchanged in the range. No test in the diff reaches the following changed code:
  - `recover_source` for decorated or repairable malformed declarations (`milestone_state.py:861-883`);
  - the narrowed `reviewed_objective_ruling` (`:914-926`);
  - `roadmap_delegation_applies` for groups and ranges (`phase_tool.py:8989-8998`);
  - `roadmap_stage_branch`, the repair of phase-2-r4's deferred branch finding (`:8881-8893`);
  - a three-ruling chain with a missing intermediate row, and the comparisons decision offered for proposals (case 4).
- **Consequence:** the approved selector exits 0 without proving case 5, and the first two findings above sit in exactly this untested code. The standing rule "a script change comes with a test" is not discharged for these five functions.
- **Reproduce:** search the range's test diff for `branch --set`, a trailing-comma declaration, or a delegated row naming several phases. There are none.

F5. **Optional hardening, by reading. The delegated-range matcher is fitted to a word list.** `skills/phase/process-phase/scripts/phase_tool.py:8989-8998`, consumed at `:9018` and `:9056-9058`.
- **Fail-open input:** register row `Approve plans from phase 2 onward` with a delegated label, checked for phase `03`. The function returns False, because the remainder has no digit and none of `all`, `every`, `phase(s)`. It should return True. `phase 2 and later` and `phase 2+` behave the same.
- **Consequence:** a manual `objective-source` row is accepted without independent comparison although the register delegates this phase.
- **Fail-closed input:** any delegated row with no phase number, such as `Adopt incremental GND`, now returns True. The baseline ignored it. Manual confirmation is then refused for every phase with a message that names no row.
- **Why optional:** the documented delegation form is the log note with an explicit `phase` field, which is read correctly.

F6. **Optional hardening, by reading. An outcome whose behavior contains a pipe cannot be changed by the owner.** `skills/phase/process-phase/scripts/phase_tool.py:2151-2153` and `:2167-2168`.
- **What is wrong:** `scope_rulings` discards the cells `_prove_lines` already parsed (which unescape `\|` at `:5072-5074`) and re-splits with `decision_cells`, which keeps the backslash. This is a second matcher for something an existing helper does.
- **Breaking input:** behavior `Compare A | B outputs`. Unescaped, the row has seven cells and `owner_row` rejects it. Escaped, cell 3 reads `old: Compare A \| B outputs -> new: removed` and does not equal the expected description.
- **Returned:** `pending comparisons: scope_change_valid ...` for an exact owner row. Expected: acceptance.
- **Same class:** a behavior with trailing whitespace or a line break also has no acceptable row.

F7. **Optional hardening, by reading. The release dependency pin has no PR-time check and the guide names the wrong trigger.** `devtools/release_plugins.py:54,261-270`, `CONTRIBUTING.md:311-318`, `.github/workflows/gates.yml:167-169`.
- **What is wrong:** `AUTO_CLOSE_DEPS_SHA256` fingerprints 16 files, including `tests/test_tools.py`, `tests/test_review_tool.py` and `devtools/sync.py`. The PR job runs the runner unpinned, and `devtools/ci_local.sh` checks only the parity pins. The guide says to refresh "after refreshing any parity pins".
- **Consequence:** an ordinary PR that edits any of the 16 files passes Phase checks. The next `release_plugins.py tag --dry-run` stops with `auto close: unreviewed committed dependencies`, naming no file.
- **Reproduce:** append a comment to `tests/test_tools.py`, commit, and run the tag dry run on `beast-3`.

## What I checked and found true

- **Approval chain.** The receipt binds the plan, plan record, spec, ruling and `auto-intake.md` digests I recomputed. The cases digest in the ruling matches. The amendment only adds seven paths and sets `previous`. Every changed source file is inside the approved paths.
- **PR 336 and 337.** PR 336 is an ancestor. PR 337 is not an ancestor, as the ruling says. Its five files are byte-identical to `0aeac973`, and its `unchanged_since` hunk, test and `docs/milestone.html` text are present. `PLUGIN_VERSION` is 0.3.25, above the released 0.3.24.
- **Merge replay.** `unchanged_since` compares every ancestry-path descendant tree with the landing, so an edit-and-revert or a discarded side-branch edit is seen.
- **Scope rulings, fail-open direction.** I found no path that drops or weakens an outcome without a row. The row must predate the gate commit, stay byte-identical at the replay revision and at `scope_head`, be unique per marker and per DEC id, and carry `owner approved`. A declaration change with no outcome change is refused. Close compares the full current scope with what completed v3 phases proved.
- **GND consumer.** `scope_change_valid` is declared in the shipped pack and consulted through `judge_phase_facts`. The reversed-rule control runs in both workflows. An unavailable judge raises a refusal.
- **Roadmap replay.** `RoadmapScope` refuses a changed declaration under an unchanged plan-set id, a dropped binding, and a changed pointer on non-transition commits.
- **Runner.** `validate_junit`, `validate_reports` and `validate_receipt` reject a missing provider, a skip, an extra child element, duplicate terminal evidence, zero digests and wrong types. Timeouts nest as 720 s, 780 s, 15 min and 25 min. Reports are written only after every assert.
- **Workflow.** Anchors are defined before the `minimal` job uses them. The job runs on every `pull_request` with no path filter and no `continue-on-error`.
- **Release pins.** `AUTO_CLOSE_SHA256`, the parity pins, `WORKFLOW_SHA256`, `CASE_SHA256` and `phase_tool.sha256` equal the brief's hashes. My independent recomputation of the dependency fingerprint from HEAD blobs gives `0789b8eb…160c`, the committed value. `INPUTS` is read with `ast` and never imported.
- **Docs.** The example DEC rows in the skills and both HTML pages parse to the six cells `owner_row` requires.
- **Matchers tried, by reading only:**
  - `recover_source` comma stripper: a quoted comma before `}` is preserved; an escaped `\"revision\":` inside an excerpt does not match the fallback.
  - `roadmap_delegation_applies`: `phase 2-4`, `phases 2 to 4`, `phase two and three` and a list-valued note phase all apply; the failures are in F5.
  - `scope_rulings`: a row split by U+2028 is rejected; backticks survive; the pipe case fails as in F6.
  - `FINDING_LABEL` and `declarations`: this answer follows them.
- **Style, no consequence.** `milestone_state.py:1483-1485` cannot fail, because `check_stage_results` returns `outcomes=assigned`. The rewrap of four paragraphs in `skills/phase/process-phase/SKILL.md` changes no words.

## What I could not check, and why

- **Any execution.** The brief forbids tests, builds and reviewed code on this Mac, so all seven findings are predictions.
- **Measured scenario time.** I found no recorded duration to compare with the 720 s bound.
- **Release export closure.** By reading, `INPUTS` covers the import chain and the two import-time `cases.json` reads. Only `test_the_first_release_tags_the_version_in_the_tree` on `beast-3` proves the materialized folder runs.
- **Hosted enforcement.** No PR has run the new step. Whether `setup-uv` exposes `gnd` to the step and whether Phase checks is required are unverified, as the plan itself says.
- **Generated plugins.** I compared hashes of the paired copies in the brief but did not run `build_plugins.py --check`.
- **Archive content.** I did not read the roughly 230,000 lines of `.planning/reviews/pr-*` that arrived with the merge of main, beyond their hashes.

VERDICT: CHANGES_REQUESTED
