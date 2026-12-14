### Visibility Confirmation

The last changed test file in `phase-2-source.patch` is `tests/test_release_plugins.py`.

---

### Findings

#### 1. [High] `wiring()` falsely reports `"absent"` for standard multi-trigger PR workflows (fixture-fitted regex)
- **Location:** `skills/commit-checks/scripts/audit.py:384-398` (specifically line 395); `tests/test_consumer_audit.py` (`test_t3_scoped_probes`, `"pull-request"` case).
- **Evidence:** `wiring()` checks:
  ```python
  re.search(r"(?m)^on:[ \t]*(?:\n[ \t]+|\[?)[\"']?pull_request\b", lines)
  ```
  This requires `pull_request` to appear immediately after `on:` (either inline or as the very first key under `on:`). `test_t3_scoped_probes` only tests the single-line form `on: pull_request`.
- **Minimal reproducer:** Any legal GitHub Actions workflow where another trigger precedes `pull_request` or where `on` is YAML-quoted:
  ```yaml
  on:
    push:
      branches: [main]
    pull_request:
  jobs:
    gates:
      steps:
        - run: python3 skills/commit-checks/scripts/check.py --range origin/main..HEAD
  ```
  or `on: [push, pull_request]` or `"on":\n  pull_request:`. All return `pr.wiring == "absent"` instead of `"present"`.
- **Impact:** Undermines the bounded PR-wiring observation (spec §6, §8 T3) on the most common GitHub Actions workflow layout. (Untested possibility: whether checkout 2 in `public.json` had such a workflow cannot be verified from this packet.)

#### 2. [High] T4's `GUARD` hard-exit audit trap never runs inside the `worker()` subprocess
- **Location:** `tests/test_consumer_audit.py:418-439`, `tests/test_consumer_audit.py:481-503`; `skills/commit-checks/scripts/audit.py:471-487`.
- **Evidence:** `test_t4_no_ambient_execution_or_private_reads` injects `GUARD` into the parent `audit.py` process (popping `AUDIT_DENIED` and installing `trap` to `os._exit(97)` on forbidden reads, `socket.connect`, `os.system`, or unsafe `git` env). However, `inspect_pairs()` (`audit.py:484-487`) launches a fresh child Python process (`sys.executable -I -S -B -c ...` with `env=environment()`). Every trusted reader (`install.py`, `components_index.py`, `coders_tool.py`) and every broad `except ERRORS:` handler (`audit.py:417-464`) runs inside that child process without `GUARD` or `AUDIT_DENIED`.
- **Minimal reproducer:** If any reader inside `worker()` executed `socket.connect(...)` or launched `git` without `GIT_OPTIONAL_LOCKS=0`, or if `restrict_reads()` missed a forbidden path whose read later triggered a caught `ValueError`, `GUARD` would not observe it and `test_t4_no_ambient_execution_or_private_reads` would still pass.
- **Impact:** The T4 test comment (`# A hard exit stops broad exception handlers from hiding forbidden reads`) is not enforced over the worker process where those reads and broad handlers actually live. (`restrict_reads()` still enforces its own policy inside `worker()`, and `poison()`'s disk-writing wrapper scripts still detect execution via `feature_snapshot`, so execution traps remain effective.)

#### 3. [Medium] `observe()` overwrites `probes["graph"] = "inapplicable"` when `index` is not inapplicable
- **Location:** `skills/commit-checks/scripts/audit.py:434-455`.
- **Evidence:** Line 437 sets `probes[feature] = "inapplicable"` when a feature's setup or intent is `declined`/`inapplicable`. Then lines 451-455 run:
  ```python
  if probes["index"] != "inapplicable":
      try:
          probes["index"], probes["graph"], row["reread_leads"] = index_probes(root, package, docs)
      except (*ERRORS, SystemExit):
          probes["index"] = probes["graph"] = "failed"
  ```
- **Minimal reproducer:** A checkout where `doctor` reports `setup["index"] == "configured"` and `setup["graph"] == "declined"` (or `"inapplicable"`). `probes["graph"]` is overwritten from `"inapplicable"` to `"working"` or `"failed"`.

#### 4. [Medium] `restrict_reads()` contradicts `index_scope()` on `package_dir == "."` and leaves hooked-checkout / symlinked-stdlib paths untested
- **Location:** `skills/commit-checks/scripts/audit.py:289-315`, `audit.py:325-327`, `audit.py:167-168`.
- **Verified contradiction (`package_dir == "."`):** `index_scope()` (`audit.py:326`) explicitly accommodates `package_dir == "."` (skipping `public_path(root, ".")`), yet `restrict_reads()` (`audit.py:313-314`) computes `relative = path.relative_to(root); require(relative.parts)`, which raises `ValueError` on any `os.scandir(root)` / `os.listdir(root)` call when `path == root`.
- **Untested possibility (installed commit hook + `dvt-python`):** `inspector_identity()` (`audit.py:167`) validates both `hooks/pre-commit` and `hooks/dvt-python` in the inspector package, but `restrict_reads()` (`audit.py:308-311`) only permits `path.name == "pre-commit"` under `common` (`.git`). No test in the patch ever audits a checkout with an installed hook (`setup["hook"] == "configured"`). If `install.py` opens `<git-common-dir>/hooks/dvt-python` when a hook is present, `restrict_reads()` will raise `ValueError` and convert a hooked checkout into `doctor_exit = 2` (`review_input`).
- **Untested possibility (symlinked stdlib path):** `restrict_reads()` resolves `library = Path(os.__file__).resolve().parent` (`audit.py:291`), but `guard()` does not resolve `path` before `path.is_relative_to(library)` (`audit.py:306`). On Python installations whose `sys.path` contains a symlinked stdlib prefix (e.g., Homebrew `/opt/homebrew/opt/python@3.11/...`), any lazy stdlib import inside `worker()` not already imported by `audit.py` (such as `ast`, `tomllib`, `fnmatch`) will fail `restrict_reads()`.

#### 5. [Medium] `assess()` skips element validation on empty-input receipts / no-consent manifests and enforces an undocumented counter invariant
- **Location:** `skills/commit-checks/scripts/audit.py:70-122` vs `skills/commit-checks/SKILL.md:175-186`.
- **Minimal reproducer 1 (malformed receipts accepted at exit 0):**
  ```python
  manifest = {"consent": True, "window": ["2025-03-01T00:00:00Z", "2025-03-02T00:00:00Z"], "inputs": []}
  receipts = [{"source": "", "interval": "invalid", "sha256": "not-hex"}]
  ```
  `assess()` checks only top-level dict keys (`audit.py:77-81`) and returns `"partial"` at line 92 before `evidence_key()` is ever called, rather than failing with exit 2. Similarly, when `consent` is `False` or omitted, `manifest["window"]` and element values in `inputs`/`receipts` are never type/format validated (`audit.py:83-84`).
- **Minimal reproducer 2 (undocumented constraint):**
  A complete receipt with `counters = {"fresh_input": 0, "cache_read": 0, "cache_write": 0, "output": 5, "reasoning_output": 10}` satisfies `SKILL.md:181-183` ("nonnegative integers"), but `audit.py:102` requires `counters["reasoning_output"] <= counters["output"]` and silently downgrades the status to `"partial"`. This rule is neither documented in `SKILL.md` nor tested in `test_t5_recovery_requires_independent_complete_evidence`. (Untested possibility: if `coders.usage` treats `reasoning_output` as a subset of `output`, `SKILL.md` and tests should state and cover that contract.)

#### 6. [Low] Overbroad `PRIVATE` denylist, trailing-slash directory assumption, and worktree/config edge cases on legal repositories
- **`PRIVATE` path component collisions (`skills/commit-checks/scripts/audit.py:29-30, 265`):** `PRIVATE` includes `"sessions"` and `"transcripts"`. Any legitimate Python repository with a source/test package such as `src/sessions/store.py` or `tests/transcripts/test_parse.py` triggers `ValueError` in `public_path()` / `restrict_reads()`, falsely marking `probes["index"]` and `probes["graph"]` as `"failed"`.
- **Directory entries without trailing `/` (`skills/commit-checks/scripts/audit.py:344`):** `public_path(root, name, directory=name.endswith("/"))` assumes any `COMPONENTS.md` `modules`/`duplicates`/`tests` entry without a trailing `/` is a regular file; a directory path without `/` fails `checked()` and marks `index` and `graph` `"failed"`. (Untested possibility: depends on whether `components_index.py` permits directory entries without trailing `/`.)
- **Valid Git linked worktree layouts rejected (`skills/commit-checks/scripts/audit.py:216-222`):** `metadata()` requires `common.name == ".git"` and an absolute `gitdir:` with `commondir == "../.."`, rejecting valid linked worktrees backed by bare repositories (`repo.git/worktrees/<name>`) or created with Git >= 2.48 `worktree.useRelativePaths = true`.
- **Missing test coverage for healthy paths (`tests/test_consumer_audit.py`):** No test exercises `doctor_exit == 0`, `setup["hook"] == "configured"`, `setup["ownership"] == "configured"` (leaving `audit.py:440-448` completely untested), multi-source recovery manifests, or `boundary("audit_checkout")`.
- **Defense-in-depth (`skills/commit-checks/scripts/audit.py:174-204, 156-169`):** `diff.external` is not blocked in `check_config()` nor cleared in `environment()` (safe only as long as no reader invokes porcelain `git diff`); and `inspector_identity()` verifies byte equality only for the 6 files in `READERS`, not auxiliary modules in the inspector package (e.g., `skills/commit-checks/scripts/python_contracts.py`), while `restrict_reads()` allows reads anywhere under `package`.

---

### Independent Review: `issue-attachment.md` vs `public.json`

- **Reconciliation:** Exact match. `public.json` has `totals = {"repositories": 3, "checkouts": 2, "pairs": 4, "excluded": 1}` and 4 rows: `(repository=1, checkout=1)` for `codex` and `claude`, and `(repository=2, checkout=1)` for `codex` and `claude`.
- **Finite schema & redaction:** Every key and value in `public.json` conforms to `public_report()`'s finite choices and counts. Zero seeded or private identifiers (repository names, paths, commit SHAs, hostnames, usernames, exclusion reasons, or free-form diagnostics) appear in either `public.json` or `issue-attachment.md`.
- **Prose vs JSON alignment:**
  - Checkout 1 matches: `doctor_exit=1`, `setup.hook="missing"`, `setup.project_rules="missing"`, `probes.index="working"`, `probes.graph="working"`, `probes.ownership="working"`, `probes.hook="failed"`, `reread_leads=10`, `pr={"wiring": "present", "bypass_possible": true}`, `action="install_hook"`, `recovery="unassessed"`.
  - Checkout 2 matches: `doctor_exit=2`, `setup={}`, `delivery="unknown"`, `probes.index="working"`, `probes.graph="working"`, `reread_leads=0`, `pr={"wiring": "absent", "bypass_possible": true}`, `action="review_input"`, `recovery="unassessed"`.
  - Authority and scope caveats in `issue-attachment.md` (disposable public clones, 2-commit shallow reread window, zero leads not proving completeness, bypass possible, no live capture/comparison/recovery/attribution range audited) accurately reflect `public.json` and spec §§4–9.
  - Minor prose note: the table labels rows "Checkout 1" and "Checkout 2" while `public.json` keys them as `(repository=1, checkout=1)` and `(repository=2, checkout=1)` (clear in context, though slightly different terminology).

---

### What Was Verified

- Complete static line-by-line review of all 15 files changed in `phase-2-source.patch`, `phase-2-spec.md`, `issue-attachment.md`, and `public.json`.
- Cross-checked CLI options, exit codes, roster schema, private JSON keys, and public JSON keys between `skills/commit-checks/scripts/audit.py`, `skills/commit-checks/SKILL.md`, `docs/adopt.html`, and `docs/token-accounting.html`.
- Verified `public_report()` reconstructs all public fields from finite choices, positional aliases, and reconciled totals without echoing private keys, paths, exclusion reasons, or diagnostics.
- Verified `devtools/PLUGIN_VERSION` bump (`0.2.17` -> `0.2.18`), `devtools/plugin_inventory.json` registration, parity probe and mirrored refusal mutation tests, and cross-file consistency of parity counts (`177 paths, 43 executable pairs`) and SHA-256 constants across `devtools/ci_local.sh`, `devtools/plugin_parity.py`, `devtools/release_plugins.py`, `tests/test_plugin_parity.py`, and `tests/test_release_plugins.py`.
- Verified `issue-attachment.md` against `public.json` for G2 totals reconciliation, probe/setup agreement, authority boundaries, and zero private/seeded identifiers.

---

### What Could Not Be Checked

- **Static review only:** No pytest suites, parity gates, plugin builds, or git commands were executed.
- **Files outside the packet:** Could not inspect `install.py`, `components_index.py`, `coders_tool.py`, `test_commit_install.py`, or generated `plugins/{dvtm,dvtp}/` copies. Consequently, the following remain untested/unverified from this packet:
  - Whether `install.py` opens `<git-common-dir>/hooks/dvt-python` when a hook is installed, or can emit any `action` string outside `public_report()`'s 13-element allowlist (especially when `doctor_exit == 0`).
  - Whether `coders_tool.py`'s `DEFAULT_SETTINGS` matches `audit.py:374-376` (including `"tools"` vs `"history_tools"` and `"gemini"` handling) and whether `coders.usage` enforces `reasoning_output <= output`.
  - Whether `components_index.py` uses `os.scandir(root)` for `package_dir == "."` or allows directory paths without trailing `/` in `COMPONENTS.md`.
  - Exact SHA-256 digest recomputation for `devtools/plugin_parity.py`, `tests/fixtures/plugin-parity/cells.json`, and generated `SKILL.md` copies (only unified diffs were supplied, not full base files).
- **Private Phase 2 evidence not in packet:** Could not independently verify `issue-attachment.md`'s non-public provenance claims (`2026-12-14 UTC`, single-checkout parity with roster output, exact exit-2 cause on checkout 2, or whether checkout 2 contained a multi-trigger workflow missed by `wiring()`).

VERDICT: CHANGES_REQUESTED
