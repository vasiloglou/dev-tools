**Visibility confirmed:** Last changed test file in the supplied patch is `tests/test_plugins.py` (ending at `test_startup_instructions`, lines 1510–1530).

---

### Concrete Defects

#### 1. `receipt_state` rejects any future release that changes `startup_group` / `BOOTSTRAP`, breaking upgrades
- **File & line:** `skills/workflow-routing/scripts/hook_setup.py:140-149` (specifically line 148)
- **Issue:** `receipt_state()` validates a saved receipt's `startup["groups"]` by exact equality against the *invoking* release's `startup_group(k)`:
  ```python
  or startup["groups"] != {k: startup_group(k) for k in value["handlers"]}):
      raise ValueError("invalid managed startup definition")
  ```
  Although `plan()` (lines 289–292) is designed to migrate an `old` managed `SessionStart` group to `new` via `reconcile(...)`, `read_receipt()` runs `receipt_state()` first. Any future release that edits `BOOTSTRAP` or `timeout` will fail to read existing receipts from `0.2.24`, breaking `preview --readiness`, `apply --readiness`, `doctor`, and `resolve` instead of upgrading the hook.
- **Minimal repro:**
  1. Enroll a checkout with `apply --readiness --target main --approve TOKEN` using release `0.2.24`.
  2. In a `0.2.25` copy of the plugin, make a legal change in `hook_setup.py` (e.g., `timeout` `3` → `4` or a 1-line fix in `BOOTSTRAP`).
  3. Run `preview --project . --workflow phase --codex plugin --codex-plugin-root $P_NEW --readiness --target main`.
  4. Fails immediately in `receipt_state()` with `invalid managed startup definition`.

#### 2. `effective_handlers` drops multiplicity checks on `definitions` and misses inherited duplicate readiness/routing/guard handlers
- **File & line:** `skills/workflow-routing/scripts/hook_setup.py:411-421`
- **Issue:**
  1. Lines 415–419 check membership (`if handler not in seen`), not multiplicity (`seen.count(handler) >= expected_count`). If a handler `H` appears in both `.claude/settings.json` (`definitions[0]`) and `.claude/settings.local.json` (`definitions[1]`), a deduplicated `DVT_EFFECTIVE_HANDLERS` payload containing only `[H]` passes validation (violating `skills/workflow-routing/SKILL.md:96`, "preserving duplicates") and masks duplicate capture producers from `feature_report()`.
  2. Line 420 checks only `seen.count(startup_group(client)["hooks"][0]) != 1`. It does not reject an inherited/older readiness `SessionStart` handler with a different command containing `DVT_READINESS_ROOT` or `workflow-routing/scripts/hook_setup.py`, nor does it check for duplicated `UserPromptSubmit` routing (`group(client)`) or `PreToolUse` guard handlers in `seen`.
- **Minimal repro:**
  - **Dropped duplicate:** In a Claude linked checkout with the same `Stop` capture handler `H` in both `.claude/settings.json` and `.claude/settings.local.json`, set `DVT_EFFECTIVE_HANDLERS` with `definitions=[proj, local]` and `hooks["Stop"]=[H]`. `effective_handlers()` succeeds and `readiness()` returns silence (`None`).
  - **Inherited duplicate readiness/routing:** In `test_t6_effective_producers`, append `{"type": "command", "command": "exec python3 -c '# DVT_READINESS_ROOT old'"}` to `view["hooks"]["SessionStart"]`, or duplicate the routing handler in `view["hooks"]["UserPromptSubmit"]`. `event(w)` returns silence (`""`) instead of `INHERITED`.

#### 3. T5 timing harness and startup tests never set `DVT_PYTHON`, allowing `PATH`-resolved `python3` to invalidate reference-Python measurements and leaving `DVT_PYTHON` untested
- **File & line:** `skills/workflow-routing/scripts/hook_setup.py:39`, `tests/test_consumer_startup.py:187-191,202-208,549-550,562-566,580-582`, `devtools/plugin_parity.py:659,690`
- **Issue:** `startup_group()` executes `'exec "${DVT_PYTHON:-python3}" -I -B -c ...'`. `timing()` verifies `sys.version_info[:2] == (3, 11)` only on the *driver* process and records `python=platform.python_version()` and `reference=True`, yet neither `timing()`, `select()`, `invocation()`, nor `plugin_parity.py` sets `DVT_PYTHON` in `env`. On a machine where `sys.executable` is Python 3.11 but `python3` on `PATH` (or inside `isolated(home)`) is another version (e.g., macOS `/usr/bin/python3` 3.9, or Homebrew 3.12/3.13), the timed subprocess runs the wrong interpreter while `timing()` falsely stamps `python: 3.11.x` and `meets_budget: true` (or fails on 3.9 lacking `tomllib`). In addition, the documented `DVT_PYTHON` launcher contract (`skills/workflow-routing/SKILL.md:77`) has zero test coverage, and falling back to `PATH` `python3` contradicts the comment at `hook_setup.py:22-23`.
- **Minimal repro:** With `/path/to/python3.11` and `PATH=/usr/bin:/bin` (where `/usr/bin/python3` is 3.9, or a directory with `python3` → 3.13) and `DVT_PYTHON` unset, run `/path/to/python3.11 tests/test_consumer_startup.py --output /tmp/t5.json --smoke`. The child hook runs `PATH`'s `python3`, not `sys.executable` (3.11).

#### 4. `readiness_plan` omits `.devtools/governed-completion.json` and `.devtools/phase_tool.settings.json` from approval-bound `inputs`
- **File & line:** `skills/workflow-routing/scripts/setup.py:1146-1148,1184-1192`
- **Issue:** `preview --readiness` evaluates `choices["resolve"]` and `doctor["feature_report"]`, whose output and applicability depend on `.devtools/governed-completion.json` and `.devtools/phase_tool.settings.json` (used in `tests/test_consumer_startup.py:292`), but `remember_inputs()` omits both files. Mutating them between `preview` and `apply` does not invalidate the approval token, violating Spec §6 ("bind approved application to exact inputs, reject stale proposals").
- **Minimal repro:**
  1. Run `preview --project . --workflow phase --codex plugin --codex-plugin-root $P --readiness --target main` and capture `TOKEN`.
  2. Create or modify `.devtools/governed-completion.json` (or `.devtools/phase_tool.settings.json`) without committing.
  3. Run `apply ... --approve TOKEN`. `apply` exits `0` instead of refusing as stale.

#### 5. `explicit_entry` passes the sync source as `plugin=release` when `.devtools/workflow-routing.json` is absent
- **File & line:** `skills/workflow-routing/scripts/setup.py:1255-1259` (compare with lines 1266–1268)
- **Issue:** Workflow skills (`skills/phase/process-phase/SKILL.md:10-12`, `skills/milestone/*/SKILL.md:7-10`) instruct synced projects to run the external sync source's `setup.py resolve --project . --harness HARNESS --requested WORKFLOW`. Lines 1266–1268 explicitly anticipate a synced checkout with `.devtools/feature-choices.json` and no `.devtools/workflow-routing.json` (`if not config: ...`). However, line 1255 guards the sync branch with `if (config and client and config["delivery"][client] == "sync" and (release / "devtools/PLUGIN_VERSION").is_file()):`. When `config is None` and `release` is a sync source, control falls to line 1259 and passes the non-plugin sync root as `plugin=release` to `resolve_workflow()`.
- **Minimal repro:** In a synced project (created via `devtools/sync.py`, without `.devtools/workflow-routing.json`, with `.devtools/feature-choices.json`), run `<source>/skills/workflow-routing/scripts/setup.py resolve --project . --harness claude --requested phase`. Execution enters line 1259 instead of line 1257. *(Exact failure mode inside `resolve_workflow` cannot be confirmed because its body is outside the patch.)*

---

### Potential Gaps (Separated from Defects)

1. **Provider-conflict enforcement skipped on explicit `resolve` without local consent (`skills/workflow-routing/scripts/hook_setup.py:455-471`, `skills/workflow-routing/scripts/setup.py:1249-1254`):** Before opting into `--readiness`, `resolve` always refused (exit 1) a disabled or conflicting provider in `.codex/config.toml` / `.claude/settings.json`. After opting in, `readiness()` returns early when permission is missing or declined, so `resolve` exits `0` with `mode` on stdout and a stderr warning even if the configured provider is disabled or conflicting. While motivated by avoiding unauthorized client-settings reads, this is a behavioral regression against the workflow skills' "stop on a conflict" rule.
2. **T6 unknown-producer test coverage missing (`tests/test_consumer_startup.py:468-492`):** Spec §8 T6 specifies "Unknown producers block duplicates", but `test_t6_effective_producers` only tests duplicating the already-known `Stop` handler (`view["hooks"]["Stop"] *= 2`), not an unknown/unrecognized producer or `capture` declined with an inherited producer (`hook_setup.py:501-502`).
3. **Untested newly added code paths (Spec §4 standing rule: "A script change comes with a test for every added path"):**
   - `hook_setup.py:260-263` (`setup.py doctor` after `--readiness` opt-in).
   - `hook_setup.py:434-443` (Claude `disableAllHooks` override/refusal and local `.claude/settings.local.json` readiness command rejection — note line 441 also checks only `"DVT_READINESS_ROOT"`, omitting `"workflow-routing/scripts/hook_setup.py"` checked by `reconcile` at line 204).
   - `setup.py:774-775` (mixed delivery invoked from `--sync-root`) and `setup.py:1178-1180` (refusal when dual releases have mismatched `hook_setup.py`).
   - `test_t2_interruption_and_repeat` (`tests/test_consumer_startup.py:325`) unlinks `ROUTE` and only tests interruption from a clean install, not interrupting an update to an existing receipt containing `"previous"`.
   - `test_t4_no_settings_before_permission` traps `.codex` opens only on `SessionStart` (`explicit=False`), not `.claude` or `explicit_entry` (`resolve`), and does not test delete-and-recreate at the same pathname (`.git` inode change).
   - `timing()` (`tests/test_consumer_startup.py:536-627`) benchmarks plugin delivery only (omitting `sync` delivery, which runs `sync_install` on startup), and no pytest test exercises `--smoke`.
4. **Diagnostic mis-classification on edge inputs:**
   - Corrupted JSON in `$HOME/.local/state/dev-tools-readiness/<hash>.json` causes `allowed()` (`hook_setup.py:394`) to raise a non-`PERMISSION` `ValueError`, mapped to `REVIEW` instead of `PERMISSION` (still 1 line, no private reads).
   - Running `permission --decision decline` when the external release version differs from the receipt raises `UPGRADE` in `binding()` (`hook_setup.py:366`), which `setup.py:1450` masks as `PERMISSION`, preventing local refusal during a pending upgrade and hiding the real cause.
   - `devtools/sync.py:678` checks `number.resolve() != number`; if `source_root` is not already canonicalized before `advise_choices()`, any relative or symlinked `--source` silently suppresses the release-upgrade notice via the broad `except` on line 686.
5. **Spec §10 size note:** Authored implementation additions are ~490 lines (below the 650–1200 estimate); tests (~673 lines) and guidance/docs (~140 lines) are within the estimated ranges.

---

### What Was Verified

- Complete static audit of `.planning/milestones/consumer-readiness/notes/phase-5-spec.md` and every file in `.planning/milestones/consumer-readiness/notes/phase-5-r1-source.patch` (excluding generated plugin copies, component pages, and reach evidence).
- Approval token hashing, `transition` vs `final` receipt recovery semantics, `umask` mode binding, and redaction of hook-file diffs during `preview --readiness`.
- Scoped permission storage (`$HOME/.local/state/dev-tools-readiness`, `0o700`/`0o600`, symlink/hardlink checks, `.git` device+inode + canonical path + release + target + handler group digest), quiet local refusal on `SessionStart`, and silent handling of disabled clients.
- `checked_file` symlink/hardlink rejection, `BOOTSTRAP` stdin cap (64 KiB) and path containment checks, and `governed.py enter` non-exemption in `test_t6_silence_never_arms_a_governed_turn`.
- Paired parity probes and mirrored mutation tests in `devtools/plugin_parity.py`, `tests/test_plugin_parity.py`, `tests/fixtures/plugin-parity/cells.json`, `devtools/ci_local.sh`, `devtools/release_plugins.py`, and `devtools/PLUGIN_VERSION` bump (`0.2.23` → `0.2.24`).
- Wording motivation (missed upgrade signals / disabled hooks), no live-activation claim (T8 explicitly pending/unqualified), and CLI example syntax across `README.md`, `docs/{adopt,coders,token-accounting}.html`, `skills/**/SKILL.md`, and `tests/test_plugins.py`.
- Nearest-rank p95 formula (`math.ceil(0.95 * count) - 1`), cold + 5 warmups + 100 samples structure, 300 ms limit, and reference hardware/OS/Python assertions in `tests/test_consumer_startup.py`.

---

### What Could Not Be Checked

- Live execution of V1–V11 commands, pytest suites, T5 timing measurements on the reference machine, and verification of the pinned SHA-256 digests in `devtools/ci_local.sh` and `devtools/release_plugins.py` against full file contents (static review of supplied packet only).
- Unchanged code outside the patch hunks:
  - `skills/commit-checks/scripts/install.py` (`feature_report` behavior with `effective_hooks`, unknown producers, and Codex `codex_hooks = false`).
  - `skills/commit-checks/scripts/feature_choices.py` (`release_identity`, `resolve`, `validate`, `absolute`).
  - Pre-existing bodies of `skills/workflow-routing/scripts/setup.py` (`saved_route`, `resolve_workflow`, `remember_inputs`, `plugin_owner`, `atomic_write`, and lines 1151–1163 of `configure` between hunks) and `skills/workflow-routing/scripts/hook_setup.py` (`read_receipt`, `hook_arrays`, `reconcile`, `document`, `checked_path`).
  - Pre-existing callers/return value of `advise_choices()` in `devtools/sync.py` (whether `source_root` is `.resolve()`d prior to call and whether a boolean `advised` flag must be updated on lines 681–685).
  - Pre-existing `isolated()` helper in `tests/test_consumer_audit.py`.

VERDICT: CHANGES_REQUESTED
