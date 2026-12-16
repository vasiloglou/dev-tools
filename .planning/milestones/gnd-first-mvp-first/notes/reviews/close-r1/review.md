### End Marker Check

Exact end marker at `.planning/milestones/gnd-first-mvp-first/notes/close-verification.md` (line 76):

> `End of verification. Coverage marker GND-CLOSE-913-81-4.`

Packet is complete as supplied (no truncation observed).

---

### Concrete Findings

#### F1 — Undiagnosed serial-run failure in `tests/test_workflow_routing_guard.py` without full-file pass or recorded failure output
- **Location:** `.planning/milestones/gnd-first-mvp-first/notes/close-verification.md` (lines 25, 28–33, 3), `.planning/milestones/gnd-first-mvp-first/notes/close/exceptions.tsv` (lines 74–84).
- **Severity:** High (blocking for clean local close disposition).
- **Missing evidence / reproduction:** After 11 `tests/test_workflow_routing_guard.py` failures in the `-n 8` full run on `cbe059ed`, the **serial** 92-case rerun with Apple Git 2.54.0 selected directly (`PATH="/Library/Developer/CommandLineTools/usr/bin:$PATH" ... tests/test_workflow_routing_guard.py`) still exited non-zero: `"one refusal at the final reapproval and 91 successes"`. Only a narrower 13-case `-k` subset then exited 0. The packet records neither the failing test ID, nor the verbatim refusal/traceback output, nor any full-file exit-0 run of `tests/test_workflow_routing_guard.py`.
- **Impact:** A failure at `"the final reapproval"` during an uncontended serial run cannot be safely attributed solely to parallel `-n 8` load sensitivity without inspecting the failure output and root cause—especially since Phases 1–2 directly modified approval/reapproval and selection binding in the workflow tools. Relying on a 13-case subset rerun leaves an undiagnosed failure in an approval-guard test suite while claiming all 81 failures have focused recoveries.
- **Remedy:** Record the exact failing test ID and verbatim refusal/traceback from the 92-case serial recurrence, determine whether it is a genuine timing/race defect (e.g., timestamp granularity) or a logic regression, fix it if reproducible, and run the entire `tests/test_workflow_routing_guard.py` module serially to a documented exit 0 (retaining verbatim output).

#### F2 — Unaccounted +781 source lines in `008-phase-5.md` omitted from `compatibility.patch` and `compatibility.sha256`
- **Location:** `.planning/milestones/gnd-first-mvp-first/008-phase-5.md` (lines 44–49, 56–58, 93–109, 132–134, 142), `.planning/milestones/gnd-first-mvp-first/007-phase-5.md` (lines 68–70), `.planning/milestones/gnd-first-mvp-first/notes/phase-5/compatibility.patch` (lines 1–125), `.planning/milestones/gnd-first-mvp-first/notes/phase-5/compatibility.sha256` (lines 1–4), `.planning/milestones/gnd-first-mvp-first/notes/close-verification.md` (line 49).
- **Severity:** Medium (review completeness / auditability).
- **Missing evidence:** Comparing `phase_tool.py status` against the same base `95e959b4`:
  - `007-phase-5.md` (`74c6656d`): `551 source, 281 tests, 28 fixtures, 26 generated`
  - `008-phase-5.md` (`9dcd1faf`): `1341 source, 293 tests, 29 fixtures, 32 generated`
  The deltas for `tests` (+12), `fixtures` (+1), and `generated` (+6) match `compatibility.patch` and `compatibility.sha256` exactly, but `source` grew by **+790 lines**, whereas `compatibility.patch` adds only **9** non-test/non-fixture lines (`PLUGIN_VERSION` +1, `ci_local.sh` +2, `plugin_parity.py` +1, `release_plugins.py` +2, `upgrade-prior.json` +3). Unlike records `003`–`007` (each of which retained a `project-evidence.patch`), `008-phase-5.md` includes no `project-evidence.patch` and no complete changed-file manifest for `74c6656d..9dcd1faf` (or `cbe059ed..9dcd1faf`), even though `reach_gate.py phase` (lines 44–49) indicates `.devtools/reach-evidence.json` was updated for 31 cumulative dispositions.
- **Impact:** The close reviewer cannot confirm from the packet that `compatibility.patch` + `compatibility.sha256` account for every non-evidence file modified in `3670d1e5` and `9dcd1faf` and that the remaining ~781 added source lines contain only reachability/administrative evidence.
- **Remedy:** Add a `project-evidence.patch` (or full `git diff --name-status` + per-file SHA-256 manifest covering `cbe059ed..9dcd1faf` and reconciling the +790 source delta) to the supplemental/close evidence so all modified paths are verifiable.

#### F3 — Missing recovery command and verbatim runner summaries required by Plan §9
- **Location:** `.planning/milestones/gnd-first-mvp-first/notes/close-verification.md` (lines 21, 24–33, 37–43), `.planning/milestones/gnd-first-mvp-first/notes/gnd-first-mvp-first-plan.md` (§9).
- **Severity:** Medium (verification record completeness).
- **Missing evidence:** Plan §9 requires retaining `"commands, exits, revisions, expected and observed results, skips and limits."` `close-verification.md` omits:
  1. The exact command and verbatim pytest summary for the `16 hand-off setup errors` rerun (which also targeted `cbe059ed`, prior to `3670d1e5` and `9dcd1faf`).
  2. Verbatim pytest summaries and exit codes for the `controller`, `guard` (92-case and 13-case), and `rehearsal` recovery commands.
  3. Verbatim pytest summaries (passed/deselected/duration) for the `core` (`gnd_first_core`) and `adoption` (`installed_adoption or gnd_first_adoption`) exit-gate reruns at `3670d1e5` (only prose counts are given, neither command appears in `008-phase-5.md`'s `gates:`, and `core` was not rerun after `9dcd1faf` edited `tests/test_tools.py`).
- **Impact:** Because focused recoveries and exit gates substitute for a clean full-suite exit 0 under the once-at-close cadence, omitting verbatim runner outputs and the `handoff` command weakens traceability.
- **Remedy:** Record the exact `handoff` recovery command (ideally rerun on `9dcd1faf`) and verbatim pytest summary lines, exits, and revisions for all recovery runs and all three close exit gates in `close-verification.md`.

#### F4 — Upgrade catalog fix not shown to cover baseline release `0.2.45` if `standing-rules.md` changed after `plugins-v0.2.0`
- **Location:** `.planning/milestones/gnd-first-mvp-first/notes/phase-5/compatibility.patch` (lines 45–57, 69–101), `.planning/milestones/gnd-first-mvp-first/notes/close-verification.md` (line 59).
- **Severity:** Low (hardening / boundary check).
- **Missing evidence:** `upgrade-prior.json` adds one SHA-256 (`83b979d30c05d2bb6eebbd790fa331fcada930bc5150ff3d62fd237eb3bb03c9`) for `skills/process-phase/references/standing-rules.md`, verified across the 7 tags in `SUPPORTED_RELEASES` (up through `plugins-v0.2.0` per `exceptions.tsv`). The milestone baseline is released `dvtm 0.2.45` (`31a88c74`), whose `standing-rules.md` digest is not shown in the packet.
- **Impact:** If `standing-rules.md` changed between `plugins-v0.2.0` and `0.2.45`, upgrading from `0.2.45` to `0.2.51` would hit the same companion-file refusal.
- **Remedy:** Verify the SHA-256 of `skills/process-phase/references/standing-rules.md` at `31a88c74` (`0.2.45`, both `dvtm` and `dvtp`) and either record confirmation that it matches `83b979d3...` or include its digest in `upgrade-prior.json` if it differs.

---

### Assessment of Milestone Requirements & Claims

#### C1–C5 and O1–O6
- **C1 / O1 (`003-phase-1.md`, `close-verification.md`):** Supported by recorded evidence. Checkpoint failure (48 failed) halted expansion, recovered on the original 48 controls, expanded to 71 `gnd_first_core` cases after `phase-1-r2` repairs, and reported 71 passing cases at `3670d1e5`.
- **C2 / O2 (`004-phase-2.md`):** Supported by recorded evidence. Legacy/Incremental/Native selection, reversible preview, 2-of-50 incremental scoping, approval/amendment/resume binding, and read-only upgrade preservation passed 60 `gnd_first_selection` cases and 38 core/roadmap controls.
- **C3 / O3 (`005-phase-3.md`):** Supported by recorded evidence. Shared physical-line section reader reproduced 244/244 historical record outcomes (111 accepted, 133 refusals: 80+27+11+10+5 = 133) across four installed copies with zero unexplained differences; `reader-audit` and Prove parser restriction retained; 71 `gnd_first_reader` cases passed after `phase-3-r1` fixes.
- **C4 / O4 (`006-phase-4.md`):** Supported by recorded evidence. Seeded literal-only and duplicate-host-decision trials failed under changed input and changed model respectively, held the ledger, and passed after general repair; 17 `gnd_first_repair` cases and 9 stop/triage controls passed.
- **C5 / O5 (`007-phase-5.md`, `close-verification.md`):** Supported by recorded evidence. Library fixture L1–L5 equivalence, reserved-loan denial (`denied reserved`), overdue priority, contrary/broken-model controls, write-blocking regressions, and rollback restoration passed across `dvtm`, `dvtp`, and synced roadmap (`3` `gnd_first_adoption`, `6` installed/policy, `10` routing/selection cases, and `6` close adoption cases reported at `3670d1e5`).
- **O6 (Paired delivery & compatibility, `003`–`008`):** Paired parity (`8 solo, 12 dual, 197 paths, 56 executable pairs, 0 skipped`, digest `2e7226fa...`) and 74 upgrade + 71 CI/release tests passed at `3670d1e5` (`0.2.51`), subject to F2 and F4.

#### Prior Review Coverage and Dispositions
- Plan review (`001-plan.md`, `002-plan.md`): `001` (`station: plan gate`) was properly superseded by `002` (`station: plan`) while preserving the identical plan digest `df4ea39f...`, owner delegation (`auto=true`), and `plan-r1` dispositions (F1–F2 rejected, F3–F9 mapped to phases 1–5 and close).
- Phase reviews (`003`–`007`, `close-verification.md`): All 5 phases have committed records and one completed independent Gemini-high review (`phase-1-r2` replacing truncated `phase-1-r1`, plus `phase-2-r1` through `phase-5-r1`). The finding totals are internally consistent: 6 + 4 + 5 + 3 + 0 = **18 findings** (15 fixed, 3 rejected).
- **Important coverage nuance (correctly acknowledged in `003`–`006` and `close-verification.md`):** `review_tool.py status` exited 0 on the five completed phase packets only because they used explicit frozen patch files under the `spec` subject; the post-review repair commits in Phases 1–4 (`0e14b6dc`, `e84e08fe`, `f32a60fc`, `c62a5edd`) were checked by regression tests and received no second independent review.

#### Question Sweep (`close-verification.md` lines 53–62)
- Plan Q1–Q3, `001`–`002`, `003` (`cost-source`), and `004`–`008` are all present and substantively answered with bounded claims and record citations. No dangling open question from `001`–`007` was dropped; `008`'s close obligation ("Account for the full run and its recoveries at close") is partially unmet due to F1 and F3.

#### Original Full Suite Failure vs. Focused Recoveries
- Full-suite accounting is arithmetically exact: `65 failed + 6576 passed + 4 skipped + 16 errors = 6,661` unique items; `exceptions.tsv` lists exactly `85` data rows = `16` handoff errors + `17` upgrade failures + `2` acceptance failures + `33` controller failures + `11` guard failures + `2` rehearsal failures (`81` failures/errors) + `4` excluded skips (`test_panel_live_synthetic` and 3 non-UTF-8 filename tests, none required).
- F5 reconciliation math is internally consistent: `807` (`selected.txt`) + `151` (`compatibility.ids`: 74+71+6) − `45` overlap = `913` affected cases (`892` passed in full run + `19` repaired + `2` added = `913`).
- However, the claim that all 81 failures/errors have clean focused recoveries is **not fully established** because of F1 (the serial recurrence in `test_workflow_routing_guard.py`) and F3 (missing `handoff` command and verbatim recovery summaries).

#### Supplemental Repairs & `compatibility.patch`
- **Upgrade catalog repair (`3670d1e5`, version `0.2.51`):** The authored changes in `compatibility.patch` (`devtools/PLUGIN_VERSION`, `devtools/ci_local.sh`, `devtools/plugin_parity.py`, `devtools/release_plugins.py`, `skills/commit-checks/references/upgrade-prior.json`, `tests/fixtures/plugin-parity/cells.json`, `tests/test_reach_upgrade.py`) are concise, internally consistent in all SHA-256 pins (`494d2f93...` for `cells.json`, `adced493...` for `plugin_parity.py`, `49d154de...` for `upgrade-prior.json` matching `compatibility.sha256`), and add two negative one-byte mutation tests for `standing-rules.md`. Subject to F2 (unaccounted +781 source lines) and F4 (`0.2.45` baseline check).
- **Acceptance fixture repair (`9dcd1faf`):** Replacing `Mock(PLUGIN=p.plugin)` in `tests/test_tools.py::test_acceptance_decision_parsed_once` with `SimpleNamespace(**runpy.run_path(str(scripts / "phase_tool.py")))` and `monkeypatch.chdir(p.root)` cleanly eliminates the stale test double while preserving `Checkout`, `Milestone`, `unit.state(db.head)`, and `helper = unit.tests`. Minor unverified observations: needing `monkeypatch.chdir(p.root)` suggests `phase_tool.py` helpers may rely on CWD rather than `Checkout`'s `root` argument, and `from unittest.mock import Mock` remains imported (cannot verify whether later lines in the function still use `Mock`).

#### Residual Risk & Local Close Support Under Once-at-Close Cadence
- Using the delegated once-at-close cadence (`close-scheduling.md`) with focused recoveries rather than repeating a 2+ hour full suite is compatible with the approved plan (`002-plan.md`), provided every failure is cleanly diagnosed/recovered and the supplemental diff is fully audited.
- Residual risks remain: unreviewed post-finding repair diffs in Phases 1–4, unverified live clients / independent consumer repos / hosted merge matrix, machine-load sensitivity in controller tests, and potential timing/reapproval instability in `workflow-routing` guard tests.
- **Local close readiness:** **Not yet supported** until F1 (serial guard failure diagnosis + clean full-file pass), F2 (complete accounting for the +790 source delta in `008-phase-5.md`), and F3 (missing `handoff` command and verbatim runner summaries) are addressed.

---

### Coverage & Limits

- **Verified (from supplied packet only; no commands were executed):**
  - All 14 supplied files, their internal cross-references, and matching SHA-256 digests where cited within the packet (`plan`, `001-plan.md`, `compatibility.patch`, `compatibility.sha256`, `exceptions.tsv`).
  - Complete line-by-line review of `compatibility.patch`, `compatibility.sha256`, `exceptions.tsv`, `close-scheduling.md`, and `close-verification.md`.
  - Arithmetic consistency of `exceptions.tsv` (81 failures/errors, 4 skips, 6,661 total), F5 reconciliation (913 affected cases), phase finding totals (18 findings: 15 fixed, 3 rejected), `001`–`008` evidence reference count (189 entries), and `007` vs `008` line-count deltas.
- **Could not check:**
  - Any file outside the 14-file compact packet, including repository source/test code outside `compatibility.patch`, the ~175+ hashed evidence artifacts referenced in `001`–`008`, `notes/reviews/*/review.md` and `FINDINGS.md`, `close/affected.tsv`, `close/selected.txt`, `auto-intake.md`, `phase-*-spec.md`, `phase-*-gate.md`, `phase-5-upgrade.md`, `phase-5-acceptance.md`, private JUnit XML, and private usage controller journals.
  - Actual SHA-256 hashes on disk, git commit trees, hosted CI runs, or execution of any test/check command.

VERDICT: CHANGES_REQUESTED
