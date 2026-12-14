### Findings

#### F1 · `commit_hooks` ignores `core.hooksPath`, breaking repo-local hooks and enabling a hook-pinning bypass
- **Location:** `skills/milestone/process-phase/scripts/milestone_grants.py:1658-1679` (`commit_hooks`)
- **Expected:** Because `core.hookspath` is explicitly allowlisted on line 1659 and line 1669 explicitly checks `hooks == host.common / "hooks" or hooks.is_relative_to(repo)`, `commit_hooks` should resolve the active hooks directory using `core.hooksPath` when configured (falling back to `host.common / "hooks"`), verify that directory is either `host.common / "hooks"` or inside `repo`, and pin every executable hook in the directory Git will actually run.
- **Observed:** Line 1666 discovers `hooks` via `git -C <repo> rev-parse --path-format=absolute --git-path hooks`. Git's `rev-parse --git-path` resolves `$GIT_DIR/<path>` / `$GIT_COMMON_DIR/<path>` and does **not** consult `core.hooksPath`; it always returns `<git-common-dir>/hooks`.
- **User impact:**
  1. **Normal workflow failure:** Any repository using `core.hooksPath` (such as `.devtools/hooks` or `.githooks`) whose `.git/hooks` directory has no executable `pre-commit` hook is refused on every commit (`active == {} != approved`).
  2. **Hook verification bypass:** If `.git/hooks/pre-commit` exists and is pinned in `inputs["hooks"]` while `.git/config` sets `core.hooksPath` to an empty/nonexistent path or an unpinned directory (even outside `repo`), `commit_hooks` validates `.git/hooks` and approves the commit, after which `git commit` obeys `core.hooksPath`—running zero hooks or executing unpinned hooks.

#### F2 · `GrantStore.check` refuses zero-dollar local-only grants and zero-remaining-dollar balances
- **Location:** `skills/milestone/process-phase/scripts/milestone_grants.py:881-883` (`Transaction.eligible`)
- **Expected:** Per `phase-4-spec.md` (Amendment: *"Zero remaining dollars suffice for proved zero-cost use only when calls remain and the ceiling has not been exceeded"*) and `docs/milestone.html:268-270,303` (*"Every launch needs a remaining call at both levels. A verified zero-cost launch can use a zero dollar balance. Spending above either ceiling blocks even that route."* and *"Only `check` reads eligibility on resume."*), `GrantStore.check(..., action="review")` should succeed for a valid local-only `mlx-local` grant with `micro_usd: 0` (or `0` remaining `micro_usd` while `spent <= budget` and `calls` remain).
- **Observed:** `Transaction.eligible(..., dispatch=False)` (used by `GrantStore.check`) enforces `require(all(balances["cumulative"].values()) and all(balances["milestones"][milestone].values()))`. When `micro_usd` remaining is `0`, `all(...)` evaluates `bool(0)` as `False` and refuses the grant, even though `dispatch()` (which passes `dispatch=True`) accepts it.
- **User impact:** Operators who sign a local-only MLX grant with `micro_usd: 0` (matching the budget used in `tests/test_milestone_actions.py:397,507`) or exhaust their `micro_usd` ceiling while calls remain cannot pass `GrantStore.check` / resume eligibility checks for `review`.

#### F3 · `review_tool.watch` mutates `run.json` before validating `pending` and mishandles `pending=None` on `done` runs
- **Location:** `skills/milestone/process-phase/scripts/review_tool.py:1291-1317` (`watch`)
- **Expected:** An unauthorized direct `_watch` invocation must refuse without modifying `run.json`, and a completed (`state="done"`) review round must never transition back to `state="running"` or re-execute.
- **Observed:**
  1. Lines 1297–1302 run `changed_files(root, out, brief)` and write `state="failed"` to `run.json` (returning `1`) **before** validating `pending`, `run["state"]`, or `require_legacy_review(settings)`. Calling `review_tool.py _watch <dir>` directly on a completed round after later edits to any briefed file corrupts `run.json` from `done` to `failed`.
  2. When `watch()` is called directly in Python with `pending=None` and `run["state"] == "done"` and `name not in MODELS` (lines 1305, 1313–1317), the `elif` guard passes without assigning `argv` (which stays `None`). Line 1316 overwrites `run.json` to `state="running"`; for `claude`/`codex`, `reviewer_command(None, ...)` then raises `Stop("no pending reviewer command")`, leaving `run.json` stuck in `running`; for `agy`/`kimi`, it re-launches a completed review without any pending launch digest.
- **User impact:** Existing one-time review records can be corrupted by an unauthenticated `_watch` call after normal post-review edits, and direct `watch(..., pending=None)` calls violate the one-time round invariant.

#### F4 · `commit_hooks` Git config matcher rejects legal Git configurations (standing check)
- **Location:** `skills/milestone/process-phase/scripts/milestone_grants.py:1660-1665` (`commit_hooks`)
- **Expected:** Any legal `.git/config` using only the allowed `core.*`, `user.*`, `remote.<name>.(url|fetch)`, and `branch.<name>.(remote|merge)` settings should pass validation.
- **Observed:**
  1. `require(key not in seen)` rejects legal multi-valued `remote.<name>.fetch` entries.
     - **Breaking input:** `[remote "origin"]` with two `fetch` refspecs (`fetch = +refs/heads/*:refs/remotes/origin/*` and `fetch = +refs/notes/*:refs/notes/*`) produces `b"remote.origin.fetch"` twice; `commit_hooks` raises `ValueError("milestone grant refused")` instead of accepting it.
  2. `re.fullmatch(rb"(?:remote\.[^.]+\.(?:url|fetch)|branch\..+\.(?:remote|merge))", key)` forbids dots in remote names (despite allowing them in branch names via `.+`).
     - **Breaking input:** `[remote "github.com"]` with `url = https://example.invalid/repo.git` produces `b"remote.github.com.url"`; `commit_hooks` raises `ValueError("milestone grant refused")` instead of accepting it.
  3. `field.partition(b"\n")[0].lower()` lowercases Git's case-sensitive subsection names.
     - **Breaking input:** Distinct branches `[branch "Main"]` and `[branch "main"]` both with `remote = origin` collide as `b"branch.main.remote"` in `seen`; `commit_hooks` raises `ValueError("milestone grant refused")` instead of accepting them.
- **User impact:** Repositories with standard multi-refspec remotes, dotted remote names, or mixed-case branch configs are unnecessarily blocked from private local commits.

#### F5 · `local_review.verdict` rejects valid reviews mentioning `VERDICT:` in prose or using CRLF line endings (standing check)
- **Location:** `skills/milestone/process-phase/scripts/local_review.py:95-96` (`verdict`)
- **Expected:** A valid UTF-8 review ending with a single unambiguous terminal verdict line (`VERDICT: APPROVE` or `VERDICT: CHANGES_REQUESTED`) should be returned verbatim, while rejecting missing, decorated, or conflicting verdict lines.
- **Observed:** `last = text.removesuffix("\n").split("\n")[-1]` and `text.count("VERDICT:") == 1` inspect raw substrings rather than verdict lines and only strip LF.
  - **Breaking input 1:** `b"F1: Check VERDICT: handling in local_review.py.\nVERDICT: CHANGES_REQUESTED\n"` -> raises `ValueError("local review refused")` (because `text.count("VERDICT:") == 2`) instead of returning the decoded review text, and leaves the reserved call charged.
  - **Breaking input 2:** `b"No findings.\r\nVERDICT: APPROVE\r\n"` -> `last` is `"VERDICT: APPROVE\r"`, raising `ValueError("local review refused")` instead of returning the text.
- **User impact:** Legitimate reviews referencing `VERDICT:` (for example, reviewing review-tool or prompt changes) fail and irrevocably consume a call reservation.

#### F6 · Project-specific `"dvt-python"` literal in shared hook allowlist and undocumented hook-directory restriction (standing check & docs)
- **Location:** `skills/milestone/process-phase/scripts/milestone_grants.py:1671-1672` (`commit_hooks`); `docs/milestone.html:420-427`
- **Expected:** Shared skills remain general (`phase-4-spec.md` §4: *"Shared skills stay general. Keep this project's commit permission and review policy in project files"*), and `docs/milestone.html` accurately documents supported hook constraints.
- **Observed:** Line 1672 hardcodes `approved.keys() <= {"pre-commit", "prepare-commit-msg", "commit-msg", "dvt-python"}` inside the shared `milestone_grants.py`. `"dvt-python"` is a project-specific executable name, while standard Git hooks that `git commit` does not even invoke (such as `pre-push`) cause `commit_hooks` to refuse commits.
  - **Breaking input:** A repository with executable `.git/hooks/pre-commit` and `.git/hooks/pre-push` fails whether `pre-push` is included in `inputs["hooks"]` (fails `approved.keys() <= {...}`) or omitted (fails `path.name in approved` during `hooks.iterdir()`).
- **User impact:** Violates the shared-skill generality rule and blocks commits in repositories containing ordinary non-commit hooks (e.g., `pre-push`), without documenting the restricted set of allowed executable filenames in `docs/milestone.html`.

---

### Style / Operational Notes (Non-blocking)
- `skills/milestone/process-phase/scripts/milestone_grants.py:1636` and `skills/milestone/process-phase/scripts/local_review.py:117` both call `verify_runtime()`, hashing the full `runtime` and `model` directory trees twice per launch under the grant lock (potentially ~40 GB of reads for a 4-bit 35B model).
- `skills/milestone/process-phase/scripts/local_review.py:134-137` spawns the sandboxed child with `start_new_session=True`, but its `finally` block calls `child.kill()` on the leader PID rather than killing the process group.
- `skills/milestone/process-phase/scripts/milestone_grants.py:687` calls `set(entries)` before validating each element with `hex_id(entry)`; an unhashable entry would raise `TypeError` instead of `ValueError` (if `locked()` converts all exceptions, behavior is unchanged).

---

### Verified Claims
- **Single synchronous offline local review with bounded I/O and no cloud/controller dispatch:** Verified by inspection of `review_tool.py:750-802` (`run_automatic`, `local_packet`, `dispatch_local`), `milestone_grants.py:1085-1097,1534-1648` (`dispatch`, `invocation`, `action_context`, `dispatch_review`), and `local_review.py:18-137`. `dispatch` restricts `action` to `("review", "commit")`; `verify_runtime` requires macOS `/usr/bin/sandbox-exec` (uid 0), `route == "mlx-local"`, `recipient == f"uid:{uid}"`, pinned `Qwen3.6-35B-A3B-4bit@<config-digest>`, `effort == "fixed"`, `data == {read: ["packet"], send: [], private_paths: [], retention_days: 0}`, and sealed read-only `runtime` and `model` trees outside Git. `_generate` runs synchronously under `(version 1)(allow default)(deny network*)` with clean offline env, 128 KiB input cap, `--max-tokens 64`, 64 KiB output cap, and 300s timeout. `review_tool.command` rejects `"mlx-local"` instead of falling through to `"claude"`.
- **Reservation durability, limits at dispatch, and replay prevention:** Verified in `milestone_grants.py:654-710,887-910,1470-1483,1600-1648,1713-1744`. `tx.reserve()` persists the reservation and counter increments before launching MLX or `git commit`, checks both `milestone` and `cumulative` `calls` and `micro_usd` ceilings (`spent + maximum <= budget`), rejects duplicate `request["id"]` globally across milestones, and is re-verified via `verified_action` -> `refresh_capture(..., published=True)`. (Exception: `GrantStore.check` eligibility check fails for zero-dollar budgets — see **F2**.)
- **Driver observation independence:** Verified in `milestone_grants.py:1073-1083,1557-1597`. `observe_entry` requires `action == "capture"`, empty inputs, single current pinned flagged capture hook, and an open run via `ENTRY_CHECK`; `dispatch` requires the matching entry fingerprint in `state["entries"]` and live completed verification via `PRIVATE_CHECK`.
- **Exact commit scope and attribution checks:** Verified in `milestone_grants.py:1681-1744` (`commit_scope`, `dispatch_commit`) for attached topic branch, clean sequencer/lock state, exact `parent`, exact staged `tree` via `write-tree`, exact NUL-delimited path set via `diff-tree -z`, verbatim message, pre- and post-commit `coders_tool.py check`, honest `uncertain` reporting on post-commit mismatch without rollback or retry, and no remote protocols (`GIT_ALLOW_PROTOCOL=""`). (Exceptions: `core.hooksPath` defect **F1**, Git config matcher **F4**, and hook allowlist **F6**.)
- **Panel policy, parity metadata, and documentation alignment:** Verified `local_packet` enforces `require_legacy_review` across `host.projects` and `reviewer == "auto"` on target `root`; `devtools/PLUGIN_VERSION` bumped once (`0.2.21` -> `0.2.22`); `devtools/plugin_inventory.json`, `devtools/plugin_parity.py`, `devtools/ci_local.sh`, `devtools/release_plugins.py`, `tests/fixtures/plugin-parity/cells.json`, `tests/test_plugin_parity.py`, and `tests/test_release_plugins.py` consistently update counts from `180 paths, 46 executable pairs` to `182 paths, 48 executable pairs`; `docs/coders.html`, `docs/milestone.html`, `SKILL.md`, `review-and-record.md`, and `review-tool.md` accurately describe the offline MLX route, zero-cost accounting semantics, and non-fallback rules (except the discrepancies in **F2** and **F6**).

### Standing Check — Matchers Evaluated
1. `local_review.py:95-96` (`verdict`: `removesuffix("\n").split("\n")[-1]` and `text.count("VERDICT:") == 1`) — tested with `b"F1: Check VERDICT: handling in local_review.py.\nVERDICT: CHANGES_REQUESTED\n"` and `b"No findings.\r\nVERDICT: APPROVE\r\n"`: both fail (**F5**).
2. `milestone_grants.py:1576` (`re.fullmatch(r"phase-[0-9]+[a-z]?", driver["phase"])`) — tested with `"phase-1"`, `"phase-12b"`, `"phase-04"` (accepted) and `"phase-1-extra"`, `"../phase-1"` (rejected); flat token grammar, passes.
3. `milestone_grants.py:1661-1665` (`commit_hooks` config parser: `split(b"\0")`, `partition(b"\n")[0].lower()`, `re.fullmatch(rb"(?:remote\.[^.]+\.(?:url|fetch)|branch\..+\.(?:remote|merge))", key)`, `key not in seen`) — tested with multi-valued `remote.origin.fetch`, dotted `remote.github.com.url`, and mixed-case `[branch "Main"]`/`[branch "main"]`: all three fail (**F4**).
4. `milestone_grants.py:1671-1672` (`approved.keys() <= {"pre-commit", "prepare-commit-msg", "commit-msg", "dvt-python"}`) — tested with a repo containing executable `.git/hooks/pre-commit` and `.git/hooks/pre-push`: fails (**F6**).
5. `milestone_grants.py:1691` (`re.fullmatch("[a-f0-9]{40}", inputs[key])`) — tested with 40-char lowercase SHA-1 hex (accepted), uppercase/39-char/64-char SHA-256 (rejected; consistent with SHA-1-only config allowlist); flat token grammar, passes.
6. `milestone_grants.py:1699-1701` (`cat-file commit HEAD` parsed with `partition(b"\n\n")`, `headers.splitlines()[:2]`, `headers.count(b"\nparent ") == 1`) — tested with multi-paragraph commit message containing `\n\n` (accepted), merge commit with two `parent ` headers (rejected), root commit with zero parents (rejected); passes.
7. `milestone_grants.py:1705-1708` (`diff-tree -z` parsed with `paths[:-1].split(b"\0")`) — tested with filenames containing spaces, quotes, newlines, and non-ASCII UTF-8; passes.
8. `devtools/ci_local.sh:49`, `devtools/release_plugins.py:220`, `tests/test_plugin_parity.py:31` (parity summary regex) — tested with `"plugin parity: 8 solo, 12 dual, 182 paths, 48 executable pairs, 0 skipped, sha256=" + "a" * 64`; passes.

---

### Limitations (What Could Not Be Checked)
- **No tool execution:** Review was performed statically on the supplied packet without running Python, `pytest`, Git, or `plugin_parity.py`; all standing-check inputs were traced analytically rather than executed.
- **Unchanged code outside the diff:** Could not inspect unchanged bodies of `milestone_grants.py` (`locked`, `Host`, `reader`, `read`, `remaining`, `validate_terms`, `pinned_binary`, `attached`, `membership`, `safe_mode`, `temporary`), `review_tool.py` (`load_settings`, `require_legacy_review`, `review_packet`, `brief_text`, `changed_files`, `REVIEWERS`, `API_ROUTES`, `MODELS`, rest of `watch`), or `phase_verification.py` (`PRIVATE_CHECK`).
- **SHA-256 pins and generated plugin copies:** Could not recompute full-file SHA-256 digests pinned in `devtools/ci_local.sh`, `devtools/release_plugins.py`, `devtools/plugin_parity.py`, and `tests/fixtures/plugin-parity/cells.json`, nor inspect generated plugin artifacts (checked separately by the coordinator).

VERDICT: CHANGES_REQUESTED
