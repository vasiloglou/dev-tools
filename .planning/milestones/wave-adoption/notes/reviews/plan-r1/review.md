# Review: wave-adoption plan and phase 1 spec (plan-r1)

**Read this first.** Both SHA-256 values match the brief, so I read the named bytes. However, `HEAD` moved during the review: it is now `2c579482` ("docs: Record the wave adoption phase and replay evidence", 17:51:02), which commits these two files unchanged. The brief describes them as uncommitted on `93ccbe136c98`. The plan was therefore committed while its status line still says the review is pending.

The code candidate (`93ccbe13`) does what the issue asks and its tests exit 0. The findings are about what the plan and spec put on the page: the cases are not measurable as written, and the approval is not bounded as written.

## 1. Findings

**F1. The cases are not stated measurably (spec lines 47-52; plan lines 28-34 and 54-58).**
- **What is wrong:** `spec-note-contract.md` §8 requires each test entry to name the file, the case and the expected exit. The spec lists six topics with none of these. Plan §4 criteria carry no names. Plan §9 names four test files and "builder, component and commit-range gates" with no command or expected result. The spec also has no Goal, no numbered Decisions table and no reuse table.
- **Consequence:** the owner gate cannot tell which test fails each criterion; any green run of the four files would satisfy the text.
- **Reproduce:** read both notes against `skills/milestone/process-phase/references/spec-note-contract.md` §§5-8 and `start-milestone/SKILL.md` section table. (Read only.)

**F2. The approval is not bounded (plan lines 3-8 and 60-63; spec lines 3-5 and 54-58).**
- **Owner rulings carry no scope or hash.** `start-milestone` asks for "dates/scope/hashes for actual approval"; the plan says only "authorized the scope in chat" and "the latest ruling". Compare `reliable-phase-checks/001-plan.md`, which pins each ruling to a file SHA-256.
- **"Publication of the fix" (line 6) is not defined.** `.devtools/project.md` says merge, `release_plugins.py tag` and GitHub posts need the owner each time. The commit message's "Fix #120" will also close the issue on merge. `release_plugins.py status` already reports "0.1.86 is ready".
- **The spec status line is not one of the contract's three forms.** It does not say whether the owner gate has happened, although the code is already committed. The plan admits the candidate "preceded this admission record".
- **The spec's size statement understates the change.** It names "two existing Python scripts"; `git show --stat 93ccbe13` shows 48 files, +1596/−297, including this repository's ontology policy, 578 lines of mappings and 20 rulings.
- **Consequence:** an approval of these bytes does not say what was approved, or whether it covers merge, tag and issue close.

**F3. The plan does not state the residual of removing signatures (plan lines 41-48; spec lines 34-36).**
- **What is wrong:** §7 says the independent reviewer requirement is not retired. After the change, `require_reviewer` (`ontology_admission.py:83-93`) checks only that the committed JSON names an authorized reviewer inside the date window. Nothing ties the ruling to that reviewer. §6 lists no such risk.
- **Consequence:** an author can commit a ruling naming the reviewer and admission exits 0. In `93ccbe13`, all 20 rulings name `vasiloglou` and arrive in a commit marked `Coded-By: codex/gpt-6`.
- **Test gap:** no test fails the remaining checks. `grep -n "authorization\|not current" tests/test_ontology_*.py tests/test_plugins.py` finds no assertion on either refusal.
- This is the owner's ruling to make; the plan should record it as an accepted residual and name a test for the window and authorization refusals.

**F4. Nothing keeps the "no audits ran" evidence after `implemented` (plan lines 11-12; spec line 11).**
- **What is wrong:** `adoptions/` is referenced only at `phase_tool.py:3363` (publish) and `:3732` (the `implemented` gate). `verified` and `complete` never look for the receipt.
- **Consequence:** a phase can reach `complete` with the receipt uncommitted or deleted; the "Adoption ran no wave audits" warning is printed once. Issue 120 asks that "the record should still state that no wave audits ran".
- **Reproduce:** `test_wave_adopt_recovers_phase_13_5_without_wave_audits` never commits after line 4537, yet `complete` exits 0 at line 4560. I ran it; it passes.

**F5. "Stale DEC reuse" has a risk row and no case (plan line 42 against lines 30-31).**
- **What is wrong:** §4 lists four refusals: missing, struck-through, extra changes, changed receipt. Reusing a valid marker for a different head or plan set is not among them, and no test does it.
- **Consequence:** by reading, the marker binds phase, ref, head and plan set (`phase_tool.py:3334-3336`), so it should refuse; no test would catch a regression.
- **Related:** two of the four refusals assert only exit 1, not the reason (`tests/test_tools.py:4524`, `:4550`).

**F6. The compatibility claims are untested, and one breaks released consumers (plan lines 38-39).**
- **Legacy ownership rulings:** by reading, the extra `public_key` and `signature` keys are ignored, so they remain usable. No fixture carries them (`grep -n "public_key" tests/` is empty).
- **Legacy zero-source policies:** a signed 0.1.84/0.1.85 policy has no `paths`, so the next start exits 3 with "the zero-source ruling must list every tracked path in sorted order" (`ontology_admission.py:153-154`). The message does not mention migration; `docs/ontology.html:81` does.
- **Consequence:** §9 should name these projects as affected consumers and give a case.

**F7. The fixture does not reproduce the refusal the issue reports (plan line 29; `tests/test_tools.py:4519`).**
- **What is wrong:** the issue reports `dedup: missing wave admitted evidence`; the fixture asserts `missing wave accepted evidence`. The issue also says the work was merged; the fixture stays on the phase branch, where `wave_adoption` requires `HEAD` to be (`:3327`).
- **Consequence:** the plan's "reproduce 13.5" is a nearby state, not the reported one. Whether `wave-adopt` works in the consumer's actual state is unshown.

**F8 (style). Leftover signing words.**
- `ontology_admission.py:187` still refuses with "manual sources need signed evidence".
- `.devtools/ontology/REVIEW.md` still has "Owner review and signing" and "independent human signer".

## 2. Checked and found true

- **Issue 120 route:** `wave-adopt NN --propose` and `--head FULL_SHA --dec DEC-NNN` exist, and the receipt carries `audits_run: false` (`phase_tool.py:3325-3366`).
- **The marker bound holds in code:** only the nominated DEC row may differ between the reviewed head and the tip. `wave_decision` (`:2842-2857`) and `wave_supervisor_paths` (`:3138-3165`) keep every existing line and allow one new row; the changed-file set must equal `DECISIONS.md` alone (`:3342-3344`).
- **Signature verification is gone:** no `ssh-keygen`, `public_key` or signing namespace remains in `skills/components/scripts/`. `docs/ontology.html`, `docs/adopt.html` and `docs/phase.html` describe the new behaviour.
- **One-year term:** the policy has `approved_on` 2026-12-10 and `valid_until` 2027-12-09.
- **Admission:** local request `2058c108…` is `admitted` for milestone `wave-adoption`.
- **Tests:** `tests/test_ontology_admission.py` gave 5 passed. The three wave tests (`-k "wave_adopt or approved_phase_can_register or solo_wave"`) gave 3 passed with the pinned GND supplied through `uv run --with`. Without GND on `PATH` they exit with `BRANCH_JUDGE`, which is my environment.
- **Gates:** `build_plugins.py --check` exited 0; `components_index.py --check --strict` exited 0; `PLUGIN_VERSION` is 0.1.86.

## 3. Could not check

- **The owner's rulings:** they are in chat and no record or hash exists in the repository.
- **The consumer's real phase 13.5:** out of scope and not available here.
- **The commit-range gate and the full suite:** not run. I also did not run `tests/test_plugins.py` or `tests/test_ontology_snapshot.py`.
- **F5 and F6 behaviour:** established by reading; I built no new fixtures because the review is read-only.
- **The revision at which the cited admission first exited 0:** `verified.json` now names `2c579482`.

VERDICT: CHANGES_REQUESTED
