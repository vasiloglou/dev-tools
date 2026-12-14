### Visibility confirmation
- Last changed test file in the supplied patch: `tests/test_sync.py`.

---

### Defects

1. **Phase-scoped hook exception conflicts with any reconciled `hook` choice (code fitted to test example)**
   - **Location**: `skills/commit-checks/scripts/feature_choices.py` (`authorities`, ~lines 439–444; `decision_row`, ~lines 453–467; `merge`, ~lines 470–479) and `tests/test_feature_choices.py` (`test_t3_hook_exception_only_for_named_phase_and_decision`).
   - **Problem**: Any project that has previously reconciled a `phase` workflow must have `{"feature": "hook", "decision": "enable", ...}` in `.devtools/feature-choices.json` (since `hook` is `"required"` and cannot be persisted as `"decline"`). When a valid phase-scoped exception (`--phase 01 --allow-missing-hook DEC-002`) is later supplied, `authorities()` sets `facts["hook"] = {"source": "DEC-002", "decision": "decline", "phase": "01"}`. In `decision_row()`, `choice["decision"] != authority["decision"]` (`"enable" != "decline"`) sets `row["state"] = "conflicting"`. Conversely, supplying `hook: "decline"` in choices also sets `"conflicting"` because the exemption guard requires `and not choice`. Because `merge()` never deletes rows, `--allow-missing-hook` only succeeds when `"hook"` is completely absent from `.devtools/feature-choices.json` — which is how `test_t3_hook_exception_only_for_named_phase_and_decision` specifically constructed its fixture (`choices(omit=("hook",))`).
   - **Minimal reproducible case**:
     1. Reconcile a `phase` project cleanly so `.devtools/feature-choices.json` stores all 9 features with `hook: "enable"` and an acknowledgement.
     2. Add `| DEC-002 | 2025-01-01 | Proceed without the hook (hook-exception 01). | Pilot | Owner |` to `.planning/DECISIONS.md`.
     3. Run `feature_choices.py preview --project . --workflow phase --client codex --target HEAD --release-root RELEASE --phase 01 --allow-missing-hook DEC-002`.
     4. Result: exits `1` with `hook` in `state: "conflicting"` instead of recognizing the scoped exception.

2. **Escaping `.planning` symlink bypasses `planning_folder()` when `.devtools/phase_tool.settings.json` overrides `planning_dir`**
   - **Location**: `skills/commit-checks/scripts/feature_choices.py` (`planning_folder`, ~lines 196–216; `route`, ~lines 219–237; `evaluate`, ~lines 510–515).
   - **Problem**: `planning_folder(root)` validates only `config.get("planning_dir", ".planning")`. Immediately afterward, `route()` calls `ROUTING["project_workflow"](root, saved)` without checking `root / ".planning"` (`route()` only checks `.devtools/workflow-routing.json`, `.devtools/workflow-routing/hooks.json`, `.devtools.toml`, and `.devtools-receipt.json`). As shown by `test_t5_planning_alias_inside_checkout`, `ROUTING["project_workflow"]` traverses `root / ".planning"` directly and follows symlinks. Thus, if `.devtools/phase_tool.settings.json` sets `"planning_dir"` to a benign directory while `.planning` is an escaping symlink, `planning_folder()` passes and `route()` traverses outside the checkout instead of refusing with `unsafe path`.
   - **Minimal reproducible case**:
     1. Write `{"planning_dir": "safe"}` to `.devtools/phase_tool.settings.json` and create `safe/`.
     2. Create `../elsewhere/phases` outside the project and symlink `.planning -> ../elsewhere`.
     3. Run `feature_choices.py preview --project . --workflow phase --client codex --target HEAD --release-root RELEASE` (with `AUDIT_DENIED=<abs(../elsewhere)>` and `GUARD`).
     4. Result: `planning_folder()` does not reject `.planning`, and `route()` follows `.planning` into `../elsewhere`.

3. **Legal in-tree relative planning alias with `..` is rejected as an escape**
   - **Location**: `skills/commit-checks/scripts/feature_choices.py` (`planning_folder`, ~lines 200–211; `public`, ~lines 145–152).
   - **Problem**: When `planning_dir` is a nested relative path (e.g., `"docs/planning"`) and that path is a relative symlink `"../plans"` pointing to `<root>/plans` inside the checkout, `link = name.parent / link` produces `Path("docs/../plans")` without normalizing relative segments against `root`. Passing `link` directly to `public(link)` rejects any `".."` part with `Refusal("unsafe path")`, failing to distinguish a safe internal alias from an escape.
   - **Minimal reproducible case**:
     1. Write `{"planning_dir": "docs/planning"}` to `.devtools/phase_tool.settings.json`.
     2. Create `docs/` and `plans/phases/` inside the project, and symlink `docs/planning -> ../plans`.
     3. Run `feature_choices.py preview --project . --workflow phase --client codex --target HEAD --release-root RELEASE`.
     4. Result: exits `2` (`feature choices: unsafe path`) despite `<root>/plans` being a valid in-tree public directory.

4. **Working-tree `.devtools/ontology-policy.json` is never checked (dirty/deleted/malformed policy and escaping symlink are ignored)**
   - **Location**: `skills/commit-checks/scripts/feature_choices.py` (`authorities`, ~lines 410–418; `preview_key`, ~lines 482–493).
   - **Problem**: Unlike `.devtools/reachability.json` (which validates both tracked revisions and the working-tree file, marks working-tree deletion `"conflicting"`, and binds working-tree bytes into `preview_sha256`), `.devtools/ontology-policy.json` is read solely from git blobs at `[target, *bases, head]`. `path_at(root, OWNERSHIP)` is never called and `OWNERSHIP` is omitted from `preview_key()`. Deleting, corrupting, weakening, or replacing `.devtools/ontology-policy.json` with an escaping symlink in the working tree is silently ignored, contradicting `docs/ontology.html` ("malformed policy or evidence, a dirty tracked checkout ... keep the request pending").
   - **Minimal reproducible case**:
     1. Commit `.devtools/ontology-policy.json` (`format: "devtools-ontology-policy/2"`, `mode: "required"`) and reconcile choices.
     2. In the working tree, delete `.devtools/ontology-policy.json`, overwrite it with invalid JSON, or replace it with a symlink to `../outside`.
     3. Run `feature_choices.py preview --project . --workflow phase --client codex --target HEAD --release-root RELEASE`.
     4. Result: exits `0` with `ownership` in `state: "current"` and `acknowledged: true`.

5. **`sync.py check --strict` exits `0` when `advise_choices()` reports omitted required workflow units, contradicting updated `docs/adopt.html`**
   - **Location**: `devtools/sync.py:605-635`, `devtools/sync.py:738-740`; `docs/adopt.html:337-338`.
   - **Problem**: `docs/adopt.html` (updated in this patch) states that listing units under `declined` only silences optional reminders while required workflow units still appear, and that `check --strict` exits `5` while there is something to report. In `devtools/sync.py:739-740`, `advise_choices(source_root, wanted)` returns `None` and is excluded from `noted = bool(behind or report["named"] or report["new"] or report["unlisted"])`. In addition, `advise_choices()` only checks `spec["units"]` from `feature-inventory.json`, omitting `skills/workflow-routing`, which `feature_choices.py:dependencies()` requires.
   - **Minimal reproducible case**:
     1. Sync only `skills/phase/process-phase` to `.claude/skills/process-phase` with `declined = ["skills/coders", "skills/commit-checks", "skills/components"]` in `.devtools.toml`.
     2. Run `devtools/sync.py check --project <proj> --source <src> --as-is --strict`.
     3. Result: prints `Feature choices (claude, phase): omitted skills/coders, skills/commit-checks, skills/components...` but exits `0` instead of `5`.

---

### Potential Gaps (non-blocking or dependent on out-of-packet code)

1. **Plugin `version` not validated by `version()` in `release_identity()`** (`skills/commit-checks/scripts/feature_choices.py`, ~lines 176–185): `sync` calls `version(text)`, whereas `plugin` returns `doc["version"]` directly. If `ROUTING["verified_provider"](doc)` does not enforce the same strict `x.y.z` regex, a non-semver manifest version could be written on first `apply` (when `previous` is `None`) and subsequently cause `validate()` to fail with exit `2` on every future invocation.
2. **Unhandled `AttributeError`/`TypeError`/`KeyError` on malformed inputs** (`skills/commit-checks/scripts/feature_choices.py`, ~lines 158–166, 200, 265–275, 322, 348, 365, 433): `load_inventory()` calls `.keys()` without checking `isinstance(..., dict)` (raises `AttributeError` on e.g. `{"version": 1, "features": []}`), `planning_folder()` passes non-string `planning_dir` (e.g. `null` or `123`) to `Path()`, and `desired()`/`sync_unit()`/`inspect_units()`/`verify_policy()`/`authorities()` index expected keys directly. Whether `TypeError`/`KeyError` exit `2` cleanly depends on `AUDIT["ERRORS"]`; `AttributeError` is unlikely to be caught.
3. **Hard-coded 9-feature set prevents inspecting a newer release inventory that adds a new feature ID** (`skills/commit-checks/scripts/feature_choices.py`, ~lines 109, 159): `validate()` and `load_inventory()` require `features.keys() == set(AUDIT["FEATURES"])`. Running a v0.2.20 inspector against a newer sync `--release-root` containing a 10th feature ID will exit `2` instead of reporting the new feature as `missing`. `test_t4_inventory_addition_and_revision_are_independent_of_version_ack` tests partial adoption and a requirement bump rather than a newly added feature key.
4. **Legacy optional declines ignore `requirement` version bumps** (`skills/commit-checks/scripts/feature_choices.py`, ~lines 453–463): If an optional feature (`project_rules`, `reachability`) is declined only via a legacy settings/preference file (no row in `.devtools/feature-choices.json`), increasing its `requirement` revision while keeping applicability `"optional"` leaves `state: "current"` because requirement checks run only inside `if choice:`.
5. **Unresolved `source_root` would silently disable `advise_choices()`** (`devtools/sync.py:617`): `if inventory.resolve() != inventory or not inventory.is_file(): return` silently suppresses the warning if `source_root` is passed unresolved (e.g. relative path or `/tmp/...` on macOS). Depends on whether `cmd_apply`/`cmd_check` already resolve `source_root` outside the diff.
6. **Symlinked ancestor directories in CLI path arguments on macOS** (`skills/commit-checks/scripts/feature_choices.py`, ~lines 137–142): `absolute()` uses `Path(path).absolute()` (not `.resolve()`) and feeds `name.relative_to("/")` into `path_at(Path("/"), ...)`. On macOS (`/tmp -> /private/tmp`, `/var -> /private/var`), legal paths like `--project /tmp/proj` will fail with `unsafe path` if `AUDIT["checked"]` rejects intermediate symlinks.
7. **Reachability `source` mislabeled as `"target"` when enabled only in `HEAD`** (`skills/commit-checks/scripts/feature_choices.py`, ~lines 409, 430, 435): Because `revisions` includes `head`, `any(policies)` is `True` even when `.devtools/reachability.json` is absent on `target` and all merge-bases, reporting `source="target"` instead of `.devtools/reachability.json`.
8. **Disabled client skips workflow mismatch check** (`skills/commit-checks/scripts/feature_choices.py`, ~lines 226–230): `route()` returns `"disabled"` before verifying `mode != workflow`, so passing the wrong `--workflow` for a disabled client exits `0`.
9. **Sync `advise_choices()` scope and target hint** (`devtools/sync.py:624-631`): Only triggers when `skills/{workflow}/process-phase/SKILL.md` is synced under a client skill root (not if other workflow units are synced without `process-phase` or under a custom path), and prints `--target HEAD` while `skills/commit-checks/SKILL.md` notes `HEAD` diagnoses a local checkout only.

---

### What was verified
- **Schema & input validation**: `validate()` enforces schema `version == 1` (rejecting `bool`), exact key sets, unique JSON keys (`AUDIT["unique"]`), rejection of `NaN`/`Infinity`, canonical ISO dates, `expires >= date`, positive integer `requirement`/`inventory`, duplicate choice/ack detection, scope enforcement on proposals, and rejection of acknowledgements inside proposals.
- **Explicit, atomic, idempotent writes**: `preview`, `resolve()`, and `reach_upgrade.py inspect` perform no writes; `apply` requires both `--proposal` and `--approve`, verifies `preview_sha256` before writing, acquires `fcntl.flock(LOCK_EX)` on `.devtools` opened with `O_NOFOLLOW`, re-verifies prior bytes against TOCTOU drift, writes to a sibling `NamedTemporaryFile` with `fchmod` + `fsync` + `os.replace`, cleans up temp files on failure, and returns without touching the file when parsed JSON equals `result`.
- **Policy, scoping, and release rules**: Per-client/per-workflow scoping with no cross-scope fallback; disabled client returns `inapplicable` and blocks proposal apply; downgrade refusal for both release semver and inventory version; mandatory `index`/`hook`/`attribution` and milestone `capture` refusal on decline; enabled-base reachability survival over local/preference decline; per-client sync drift detection (`omitted`, `missing`, `moved`, `stale`) against desired files, actual bytes/modes, and receipt; provider/delivery route mismatch refusal.
- **Documentation, inventory, and parity wiring**: `skills/commit-checks/references/feature-inventory.json` matches the 9 structural rows; JSON examples in `skills/commit-checks/SKILL.md` match `validate()`; `docs/adopt.html`, `docs/ontology.html`, `README.md`, and `SKILL.md` reflect the missed `commit-checks`/`coders` dependency; `devtools/plugin_inventory.json`, `devtools/plugin_parity.py`, `devtools/ci_local.sh`, `devtools/release_plugins.py`, and `tests/fixtures/plugin-parity/cells.json` consistently update the probe count (`43 -> 44`), path count (`177 -> 179`), and mirrored sha256 pin strings across callers.

---

### What could not be checked
- **Runtime execution**: No tests, linters, parity gates, or build checks were executed (static review only).
- **Out-of-packet dependencies**: Exact implementations of `skills/commit-checks/scripts/audit.py` (`checked`, `ERRORS`, `FEATURES`, `PRIVATE`, `unique`, `fields`, `label`, `environment`), `skills/workflow-routing/scripts/setup.py` (`saved_route`, `project_workflow`, `verified_provider`, `plugin_owner`, `Conflict`), `skills/components/scripts/ontology_admission.py` (`validate_policy`), `skills/phase/process-phase/scripts/phase_tool.py` (`require_dec`), and unchanged sections of `devtools/sync.py` (such as `source_root` normalization and `exclude` semantics) and `skills/commit-checks/scripts/reach_upgrade.py` (such as `sys.path` setup under `-I`).
- **Cryptographic hashes**: Exact SHA-256 digests pinned in `devtools/ci_local.sh`, `devtools/release_plugins.py`, `devtools/plugin_parity.py`, and `tests/fixtures/plugin-parity/cells.json` against the complete post-patch files.
- **Excluded artifacts**: Generated plugin copies, component pages, and reach evidence.

VERDICT: CHANGES_REQUESTED
