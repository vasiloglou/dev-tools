# Review: objective-coverage milestone plan (plan-r1)

The plan can detect an omitted outcome before delegated approval, but as written it cannot yet be shown to detect a weakened one, to separate new plans from legacy ones, or to cover the roadmap workflow. The plan's SHA-256 matches the brief (`377621f2…`) and HEAD is `ff949c37`, so I read the named bytes. I ran no tests; I ran two read-only commands with the built `plugins/dvtm` copy and otherwise read files.

## Findings

### F1 — The plan never says what makes a weakened spec differ from a complete one

- **Where:** `objective-coverage-plan.md:8`, `:22`, `:36`, `:42`, `:74`.
- **What is wrong:** The phase-1 case keeps both outcome IDs and lets every declared command exit 0 (`:36`), so the refusal must key on a new structured field. The plan does not name that field or say who fixes its required value, and `:74` defers "the exact evidence fields and approval diagnostics" to the spec gate.
- **Why the deferral matters:** Under `auto=true` the driver rules the spec gate, and spec reviews default to omitted (`skills/milestone/process-phase/SKILL.md:652-660`). The control's discriminating rule is therefore chosen and approved by the party it constrains.
- **What the code does today:** `Milestone.coverage` reads the spec only as tokens and exact command lines (`milestone_state.py:1011-1023`). Phase verification checks driver-transcribed gate output for exit 0 and non-empty text (`phase_verification.py:253-258`); the one structured precedent, `check_handoff` (`:189-217`), trusts self-reported fields.
- **Consequence:** `test_spec_coverage` can exit 0 with a detector that keys on a label the fixture spec writes about itself. A real narrowing spec that does not label its test "simulated" is admitted, which is the #323 regression case. Phase 2 has the same exposure if "live" is a flag in the output.
- **Reproduce:** Read the cited lines; no line of the plan names the field, its home or its required value.
- **Repair:**
  - In §2, make the plan-level outcome declaration carry each outcome's required proof kind and required observations per stage.
  - Require the spec to restate them structurally and forbid lowering them.
  - Say that phase 1 judges declared intent and phase 2 judges observations (intervals, distinct work IDs, non-zero work per stage), not a flag.
  - Add a phase-1 case where the spec says "live" but drops a required observation.

### F2 — The version boundary is not defined, so I cannot confirm what `:74` asks

- **Where:** `objective-coverage-plan.md:36`, `:56`, `:74`.
- **What is wrong:** "Use prior committed approval history to identify legacy work" names no predicate or marker. A plugin upgrade is not a commit in the adopting project, so a pre-upgrade plan and a new plan that omits the declaration both show a committed plan ruling.
- **What the code does today:**
  - Every call revalidates every historical receipt through `approval_at` → `coverage` (`milestone_state.py:1105`, `:1127-1128`, `:1220`, `:964`, `:1049`).
  - The receipt key set is exact (`:1081-1091`).
  - Optional contracts are selected by presence in the spec or receipt (`:1083-1089`), which is the "delete the field, get legacy" hole `:56` warns about.
  - Three legacy predicates already exist and the plan picks none: the immutable `dvt-legacy-base` pin (`:727-760`), the first plan ruling's policy (`:785-804`), and the format required at a new `start` (`:1385-1387`).
- **Consequence:** On one reading, a new milestone omits the declaration and gets legacy treatment with no refusal. On the other, in-flight milestones are refused after upgrade.
- **Reproduce:** List `.planning/milestones/*/`: six folders hold a plan record and no close record (`ci-performance`, `enforce-phase-token-tracking`, `gap-wave-admission`, `required-component-index`, `wave-adoption`, `wave-index-proof`). `grep dvt-legacy-base .planning/PROJECT.md` prints nothing.
- **Repair:** Name the predicate and marker. The `:1385` precedent fits "newly started work": a new `start` requires the new receipt format and replay keys on that format. Say what an approved plan with unstarted phases must do.

### F3 — The plan does not say whether the roadmap workflow is enforced

- **Where:** `objective-coverage-plan.md:28` ("Check the equivalent roadmap… paths"), `:36`, `:48` ("both installed workflows"), `:14`.
- **What is wrong:** The §2 contract (`:22-24`) is written only in milestone artifacts: plan, spec, receipt, close. The adoption consumer names only `milestone_state.py`.
- **What the code does today:**
  - Roadmap approval and completion never reach `approval_at` or `coverage` (`phase_tool.py:7940-7958`, `:7910`, `:8554`).
  - The roadmap has its own delegated approvals (`skills/phase/process-phase/SKILL.md:166`).
  - It has a deferral ledger at completion (`phase_tool.py:8570-8577`).
  - It has no spec receipt and no milestone close.
  - The parity catalog treats the workflows as separate modes (`cells.json`: `roadmap` is "phase", `milestone` is "milestone").
- **Consequence:** All three selectors can exit 0 in both packages with only the milestone workflow exercised, leaving roadmap `auto=true` approvals unprotected. Otherwise phase 3 meets an unplanned contract.
- **Reproduce:** Read the cited lines; `grep -n "coverage\|approval_at" phase_tool.py` shows no roadmap caller.
- **Repair:** State which. If in scope, name the roadmap home of the original set, the refusal point, the completion check, the owner-ruling form, and a case per workflow. If out, list it in §7; the plan itself keeps scope reductions with the owner (`:74`).

### F4 — The intake controls in §2 have no phase, obligation or test

- **Where:** `objective-coverage-plan.md:22` (excerpt and source revision, enumeration at intake, comparison in plan review, ambiguity to the owner) against `:34-48`.
- **What is wrong:** Every later check compares against the plan's own outcome list. An outcome dropped at enumeration is invisible downstream. The only control is a plan reviewer comparing the list with the owner's wording, and nothing assigns that or puts the wording in front of the reviewer.
- **Consequence, shown by this round:** The brief lists one file. The plan holds a paraphrase (`:5`) and a link. `git grep "Trace each owner outcome"` finds #323's wording in no committed file, so I had to fetch the issue from GitHub to compare.
- **Repair:** Give it to phase 1 or its own obligation. Name where the excerpt lives, refuse at the plan gate when the excerpt or its source revision is missing, include it in the plan-review brief, and add one refusal case.

### F5 — The "original set" has no named anchor and the owner ruling has no named home or form

- **Where:** `objective-coverage-plan.md:24`, `:28` ("the owner's decision history"), `:48`.
- **What the code does today:**
  - Close reads the plan at the close revision (`phase_verification.py:623-630`).
  - `binding` accepts a delegated "amended" plan ruling (`milestone_state.py:839-843`).
  - The question sweep accepts a residual (`phase_verification.py:616`).
  - An obligation can be declared deferred (`phase_tool.py:770`).
  - A clarification compares receipt fields only (`milestone_state.py:1145-1148`).
  - Owner and delegated rulings differ only by a text label (`:839-841`, `:717-725`).
- **Consequence:** If phase 3 reconciles against the current plan, a delegated amendment that drops an outcome passes close. `test_scope_at_close` can refuse a "delegated waiver" while those four channels stay open, unless each is a named case.
- **Reproduce:** Read the cited lines.
- **Repair:**
  - Anchor the set to the declaration at the first plan-ruling commit, walked as `prerequisite_policy` does (`:785-804`).
  - Name the ruling's home, for example a `DECISIONS.md` row read by `owner_row` with a marker binding outcome and plan digest.
  - Say whether the refusal also applies to "owner approved" receipts.
  - List the four channels as refusal cases.
  - State that authority is label-based.

### F6 — The adoption line's consumer cannot be replayed by the `--rule` route

- **Where:** `objective-coverage-plan.md:14`.
- **What is wrong:** The plan binds three decisions to `milestone_state.py:coverage` and does not say which adoption route it uses.
- **What the code does today:**
  - `bind_decisions` requires every `--rule` consumer to equal the plan's (`phase_tool.py:2369-2371`).
  - Replay calls `runpy.run_path(source)[function](value)` with one Boolean (`skills/commit-checks/scripts/check.py:649`).
  - `coverage` is a method of `Milestone` (`milestone_state.py:1007`), not a module-level name.
  - `decide` loads the rule from the working project's `.devtools/gnd-decisions` (`rules_check.py:291-294`, `:1147-1148`), which adopting projects do not have.
  - `rules.md:381-383` and `:408` require one self-contained one-Boolean consumer per decision.
- **Consequence:** `adoption --milestone objective-coverage --permit extend --rule … --verify` cannot exit 0 for any of the three. If the rules are bound, every later commit touching `milestone_state.py` replays them and fails `decision_uses_model` (`check.py:816-821`).
- **Reproduce:** Read the cited lines. I ran only `--route-only`, which returned `ok: true`.
- **Repair:** Say in §0 that the decisions go in the shipped rule family read through `judge_phase_facts` (precedent `milestone_state.py:1252`, `phase_tool.py:2170`), proved through the application skill, and name the real first consumer of each.

### F7 — The close contract omits the installed-behavior gate

- **Where:** `objective-coverage-plan.md:52`, `:68`, `:70`.
- **What is wrong:** `dvt-close` holds three pytest nodes and a slow `build_plugins.py --check`, which compares generated files, not behavior. The project's instrument for "both installations exercise the behavior" is `bash devtools/ci_local.sh parity` (`.devtools/project.md:299`, `CONTRIBUTING.md:184-198`).
- **Consequence:** Close can exit 0 without either installed package running the new refusal if the tests load from `skills/`.
- **Reproduce:** Read `:70`.
- **Repair:** Add the parity gate to the close requirements, or state that each selector runs both built packages.

## Checked and found true

- **Declarations parse.** `status --planning --milestone objective-coverage --phase phase-1` returned `ok: true`, three phase sections, obligations `coverage`, `evidence`, `continuity`, and `owner_required: false`.
- **`dvt-prerequisites` is accepted.** `adoption --milestone objective-coverage --permit extend --route-only` returned `ok: true`. I recomputed the corpus tree digest at `1f642e23` and got `255b3edd…`; the folder is unchanged at HEAD.
- **`dvt-mvp` and `dvt-close` match the code by reading.** They fit `core_contract` (`milestone_state.py:217-232`) and `close_check` (`phase_verification.py:625-629`): exact key sets, `core` a prefix of the phases, MVP command equal to the `coverage` requirement, slow command distinct.
- **§1's description of today's code is accurate.** `coverage` checks only what the receipt supplies; planning signals report only explicit `"scope":"outside"`.
- **All four #323 acceptance criteria and the regression case map to a phase** (1 → phase 1, 2 → phase 2, 3 → phase 3, 4 → all). I found no criterion dropped at the level of the issue text.
- **Cited history exists.** Corpus cases C and D are present; `test_verified_native_close` is at `tests/test_tools.py:12876`; `4bf9166d` and `1f642e23` are ancestors of HEAD.
- **Both packages ship the same 21 skills.** Existing tests parametrize over `dvtp` and `dvtm`, so one selector can cover both.

## Could not check

- **The probe at `4bf9166d` (`:18`).** No artifact of it is committed.
- **The owner's wording beyond the #323 text.** `notes/auto-intake.md` appeared untracked at 15:49, after the round started; it is outside the brief and I did not rely on it.
- **Whether the three planned tests can be written to fail first.** They do not exist, and the brief says not to run tests.
- **Whether the plan passes the full plan gate.** That needs this round's completed evidence and a ruling.

VERDICT: CHANGES_REQUESTED
