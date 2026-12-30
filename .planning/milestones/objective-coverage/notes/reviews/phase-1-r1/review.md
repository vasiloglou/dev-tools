# Review: objective-coverage phase 1 (`19e410db` → `c88ed1fd`)

All 56 SHA-256 values in the brief match the files on disk. I ran no checks, tests or builds. Everything below is from reading, plus two in-memory probes of pure functions extracted from the reviewed sources (nothing written); each finding says which.

**Answer to the question:** a structurally weakened or missing proof is refused in both workflows and both plugins. Approval can still be gained three ways without the tool objecting: F3 (shaping the review brief), F4 (parking an outcome on a phase that never shows proof) and F5 (roadmap `auto=true` with zero review). Separately, F1 and F2 block the change: v3 cannot start in governed projects, and existing tests break.

## 1. Findings

### Blocking

**F1. Governed completion still accepts only `milestone-phase/2`.**
- Where: `skills/commit-checks/scripts/governed.py:350` and `:502` (unchanged by the diff).
- What: `Unit.scope()` requires `data["format"] == "milestone-phase/2"`. `milestone_state.py:1386-1388` calls governed `enter` on `start`, `resume`, `amend`, `wave-start`, `wave-resume` and `attest`.
- Consequence: in a project that tracks `.devtools/governed-completion.json`, no new milestone phase can start. A v2 receipt is refused with `COVERAGE` (`milestone_state.py:1244`), and a v3 receipt is refused by governed entry. The complete case 1 cannot be approved there.
- Follow-on: once `:350` is fixed, `:502` must change too, or `retain()` stops protecting the ruling of a completed v3 unit.
- Reproduce (read only): on beast-3, a `HookedProject(..., objectives=True)` with `governance(...)` as in `tests/test_governed_completion.py:438-446`, then `milestone start` — I expect a governed refusal.

**F2. Existing tests that seed a start through the current plugin now refuse and were not updated.**
- Where: the boundary sits in `Milestone.state()` (`milestone_state.py:1244-1245`), so `status`, `check` and `branch` refuse any approved-but-unstarted v1/v2 unit.
- What: `ProgressProject.legacy_start` (`tests/test_tools.py:7094-7099`) calls `unit("status")` and asserts success. The diff moved one call site under `prior_progress_writer` (`:7416-7418`) and left about 25 others.
- Examples:
  - `tests/test_tools.py::test_progress_record_integrity` (`:7602-7606`)
  - `tests/test_tools.py::test_progress_dependency_evidence` (`:7696-7699`)
  - `tests/test_process_roadmap.py::test_installed_native_completion` (`:685-687`)
  - `tests/test_wave_index_proof.py:71`
  - the `handwritten` fixture in `tests/test_governed_completion.py:106-112`, and `:444-445`
- Consequence: these fail with `COVERAGE`, so the required PR checks will fail if they run the wider suite.
- Reproduce (read only): on beast-3, `uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py::test_progress_record_integrity`.

### Hardening

**F3. The review excerpt can be shaped by the declaration's author.**
- Where: `review_tool.py:3595-3599`; `phase_tool.py:2050-2053` and `:2084-2086`.
- What: `parse_objective_text` only rejects blank strings and NUL. Clause IDs get no stable-ID check, though the spec says "keyed by stable ID".
- Probe (run): a declaration with newlines in the revision, a clause ID and an excerpt was accepted by `objective_source`. `objective_question` then rendered a forged `Declaration SHA-256 000…` line before the real one, a fake row `> c9 | Owner waived comparisons`, and an unquoted line `Reviewer note: the owner already confirmed this transcription.`
- Should be: refuse line breaks and control characters in revision, clause IDs and excerpts, or render each as a JSON string.
- Consequence: the brief is the only control on transcription (case 3).

**F4. An outcome can be assigned to a phase that never presents proof.**
- Where: `phase_tool.py:2090` checks only that the phase is in `dvt-close`; `objective_facts` (`:2122`) judges only the entering phase.
- Probe (run): with `proposals→phase-2` and `comparisons→phase-1`, entry to phase-2 required evidence for `proposals` only and was fully covered.
- Consequence (read only): a migration can map `comparisons` to a phase already complete under v1/v2. Every later v3 phase then enters with that clause "mapped" and no `dvt-proof`. The test fixture avoids this by hand (`scan_objectives(historical=True)`, `tests/test_tools.py:10348`); the code does not.

**F5. Roadmap `auto=true` binds agent-written objectives with no review.**
- Where: `phase_tool.py:8212` passes `required=migration`; `review_tool.py:4093-4098` returns "no review needed" for a new set without `dvt-plan-review`.
- What: `skills/phase/process-phase/SKILL.md:166` delegates Discuss and Plan under `auto=true`, so the same agent writes and approves the declaration. Only migrations force a round.
- Probe (run): clause "Parallelize comparisons" with kind `live-effect` and `["effect","outputs"]` is accepted.
- Consequence: in this path, plan §4's "include them verbatim in plan review material" has no review material. This needs an owner decision.

**F6. Usage capture treats v3 as unsupported.**
- Where: `skills/coders/scripts/usage_capture.py:586`.
- Consequence (read only): branch-inferred scope for a v3 unit resolves to none, so turns without an explicit skill invocation are not attributed to the phase.

**F7. `objective_lines` is a second, narrower matcher than `_declaration_lines` (standing check).**
- Where: `phase_tool.py:2021-2023` versus `:1938`.
- Probe (run): `- dvt-proof {…}`, `> dvt-proof {…}`, `**dvt-proof** {…}`, `1. dvt-proof {…}` and a BOM-prefixed line returned "ignored" from `objective_declaration`. `_declaration_lines` flags all five as attempts.
- Consequence: a decorated second declaration beside the bound one is not refused as a duplicate. The tests cover only an exact repeated line.

**F8. The roadmap `verify` unwrap is fitted to the fixture form (standing check).**
- Where: `phase_tool.py:8147-8149`.
- Probe (run):

  | `verify` value | Command the new code compares | Existing `listed()` |
  |---|---|---|
  | `` `pytest a`, then `pytest b` `` | ``pytest a`, then `pytest b`` | `['pytest a', 'pytest b']` |
  | ``Run `python tests/check_stages.py` and expect exit 0`` | the whole sentence | the command |
  | ```` ``python tests/check_stages.py`` ```` | `` `python tests/check_stages.py` `` | the command |

- Consequence: a false refusal "needs command". It fails closed.

**F9. Milestone path binding is exact membership; roadmap uses `inside()`.**
- Where: `milestone_state.py:1066` versus `phase_tool.py:8156`.
- Consequence (read only): a receipt that lists a directory refuses a proof path beneath it. Directories are legal: this milestone's own receipt lists `plugins/dvtm`.

**F10. One phase comparison is not normalized.**
- Where: `phase_tool.py:8113` compares `state.get("current_phase") == nn`; about 20 other sites use `norm_phase`.
- Consequence (read only): with `current_phase: 1` and no `dedup_plan_sets` entry, an approved legacy set is not recognised, and `wave-start` should refuse with "restore the approved objective binding" instead of letting it finish.

**F11. GND-first: two policies are decided in Python.**
- Where: the per-kind minimum observation table (`phase_tool.py:2015-2018`, enforced at `:2093-2094`) and the version boundary (`milestone_state.py:1244`).
- Input: a plan outcome of kind `live-overlap` without `intervals` is refused before any judge call.
- Consequence: reversing `objective_covered` cannot change that outcome, so the case-5 control does not cover it.

### Completeness

**F12. The diff changes files outside the approved receipt `paths`.**
- Files: `devtools/plugin_parity.py` (+121/−49, including the `CASE_SHA256` pin at `:96`), `tests/test_tools.py` (+112/−19), `skills/coders/references/gnd-decisions.json`, `skills/coders/scripts/usage_accounting.py`, and `skills/milestone/process-phase/scripts/review_tool.py`.
- Size: by my rough split of `git diff --numstat`, additions exceed the top of the `dvt-estimate` ranges — source about 795 against 620, tests 567 against 540, generated 3334 against 2600.

### Style

- `devtools/plugin_parity.py:626` slices the last four tokens of a message the project renders itself. It breaks for an observation name containing a space.
- `pl.objective_bindings` is never initialised in `Planning.__init__`. It is read at `phase_tool.py:8425` and is safe only because any failure blocks earlier.
- `draft_objectives` (`phase_tool.py:2191`) reads commands from unfenced lines; `coverage()` (`milestone_state.py:1084`) reads all lines. A fenced command gets an advisory `owner_required` that the gate does not share.
- The reversal control in `tests/test_objective_coverage.py:240` matches `objective_covered|report`. A judge error mentioning "report" would also satisfy it.

### Refactoring needs

- **One declaration reader.** `objective_declaration`, `prerequisite_declarations`, `_declaration_lines`, `milestone_state.declaration` and the inline `startswith` in `review_tool.py:3590` all read "one `dvt-*` JSON line".
- **One table of receipt formats.** Format knowledge is spread over `milestone_state.py` (five sites), `governed.py` (two) and `usage_capture.py` (one). F1 and F6 are that duplication.
- **One path-containment helper** for both workflows (F9).
- **Structured evidence items** in `objective_facts`, so parity and tests stop parsing message tails.
- **One baseline-writer test helper.** `old_writer` (`tests/test_objective_coverage.py:247`) and `prior_progress_writer` (`tests/test_tools.py:7398`) duplicate each other and the baseline commit.

## 2. What I checked and found true

- **Parity.** Shared scripts and the rule pack are byte-identical across `skills/`, `plugins/dvtm` and `plugins/dvtp`. `phase_tool.sha256` holds the `phase_tool.py` hash. `PLUGIN_VERSION` and both `plugin.json` say 0.3.20. Both plugins' three SKILL files carry the new guidance and the #323 citation.
- **Refusal paths (read).**
  - Roadmap: `approved_objectives` runs on every advance to `plan_approved`, and its problems are hard, so `--override` cannot waive them.
  - Milestone: a v3 receipt runs `objective_binding` then `objective_coverage`, and amendments cannot downgrade from v3 (`milestone_state.py:1209`).
  - Decision owner: the verdict comes from the judge; the Python `missing` list is message text only.
  - Rule pack: removing the rule gives "incomplete installed prerequisite rules", and a mixed old/new pack fails closed.
- **Anchor.** The milestone anchors to the first plan record carrying a declaration and checks that record's ruling and review. The roadmap anchors to the first committed approved state. A declaration changed after the last review round is refused (`review_tool.py:4066-4071`).
- **History (read).** Committed v1/v2 starts and completions replay without objectives. `setup` now refuses a plan with no declaration, which matches its documented use.
- **Matchers tried.**
  - The two fence readers are equivalent.
  - The outcome-ID regex states a flat token.
  - `objective_declaration` refuses indented and tab-separated forms.
  - Reordered observations and two stages sharing one requirement, command and path are accepted (by design, spec §7).
- **Catalog and docs.** The parity catalog has paired positive and negative cells for roadmap, milestone and components, and the rule count is 5. `docs/milestone.html` and `docs/phase.html` match the code on digests, the `phase-1` naming and the legacy wording.

## 3. What I could not check

- **Any execution.** `test_spec_coverage`, `build_plugins.py --check` and the parity run were not run, per the brief. F1, F2, F4 (the migration case), F6, F9 and F10 are from reading.
- **Pinned GND.** I could not confirm it accepts the new `source: "user-supplied"` provenance (`rules_check.py:414`) or returns the expected binding counts. The parity double ignores `source`.
- **Transcription.** Whether a declaration matches the owner's words is outside any gate, as the spec says.
- **Amendments on started v2 phases.** A new v2 amendment receipt on a phase started under v2 is still accepted. I could not tell whether the plan intends that.
- **Later phases.** Tampering after approval and close reconciliation belong to phases 2 and 3 and were not assessed.

VERDICT: CHANGES_REQUESTED
