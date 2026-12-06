# Plan review plan-r1: the reachability-evidence milestone plan and phase-1 spec

Both files match the brief's SHA-256 values at `c4776d7`, so this review reads the bytes the brief names. I wrote nothing in the repository. My only write was the plan-mode scratch file outside the repository. Every command I ran was read-only.

**Recommended owner ruling: changes requested.** The plan's direction is sound, but four decisions that change what the gates decide (F1–F4) need to be in the plan before the plan gate. F5–F7 can be settled in the phase-1 spec.

## 1. Findings

### Plan blockers

**F1. The phase gate and the PR gate find different subjects, and phase evidence goes stale under the PR gate.** Blocking.
- **Where:** `reachability-evidence-plan.md:25`, `:29`, `:35`, `:61`.
- **What is wrong:** Growth is counted "from the phase base to head or PR merge base to head", and evidence is bound to "the base commit". A milestone PR spans several phases, so a function can stay under 30 lines in every phase and exceed 30 across the PR.
- **Consequence:** The PR gate fails while every phase gate passed. Even when both gates find the same subject, the phase's evidence names the phase base, not the merge base, so the PR gate rejects it as stale. Line 29 has a second cause: roots "agreed in the phase spec" against "project defaults" for PRs. Narrowed roots are a failure case in §9, so the PR gate would also reject phase evidence collected under spec-agreed roots.
- **Effect on the goal:** This contradicts line 5, which requires the same missing or stale evidence to fail both gates. Line 61 tests agreement only on "the same fixture", where phase base and merge base are the same commit.
- **Reproduced on real history:** `Extraction.statement` in `skills/components/scripts/python_reach.py`, from `9a2195a^` to `3660b2d`:

  | Comparison | Added code lines |
  |---|---|
  | Each commit separately | 23, 11, 0, 27, 4 |
  | Whole range | 49 |

  With one phase per commit, no phase gate triggers and the PR gate does.
- **Needed:** The plan should say what binds evidence, for example the subject plus its digests at base and head rather than the base commit. It should also say whether the phase gate also counts from the milestone base, and which roots the PR gate checks phase evidence against.

**F2. No rule says which Python files count, so generated copies and fixtures create obligations.** Blocking for C2.
- **Where:** plan `:25` ("any … Python source module"), spec `:33–37`.
- **What is wrong:** Neither file defines the file scope, how generated copies are excluded, or which setting holds those rules.
- **Reproduced (counter run against git):** On `9a2195a^..3660b2d` the spec's rules give 1 growth subject and 3 deleted definitions in each of `skills/…/python_reach.py`, `plugins/dvt-milestone/…` and `plugins/dvt-phase/…`. That is 12 obligations, 8 of them in generated copies, which AGENTS.md says are never edited by hand.
- **Also affected:** PR #78 added `.py` fixtures under `.planning/milestones/python-reachability/notes/trial/`. Deleting them later would count as a "deleted module".
- **Needed:** A scope setting (source folders and exclusions) in project configuration, read from the base policy.

**F3. The analyzer cannot target most real subjects, and the plan does not say what fallback evidence the gate accepts.** Blocking for C1.
- **Where:** plan `:29`, `:35`, `:65`; spec `:31`.
- **What is wrong:** The released analyzer indexes only module-level functions (`python_reach.py:111-127`). It accepts only those, `file:` targets and `:<module>` targets (`:1001-1005`). Methods, nested functions and classes are rejected.
- **Reproduced (ran the released CLI):** `reach reverse … --target python_reach:Extraction.statement` returned `{"status":"incomplete","reason":"unknown target: python_reach:Extraction.statement"}` with exit 2.
- **How common this is:** All 4 distinct subjects in the F2 range are methods or nested functions, so every one would go to fallback.
- **The gap:** §3 says self-reported success is insufficient and the gate must validate evidence itself. A "source-site inspection" fallback is self-reported by nature, and the plan never says what the gate checks for one. That makes "adequate evidence" undefined for the most common case.
- **Distinguishing failures:** With GND missing, the same command returned `"reason": "No module named 'gnd'"`, also `incomplete`, also exit 2. Line 29 requires a missing tool to be distinguishable from an analysis limitation. Today only the free-text reason separates them (`components_index.py:2787-2800`).
- **Needed:** An owner decision on what fallback the gate accepts, for example a named test node that exists at head, or falling back to the nearest supported target (`file:` or the module function).

**F4. A removal inside a surviving function creates no obligation unless someone declares it.** Blocking for C1 as stated; needs an owner decision.
- **Where:** plan `:25`, spec `:37`.
- **What is wrong:** Only declared partial removals create a subject.
- **Consequence:** Deleting a 40-line branch from an existing function, with nothing declared, passes both gates with no evidence. The owner asked about "branch removals" (`:17`), and §10 leaves this as a proposal.
- **Needed:** Either the owner accepts this explicitly, or undeclared removed lines above a threshold trigger an obligation that requires a declaration.

### Phase-1 spec details (not plan blockers)

**F5. The line counts and rename matches depend on Git settings.**
- **Where:** spec `:30`, `:35`.
- **What is wrong:** Plain `git diff` follows the user's `diff.algorithm`, `diff.renames` and `diff.renameLimit` settings. The runner the spec reuses calls `git diff --no-renames` (`check.py:314`), so it provides no rename detection, yet the spec relies on "a recognized Git rename".
- **Consequence:** A local phase gate and the CI PR gate could compute different subjects for the same revisions.
- **Status:** Found by reading. myers and histogram gave identical counts on the real range, so I did not observe a divergence.
- **Needed:** Pin plumbing, the algorithm and the rename similarity threshold, or compare blobs directly.

**F6. Some counting rules let growth escape or leave counts ambiguous.**
- **Where:** spec `:35–36`.
- A new 40-line nested function added inside an existing function is excluded from the enclosing count and is also exempt as "new". It escapes the threshold.
- The spec does not say whether docstring lines and multi-line string lines count as code. That decides the 29/30/31 boundary.
- Growth in module-level code is never counted.
- The tests should pin all three.

**F7. "Approved/base policy" names two sources for the settings.**
- **Where:** spec `:33`.
- **What is wrong:** It is unclear which source the threshold comes from when the spec and the base configuration disagree.
- **Consequence:** Reading from the base policy means the phase-3 PR that turns the check on for dev-tools is itself unchecked. That is acceptable, but the plan should say so.

## 2. What I checked and found true

- **The threshold rule is consistent.** The 30-line threshold is inclusive ("at or above"), configurable, rejects booleans and is tested at 29/30/31 and with an override of 10.
- **Counting across commits works as intended.** Comparing base to head makes the result the same however the commits are split. The real data shows cumulative counting catches growth that per-commit counting misses (49 against a largest single commit of 27).
- **Running the analyzer at the base is feasible.**
  - The analyzer reads files from disk (`python_reach.py:34-44`).
  - `check.py:283-310` already writes a revision's files into a temporary checkout that can be reused.
  - Reports carry digests of the source snapshot, the model and the extractor (`:1031-1033`), so evidence can be bound to a revision.
- **Dead-code results stay advisory.** Candidate output sets `advisory: True`. The plan never lets a candidate label block a deletion or discharge an obligation (spec A1, plan `:29`).
- **GND is available in CI.** The PR job installs the pinned GND (`gates.yml:37`), and the existing per-commit range check stays in place.

## 3. What I could not check

- Phase 2's evidence format and phase 3's gate wiring are not specified yet, so they cannot be tested.
- I did not run a successful reach query, because GND is not installed locally. I observed only the `incomplete` responses.
- I did not measure trigger counts across more than one historical range.

VERDICT: CHANGES_REQUESTED
