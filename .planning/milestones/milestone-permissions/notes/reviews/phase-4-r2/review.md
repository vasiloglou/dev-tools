### Findings

No blocking findings.

---

### What Was Verified

1. **Phase-4-r1 F2 — Zero-balance accounting and resume check**
   - `skills/milestone/process-phase/scripts/milestone_grants.py` lines 749–759 (`launch_capacity`), lines 894–900 (`Transaction.eligible`), lines 914–919 (`Transaction.reserve`), and lines 1639–1645 (`local_adapter`):
     - `launch_capacity` requires `not state.get("uncertain")`, strictly remaining `calls` (`row["calls"] < budget[level]["calls"]`), and no monetary overrun (`row["micro_usd"] <= budget[level]["micro_usd"]`) at both the per-milestone and cumulative levels, returning `min(balances)`. This cleanly separates an exact zero remaining balance from an overrun (which `remaining()` clamps to `0`).
     - In `Transaction.eligible` (invoked by `GrantStore.check` with `dispatch=False`), when `action in ("controller", "review")` and `launch_capacity(...) == 0`, it requires `action == "review"`, loads the verified sibling `local_review.py` via `local_adapter()`, and runs `verify_runtime` on **every** alternative in `terms["actions"]["review"]`. Mixed review routes, tampered/missing offline runtime state, overruns, exhausted calls, and `controller` checks all fail without mutating state.
     - In `Transaction.reserve`, `action == "review"` checks `maximum <= launch_capacity(state, terms, milestone)` and atomically debits `calls += 1` and `micro_usd += maximum` at both levels under the exclusive `flock` before `self.save()`, with `request["id"]` recorded in `reservations` to block duplicate spend or replay. Leaving `not dispatch` in `eligible` prevents `recheck()` from falsely failing after the final call is reserved.
   - Matching test coverage in `diff.patch` (`tests/test_milestone_actions.py` lines 386–451, `devtools/plugin_parity.py` lines 1050–1051) exercises zero-balance resume, tampered runtime config, mixed review alternatives, `controller` rejection, exhausted calls, and post-amendment overruns vs. exact cumulative balances.

2. **Phase-4-r1 F3 — Pending watcher compatibility**
   - `diff.patch` (`skills/milestone/process-phase/scripts/review_tool.py` lines 1296–1312):
     - `watch()` now rejects missing/empty `pending` or `run.get("state") != "starting"` and validates `load_runtime_settings`, `require_legacy_review`, `_launch_digest`, `(argv, stdout) == expected`, and `BRIEF.md` SHA-256 **before** running `changed_files` or writing `run.json`.
     - The legacy `elif` path that allowed re-entering a `state == "done"` round without `pending` is removed.
   - Matching test coverage in `diff.patch` (`tests/test_review_tool.py` lines 419–465 and 2628–2645; `tests/test_usage_capture.py` lines 242–264) verifies that direct `_watch` or mismatched `pending` exits without modifying `run.json` or launching, that completed rounds cannot be re-entered with or without drift, and that existing tests now go through `main(["run", ...])`.

3. **Local hook control and scoped topic commit**
   - `skills/milestone/process-phase/scripts/milestone_grants.py` lines 324–343 (`git_config`), lines 1668–1696 (`commit_hooks`), lines 1699–1752 (`commit_scope`, `dispatch_commit`):
     - `commit_hooks` pins `host.common / "config"` by `inputs["config_sha256"]`, parses it via `git config --no-includes --null --file - --list` (without reading the checkout), restricts keys to the documented allowlist (and unique after lowercasing), resolves the active hooks directory via `git -C <repo> rev-parse --path-format=absolute --git-path hooks`, enforces `directory(hooks)` and `hooks == host.common / "hooks" or hooks.is_relative_to(repo)`, rejects any symlink entry in `hooks`, ignores `*.sample`, requires an executable `pre-commit`, allows only `prepare-commit-msg`, `commit-msg`, and `dvt-python` as additional executables, and pins every executable's exact path and SHA-256 against `inputs["hooks"]`.
     - `commit_scope` and `dispatch_commit` verify the attached topic ref, parent, staged tree, exact diff paths, verbatim message, and coder attribution before and after ordinary `git commit --cleanup=verbatim --file=-` (no `--no-verify`), returning `uncertain` on ambiguous state.
   - `diff.patch` (`tests/test_milestone_actions.py` lines 210–217, 454–466) parametrizes the commit test across both providers and `local_hooks in [False, True]` (`core.hooksPath = .githooks`).

4. **Documented limits and MLX token cap**
   - `skills/milestone/process-phase/scripts/local_review.py` lines 20–21 (`INPUT_LIMIT = 128 * 1024`, `OUTPUT_LIMIT = 64 * 1024`), lines 90–99 (`verdict`), and lines 118–124 (`_generate` with `--max-tokens 1024 --temp 0`, fixed `sandbox-exec` network-deny profile, private temp `HOME`/`cwd`, offline env vars, and `TIMEOUT = 300`).
   - All four documentation/reference surfaces in `diff.patch` (`docs/coders.html` lines 111–115, `docs/milestone.html` lines 303–308, 409–414, 431–449, `skills/milestone/process-phase/references/review-and-record.md` lines 205–213, and `skills/milestone/process-phase/references/review-tool.md` lines 186–201) match the implemented limits (128 KiB input, 1,024 tokens, 64 KiB output, verbatim UTF-8 + LF/CRLF, single terminal `VERDICT:`, zero-balance check rules, pending `starting` watcher rule, supported Git config keys, and active hooks directory rules).
   - `diff.patch` also updates `tests/test_milestone_actions.py` (line 244 for `--max-tokens 1024`, lines 337–348 for `verdict` CRLF/marker tests, lines 528–550 for paired CRLF-normalization mutation detection) and `devtools/plugin_parity.py` (lines 966–971).

5. **Standing check (matchers audited by trace)**
   - **`local_review.py` `verdict(raw)` (lines 96–98):**
     `body = text[:-2] if text.endswith("\r\n") else text.removesuffix("\n")`; `last = body.rsplit("\n", 1)[-1]`; `last in (...) and text.count("VERDICT:") == 1`.
     - Inputs traced:
       - `"Summary \xc3\xa9.\r\nVERDICT: APPROVE\r\n"` (UTF-8 + CRLF) -> accepted verbatim.
       - `"Summary.\r\nVERDICT: CHANGES_REQUESTED"` (CRLF body, no final line ending) -> accepted verbatim.
       - `"Line 1\r\n\r\nVERDICT: APPROVE\r\n"` (blank CRLF line before verdict) -> accepted verbatim.
       - `"Line 1\rVERDICT: APPROVE\r\n"` (bare CR before verdict) -> refused.
       - `"VERDICT: APPROVE\r\r\n"` (extra CR before CRLF) -> refused.
       - `"VERDICT: APPROVE\r\n\n"` (double trailing ending) -> refused.
       - `"Line 1\u2028VERDICT: APPROVE\n"` (Unicode line separator) -> refused.
       - `"Note VERDICT: x\nVERDICT: APPROVE\n"` (second marker in prose) -> refused.
       - `"\ufeffVERDICT: APPROVE\n"` (BOM before verdict) -> refused.
     - No breaking input found.
   - **`milestone_grants.py` `commit_hooks` config key allowlist regex (lines 1678–1682):**
     `re.fullmatch(rb"(?:remote\.[^.]+\.(?:url|fetch)|branch\..+\.(?:remote|merge))", key)` over Git's own `--null --list` output (after `.partition(b"\n")[0].lower()`).
     - Inputs traced:
       - `b"branch.v1.0.merge\nrefs/heads/v1.0"` (dotted branch name) -> accepted.
       - `"branch.café.remote\norigin".encode("utf-8")` (UTF-8 branch name) -> accepted.
       - `b"branch.foo.remote.pushremote\norigin"` (dotted branch with unsupported variable) -> refused.
       - `b"branch..remote\norigin"` (empty subsection) -> refused.
       - `b"remote.my.origin.url\nhttps://example.invalid"` (dotted remote name) -> refused (documented).
       - Duplicate `b"branch.Main.remote"` + `b"branch.main.remote"` -> refused (documented).
     - No breaking input found.
   - **`milestone_grants.py` `commit_scope` commit object check (lines 1711–1714):**
     `headers, _, body = commit.partition(b"\n\n")`; `headers.splitlines()[:2] == [...] and headers.count(b"\nparent ") == 1 and body == message`.
     - Inputs traced: message beginning with `b"\n"` (splits at first `b"\n\n"`, preserving leading newline in `body`), merge commit with two `parent` lines (refused by `count == 1`). No breaking input found.

---

### Limitations (What Could Not Be Checked)

- **No tool execution:** Tests, linters, parity checks, and Git/Python runtime behavior could not be executed.
- **Files absent from the packet:**
  - Full `skills/milestone/process-phase/scripts/review_tool.py` (`cmd_run`, `cmd_watch`, `_launch_digest`, `require_legacy_review`, `local_packet`, `dispatch_local`, and panel policy enforcement are outside the supplied diff hunk).
  - Full `skills/coders/scripts/coders_tool.py`, `skills/milestone/process-phase/scripts/phase_verification.py`, `devtools/plugin_parity.py`, `tests/fixtures/plugin-parity/cells.json`, `docs/coders.html`, `docs/milestone.html`, `skills/milestone/process-phase/references/review-and-record.md`, `skills/milestone/process-phase/references/review-tool.md`, and `.planning/milestones/milestone-permissions/notes/phase-4-launch-ceiling.md`.
  - Built plugin copies (`plugins/dvtm/**`, `plugins/dvtp/**`), `.claude-plugin/marketplace.json`, `devtools/plugin_inventory.json`, and `docs/components/COMPONENTS.md` are not in the packet, so plugin rebuild parity and updated SHA-256 pins in `devtools/ci_local.sh`, `devtools/release_plugins.py`, `devtools/plugin_parity.py`, `tests/fixtures/plugin-parity/cells.json`, and `tests/test_plugins.py` could not be independently recomputed or verified.
- **Unverified Git formatting edge case:** Without running `git`, it could not be verified whether `git rev-parse --path-format=absolute --git-path hooks` preserves a trailing slash when a user configures `core.hooksPath = .githooks/` (which, if preserved, would fail `path_value`'s `str(path) == value` check safely/closed).

VERDICT: APPROVE
