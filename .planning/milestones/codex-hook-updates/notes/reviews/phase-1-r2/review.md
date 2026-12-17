**Findings**

No residual blocking defects found in the supplied Phase 1 repair diff.

**Verified**

- **Passive detector** (`skills/commit-checks/scripts/install.py:862-876`, `tests/test_codex_hooks.py:266-300`): Restricts stable recognition to `delivery == "plugin"`, `dvtm`/`dvtp`, non-empty `delivery_version`, standard `CODEX_HOME`, exact `cache` `delivery_root`/`observer`, and fixed `launcher` path; refuses symlinked launcher/ancestors or non-file launcher (`broken`/`observer_missing`). Disabled handlers are refused by preview and reported as `handlers_disabled`.
- **Journal boundary** (`skills/coders/scripts/codex_hooks.py:283-300`, `tests/test_codex_hooks.py:316-341`): Rejects empty filename (`/`), non-canonical/relative paths, and paths under `project`, `traces`, or `home / STORE`; checks intermediate directories below `home` via `protected_tree`, nearest existing ancestor outside `home` via `directory`, `0o077` mask on existing parent, and `lstat()` owner-only regular-file checks on existing journal.
- **NUL Git worktree records & Git checks** (`skills/coders/scripts/codex_hooks.py:68-112, 209, 249-250`, `tests/test_codex_hooks.py:301-313, 361-362`): Splits `--porcelain -z` on NUL and counts fields starting with `worktree `, allowing checkout names containing `"worktree "` while rejecting linked worktrees. Disables `core.fsmonitor`, enforces single `remote.origin.url` via `--get-all`, validates detached `ref` via `check-ref-format` with `refs/remotes/origin/` fallback, verifies manifest parent dir, and enforces sole non-symlink launcher in `dispatch()`.
- **Concurrent fallback measurements** (`tests/test_codex_hooks.py:96-120, 161-191`): Distinct per-turn `session_id`/`turn_id`, armed fallback turn verifies 1 observation without switching `active.json`, and 4 concurrent turns across recovery verify 5 single-observation runs, updated `active.json`, and cleared pending notice.
- **Settings recheck, preview & safe writes** (`skills/coders/scripts/codex_hooks.py:126-135, 305-333`, `tests/test_codex_hooks.py:344-385`, `docs/coders.html:195`): `install()` rechecks `settings(...) == inputs` upon acquiring `locked(store)` before activation/launcher write and again before `atomic(path, after)`; `atomic()` unlinks temp drafts on `write`/`flush`/`fsync` failures; preview exposes private paths bound to the token; docs add `DVT_PYTHON`.

**Could Not Check**

- Unmodified surrounding code in `skills/commit-checks/scripts/install.py`, `docs/coders.html`, and `usage_capture.py`/`usage_accounting.py`.
- Rebuilt plugin trees (`plugins/dvtm`, `plugins/dvtp`) and live test/gate execution (read-only review).

VERDICT: APPROVE
