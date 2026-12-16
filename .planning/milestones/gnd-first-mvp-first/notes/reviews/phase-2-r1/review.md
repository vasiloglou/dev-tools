Receipt confirmed: `End of phase 2 evidence. Coverage marker GND2-44-197-56.`

### Findings

#### F1 — Medium — Pre-plan-set legacy roadmap phases fail `check --plans` after selecting Incremental or Native for future work
- **Path and changed line**: `skills/phase/process-phase/scripts/phase_tool.py`, line 2994 (in `check_plans`, interacting with `retained_prerequisites` at line 1998).
- **Reproduction**:
  1. Have an older roadmap project with an already-approved, in-progress, or completed pre-plan-set phase `01` (no `dedup_plan_sets` entry for `01` in `STATE.md`, no `plan-sets/*.json` in git history, no `dvt-prerequisites` in `01-CONTEXT.md`, and `phase_status` past planning such as `plan_approved`, `executing`, or `verified`).
  2. Commit `.devtools/gnd-adoption.json` with `{"version":1,"mode":"incremental"}` (or `"native"`) for future work.
  3. Run `phase_tool.py check --plans 01`.
  4. Because `catalog` is empty, `check_plans` takes the `else` branch at line 2994 and calls `retained_prerequisites(pl, nn, catalog, proposal=True)`. That skips line 1998 (`if not catalog and not proposal: policy = "legacy"`), leaving `policy=None`, so `roadmap_prerequisites` reads `.devtools/gnd-adoption.json` (`incremental`/`native`) and fails with `expected dvt-prerequisites with incremental adoption`.
- **Consequence**: Violates Spec §6.3 ("Validate approved unit data against its original obligation after project defaults change", "Distinguish a new unit from a resumed unit", "Preserve setup and status for an unselected older project") and Claim 2 ("Future defaults apply to new units") by retroactively applying a future project default to pre-plan-set legacy phases.
- **General remedy**: In `check_plans`, when `catalog` is empty, pass `proposal=True` only if the target phase is still pre-approval (determined from `STATE.md` / `ROADMAP.md`, since `state` is already read at line 2991), and pass `proposal=False` for already-approved, in-progress, or completed pre-plan-set phases. Add a regression test exercising `check --plans` on a pre-plan-set legacy phase after switching the project default to `incremental` or `native`.

#### F2 — Medium — `roadmap_approval` uses committer-date `git log --reverse` without `--topo-order` (and `{nn}-*` glob) to identify the original approval commit
- **Path and changed line**: `skills/phase/process-phase/scripts/phase_tool.py`, lines 1949–1959 (`roadmap_approval`).
- **Reproduction**:
  1. Approve phase `01` under `incremental` at commit `C1` (committer timestamp `T1`).
  2. Switch `.devtools/gnd-adoption.json` to `legacy` at commit `C2`.
  3. Amend phase `01` at `gaps_found` in commit `C3` whose committer timestamp is earlier than `T1` (e.g., clock skew across machines or a rebased/backdated commit).
  4. `git log --full-history --simplify-merges --no-renames --reverse --format=%H HEAD -- <pattern>` orders by committer date before reversing, placing child `C3` ahead of ancestor `C1`. `first = history.split()[0]` selects `C3`, reading `.devtools/gnd-adoption.json` at `C3` (`legacy`) instead of `C1` (`incremental`).
  5. Independently, if a phase directory has no slug suffix (`phases/{nn}`, which line 1928 `folder or pl.dir / "phases" / nn` allows as a fallback), `phases/{nn}-*` at line 1949 does not match its `plan-sets/*.json` history, causing `roadmap_approval` to return `None` and fall back to the current working-tree project default.
- **Consequence**: Non-monotonic committer timestamps can bind a roadmap phase to the wrong historical commit (falsely rejecting a valid `incremental` amendment or accepting a downgrade to `legacy`), and hyphen-less phase directories bypass historical policy binding.
- **General remedy**: Add `--topo-order` to the `git log` call (or select the topological root among commits touching the plan-set manifests) so descendant amendments never sort before their ancestor initial approval, and match both `phases/{nn}` and `phases/{nn}-*` consistently with `pl.phase_dir(nn)`.

#### F3 — Medium — New tests do not expose three broken adoption decisions
- **Path and changed line**: `tests/test_tools.py`, lines 9751–9867 (`test_gnd_first_selection_T2_initial_milestone`, `test_gnd_first_selection_T2_initial_roadmap`, `test_gnd_first_selection_T3_paused_milestone`, `test_gnd_first_selection_T3_amended_roadmap`), and `devtools/plugin_parity.py`, line 858 (`adoption_case`).
- **Reproduction**:
  1. **Missing `dvt-prerequisites` on initial milestone approval**: Both `T2_initial_milestone` (line 9754–9755, `del plan["adoption"]`) and `adoption_case` (line 858) still include a `dvt-prerequisites` line. If `Milestone.prerequisite_policy` skipped `adoption_policy` when `selected is None`, every milestone and parity test would still pass while allowing a `native`/`incremental` milestone with no `dvt-prerequisites` declaration at all.
  2. **Uncommitted `.devtools/gnd-adoption.json` guard at roadmap approval**: Every test in `test_tools.py` commits `.devtools/gnd-adoption.json` via `selection_setting()` before approving. Removing lines 1995–1997 of `phase_tool.py` (`commit or restore .devtools/gnd-adoption.json before approval`) would not fail any test.
  3. **Active Legacy units after selecting Incremental/Native**: Both `T3_paused_milestone` and `T3_amended_roadmap` only test `incremental` -> change default to `legacy`. Neither workflow tests approving a Legacy unit (without `dvt-prerequisites`), changing `.devtools/gnd-adoption.json` to `incremental`/`native`, and then resuming, checking (`check --plans`), and amending without `dvt-prerequisites` (which also left F1 undetected). Additionally, `T3_amended_roadmap` does not test removing `adoption` during a roadmap `gaps_found` amendment.
- **Consequence**: Regressions in those three enforcement paths would pass the test suite unnoticed.
- **General remedy**: Add cases in `tests/test_tools.py` for: (a) an initial milestone under `incremental`/`native` with no `dvt-prerequisites` line at all; (b) roadmap `plan_approved` blocked when `.devtools/gnd-adoption.json` is uncommitted or modified in the working tree; (c) active Legacy units (both milestone and cataloged/pre-plan-set roadmap phases) continuing cleanly through resume, `check --plans`, and amendment after adopting `incremental`/`native`; and (d) rejecting removal of `adoption` during a roadmap `gaps_found` amendment.

#### F4 — Low — Symlink loop at `.devtools/gnd-adoption.json` raises uncaught `RuntimeError` outside `cmd_adoption`
- **Path and changed line**: `skills/phase/process-phase/scripts/phase_tool.py`, lines 1712–1715 (`adoption_setting`), 1938 (`roadmap_prerequisites`), 7295 (`cmd_check`), and 7522 (`gate_problems`).
- **Reproduction**: Create a self-referencing symlink `.devtools/gnd-adoption.json -> gnd-adoption.json` on Python 3.11 and invoke `phase_tool.py check --prerequisites --phase 01` or `phase_tool.py advance --to plan_approved`. `path.resolve()` raises `RuntimeError` ("Symlink loop"), which `cmd_adoption` catches at line 2064, but `roadmap_prerequisites`, `cmd_check`, `gate_problems`, and `Milestone.plan_prerequisites` (line 794) do not catch.
- **Consequence**: Unhandled traceback instead of a structured `BAD_PREREQUISITE` or gate-problem refusal when `.devtools/gnd-adoption.json` is a symlink loop.
- **General remedy**: Reject `path.is_symlink()` before calling `path.resolve()` (or catch `RuntimeError` inside `adoption_setting` and raise `ValueError`) so all callers receive `ValueError` consistently.

---

### Example-specific code check

No example-specific or fixture-specific logic was found in product code (`phase_tool.py`, `milestone_state.py`, `setup.py`, `devtools/sync.py`, skill instructions, or docs). Sample names (`scanner`, `validator-04`, `validator-39`, `sample`, `01-list`, `future`) are confined to tests and the parity probe, and `"renew"` / `"library.renew"` in `skills/components/references/rules.md` is an illustrative example matching the spec.

---

### What was verified from the packet

- **Claim 1 (Supported)**:
  - Missing `.devtools/gnd-adoption.json` defaults to `legacy` (`adoption_setting`, lines 1721–1722); malformed JSON, duplicate keys, boolean `version`, extra fields, unknown mode, and symlinks to other files are rejected (`adoption_setting`, lines 1713–1729; tested in `T1_preview`).
  - `phase_tool.py adoption` and `--preview MODE` are read-only, return exact proposed contents and rollback instructions, omit `route`, and do not infer settings from plugins, delivery, PATH, hooks, or upgrades (`cmd_adoption`, lines 2042–2065).
  - `setup.py` preview (`setup.py`, lines 1327–1330) and `devtools/sync.py` apply/dry-run (`sync.py`, lines 664–666, 721, 743) emit read-only advice without writing `.devtools/gnd-adoption.json` or modifying approved plans.
  - `--permit ACTION` requires exactly one `--phase` or `--milestone` (exit 2 otherwise), checks `prerequisite_proposal` (including GND evidence), requires `scope["application"] == args.permit`, returns only the matching route metadata (`gnd-existing-applications` for `first`/`extend`, `gnd-application` for `new`), and neither writes files nor launches any skill.
- **Claim 2 (Partially supported — blocked by F1, F2, F3)**:
  - `adoption_policy` enforces unique nonblank `decisions`, nonblank `consumer`, valid `application`, mode matching, and preservation of `adoption` scope plus `input` across amendments (allowing reordered `decisions` via `sorted()` and updated proof edges).
  - `check_prerequisites` preserves `identity = None` for unselected Legacy plans and identical digests for Phase 1 Legacy declarations, while binding `adoption` into `identity` for selected plans and still invoking GND judgment and evidence verification.
  - `Milestone.prerequisite_policy` replays `NNN-plan.md` rulings in chronological order, reading `.devtools/gnd-adoption.json` only at the first ruling, and `retained_prerequisites`/`roadmap_approval` preserve cataloged roadmap policy across resume, gap amendment, and `awaiting_commit`.
  - However, **F1** breaks pre-plan-set legacy roadmap phases under `check --plans`, **F2** can misidentify the first roadmap approval commit under non-monotonic committer dates (or hyphen-less phase dirs), and **F3** leaves key decision branches untested.
- **Claim 3 (Supported)**:
  - `skills/gnd-application/SKILL.md` and `skills/gnd-existing-applications/SKILL.md` preserve frontmatter (`disable-model-invocation: true`, asserted in `test_gnd_first_selection_installed_planning`) while documenting explicit `--permit` inspection.
  - `docs/adopt.html`, `docs/milestone.html`, `docs/phase.html`, `skills/workflow-routing/SKILL.md`, `skills/milestone/start-milestone/SKILL.md`, `skills/phase/process-phase/references/plan.md`, and `skills/components/references/rules.md` are updated consistently, with `#gnd-adoption` matching the URL in `devtools/sync.py`.
  - `devtools/PLUGIN_VERSION` bumps once (`0.2.46` -> `0.2.47`); `CASE_SHA256` in `devtools/plugin_parity.py` matches `devtools/ci_local.sh` and `devtools/release_plugins.py`; all updated file SHA-256 digests in `tests/fixtures/plugin-parity/cells.json` match `generated.sha256` for both `dvtp` and `dvtm`, and `phase_tool.py`/`milestone_state.py`/`setup.py`/`phase_tool.sha256` match identically across both packages.
  - `devtools/plugin_parity.py` and `tests/test_plugin_parity.py` exercise both packages, both workflows, and both `plugin` and `sync` deliveries, including a mutation check proving a broken `BAD_ADOPTION` error code fails the parity probe.
  - `tests/test_tools.py` retains the `T3` listing and filtering assertions (`START_FILTER`, `candidate`, `prerequisite_filter_outputs`).

---

### Limits (what could not be checked from this packet)

- No commands or tests were executed; test outcomes and parity/reachability runs are taken solely as reported evidence in `results.md`.
- Unchanged context outside the diff hunks was not present in the packet, including:
  - `Planning.__init__` (whether `pl.root` is always resolved before `adoption_setting(pl.root)` runs when `--root` traverses a symlink above the project),
  - `dedup_entry`/`dedup_source`/`prerequisite_blob`/`prerequisite_declarations` implementations (symlink handling in git trees and strict JSON parsing inside `dvt-prerequisites`),
  - `Milestone.__init__` and `Refusal`'s base class (whether `Refusal` raised inside `unit.prerequisite_policy(db.head)` in `prerequisite_proposal` is caught by `except (ValueError, OSError, subprocess.SubprocessError)` and whether passing `"phase-1"` to `Milestone(...)` at line 2035 has any side effects for milestones with other phase names),
  - `--format md` rendering for `cmd_adoption`,
  - full generated plugin contents beyond the `generated.sha256` digest manifest and `cells.json` pins, and the full `results.md` baseline/CI logs.

VERDICT: CHANGES_REQUESTED
