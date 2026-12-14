### Coverage Boundary (Truncated Packet)

The supplied packet contains `.planning/milestones/mvp-first-planning/notes/reviews/phase-2-r1/diff.patch` truncated with **3,808,409 bytes omitted** mid-hunk inside `plugins/dvtm/skills/process-roadmap-phase/references/plan.md` at new-file line 79 (`Two entries name the same file when they are the same path, when one is a folder (ending in `/`) that holds the oth`).

- **Present in full:** `.planning/milestones/mvp-first-planning/notes/phase-2-spec.md`; all shared `skills/phase/...` scripts, references, templates, and `skills/process-phase.md`; `devtools/{PLUGIN_VERSION,ci_local.sh,plugin_parity.py,release_plugins.py}`; `tests/fixtures/plugin-parity/cells.json`; `tests/{test_phase_rehearsal,test_plugin_parity,test_plugins,test_tools}.py`; `docs/phase.html`; and `plugins/dvtm` up through `plugins/dvtm/skills/process-roadmap-phase/references/implement.md`.
- **Omitted by truncation:** Remainder of `plugins/dvtm/skills/process-roadmap-phase/` (`plan.md` line 79+, `specify.md`, `verify.md`, `scripts/*`, `templates/*`), all of `plugins/dvtp/`, and any trailing manifest/inventory diffs (e.g., `devtools/plugin_inventory.json`, `.claude-plugin/marketplace.json`).

---

### Findings

#### Demonstrated Regressions / Spec & Standing-Check Violations

**F1 — `dedup_init` silently freezes `"contracts": []` on unreadable or empty `Traceability`, allowing approved contract tests to be dropped before `plan_approved` (C3 / Spec §6.2 violation)**
- **Location:** `skills/phase/process-phase/scripts/phase_tool.py:1286-1294` (and generated `plugins/dvtm/skills/process-phase/scripts/phase_tool.py:1286-1294`); interacting with `gate_problems` (`phase_tool.py:4260-4290`) and `check_prototype` (`phase_tool.py:1890-1893`).
- **Defect:** For `mvp_version: 1`, `dedup_init` reads `NN-TESTS.md` with `traceability(..., strict=True)`, but never requires `rows is not None`, non-empty `record["contracts"]`, or locked-file membership before writing `NN-DEDUP-CONTRACT.json`:
  ```python
  folder, rows = traceability(tests.read_text() if tests.is_file() else "", strict=True)
  record["contracts"] = sorted(test_path(folder, name) for _, names, guard in rows or []
                               if not guard for name in names)
  ```
  Nor does `gate_problems` enforce `traceability(..., strict=True)` at `target == "tests_approved"`. Whenever `traceability(..., strict=True)` returns `(folder, None)` or `(folder, [])`, `rows or []` silently freezes `"contracts": []` in `NN-DEDUP-CONTRACT.json`.
- **Concrete counterexample:**
  1. Initialize phase `01` (`mvp_version: 1`) and advance to `context_approved`.
  2. Write `tests/acceptance/p01_scan/test_scan.py` containing `test_lists_files` and `test_skips_hidden`, and write `01-TESTLOCK.json`.
  3. Write `01-TESTS.md` containing those two `contract` rows plus any row rejected by `strict=True` (for example, an unremoved placeholder row `| 3 | | | | |`, a manual-criterion row with no pytest ID in column 3, a row with `Kind` = `manual`, or a second markdown table under `## Traceability`).
  4. Run `phase_tool.py advance --to tests_approved` (or `dedup-init 01`).
  - **What the code returns:** Exit `0`, writing `01-DEDUP-CONTRACT.json` with `"contracts": []`.
  5. Before `plan_approved`, edit `01-TESTS.md` to delete row 3 **and** silently delete `test_skips_hidden`, leaving only `test_lists_files`. Write `01-01-PLAN.md` claiming only `test_lists_files` and run `phase_tool.py advance --to plan_approved`.
  - **What the code returns:** In `check_prototype`, `retained` is `{"tests/acceptance/p01_scan/test_scan.py::test_lists_files"}` and `set(contract["contracts"]) <= retained` evaluates `set() <= retained` → `True`. Approval exits `0` with an approved contract test silently dropped and unclaimed.
  - **What it should return:** `dedup_init` (and `advance --to tests_approved`) must reject `rows is None`, empty `record["contracts"]`, or contract paths outside `NN-TESTLOCK.json` (`dedup_require(...)`), never freezing `"contracts": []`.

**F2 — `roadmap_mvp` matches raw line `"mvp_version: 1"` instead of using `parse_frontmatter`, rejecting legal YAML frontmatter (Standing check violation)**
- **Location:** `skills/phase/process-phase/scripts/phase_tool.py:808-817` (and generated `plugins/dvtm/skills/process-phase/scripts/phase_tool.py:808-817`).
- **Defect:** `roadmap_mvp` extracts raw frontmatter lines with `re.match(r"^mvp_version\s*:", line)` and then asserts exact string equality `versions == ["mvp_version: 1"]`. This is fitted to the literal template line instead of delegating value parsing to the existing `parse_frontmatter(text)` helper (which `prototype_node` at `phase_tool.py:1876-1881` already uses after checking `len(keys) == 1`).
- **Concrete counterexamples (all legal YAML frontmatter for `mvp_version: 1`):**
  - `mvp_version: "1"` (quoted scalar, matching `phase: "01"` in `templates/CONTEXT.md`)
  - `mvp_version: 1  # roadmap protocol` (inline comment, matching `requirements:` / `turns_green:` in `templates/PLAN.md`)
  - `mvp_version:  1` (extra alignment space) or `mvp_version: 1 ` (trailing space)
  - **What the code returns:** `versions != ["mvp_version: 1"]` → raises `ValueError("missing or changed MVP initialization or mvp_version")`, blocking `init`, `check --plans`, `advance`, `wave-start`, `wave-accept`, and `wave-adopt` (`ToolError("MVP_VERSION", ...)` / `GATE_BLOCKED`).
  - **What it should return:** Keep `len(versions) == 1` to block duplicate keys, then validate the parsed value from `parse_frontmatter(text).get("mvp_version")` (accepting `1` / `"1"` with legal YAML quoting, spacing, or inline comments), returning `True`.

---

#### Optional Additions / Non-blocking Observations

- `tests/test_tools.py:382-384`: `pre_mvp_bytes` runs `git show f1b498de:skills/phase/process-phase/...`, which assumes commit `f1b498de` is reachable in local git history (will fail in a shallow clone without that commit).
- `skills/phase/process-phase/references/plan.md:91`: Uses `mvp_case: tests/acceptance/p01_scan/test_scan.py::test_lists_files` as a format illustration (matching pre-existing `test_scan.py::test_x` in the same file and spec §6.2), whereas `templates/PLAN.md` uses a generic placeholder; optional to generalize if strict separation from the test example is desired.
- `skills/phase/process-phase/scripts/phase_tool.py:3739`: `gap_prototype` checks `any(path.rglob("admitted.json"))` in sibling wave-1 directories (`path != original`); checking `accepted.json` and `integrations/*.json` as well would further harden against deleting `admitted.json` alone before altering `NN-01-PLAN.md` in `gaps_found`.

---

### What Was Verified

#### 1. Shared Source (`milestone_tests.py`, `phase_tool.py`, `devtools/*`)
- **Actual prototype call on exact candidate (`milestone_tests.py:29-55,107-111,179-199`; `phase_tool.py:3701-3730`):** `observe_pytest` materializes raw Git objects of `tip` into an isolated temp directory, runs `check_snapshot` to verify `NN-TESTLOCK.json` (plus locked files/fixtures via `check_testlock`) and `NN-01-PLAN.md` digest in the committed candidate, runs pytest with `-I -S -B`, `PYTEST_DISABLE_PLUGIN_AUTOLOAD=1`, `--confcutdir=.`, `--phase NN`, `./<node>`. `pytest_configure` rejects `addopts` that expand `config.args` or alter `--phase` before collection; `pytest_collection_finish` rejects multi-node or mismatched collection (including unparameterized selection of a parametrized test); `check_reports(..., {node: {}}, "green", "PROTOTYPE")` rejects skips, collect-only, missing/deselected nodes, and non-zero exits; root validation binds `rootpath`, `phase_planning_dir`, and `phase_acceptance_dir`.
- **Execution authority separation (`phase_tool.py:3712,3859-3862,4057-4062,5458,5471`):** Neither `wave-accept` nor `wave-adopt` runs pytest without explicit `--run-pytest`. `--override` proposals return before `prototype_proof`, and `--override DEC-NNN` in `gate_problems` cannot waive missing coverage, prototype rules, or missing/tampered proof.
- **Wave replay, stale evidence, and multi-wave retries (`phase_tool.py:3753-3763,4057-4077`):** `prototype_proof` binds `candidate`, `plan_sha256`, `phase`, `lock_sha256`, `node`, `planning_dir`, `acceptance_dir`, and commit `tree`. `wave_replay` requires `original == accepted` and re-verifies `prototype_proof` on wave 1. `cmd_wave` verifies wave-1 proof on retries, checks `wave_previous` prerequisites on wave > 1 retries (`head != base`), and verifies the entire accepted prefix + boundary when retrying an earlier accepted wave after later waves have been accepted (`mvp and tip != head`).
- **Gaps (`phase_tool.py:3733-3750,4269-4276`):** `gate_problems` runs `check_plans` and `gap_prototype` on `gaps_found -> plan_approved`, replaying wave 1 audits and prototype proof, refusing missing `accepted.json` when integration records exist, and re-checking retained adoption.
- **Adoption (`phase_tool.py:3835-3863,3877-3881,4297-4305`):** `wave_adoption` requires valid saved proof or explicit `--run-pytest` on `reviewed` (a DEC alone cannot substitute); `require_retained_adoption` re-verifies `prototype_proof` against `receipt["head"]`; `gate_problems(..., "implemented")` triggers wave/adoption validation when `current` is true even if `NN-DEDUP-CONTRACT.json` is missing.
- **Historical & downgrade protection (`phase_tool.py:799-872`):** Unmarked historical phases without `mvp.json`, `mvp_version`, `mvp_phases` entry, or git history of `mvp.json` return `False` and report `mvp_version: "legacy"` on repeat `init` without modifying files. Removing `mvp_version`, `mvp.json`, and `STATE.md` `mvp_phases` (even across a phase folder slug rename) is caught via `git log --full-history`. `CONTEXT_SKELETON` fallback includes `mvp_version: 1`.
- **Permitted independent leaves (`phase_tool.py:1901-1906`):** Wave-1 peers of `NN-01` are allowed iff they have no `claims`, no `depends_on` (`after[peer["id"]]`), and `NN-01` does not depend on them (file overlap is blocked by `check_plan_order`).
- **Parity probe and pins (`devtools/plugin_parity.py:94,949-992,1144-1147`; `devtools/ci_local.sh:42-43`; `devtools/release_plugins.py:196-197`; `tests/fixtures/plugin-parity/cells.json`):** `Probes.phase_tool` exercises real unclaimed-test refusal (with unchanged snapshot) and restored-claim approval under the same lock. Runner digests match across `ci_local.sh`, `release_plugins.py`, and `plugin_parity.py`.

#### 2. Tests & Docs
- `tests/test_tools.py`: Confirmed 22 `mvp_roadmap` cases across both `dvtp` and `dvtm` covering unclaimed coverage, `addopts` isolation, coverage/lock/leaf/wave-1 rules, broken vs fixed scanner listing and filter wave, skip/collect/missing no-call refusals, gap/stale-proof replay across each bound input, adoption proof/tamper, downgrade/rename/fallback, and pre-upgrade legacy preservation.
- `tests/test_plugin_parity.py`: `test_parity_mvp_roadmap_unclaimed` mutates only `plugins/dvtp`'s `phase_tool.py` alias to drop coverage refusal and verifies `installed_probes` catches the one-sided drift.
- `tests/test_plugins.py`: `test_paired_invocation` preserves `dvtm` pin and pins the updated `dvtp` roadmap suffix containing `mvp_case`, `wave-accept NN 1 --candidate FULL_SHA --run-pytest`, and explicit test-execution permission.
- `tests/test_phase_rehearsal.py`: Historical fixture preserved via `pre_mvp_writer`.
- Shared docs/templates (`skills/phase/phase-tests/SKILL.md`, `skills/phase/process-phase/{SKILL.md,references/*,templates/*}`, `skills/process-phase.md`, `docs/phase.html`): Aligned across Discuss, Specify, Plan, Implement, Verify, alias (`process-phase.md` explicitly states alias cannot authorize `--run-pytest`), templates, and `docs/phase.html` (preserving existing captures as legacy).
- Visible `plugins/dvtm` scripts (`phase_tool.py`, `milestone_tests.py`) have identical git blob hashes (`68420160`, `09ca595c`) to the shared scripts.

#### 3. Standing Check — Matchers Inspected and Inputs Traced
- `re.match(r"^mvp_version\s*:", line)` + `versions == ["mvp_version: 1"]` (`phase_tool.py:808,817`): Traced `mvp_version: 1`, `mvp_version: 0`, duplicate `mvp_version: 1`, `mvp_version: "1"`, `mvp_version:  1`, `mvp_version: 1  # comment`, `mvp_version: 1 ` → **failed on the last 4 legal YAML inputs (reported as F2)**.
- `re.match(r"^mvp_case\s*:", line)` + `parse_frontmatter(text)["mvp_case"]` (`phase_tool.py:1879-1881`): Traced missing key, duplicate key, empty value, full path, parametrized path `test_scan.py::test_x[a]`, quoted value → relies on `parse_frontmatter` after cardinality check.
- `traceability(..., strict=True)` (`phase_tool.py:1840-1852`: `^## Traceability`, `markdown_tables`, `len == 5`, `cells[-1] in ("guard", "contract")`, `TEST_ID.findall(cells[2])`): Traced missing section, 0 data rows, 4-column table, 2 tables, `Kind` = `manual` / `` `contract` ``, row without test ID → returns `(folder, None)` or `(folder, [])`, which `dedup_init` silently turns into `"contracts": []` (**reported as F1**).
- `name.partition("::")[0] in files` (`phase_tool.py:1893`): Traced function node, class method node (`a.py::Cls::test_m`), parametrized node (`a.py::test_m[1]`), bare filename (normalized via `test_path`), foreign path (`p02_dupes/...`), and file-only node (`a.py`, later rejected at collection in `milestone_tests.py:52`).
- `:(glob){PLANNING}/phases/{nn}-*/{nn}-EVIDENCE/dedup/mvp.json` (`phase_tool.py:812`): Traced slug rename (`01-scan` → `01-renamed`), decimal phase `13.5`, and `PLANNING = "my plans"`.
- `sys.argv[-2:] if sys.argv[-3] == "--phase" else None`, `config.getoption("--phase") != phase or config.args != [node]`, and `self.selected != [self.roadmap[1].removeprefix("./")]` (`milestone_tests.py:41,52,107`): Traced `--milestone` invocation, `--phase 01 ./tests/...::test_lists_files`, parametrized node, unparameterized node matching parametrized test, `addopts = test_other.py`, `addopts = -q`, `addopts = --collect-only`, `addopts = -k other`.

---

### What Could Not Be Checked

- **Truncated diff content (`3,808,409` bytes omitted):** Could not inspect `plugins/dvtp/` (any skill, script, template, or manifest), the remainder of `plugins/dvtm/skills/process-roadmap-phase/`, `.claude-plugin/marketplace.json`, or `devtools/plugin_inventory.json`.
- **Unchanged code outside diff hunks:** Could not inspect implementations of `TEST_ID`, `markdown_tables`, `parse_frontmatter`, `split_frontmatter`, `dedup_read`, `dedup_publish`, `check_plan_order`, `plan_order`, `check_testlock`, `wave_previous`, `wave_boundary`, `wave_unchanged`, `cmd_complete`, or the remainder of `gate_problems` (e.g., `verified` / `complete` transitions) and `cmd_wave` (pre-existing `head == base` path).
- **Execution and full-file digests:** Read-only packet review; could not execute the claimed 22 focused cases, 30 impact checks, 302 packaging checks, 42 paired probes, `build_plugins.py --check`, `ci_local.sh`, or recompute full-file SHA-256 hashes pinned in `ci_local.sh`, `release_plugins.py`, `plugin_parity.py`, `cells.json`, and `test_plugins.py`.

VERDICT: CHANGES_REQUESTED
