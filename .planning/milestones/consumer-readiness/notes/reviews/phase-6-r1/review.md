### Visibility confirmation
Last changed test file in the supplied diff: `tests/test_trial_comparison.py`.

---

### Confirmed defects

1. **Zero-edit measured failures are rejected as missing/invalid evidence in both workflows**
   - **Locations**: `skills/coders/scripts/trial_comparison.py:172`, `skills/coders/scripts/trial_comparison.py:194`, `skills/coders/scripts/trial_comparison.py:219`, `skills/coders/scripts/trial_comparison.py:440`
   - **Defect**:
     - In roadmap replay (`changes()`), line 172 requires `patch.startswith(b"diff --git ")` and raises `Excluded("missing_patch")` on an empty `0`-byte patch (and line 194 requires non-empty `hunks`, rejecting empty-file creation/deletion or mode-only diffs as `patch_mismatch`).
     - In `scope()`, line 219 unpacks `added, deleted = map(sum, zip(*changed.values()))`, which raises `ValueError: not enough values to unpack (expected 2, got 0)` whenever `changed` is empty (`{}`).
     - In milestone replay (`track_lines()`), an empty diff between `base` and `candidate` leaves `changed = {}` and calls `scope(changed, assignment["track"])` at line 440, hitting the same `ValueError` (caught by `INVALID` and turned into `comparison refused: invalid evidence`).
   - **Minimal legal reproducible cases**:
     - *Roadmap*: Run `experiment(tmp_path, failure=True)` from `tests/test_trial_comparison.py` where the local `qwen` double exits `0` without editing `answer.py`. `codex_gate.py` exits `0` (`added=0`), `verify.py` runs and fails (`test_exit=1`, `outcome="test-failed"`), and `trial.patch` is `b""`. Calling `coders trial --phase-dir ... --import-result ... --primary-tree ... --primary-test-exit 0` fails with exit `2` (`coders: comparison refused: missing_patch`). If imported without `--primary-tree` and paired via a valid `comparison.json` (`patch_sha256 = sha256(b"")`, `tests=[{"path":"verify.py","exit":1}]`), `coders report --phase-dir ... --json` excludes the pair with `{"eligible": false, "reason": "missing_patch"}` and `coverage["matched"] == 0, coverage["outcome"] == 0`.
     - *Milestone*: In `test_trial_of_approved_wave`, create the `trial` track commit as an empty direct child of `base` with its valid `dvt-track <assignment_sha256>` trailer (`added: 0, files: {}` in `packet.json`) and failing locked test observations (`exit: 1`). `coders report --wave ... --json` exits `2` with `coders: comparison refused: invalid evidence`.
   - **Spec / claim impact**: Refutes the claim that comparison "distinguishes failure and missing data, reports per-metric denominators" and violates Phase 6 Spec §3 (O4/P6B/Q5), §5, §6 ("Make failures visible"), and §8 T3 ("Preserve failed, skipped, incomplete and historical outcomes"): a legal measured failure (`test-failed`, `added=0`, `deleted=0`) is misclassified as missing/invalid evidence and dropped from matched outcome coverage.

2. **Unrequested root `contract.json` breaks ordinary trials on any other task**
   - **Locations**: `skills/coders/scripts/coders_tool.py:1171-1172`, `skills/coders/scripts/trial_comparison.py:151-157`, `skills/coders/SKILL.md:162-163`
   - **Defect**: When `--contract` is omitted, `coders_tool.py:1171` triggers `compare("admission", ...)` whenever `(root / "contract.json").is_file()`. Inside `admission()`, lines 153–156 only check that the committed `contract.json` contains the JSON keys `"brief_sha256"` and `"max_rounds"`—not whether `contract["task"] == args.task`—before calling `locked(root, base, name, args.task, args.primary)` at line 157, which raises `Excluded("identity_mismatch")` for any other task.
   - **Minimal legal reproducible case**:
     1. Use `project(tmp_path)` from `tests/test_trial_comparison.py` (which commits `contract.json` at the repo root for `task = "04-01-T1"`).
     2. Configure `.devtools/coders.local.toml` with `coders=["qwen/fixture-b"]`, `primaries=["codex/fixture-a"]`, `every=1`, `max_runs_per_phase=2`.
     3. Invoke an ordinary (non-contract) trial for a second task `04-01-T2` without `--contract`: `coders trial --phase-dir .planning/phases/04-quality --task 04-01-T2 --primary codex/fixture-a --coder qwen/fixture-b --brief brief.md --base <base> --command ... --test ... --one-round --timeout 10 --allow answer.py --max-added 4`.
     4. `coders trial` exits `2` with `coders: comparison refused: identity_mismatch`, refusing an authorized trial on `04-01-T2`.
   - **Spec / claim impact**: Contradicts `skills/coders/SKILL.md:163` ("A matching `contract.json` at the root is also recognized") and Phase 6 Spec §8 T5 ("Retain existing workflow and pool controls").

---

### Uncertainties (could not confirm from the packet alone)

1. **`milestone_execution.py` resolution path from source tree / `dvtp` layout (`skills/coders/scripts/trial_comparison.py:16-18, 478`)**:
   - `PHASE` falls back from `skills/process-phase/scripts` to `skills/phase/process-phase/scripts`, and `wave()` loads `PHASE / "milestone_execution.py"`. The packet does not include the `skills/` or `plugins/` directory trees, so we could not verify whether `milestone_execution.py` exists under `skills/phase/process-phase/scripts` (vs `skills/milestone/process-phase/scripts`) when invoked directly from the source tree, or under `plugins/dvtp/skills/process-phase/scripts` (note `test_trial_of_approved_wave` parametrizes over both `dvtm` and `dvtp`).
2. **Custom tool definitions in `admission()` (`skills/coders/scripts/trial_comparison.py:160-161`)**:
   - `admission()` validates `args.primary` against `coders["DEFAULT_SETTINGS"]["tools"]` rather than project-loaded `settings["tools"]`. Because `coders_tool.py`'s full settings handling and `parse_trailer()` are outside the diff, we could not verify whether custom project-configured tools are supported and would be erroneously rejected here.
3. **Path normalization between `wave()` test-lock overlap check and `codex_gate.scope_violations` (`skills/coders/scripts/trial_comparison.py:221, 519`)**:
   - `wave()` checks `not frozen.keys() & set(track["paths"])` without running `relative()` on `track["paths"]`, while `scope()` delegates to `codex_gate.py`'s `scope_violations(..., literal=True)`. Without `codex_gate.py` and `milestone_execution.py`, we could not verify whether non-canonical paths (e.g., `./tests/test_x.py`) are already rejected at admission or normalized inside `scope_violations`.
4. **Candidate commit `Coded-By` trailer verification in milestone `wave()` (`skills/coders/scripts/trial_comparison.py:424-443`)**:
   - `track_lines()` verifies `parent == base`, `dvt-track <assignment_sha256>`, numstat/files, and scope, but does not inspect `Coded-By` on candidate commits. Without `milestone_execution.py` / `test_tools.py`, we could not confirm whether milestone candidate commits carry `Coded-By` before adoption or whether that attribution check is enforced elsewhere.
5. **Unseen code, runtime execution, and pinned hashes**:
   - Static review only; none of V1–V11 were executed.
   - Outside-diff implementations (`coders_tool.py` `root` resolution on symlinked paths such as macOS `/var` -> `/private/var` relative to `safe()`, `read_phase_rounds()`, `available_trials()` reserve path, `usage_accounting.py`, `coder_pool.py`, `codex_gate.py`, `milestone_execution.py`) and SHA-256 pins in `devtools/ci_local.sh`, `devtools/release_plugins.py`, `devtools/plugin_parity.py`, and `tests/fixtures/plugin-parity/cells.json` could not be independently recomputed or verified.

---

### What was verified

- **Read-only report / preview boundaries**: `coders report --phase-dir` and `coders report --wave` invoke `trial_comparison.py` without running candidate code, provider CLIs, or tests, without writing to ledgers/reservations/evidence, and without adopting patches. `available_trials()` in `coders_tool.py:944-950` opens `coders-trials.sqlite3` read-only (`?mode=ro`) during preview and refuses symlinks.
- **Roadmap evidence binding & authority (`trial_comparison.py:102-167, 283-409`)**: Verified committed contract digest, brief/test blob digests at `base`, non-overlapping contract/brief/test/allowed paths, non-empty requirements, `max_rounds` in `(1, 2)`, positive `timeout`, ancestor check on `base`, local untracked non-symlink `coders.local.toml` consent/sampling/cap, SQLite reservation check, private untracked + git-ignored evidence folder check, distinct isolated `workspace_sha256` (distinct from `root` and across candidates), full-index hunk replay with `\ No newline at end of file` handling and blob OID verification (subject to Defect 1 for empty patches/hunks), round-ordering/retry checks, and idempotent re-import preserving added `review`/`usage` observations in `prepare()`.
- **Milestone wave binding & authority (`trial_comparison.py:424-523`)**: Verified committed `packet.json` matching `HEAD`, `packet_sha256`, `admission_sha256`, `start.json` unchanged between `base` and `HEAD`, `dvt-milestone-waves.json` reservation match, `approval_sha256` and `spec_sha256`, capacity limits, assignment hashes, `trial_of` primary matching (`paths`, `requirements`, `max_added`), cumulative phase trial count against `max_runs_per_phase`, `testlock.json` verification against `base`, distinct isolated workspaces, and fail-closed refusal on invalid observations.
- **Metrics, missing data, and coverage (`trial_comparison.py:213-267`)**: Verified separation of absent review (`None`, coverage `0`) from empty/unreproduced review (`0` counts, coverage `1`), separation of unavailable/partial tokens (`unknown_rows > 0`, coverage `0`) from measured zero (`unknown_rows == 0`, coverage `1`), per-metric matched denominators in `summarize()`, and preservation of legacy v1 (`unmeasured`) and incomplete/skipped v2 rows without inflating coverage.
- **Private-data boundaries**: Confirmed `roadmap()` and `wave()` emit only bounded structured metrics and constant reason codes (no raw commands, prompts, logs, user paths, workspace digests, or patches), and `compare()` maps internal exceptions to constant refusal messages.
- **Docs, examples, and parity wiring**: Checked alignment across `docs/coders.html`, `docs/milestone.html`, `examples/trial-comparison.md`, `skills/coders/SKILL.md`, `skills/milestone/process-phase/SKILL.md`, `skills/phase/process-phase/references/implement.md`, `devtools/PLUGIN_VERSION`, `devtools/plugin_inventory.json`, `devtools/plugin_parity.py`, `tests/test_plugin_parity.py`, `tests/test_plugins.py`, `tests/test_release_plugins.py`, and `tests/test_trial_comparison.py` (excluding generated copies, component metadata, and reach evidence).

VERDICT: CHANGES_REQUESTED
