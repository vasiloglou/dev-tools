I found no remaining blocker. The repair closes close-r2 F1 for interrupted installation, restart, legacy restart and direct product commits. Three smaller issues remain, all non-blocking: two gaps in the tests and one awkward recovery case. I only read code and ran two checks; no tests were run.

All 16 SHA-256 values match the brief at HEAD `1b40284f315b`, so I read the bytes it names. The working tree is unchanged apart from the existing untracked `close-r3/` folder.

## 1. Findings

**F1. Completeness: the STATE.md restart test is refused by a different check, so the ledger claims more than the tests show** (`tests/test_tools.py:4457-4459`; `close-r2/FINDINGS.md:23`)
- **What is wrong:** the test calls `state(project, phase_status="implemented")`, commits it, and expects `--restart` to exit 1. But `wave_context` (`phase_tool.py:2756-2757`) refuses every wave command unless `phase_status == "plan_approved"`. So the run stops with "waves run only in the active approved phase" before it reaches the new `wave_unchanged(prior["base"], head)` check at `:2861`.
- **What is still true:** the code itself does refuse a STATE.md change that isn't registration-only. Neither `wave_registration_only` nor `permitted=()` lets it through.
- **Consequence:** if the STATE clause of `wave_unchanged` broke, this test would stay green. Close-r2 F6 is marked "fixed" with the note "covers … unrelated STATE.md changes", which isn't true. `close-restart-before.txt` never shows this assertion failing before the repair; the pre-repair test didn't contain it.
- **Reproduce (from reading):** delete the `phase_status` edit's effect on `wave_unchanged`, for example by making STATE.md always pass in it. The assertion at `:4459` still passes, because `wave_context` already refuses.
- **Fix:** in the test, keep `phase_status: plan_approved` and change some other STATE field, or assert the error text. Then correct the F6 note.

**F2. Completeness: the installed-integration refusal is masked in its test, and neither refusal is checked by its message** (`tests/test_tools.py:4353`; `phase_tool.py:2859-2860`)
- **What is wrong:** at `:4353`, after `accepted.unlink()`, head is the installed candidate, and that candidate changes `src/widget/jobs.py`. So `wave_unchanged(base, candidate)` at `:2861` would refuse even without the new `integrations/<head>.json` check.
- **Consequence:** deleting lines `2859-2860` keeps the test green. If that happened, an operator after a crash would get "cannot restart across unreviewed phase changes" instead of "retry wave-accept with the original candidate", which is the instruction `implement.md:30` relies on.
- **Fix:** assert the message in the WAVE_BLOCKED envelope at `:4353` and `:4459`/`:4463`.

**F3. Hardening: committing evidence after an interrupted install leaves no way forward, and the message is misleading** (`phase_tool.py:2898`, `:2861`; `implement.md:30`)
- **Scenario (from reading):** acceptance is interrupted after the compare-and-swap moves the phase ref, so head is the candidate and `accepted.json` is missing. The operator then commits evidence or SUMMARY, as `implement.md` says to do after acceptance.
- **What happens:**
  - `wave-accept` now needs `head == tip` and refuses with "phase branch moved before acceptance".
  - `--restart` finds no `integrations/<head>.json`. `wave_unchanged(base, head)` then sees the candidate's already-reviewed product change and refuses with "unreviewed phase changes".
  - The only way out is to reset the phase branch to the candidate, and nothing documents that.
- **Not a regression:** before the repair this state was a dead end too, or a silent absorption. It isn't blocking. A sentence in `implement.md` (finish acceptance before committing anything on the phase branch) or a clearer message would cover it.

## 2. What I checked and found true

**The patch matches the commits.**
- `close-repair.patch` equals `git diff 1905e27 1b40284` for `examples/`, `skills/` and `tests/`. `git apply --check -R` against the working tree succeeds.
- The patch leaves out only the generated `plugins/` copies and the plugin version bump.

**Interrupted installation.**
- `wave_apply` publishes `integrations/<tip>.json` (`:2820`) before the compare-and-swap. So after a crash with head equal to the tip, restart refuses at `:2859` and no retry folder is created (`:4354`).
- A retry of `wave-accept` from a detached HEAD at the tip reattaches and publishes byte-identical `accepted.json` (`:4355-4357`).

**Phase movement.**
- For the first wave, restart now requires that `prior["base"]..head` touches only `NN-EVIDENCE`, SUMMARY files or registration-only STATE, with nothing extra permitted.
  - An empty commit still restarts (`:4452-4454`).
  - A direct product commit is refused (`:4461-4463`), and exactly one retry admission exists.
- For later waves, `wave_previous` → `wave_boundary` refuses product movement before the restart check is reached.
- A plain `wave-start` at a moved head is still refused by the "already admitted at another base" check at `:2865`.

**Legacy restart.**
- `:2839` refuses it before any receipt is written, and `:4426` tests that.

**Helper extraction (close-r2 F4).**
- `wave_shared_paths()` returns the same list both call sites built before. `check_plan_order` still adds `PLANNING + "/"`, and `wave_boundary` still leaves it out, so behaviour is unchanged.
- `.devtools/components/modules/skills.md` lists it at line 1495, and the other wave functions at their current lines.

**Phase sync configuration.**
- The example takes `skills/milestone/process-phase/scripts/review_tool.py`. That counts the `skills/milestone/process-phase` skill as taken (`takes`), so the `skills/milestone` workflow folder no longer gets the "takes nothing" exemption in `unit_report`.
- Without `declined`, the other three milestone skills would be reported. `close-restart-before.txt` shows exactly that report.
- None of the three declined paths covers a taken unit, so `declined_paths` raises no clash. `test_each_example_applies_with_no_unit_report` is in the focused selection.

**Delivery copies and generated outputs.**
- `phase_tool.py`: the plugin copy is byte-identical to the source.
- `implement.md`: the copies differ only by the expected plugin path rewrites. The wave paragraph at line 30 is identical.
- `python3 devtools/build_plugins.py --check` exited 0.
- `components_index.py --check --strict` exited 0.

**Evidence and ledgers.**
- `close-restart-before.txt` matches its recorded digest and shows both pre-repair failures.
- The test count in `close-repair-tests.txt` (7 passed) fits the six test names selected, with one of them run for two examples.
- Close-r2 ledger:
  - F1, F3, F4 and F5 are disposed correctly against `78792e6`.
  - F2 is correctly deferred with an owner in `question-sweep.md:19`.
  - F6 is mostly right, apart from the STATE claim in F1 above.
- Close-r1 F1 now points to the close-r2 repair, and both rounds are committed in `78792e6`.

## 3. What I could not check

- I ran no pytest selection. That follows plan mode and the brief's instruction not to run a duplicate suite, so the reproductions for F1–F3 come from reading the code.
- The final platform matrix is running outside this round, and no result for it was recorded at this HEAD.
- `78792e6` itself is unreviewed until this round. I reviewed only the product delta and the records the brief lists.

VERDICT: APPROVE
