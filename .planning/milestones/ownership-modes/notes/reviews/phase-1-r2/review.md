**Findings**

1. **Nonexistent parent segment bypasses `--exporter` symlink check** — `skills/components/scripts/ontology_admission.py:317-321`
   `verify_ownership` checks `part.is_symlink()` along `exporter.parents` before `exporter = exporter.resolve()`. Because `is_symlink()` swallows `ENOENT` and `resolve()` defaults to `strict=False`, `resolve()` lexically collapses `absent/..` and then follows a repository symlink.
   - *Input*: In `test_exporter_repository_symlinks`, pass `--exporter <root>/absent/../file` (`absent` nonexistent; `file` symlinked to `scripts/components_index.py`).
   - *Returned vs expected*: Returns `status: "admitted"` (exit 0); should return `status: "pending"` (exit 3).

2. **Committed settings integrity bypassed under `--skip-worktree`** — `skills/components/scripts/ontology_admission.py:259-267`
   `runtime_inputs` now reads `.devtools-receipt.json` from `git ls-tree revision`, yet still gates `settings` solely on working-tree `settings.exists() or settings.is_symlink()`.
   - *Input A*: Commit `scripts/components_index.settings.json` as a symlink to valid JSON (or invalid JSON `{` with `POLICY_V2` advisory and missing scope) without `.devtools-receipt.json`; run `git update-index --skip-worktree scripts/components_index.settings.json` and unlink it.
   - *Returned vs expected*: Skips `tracked_bytes`/`object_json`, omits `runtime["exporter_settings"]`, and returns `admitted` (exit 0) while `selected_checkout` restores the committed file; should return `pending` (exit 3).
   - *Input B*: With both `settings` and `.devtools-receipt.json` listing it committed, `--skip-worktree` + unlink `settings` falsely returns `pending` (`missing installed exporter settings`) despite `settings` being committed at `revision`.

**Verified**
- Matchers checked:
  - `git ls-tree` receipt check (`ontology_admission.py:263`): untracked/ignored receipt, `files: []`, `--skip-worktree` unlinked receipt.
  - Symlink walk (`ontology_admission.py:317-321`): `src/../scripts/components_index.py`, `scripts/../../outside/components_index.py`, `dir/../scripts/components_index.py`, and breaking `absent/../file`.
  - `relative_path` (`ontology_snapshot.py:38-42`): `./src/core.py`, `src/./core.py`, `src//core.py`, `src/`, `.` — rejects noncanonical paths.
  - `coverage_errors` (`ontology_admission.py:370-377`): removed locator file and overlong `end > lines` convert to `OwnershipFailure` (advisory warning / required exit 3); `start > end` stays blocking.
- Legacy `admission/1`, `grace/1`, `policy/2` compatibility, and `mappings.json` / `reviews/components.ontology.json` file-digest linkage match packet hashes.

**Could not check**
- Live test execution, `mapping_sha256` recomputation, and generated plugin bytes (no tools available).

VERDICT: CHANGES_REQUESTED
