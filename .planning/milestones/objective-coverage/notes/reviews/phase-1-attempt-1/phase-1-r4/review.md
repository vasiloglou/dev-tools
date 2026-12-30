All 118 SHA-256 values in the brief match the files on disk. I executed no code under review and ran no tests, checks or builds; everything below is from reading and hand-tracing.

**Answer.** By reading, structurally weakened or missing proof is still refused in both workflows and both plugins, and all five r3 repairs are present. One concrete blocker remains: the F4 repair changed a message the parity catalog pins verbatim (F1). The F3 repair is also fitted to its two examples (F2).

## 1. Findings

### Blocking

**F1. The new missing-GND message breaks the pinned parity observation.**
- Where:
  - `skills/components/scripts/rules_check.py:1220-1223` (same bytes in both plugins)
  - `tests/fixtures/plugin-parity/cells.json:1125-1128`
  - `devtools/plugin_parity.py:2917-2919`, `:4497-4502` and `:96`
- What: the repair changed the refusal from `prerequisite rules require GND at <rev>` to that text plus `. Command '<gnd[0]>' unavailable. Run uv tool install …`. The `rules_check` parity probe runs the installed checker with `gnd_command` set to `<tempdir>/missing-gnd` and returns the JSON as `runtime_unavailable`. The catalog still holds the old one-sentence remedy, and `CASE_SHA256` pins that file.
- Consequence, by reading:
  - The observed remedy no longer equals the catalog, so `verified_probe_paths` raises `unexpected both observation`.
  - The message now embeds a random temporary path, so `dvtp` and `dvtm` results also differ from each other (`divergent probe`, `:4497`). Updating the catalog string alone cannot fix it.
  - This fails `test_gnd_first_repair_installed_observations[dvtm|dvtp]`, `test_parity_prerequisite_refusal_in_one_installation`, `test_offline_parity` and the parity step at `.github/workflows/gates.yml:76`.
- Reproduce on beast-3: `uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py -q -k "test_gnd_first_repair_installed_observations or test_parity_prerequisite_refusal_in_one_installation"`.
- Fix direction: keep the configured path out of the remedy, or give the probe a fixed relative command name. Then update `cells.json:1127` and `CASE_SHA256`.

### Hardening

**F2. The corrected-ruling repair covers two setup refusals; three others still anchor permanently.**
- Where: `skills/phase/process-phase/scripts/milestone_state.py:858-893`.
- Failed invariant: a ruling that `setup` refused must be correctable by a later reviewed ruling. The two tested inputs (unmapped clause, missing observation) now recover. Varying the input:
  - **Completed-phase assignment (`:884-890`).**
    - Input: ruling N assigns `comparisons` to a completed `phase-1`.
    - First refusal: "Assign the objective to an unstarted phase and review the plan."
    - Following it: ruling N+1 reassigns to `phase-2`. Ruling N's declaration parses and is complete, so `:877` returns "restore the original approved objective declaration".
    - The two remedies contradict. `test_migration_cannot_assign_completed_work` never tries the correction.
  - **Missing or invalid `dvt-close` at the first declaration-bearing ruling (`:866`).**
    - `close_selection(original, "BAD_PLAN")` sits outside the inner `try`, so a `BAD_PLAN` refusal on the historical bytes is re-raised at `:894` for every later ruling.
    - Input: a legacy plan gains `dvt-objectives` at ruling 002 without `dvt-close`, which is added at ruling 003 with the declaration unchanged.
    - Returned: "bind exactly one dvt-close line", although the current plan has one.
    - This is a regression from this repair. The r3 code read only the declaration line of the old plan and accepted this case.
  - **First ruling lacking valid review evidence (`:878-880`).**
    - Input: ruling 001 is refused with `PLAN_REVIEW`; the author obtains the review and records ruling 002 with the same declaration.
    - Returned: `PLAN_REVIEW` again, because the anchor's review is checked at its own introduction.
    - Changing the declaration instead gives "restore the original".
- Consequence: recovery needs a rewritten committed record. It fails closed.
- Fix direction: one test of "would this ruling have passed setup at its gate" for anchor candidates, in place of the piecemeal re-derivation.

**F3. A manual first approval is not bound to the plan set.**
- Where: `skills/phase/process-phase/scripts/phase_tool.py:8215` and `:8291-8292`.
- The r3-F2 scenario after gaps is now refused. The first-approval variant is not, because `reapproval` is false and the note carries no `plans_sha256`.
- Input: the owner commits the DEC row and five-field note for a draft set. The proof command for `comparisons` is then changed to another listed `verify` command, nothing is appended to the log, and the phase advances.
- Returned, by reading: approved. Should be: refused pending fresh confirmation or review.
- Bound: proof rows must still be structurally complete. The 2026-12-29 ruling asked for binding "on reapproval", so this may be an owner decision. Binding always would also remove the two-format note.

**F4. A correction after a skipped ruling is not limited to the defect.**
- Where: `milestone_state.py:867-876`.
- Input: ruling 001 leaves `c2` unmapped and is refused; ruling 002 deletes clause `c2` instead of mapping it.
- Returned, by reading: 002 becomes the anchor once reviewed, and the brief for that round shows only `c1`. Case 3 says "Retain the source clause".
- Bound: nothing was ever accepted under 001, and 002 needs its own ruling and live review.

### Style (no wrong approval)

- **Verify grammar (`phase_tool.py:8165-8184`).** The repair accepts exactly the three r3 forms. These still yield no command and fail closed with "needs command":
  - ``1. `pytest a` ``
  - ``Run `pytest a` and then `pytest b` ``
  - ``Run: `pytest a` ``
  - `` `pytest a`, `pytest b` ``
- **GND-first.** `milestone_state.py:874-875` recomputes "is this declaration covered" in Python to choose the anchor. Reversing `objective_covered` does not change it.
- **Install wording.** `rules_check.py:1220` is a third copy, beside `:995` and `:1100`.
- **Skill length.** The synced roadmap and coder guides are at 495 and 499 of the 500-line limit after the reflow.
- **Docs.** They say "first valid declaration"; the code also skips a valid declaration that misses a minimum observation.
- **Carried from r3.** The `missing_intervals` last-four-words match, the "phases 1-2" register row and the second `dvt-objectives` reader in `review_tool.py` are unchanged.

### Refactoring needs

- One anchor-eligibility decision (F2).
- One confirmation note format (F3).
- Structured refusal fields so parity stops comparing message text (F1).
- The r3 list still stands: one historical-writer helper (now also `pre_mvp_writer`), one declaration reader, one receipt-format table, one decision-cell reader.

## 2. Checked and found true

- **r3-F1.**
  - The objective check runs in its own `try` after the contract and reuse checks (`phase_tool.py:8358-8362`).
  - "no plans in adopted phase" returns before it.
  - The legacy and converted fixtures add declarations through `classic_objectives`, or use the historical writer where only it could approve.
  - The parity roadmap probe still sees exactly one hard problem at each step.
- **r3-F2.** After gaps, or once a binding or committed approval exists, the final note must carry the digest of every current plan file. An old note, stale bytes or an earlier delegated note refuses.
- **r3-F3.** Both tested defects recover, and a later edit to a valid, complete declaration is refused.
- **r3-F4.** The install command equals `CONTRIBUTING.md:13`. Three skills and two pages state the Legacy requirement. A missing judge fails closed through `check_objectives`.
- **r3-F5.** Traced the trailing period, `and`-joined commands, bullets with plain and quoted items, and `and expect … .`. Relative paths are kept and quoted output is not a command.
- **Gate and consumer.**
  - `objective_covered` is judged through `judge_phase_facts` at setup, at v3 entry and at the roadmap plan gate.
  - Problems are hard and cannot be overridden.
  - The roadmap binding is written with every plan set.
  - Wave start rechecks the committed anchor.
  - A v2 receipt starts nothing new, and started v2 work replays.
- **Cases.** `test_spec_coverage` drives all five stories through both plugins and both workflows and asserts the four combinations.
- **Generated copies and pins.**
  - Scripts, rule pack and templates are byte-identical across `skills/` and both plugins.
  - `phase_tool.sha256`, the `gnd-decisions.json` evaluator hash, `documents.json`, `CASE_SHA256` and version 0.3.20 agree with the files.
  - The component index lists the changed signatures.
- **Receipt.** The spec and ruling digests match, and every file changed since r3 is inside `paths`.

## 3. Could not check

- **Any execution.** F1 to F4 are from reading; F1 has the command above.
- **Pinned GND.** Whether it accepts `source: "user-supplied"` and returns the expected binding counts.
- **`gnd-decisions.json` `sha256`.** I did not find its definition to recompute it.
- **`build_plugins.py --check`.** Not run.
- **Unchanged fixtures.** `test_review_tool.py` calls `setup` through shared helpers that now add declarations; I did not trace each call.
- **F2 third input.** I did not read `PlanHistory` to confirm the non-live review check refuses a ruling with no rounds.
- **Transcription and later phases.** Whether a declaration matches the owner's words, live evidence, scope changes and close.

VERDICT: CHANGES_REQUESTED
