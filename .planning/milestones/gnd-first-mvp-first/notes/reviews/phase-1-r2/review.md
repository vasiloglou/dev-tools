Receipt confirmed: `End of phase 1 evidence. Coverage marker GND1-48-197-56.`

## Concrete Findings

### F1 — High: Constraint-ruling commit check (`revision + "^" if revision else "HEAD"`) breaks merged histories, root commits, and check-vs-gate consistency
- **Path & line:** `skills/phase/process-phase/scripts/phase_tool.py:1793` (`prerequisite_observation`)
- **Evidence:**
  ```python
  dedup_require(prerequisite_blob(root, revision + "^" if revision else "HEAD", name) == ruling, "commit the scoped owner ruling")
  ```
- **Code fitted to fixtures & legal inputs outside fixtures:**
  In `tests/test_tools.py:9595-9607`, `"kind": "constraint"` is only exercised via `prerequisite_check` (`revision=None`), where `HEAD` contains `evidence/constraint.md`. No test in `T1`–`T4` approves or enters a milestone or roadmap phase with a constraint ruling (`revision != None`). Outside the fixtures, legal Git histories fail or behave inconsistently:
  1. **Merge commit in either workflow:** Commit `B1` on a branch off `main` (`M0`) commits the prior owner ruling `evidence/constraint.md`; `B2` commits `evidence/reader.json`, the plan/CONTEXT, and approval; `M1` merges the branch into `main` (first parent `M0`, second parent `B2`). Running `milestone check`/`milestone start` at `rev=M1`, or `wave-accept --candidate M1` / `wave-adopt --head M1`, inspects `M1^` (= `M0`), which predates the branch and lacks `evidence/constraint.md`, falsely refusing with `missing committed prerequisite input evidence/constraint.md`.
  2. **Proposal-vs-gate contradiction (and root commits):** Commit `C1` commits `sample/`. Commit `C2` commits `evidence/constraint.md`, `evidence/reader.json`, `reader-plan.md`, and `002-plan.md` (or in roadmap, `01-CONTEXT.md` where `candidate == C2`). `phase_tool.py check --prerequisites --milestone reader` (`revision=None`) checks `HEAD` (`C2`) and exits `0`, whereas `milestone_state.py:plan_prerequisites` (`revision=gate=C2`) checks `C2^` (`C1`) and refuses with `BAD_PREREQUISITE`. Conversely, in the roadmap workflow, `check --prerequisites`, `advance --to plan_approved`, and `wave-start` all pass `revision=None` (`HEAD`), accepting a ruling committed in the same commit as `01-CONTEXT.md` (not strictly prior) and then passing `wave-accept --candidate C3` because `C3^ == HEAD`. Any root commit (`revision` with no parent) also fails `revision + "^"` unconditionally.
- **Impact:** Refutes Claim 2 (and constraint support under Claim 1) on valid committed repositories: legally merged constraint rulings are falsely refused at entry, and the planning check disagrees with milestone gate enforcement on identical commits.

### F2 — Medium: `Milestone.plan_prerequisites` calls `prerequisite_declarations` outside its exception handler
- **Path & line:** `skills/phase/process-phase/scripts/milestone_state.py:773,778` (`Milestone.plan_prerequisites`)
- **Evidence:**
  ```python
  if b"dvt-prerequisites" not in plan or not db.tool.prerequisite_declarations(plan, "dvt-prerequisites"):
      ...
          if b"dvt-prerequisites" in raw and db.tool.prerequisite_declarations(raw, "dvt-prerequisites"):
  ```
  Both calls occur before the `try ... except (OSError, ValueError, subprocess.SubprocessError)` block at `milestone_state.py:789-792`.
- **Reproduction (legal/boundary input outside fixtures):**
  1. Put a malformed unfenced declaration in a milestone plan (e.g., `dvt-prerequisites {"version":1,"version":1}` or `dvt-prerequisites: {...}`), or an unselected/historical milestone plan whose unfenced prose wraps so that `dvt-prerequisites` begins a line (e.g., `dvt-prerequisites is not used in this milestone.`).
  2. Run `phase_tool.py milestone check`, `status`, `setup`, or `start`. `prerequisite_declarations` raises `ValueError` (or `UnicodeDecodeError`) uncaught by `plan_prerequisites` instead of raising `Refusal("BAD_PREREQUISITE", ...)`.
- **Impact:** Breaks structured `BAD_PREREQUISITE` refusal reporting in the milestone workflow and can crash unselected/historical milestone readers on unfenced prose starting with `dvt-prerequisites`.

### F3 — Medium: `check --plans NN` refuses validly amended prerequisites during `gaps_found` re-planning
- **Path & line:** `skills/phase/process-phase/scripts/phase_tool.py:2826-2831` (`check_plans`)
- **Evidence:**
  ```python
  if prerequisites:
      catalog = prerequisite_catalog(pl, nn) if (pl.dir / "STATE.md").is_file() else {}
      if catalog:
          retained_prerequisites(pl, nn, catalog)
      else:
          roadmap_prerequisites(pl, nn)
  ```
- **Reproduction (legal input outside fixtures):**
  1. Approve a selected roadmap phase `01` (`STATE.md` records `dedup_plan_sets["01"]` referencing the approved catalog with `prerequisites_sha256 = HASH_1`), or an unselected approved phase (`catalog` without `prerequisites_sha256`).
  2. Re-enter planning via `phase_tool.py advance --to gaps_found` and amend `01-CONTEXT.md` with a valid updated `dvt-prerequisites` (`HASH_2`), following `skills/phase/process-phase/SKILL.md` ("return a changed plan for approval").
  3. Run `phase_tool.py check --plans 01`. Because `dedup_plan_sets["01"]` still points to the prior catalog until re-approval commits, `check_plans` runs `retained_prerequisites(pl, "01", catalog)` and fails with `approved prerequisite selection changed`, even though `check --prerequisites --phase 01` and `advance --to plan_approved` (`gate_problems` at lines `7354-7359`, which calls `check_plans(..., prerequisites=False)`) both accept `HASH_2`.
- **Impact:** Contradicts `advance --to plan_approved` and blocks `check --plans` during documented roadmap plan-amendment workflows.

### F4 — Medium: Milestone deletion-rejection path (`milestone_state.py:774-779`) is untested; `T1`/`T4` entry-refusal assertions use wildcard `"."`
- **Path & line:** `tests/test_tools.py:9710-9715` (and `:9550`, `:9555`, `:9741`)
- **Evidence:**
  In `test_gnd_first_core_T4_milestone`:
  ```python
  for path, changed in ((proof, proof.read_text() + "\n"), (p.plan, p.plan.read_text().replace(selected, ""))):
      saved = path.read_bytes()
      path.write_text(changed)
      p.refuse("start", ".", "phase-2", expect=token)
      path.write_bytes(saved)
  ```
- **Reproduction:**
  When `p.plan` is mutated in the working tree without recording a new plan ruling (`003-plan.md`), `milestone_state.py:binding` checks `decision_note(..., plan_sha256=digest(plan), ...)` at line `809` *before* calling `self.plan_prerequisites` at line `812`. The command refuses with `BAD_APPROVAL` (plan digest mismatch) and never reaches `milestone_state.py:774-779`. Because `p.refuse("start", ".", ...)` matches any character, the test passes without verifying `BAD_PREREQUISITE`. Similarly, `p.blocked(".", *APPROVE_SCAN)` (`:9550`), `p.refuse("check", ".")` (`:9555`), and `p.blocked(".", *START_FILTER)` (`:9741`) do not assert prerequisite-specific diagnostics. A legal test input outside the fixture is amending `reader-plan.md` to delete `dvt-prerequisites` *and* recording an amended `003-plan.md` ruling matching the new `plan_sha256`, then verifying refusal with `BAD_PREREQUISITE`.
- **Impact:** Leaves the milestone selection-deletion guard (`milestone_state.py:774-779`) unexercised and allows unrelated refusal errors to satisfy `T1`/`T4` gate assertions.

### F5 — Low: Path-safety check `path.resolve() == path` diverges from `_premise_notes` alias handling
- **Path & line:** `skills/phase/process-phase/scripts/phase_tool.py:1854,1901` (cf. `_premise_notes` at `:1907-1909`)
- **Evidence:**
  `roadmap_prerequisites` (`:1854`) and `prerequisite_proposal` (`:1901`) enforce:
  ```python
  dedup_require(path.resolve() == path and path.is_relative_to(pl.root), ...)
  ```
  Directly below at `:1907-1909`, the existing `_premise_notes` explicitly resolves `pl.root`:
  ```python
  def _premise_notes(pl, folder, nn):
      """Allow aliases above the project, never a redirect inside it."""
      root = pl.root.resolve()
  ```
- **Reproduction (legal input outside fixtures):** If `Planning.root` is not already resolved at construction (unverifiable from the diff alone—see Review Limits) and a project is opened through a symlinked ancestor directory (e.g., `/tmp/proj` on macOS where `/tmp -> /private/tmp`, or a symlinked workspace folder on Linux), `path.resolve() == path` evaluates to `False`, rejecting even unselected roadmap phases on `check --plans`, `advance`, and `wave-*`, as well as `check --prerequisites`.
- **Impact:** Potential regression of alias preservation (spec §3) and unselected compatibility on symlinked ancestor paths; comparing `path.resolve() == pl.root.resolve() / path.relative_to(pl.root)` avoids depending on whether `pl.root` was pre-resolved.

### F6 — Low: `rules_check.py` checks global `not broken` instead of per-rule findings on `fail` verdicts
- **Path & line:** `skills/components/scripts/rules_check.py:1181-1186` (`prerequisite_rules`)
- **Evidence:**
  ```python
  if row['verdict'] not in ('pass', 'fail') or (row['verdict'] == 'fail' and not broken):
      raise Problem(f'GND could not judge {name}')
  ```
- **Reproduction (malformed judge report outside fixtures):** If a defective/truncated GND report returns `verdict: "fail"` with offending facts for `outcome_inventory_complete` and `verdict: "fail"` with `offending_facts: []` for `prerequisite_supported`, `broken` is non-empty, so `prerequisite_supported`'s missing offending facts pass line `1185` silently and only `outcome_inventory_complete` is reported. Checking `not any(r['id'] == name for _, r, _, _ in broken)` closes the gap.
- **Impact:** Minor diagnostic-integrity gap when both rules fail simultaneously and one omits offending facts (exit code remains `1`).

---

## Verification Against Claims

- **Claim 1 (Partially supported; weakened by F1 and F6):**
  - Verified by code inspection in `skills/components/references/phase-prerequisite-rules.json:1-70` and `skills/components/scripts/rules_check.py:1139-1198,1378-1417` that GND judges both guarded rules (`prerequisite_supported` with `any_of` over `failed_omission` and `approved_constraint`, and `outcome_inventory_complete` requiring `edge_scan` for every `selected_outcome`), checks exact binding counts against the validated population, refuses unavailable GND / missing rules / indeterminate verdicts / inconsistent exit codes, and permits an explicit empty inventory (`edges: []`) only when `outcome_inventory_complete` passes and `prerequisite_supported` has zero bindings.
  - Verified in `skills/phase/process-phase/scripts/phase_tool.py:1759-1847` that `omission_fact` requires exact baseline match (`exit == 0`), refuses `omitted.exit == 1` without a recorded byte mismatch, withholds `failed_omission` when omitted stdout matches expected (so `export` receives no support fact and is rejected by GND), and uses arbitrary nonblank identifiers with no hardcoded `list`/`reader`/`export` names in product code.
  - Refuted for constraint-backed snapshots under F1 (`phase_tool.py:1793`).
- **Claim 2 (Refuted on constraint snapshots & re-planning; supported for omission bindings and authority separation):**
  - Verified that commands in evidence are treated purely as data and never executed (`phase_tool.py:1788,1797,1805`), `check --prerequisites` is read-only and does not grant execution authority, and core/prototype proof and execution permission gates remain separate in `milestone_state.py:812` and `phase_tool.py:6015,7354-7365`.
  - Verified that omission input-tree digests (`prerequisite_tree`/`prerequisite_input`, `phase_tool.py:1716-1756`), distinct non-input evidence paths (`:1779`), and approved `prerequisites_sha256` bindings in roadmap `plan-sets` (`plan_set_id`, `retained_prerequisites`, `wave_layout`, `gate_problems`, `advance_locked`) reject tampered omission evidence and tampered inputs.
  - Refuted by **F1** (constraint ruling check on merge/same-commit snapshots), **F2** (uncaught `ValueError` in `milestone_state.py`), **F3** (`check --plans` during `gaps_found`), and **F4** (untested milestone deletion-rejection path).
- **Claim 3 (Partially supported; full `test_plugin_parity.py` still running per `results.md`):**
  - Verified that unselected roadmap plan-set IDs (`plan_set_id(files, None)` at `phase_tool.py:1865-1867`) and `roadmap_estimate` (`:940-961`) preserve historical hashes when `prerequisites_sha256` is absent, and unselected milestones with no `dvt-prerequisites` avoid GND invocation.
  - Verified cross-file digest consistency across `devtools/PLUGIN_VERSION` (`0.2.46`), `devtools/plugin_inventory.json` (+1 shared file), `devtools/plugin_parity.py`, `devtools/ci_local.sh`, `devtools/release_plugins.py`, `tests/fixtures/plugin-parity/cells.json`, `tests/test_plugin_parity.py` (including one-copy mutation test `test_parity_prerequisite_refusal_in_one_installation`), `tests/test_plugins.py`, `tests/test_release_plugins.py`, `docs/{components,milestone,phase}.html`, skill docs, and `generated.sha256` (all 30 listed generated files match their `cells.json` document hashes and show identical script hashes across `dvtm` and `dvtp`).
  - Note: `results.md` reports that the author's beast-3 runs passed `gnd_first_core` (48 passed), plan/wave (50 passed), `tests/test_ci_local.py` (32 passed), standalone parity, and the prerequisite changed-copy test, while the full `tests/test_plugin_parity.py` suite was still running when the packet was frozen.

---

## Review Limits

- This review inspected only the supplied packet; no code or tests were executed by this reviewer.
- Unmodified context outside `authored.patch` was not supplied and could not be checked, specifically:
  - `Planning.__init__` (whether `pl.root` is pre-resolved, affecting F5's runtime trigger, and whether `pl.prerequisite_selection` is initialized before `gate_problems` sets it at `phase_tool.py:7357` for any direct caller of `_plan_approval_problems` or `advance_locked`).
  - `rules_check.py:describe(binding)` (whether `describe(None)` at `rules_check.py:1196` handles `binding=None` safely in default `--format text` error output).
  - Pre-existing helpers called by new code: `unfenced_lines`, `planning_rows`, `dedup_source`, `dedup_entry`, `dedup_read`, `native_adapter()` (`literal_path`, `premise_revision`, `safe`, `premise_asset`, `document`), and `milestone_state.py`'s `self.inventory()` / `self.introduction()`.
  - The generated plugin file contents themselves (only their paths and SHA-256 digests in `generated.sha256` were supplied), git history/commits `b1bc7e9a..a6a26792`, and the incomplete `tests/test_plugin_parity.py` run noted in `results.md`.

VERDICT: CHANGES_REQUESTED
