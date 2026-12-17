### Findings

#### Blocking

1. **Passive diagnosis reports `configured` when the stable launcher is missing/symlinked or the plugin is outside the standard `dvt` marketplace / `CODEX_HOME`**
   - **Location:** `skills/commit-checks/scripts/install.py:862-871`
   - **Issue:** For direct hooks, `target == observer` and line 871 checks `observer.is_file()`, confirming the hook target exists. For `stable` hooks, `target` is `~/.local/share/dev-tools/codex-hooks/<provider>/skills/coders/scripts/usage_capture.py` rather than `observer`, yet `capture_setup()` only checks `observer.is_file()` and never checks `target.is_file()` / `not target.is_symlink()`. It also does not verify that `CODEX_HOME` is the standard `~/.codex` or that `context["delivery_root"]` is under `~/.codex/plugins/cache/dvt/<provider>/`.
   - **Reproducible inputs:**
     - Run `p.apply()`, delete `p.storage / "skills/coders/scripts/usage_capture.py"` (or replace it with a symlink), and call `capture_setup(p.repo, context, True)` -> returns `("configured", "handlers", "selected")` even though hook execution will fail.
     - Set `CODEX_HOME=/tmp/alt-codex` or `context["delivery_root"] = p.home / ".codex/plugins/cache/other/dvtm/0.1.1"` -> `codex_hooks.py` refuses this installation, while `capture_setup()` still returns `("configured", "handlers", "selected")`.
   - **Spec conflict:** Spec §3 O3 and §8 Case E ("Passive recognition reports only exact compatible configurations").

2. **Private journal directory permission check is bypassed whenever `journal.parent` does not yet exist**
   - **Location:** `skills/coders/scripts/codex_hooks.py:270-276` (and untested in `tests/test_codex_hooks.py:31`, `devtools/plugin_parity.py:1749`)
   - **Issue:** `if journal.parent.exists():` skips both `directory(journal.parent)` and `not journal.parent.stat().st_mode & 0o077` when `journal.parent` has not been created yet. Both test fixtures use a non-existent `home / "private"` directory, so lines 275–276 are never executed. In addition, `journal` is not rejected when placed inside `store` (`~/.local/share/dev-tools/codex-hooks/<provider>`).
   - **Reproducible inputs:**
     - Pass `--journal /tmp/new-dvt-dir/journal.json` on POSIX where `/tmp` is `0o1777` and `/tmp/new-dvt-dir` does not exist -> `preview` and `apply` accept a private journal under a world-writable parent.
     - Pass `--journal "$HOME/.local/share/dev-tools/codex-hooks/dvtm/active.json"` (after `store` exists at `0o700`) -> `preview` accepts a journal colliding with private runtime state.
   - **Spec conflict:** Spec §6 ("Refuse symlinked payloads, unverified sources and unsafe private writes").

3. **`git worktree list --porcelain -z` check breaks on valid repository paths containing `"worktree "`**
   - **Location:** `skills/coders/scripts/codex_hooks.py:237-238`
   - **Issue:** `git(project, "worktree", "list", "--porcelain", "-z").count(b"worktree ") == 1` searches the raw byte stream instead of NUL-delimited records, undermining `-z`.
   - **Reproducible input:** Create an ordinary single-worktree Git repo at `/tmp/my worktree project` and run `preview --project "/tmp/my worktree project" ...`. The output `b"worktree /tmp/my worktree project\x00..."` matches `b"worktree "` twice and falsely fails with `"Inspect inherited capture in all linked worktrees before setup."`
   - **Fix:** Count NUL-delimited entries starting with `b"worktree "`: `sum(entry.startswith(b"worktree ") for entry in git(project, "worktree", "list", "--porcelain", "-z").split(b"\0")) == 1`.

4. **Case C test does not verify that the fallback snapshot still captures without duplicate delivery during broken/concurrent refreshes**
   - **Location:** `tests/test_codex_hooks.py:156-186` (`test_refresh_failure_and_recovery`)
   - **Issue:** Unlike `test_new_project_and_upgrade`, `test_refresh_failure_and_recovery` never arms the project (`usage_capture.py arm`) and never runs a full synthetic turn (`p.turn(...)`) during broken-update fallback or concurrent 4-thread activation. It only sends unarmed `UserPromptSubmit` events and asserts exit 0 and unchanged `active.json`, leaving "no extra delivery" and "prior snapshot survives and recovers" (for actual capture) unverified.
   - **Spec conflict:** Spec §8 Case C ("No unverified switch or extra delivery. Prior snapshot survives and recovers") and the claim that a previous snapshot is preserved during a broken install.

---

#### Hardening

1. **Marketplace `ref` check is fitted to the fixture (`ref == rev`) and fails on detached-HEAD branch checkouts**
   - **Location:** `skills/coders/scripts/codex_hooks.py:92-94`; `tests/test_codex_hooks.py:67-71`; `devtools/plugin_parity.py:1743-1745`
   - **Issue:** `test_codex_hooks.py` sets `ref="{self.rev}"` (matching `rev`) and `plugin_parity.py` omits `ref`, so `if ref and ref != rev:` at line 93 is dead code across all tests. If a real Codex `config.toml` sets a branch name such as `ref = "main"` while `.codex/.tmp/marketplaces/dvt` is on a detached HEAD with only `refs/remotes/origin/main` (no local `refs/heads/main`), `git rev-parse --verify --end-of-options main^{commit}` fails closed.
   - **Reproducible input:** In `Project.install()`, set `ref="main"` in `config.toml`, detach `HEAD` (`git checkout --detach HEAD`), and delete the local `main` branch while keeping `refs/remotes/origin/main` -> `preview` and refresh both fail. Add tests covering branch `ref` matching and mismatching.

2. **`install()` mutates private runtime storage before re-verifying project `settings()` inside the lock**
   - **Location:** `skills/coders/scripts/codex_hooks.py:300-311`
   - **Issue:** Inside `with locked(store):`, `activate()` writes `releases/<rev>` and updates `active.json`, and `atomic(launcher, ...)` creates the launcher *before* line 310 checks `settings(path.parent.parent, store.name) == inputs` and line 309 checks `directory(path.parent, create=True)`.
   - **Reproducible input:** Modify `.codex/hooks.json` or `.codex/config.toml` (or make `.codex` group-writable) between `proposal()` (line 293) and line 309. `apply` exits 1 (`"Settings changed. Preview again."`), but private `store`, `active.json`, and `launcher` have already been created or updated. Re-validate `settings()` (and existing `path.parent`) before mutating `store`, as well as immediately before `atomic(path, after)`.

3. **`atomic()` leaks a temporary file if `write()` or `fsync()` fails**
   - **Location:** `skills/coders/scripts/codex_hooks.py:116-124`
   - **Issue:** Because `NamedTemporaryFile(..., delete=False)` is outside the `try ... finally: Path(draft.name).unlink(missing_ok=True)` block, an `OSError` (e.g., `ENOSPC`) during `draft.write()` or `os.fsync()` leaves an orphaned temp file in `path.parent`.

4. **Defense-in-depth checks in `codex_hooks.py`**
   - `skills/coders/scripts/codex_hooks.py:68`: Passing `-c core.fsmonitor=false` to `git()` prevents repo-local `.git/config` fsmonitor hooks from running when inspecting `project`.
   - `skills/coders/scripts/codex_hooks.py:90`: `git config --local --no-includes --get remote.origin.url` returns only the last value if multiple `url` entries exist under `[remote "origin"]`; `--get-all` checking a single exact line `[SOURCE]` is stricter.
   - `skills/coders/scripts/codex_hooks.py:102`: `protected_tree(home, cache / SCRIPTS)` checks `cache / skills/coders/scripts` but not `cache / .claude-plugin` (parent of `MANIFEST`).
   - `skills/coders/scripts/codex_hooks.py:197`: `dispatch()` checks `protected_tree(home, HERE.parent)` but does not check `not HERE.is_symlink()` or that `HERE.parent` contains only `PAIR[0]` (relevant because `-E -s -S -B` places `HERE.parent` on `sys.path[0]`).
   - `skills/coders/scripts/codex_hooks.py:277-279`: `journal.lstat()` is followed by two separate `journal.stat()` calls; reuse the single `info = journal.lstat()` result as `read()` does.

---

#### Completeness

1. **Missing focused tests for spec-required edge cases**
   - **Location:** `tests/test_codex_hooks.py`
   - **Missing cases:**
     - Refusal to overwrite a modified existing private launcher (`codex_hooks.py:268-269, 303-304`, Spec §6).
     - Preservation/refusal of disabled capture hooks (`"enabled": false`, Spec §7), in both `codex_hooks.py` and `install.py`.
     - Existing `journal.parent` with group/world permissions (`0o755`/`0o777`) and existing `journal` with unsafe permissions (`codex_hooks.py:274-279`).
     - Non-zero exit code preservation from `usage_capture.py` through `dispatch()` (Spec §6: "Preserve script exits").
     - Passive diagnosis against the opposite valid provider (`dvtp` vs `dvtm`), `delivery="sync"`, and missing launcher (`tests/test_codex_hooks.py:257-270`).

2. **Minor documentation alignment gaps**
   - **`docs/coders.html:194-197`:** Tells the user to "Select a stable Python 3.11+ path" and invokes `"$P/bin/dvt-python" ...`, but omits `export DVT_PYTHON=...` (which `skills/coders/SKILL.md:258-260` explicitly instructs).
   - **`skills/coders/scripts/codex_hooks.py:283-285`:** Spec §6 states preview shows "both literal commands, project settings, source, provider, private paths and a token". Private store/active paths are only implied by the launcher path inside `command` rather than shown as explicit fields in the preview JSON.

---

### What Was Verified

- **Core design & separation:** `skills/coders/scripts/codex_hooks.py` implements both installer (`preview`/`apply`) and private launcher (`dispatch`) in one module, reuses `usage_capture.py` and `usage_accounting.py` without modifying them, and leaves routing/Claude/synced capture untouched.
- **Consent & preview/apply gating:** `preview` performs no writes; `apply` requires both `--confirm-sources` and an exact SHA-256 token bound to settings, project `config.toml`, `~/.codex/config.toml`, `codex_hooks.py`, provider, revision, version, and command. Exact reapply is idempotent and preserves unrelated settings/routing hooks (`merge()` at `codex_hooks.py:209-231`).
- **Git & cache verification + atomic switch:** `installation()` validates marketplace metadata, `config.toml` source and enabled provider, local Git `origin` URL and `HEAD`, manifest and both scripts against commit blobs, and cache selection by manifest version. `activate()` stages `releases/<rev>` via `TemporaryDirectory` + `rename`, verifies exact directory membership and SHA-256 digests, checks `usage_capture.py hook --help` from the private snapshot with `-E -s -S -B`, re-checks `revision(home)`, and atomically swaps `active.json` under an `flock` (`O_NOFOLLOW`) lock.
- **Failure privacy & fallback:** On refresh failure, `select()` retains the previously verified snapshot and creates `update-pending.txt` via `O_CREAT | O_EXCL` (`"x"`). On corrupt active state, `dispatch()` exits 1 with a generic stderr message, no stdout, and no personal paths; `os.execv` forwards stdin once and preserves script exits.
- **Packaging, parity, and docs wiring:** `devtools/PLUGIN_VERSION` bumped `0.2.76` -> `0.2.77`; `codex_hooks.py` added to `devtools/plugin_inventory.json`, `skills/components/scripts/components_index.py`, `devtools/plugin_parity.py`, and `tests/fixtures/plugin-parity/cells.json`; expected counts (`207 paths, 61 executable pairs`) and SHA-256 pins agree consistently across `devtools/ci_local.sh`, `devtools/release_plugins.py`, `devtools/plugin_parity.py`, `tests/test_plugin_parity.py`, and `tests/test_release_plugins.py`; mutation test added for both providers in `tests/test_plugin_parity.py:81-92`; `docs/adopt.html`, `docs/coders.html`, `skills/coders/SKILL.md`, `skills/commit-checks/SKILL.md`, and `skills/workflow-routing/SKILL.md` updated and qualified by client/delivery.

---

### What Could Not Be Checked

- **Test & gate execution:** Read-only packet; `pytest`, `devtools/plugin_parity.py`, `devtools/build_plugins.py --check`, and `ci_local.sh` were not executed.
- **Pinned digests and generated mirrors:** Exact SHA-256 values in `devtools/ci_local.sh`, `devtools/release_plugins.py`, `devtools/plugin_parity.py`, and `tests/fixtures/plugin-parity/cells.json` (and omitted generated plugin mirror trees) could not be recomputed against full files.
- **Omitted source files/context:** `skills/commit-checks/scripts/install.py` lines prior to 753 (e.g., how `words[0]` interpreter paths are validated in `capture_command`), `bin/dvt-python`, `usage_capture.py`, and `usage_accounting.py` were not in the packet.
- **Live Codex client behavior:** Whether the live Codex client matches the assumed `.codex/config.toml` and `.codex/.tmp/marketplaces/dvt/.codex-marketplace-install.json` schemas and hook execution semantics (consistent with the packet's "No live client qualification claim").

VERDICT: CHANGES_REQUESTED
