# plan-r2 review: auto-workflow-gates

Both files match the SHA-256 values in the brief: the plan is `f7c2bcab…` and the spec is `0a8a6b56…`. HEAD is `2ea1e2fdedb1`. I only read files and ran read-only commands, and I edited nothing in the repository.

**Answer:** Yes, the plan's section 10 rulings resolve all four round-1 blockers. But the amended spec still has three gaps that a delegated spec ruling would have to approve as they stand.

## 1. Findings

**F1 (spec contract; hardening at minimum): the spec has no verification-selection ledger.**
- **Where:** `phase-1-spec.md:66` says "Select plugin/build/index checks and local close suite with expected exit 0."
- **What's wrong:** `skills/milestone/process-phase/references/verification-selection.md` ("Required selection ledger") says: "Before the owner gate, the spec records one row per logical verification gate". Each row needs these fields:
  - obligation;
  - disposition (`run`, `inherit` or `cadence`);
  - the exact command and expected exit;
  - input boundary;
  - justification;
  - invalidation.

  The spec names none of the commands. `AGENTS.md` does give them: `build_plugins.py --check`, the `components_index.py` gate, and `pytest tests -q` at close. It also doesn't say whether the full suite is `run` or `cadence`.
- **Consequence:** The delegated spec ruling would approve a spec that is missing a section its own contract requires before the owner gate. When the phase is recorded, there is no list of commands with expected exits to compare against. This is the part of round-1 F5 that is still open.
- **How to reproduce:** Read the "Required selection ledger" section of that reference, then the spec. The spec has no table with those fields.

**F2 (hardening): the failed-gate row conflicts with a shared reference the plan freezes.**
- **Where:** `phase-1-spec.md:63`, plan section 10 (`plan:58`), and `skills/milestone/process-phase/references/milestone-record-format.md:18`.
- **What's wrong:** The spec's expected outcome is "record unresolved failure, no approval prompt". The shared reference says a separate stop is owed when a record departs from the approved spec, for example when "a selected gate … exited non-zero". `build_plugins.py:76-84` copies that reference to dvt-phase, so plan section 10 forbids editing it.
- **Consequence:** If "record" means a numbered, committed record, the frozen reference requires the very stop the spec forbids. If it means a blocked note that is never committed, the spec doesn't say so. Either way, someone walking the scenario matrix can't tell whether a commit stop after a failed gate passes or fails. The plan names this risk itself: "Unconditional stop wording can override an earlier delegation."
- **Fix:** Say that the failure goes into an uncommitted blocked state, or into `auto-intake.md` or the phase notes, with no record commit. The stop in `milestone-record-format.md:18` then never arises.

**F3 (hardening): the row for a direct phase followed by nested work contradicts the plan's scope rule.**
- **Where:** `phase-1-spec.md:59` against `plan:60`.
- **What's wrong:** The plan says "a standalone phase's permission ends with that phase." The spec row "Direct phase, then nested or resumed phase" expects "Reuse matching scope … no repeated go-ahead."
- **Consequence:** Take a direct `process-phase` on phase 1 under `auto=true`, then `process-milestone` for the rest. By the plan's rule, the coordinator has no matching milestone scope, so it should take its own intake. That is a second go-ahead, which the spec row says should not happen. Each reading fails the walkthrough under the other.
- **Fix:** Split the row:
  - a resumed direct phase reuses its grant;
  - a later milestone invocation takes one intake of its own (the fresh-invocation row).

**F4 (style, no observable consequence): three lines no longer match the amendments.**
- `plan:17` still lists "process-phase review and delegation references" as a source with an obligation. Section 10 now leaves those files unchanged.
- `spec:13` and `spec:28` say "existing record" and "existing milestone artifacts". The intake now goes in a new file, `auto-intake.md`. The amendment at `spec:52` points to plan section 10, so a careful reader gets it right.

## 2. What I checked and found true

**The round-1 blockers are resolved:**
- **F1 (references shipped to dvt-phase):**
  - dvt-phase builds its process-phase skill from `skills/phase/process-phase` (`build_plugins.py:64`), so `skills/milestone/process-phase/SKILL.md` and `process-milestone/SKILL.md` ship only in dvt-milestone.
  - The copied files are review-tool, review-and-record, review-convergence, standing-rules, agent-delegation and milestone-record-format.
  - `spec-note-contract.md`, `verification-selection.md` and `architect-overrides.md` are milestone-only, so "a milestone-only reference if useful" is possible.
  - Plan section 10 freezes the copied files, which removes the leak into dvt-phase.
- **F2 (unprompted PRs):** `process-milestone/SKILL.md:133` ("Submit/attach PRs for changes") is now named and limited to explicit authorization.
- **F3 (no intake home):** the intake now has one home (`notes/auto-intake.md`), a dated entry format, append-only amendments and revocations, and the rule that the latest applicable explicit owner decision wins.
- **F4 (reviewer setting as consent):** "A configured reviewer is a suggested instrument, not permission." The rule for where authority comes from leaves out instructions found in the checkout. This agrees with `review-tool.md:14` ("not consent").

**The other round-1 findings:**
- **F5:** the scenario table gives a falsifiable outcome for each case, and `spec:66` says what fails the walkthrough. Only the ledger is missing (F1 above).
- **F6:** fixed except for the conflict in F2 above.
- **F8:** the authorization is now dated and quoted at `plan:58`.
- **F9:** `spec:66` narrows the conflict to `process-phase:91-92` against the later unconditional language. I confirmed that lines 91–92 hold the qualifier.

**Defaults:** the frozen `agent-delegation.md` already says auto doesn't cover a fan-out. That matches "skip optional delegation when omitted." Optional actions default to off, a legacy resume defaults to local-only, and the plan grants no external authority by default.

## 3. What I couldn't check

- I didn't run `build_plugins.py`, the index gate or the tests. The review was read-only, and those write build output.
- I didn't check that each of the seven standing rules is discharged by name, beyond reading `spec:20` and `spec:52-66`. Most are covered in prose. "Shared skills stay general" is covered only by "Keep new mandates generic".
- I didn't check whether Codex's `agents/openai.yaml` affects how `auto` is parsed.
- `plan-r2/review.md` is empty in the checkout, and I didn't write to it.

VERDICT: CHANGES_REQUESTED
