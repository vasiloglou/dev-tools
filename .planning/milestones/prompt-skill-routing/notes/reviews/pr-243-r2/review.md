Sanitized: absolute paths replaced with <repo> and <home>; original SHA-256 4ebf08731a9bf0bdbdf6b2c022fde8ab734c964e61bbec9d6d9b9620881015a3.

All findings below are from reading the provided diff only: both file reading and command execution are denied in this review environment, so no code or tests could be executed.

## 1. Findings

### F1 (Blocking) — `test_t1_setup_scope` contradicts Codex observer registration
- **File and lines:** [test_consumer_startup.py](<repo>/tests/test_consumer_startup.py#L254-L255) (against [hook_setup.py](<repo>/skills/workflow-routing/scripts/hook_setup.py#L88-L90), [hook_setup.py](<repo>/skills/workflow-routing/scripts/hook_setup.py#L340-L343), [hook_setup.py](<repo>/skills/workflow-routing/scripts/hook_setup.py#L384-L388))
- **What is wrong:** `hook_setup.plan()` calls `observer_groups(harness, digest)` for every enabled harness in `routes`, and `observer_groups()` registers `PostToolUse` and `Stop` for every harness in `DESTINATIONS` (`"codex"` and `"claude"`). However, `test_t1_setup_scope` asserts `observer = {"PostToolUse", "Stop"} if client == "claude" else set()`, expecting `.codex/hooks.json` to contain only `{"UserPromptSubmit", "SessionStart", "PreToolUse"}`.
- **Observable consequence:** Running `tests/test_consumer_startup.py::test_t1_setup_scope` with `client == "codex"` fails with an `AssertionError` because `.codex/hooks.json` contains `PostToolUse` and `Stop` (as verified by `test_codex_observer`, `test_parity_upgrade`, `test_paired_sync_ownership`, and `test_b2_preserves_existing_and_disabled_handlers`).
- **How to reproduce:** Run `pytest tests/test_consumer_startup.py -k test_t1_setup_scope` (read only; could not execute here).

### F2 (Blocking, refutes C2) — Codex read-only turns drop the active skill
- **File and lines:** [prompt.py](<repo>/skills/workflow-routing/scripts/prompt.py#L1034-L1067) (`verdict`, `_active_skill`), [adopt.html](<repo>/docs/adopt.html#L919-L920)
- **What is wrong:** `_active_skill()` preserves `turn.get("previous")` only when `verdict(turn) in ("lane", "read-only", "clarify")`. In Codex, `Bash` is the only tool for reading files, and any `Bash` call after `declare` puts `"Bash"` into `non_read` in `verdict()`, which returns `"unobservable"` rather than `"read-only"`. Because `"unobservable"` is not in `("lane", "read-only", "clarify")`, `_active_skill()` returns `None`.
- **Observable consequence:** After any substantive read-only question in Codex (where Codex inspects a file or git state via `Bash`), the active skill is cleared. The next turn's directive drops `continue:<skill>`, and if the model declares `continue:<skill>`, `prompt.py report` judges it `mismatch` because `previous` is `None`. This falsifies C2 and contradicts `docs/adopt.html` lines 919–920.
- **How to reproduce (by trace):** In Codex:
  1. Turn 1: `UserPromptSubmit`, `declare --route process-phase`, `PostToolUse(Bash, "cat .agents/skills/process-phase/SKILL.md")`, `Stop` → `verdict == "routed"`, `_active_skill == "process-phase"`.
  2. Turn 2: `UserPromptSubmit` (`previous == "process-phase"`), `declare --route read-only`, `PostToolUse(Bash, "sed -n '1,20p' README.md")`, `Stop` → `verdict == "unobservable"`, `_active_skill == None`.
  3. Turn 3: `UserPromptSubmit` → `previous` is `None`, directive omits `continue:process-phase`, and `declare --route continue:process-phase` + `Stop` reports `verdict=mismatch`.

### F3 (Blocking, standing check) — Codex shell command parser fails on newlines and standard shell flags
- **File and lines:** [prompt.py](<repo>/skills/workflow-routing/scripts/prompt.py#L834-L922) (`_split_simple`, `_codex_skill_command`)
- **What is wrong:**
  1. `_split_simple` configures `shlex.shlex(command, posix=True, punctuation_chars=True)` with `lex.whitespace_split = True`. In Python's `shlex`, `\n` is in `lex.whitespace` (`' \t\r\n'`) and not in `punctuation_chars` (`'();<>|&'`), so line breaks are discarded as spaces rather than splitting commands.
  2. Nested shell unwrapping checks only `rest[0] in ("-c", "-lc", "-cl")` or `(rest[0] == "-l" and rest[1] == "-c")`, ignoring other valid POSIX/bash flag combinations.
- **Observable consequence:**
  - **False negative (valid skill read judged `mismatch`):** Multi-line Codex commands such as:
    ```sh
    set -e
    cat .agents/skills/process-phase/SKILL.md
    ```
    or:
    ```sh
    .devtools/bin/dvt-python .devtools/workflow-routing/prompt.py declare --token <tok> --route process-phase
    cat .agents/skills/process-phase/SKILL.md
    ```
    collapse into a single command with `prog = "set"` / `"dvt-python"`. `_codex_skill_command` returns `None`, `record_observe` records `tool="Bash"`, and `report` outputs `verdict=mismatch`.
  - **False positive (non-read judged `routed`):** A multi-line command starting with a reader, e.g.:
    ```sh
    cat README.md
    echo .agents/skills/process-phase/SKILL.md
    ```
    merges line 2 into `cat`'s `rest` arguments. `_codex_skill_command` returns `"process-phase"` even though `SKILL.md` was never read, so `report` outputs `verdict=routed`.
  - **Nested shell false negative:** `bash -ec "cat .agents/skills/process-phase/SKILL.md"` or `bash -euo pipefail -c "cat .agents/skills/process-phase/SKILL.md"` returns `None` instead of `"process-phase"`, producing `verdict=mismatch`.
- **How to reproduce (by trace):** Pass any of the three inputs above to `_codex_skill_command(root, cmd)` in a repo with `process-phase` installed in `.agents/skills/process-phase/SKILL.md`.

### F4 (Blocking) — Compound Codex `Bash` command masks pre-declare actions and drops multi-skill reads
- **File and lines:** [prompt.py](<repo>/skills/workflow-routing/scripts/prompt.py#L852-L922) (`_codex_skill_command`), [prompt.py](<repo>/skills/workflow-routing/scripts/prompt.py#L1152-L1168) (`record_observe`)
- **What is wrong:** `_codex_skill_command` returns the first skill read it finds anywhere in a compound `Bash` command, ignoring all other subcommands in the same invocation, and `record_observe` overwrites `row["tool"] = "Bash"` with `row["tool"] = "Skill"`.
- **Observable consequence:**
  1. **Bypass of Codex pre-declare `unobservable` guard:** If Codex runs `git commit -m "x" && cat .agents/skills/process-phase/SKILL.md` *before* `declare --route process-phase`, `tools[:at]` contains `"Skill"` (which is in `READ_TOOLS` and not in `opaque`), so `pre_opaque` is `False` and `verdict()` returns `"routed"` instead of `"unobservable"`.
  2. **Multi-skill misjudgment:** If Codex runs `cat .agents/skills/start-milestone/SKILL.md && cat .agents/skills/process-phase/SKILL.md`, only `"start-milestone"` is recorded. A turn declaring `start-milestone` is falsely reported as `routed` instead of `mismatch`, and a turn declaring `process-phase` is falsely reported as `mismatch`.
- **How to reproduce (by trace):** Feed `PostToolUse(Bash, "git commit -m x && cat .agents/skills/process-phase/SKILL.md")` before `declare --route process-phase` and `Stop` into `observe`/`declare`/`report`; `report` yields `verdict=routed`.

### F5 (Blocking, refutes C3 for `none` and `continue:<active>`) — Codex `skills.read` after `declare` reports `lane` or `routed` instead of `unobservable`
- **File and lines:** [prompt.py](<repo>/skills/workflow-routing/scripts/prompt.py#L1039-L1053) (`verdict`)
- **What is wrong:** `record_observe` maps Codex `skills.read` to `tool="other"`, and `verdict()` defines `has_other = codex and "other" in tools`. However:
  - In `declared == "none"`: `return "mismatch" if used else ("unobservable" if pre_opaque else "lane")` never checks `has_other`.
  - In `declared.startswith("continue:")` (when `ok` is `True` via `previous == target`) and in `declared == "<skill>"` (when `ok` is `True` via `used`): `return "unobservable" if pre_opaque else "routed"` never checks `has_other`.
- **Observable consequence:**
  - A Codex turn that declares `none` and then calls `skills.read` (after `declare`, so `pre_opaque` is `False`) is reported as `verdict=lane` ("Declared `none`, and no skill was used") instead of `unobservable`.
  - A Codex turn that declares `continue:<active>` (with `previous == <active>`) and then calls `skills.read` (which could load a different skill) is reported as `verdict=routed` instead of `unobservable`.
- **How to reproduce (by trace):** Codex turn with `declare --route none`, `PostToolUse(tool_name="skills.read")`, `Stop` → `tools == ["Bash", "other"]`, `at == 0`, `pre_opaque == False`, `used == []` → `verdict()` returns `"lane"`.

### F6 (Blocking, refutes C1 on budget overflow) — `context()` writes a receipt before checking the 2048-byte limit, producing false `unrouted` turns
- **File and lines:** [prompt.py](<repo>/skills/workflow-routing/scripts/prompt.py#L1299-L1314) (`context`)
- **What is wrong:** `context()` calls `_record_receipt(...)` (appending the receipt row to `turns.jsonl`) *before* checking `len(json.dumps(probe).encode()) + 1 <= 2048`. If the serialized probe exceeds 2048 bytes, `data` is not replaced with `candidate`, so the hook emits `additionalContext` without `turn` or `route` while leaving the receipt in the journal. In addition, `probe` omits `envelope["systemMessage"] = completion` (lines 1313–1314), undercounting total stdout bytes when a completion message is present.
- **Observable consequence:** Whenever project metadata (`planning_dir`, `milestone`, `revision`, `phase`, `gate`, `active`) pushes `probe` past 2048 bytes, the prompt receives neither a turn token nor a route directive, yet `prompt.py report` records a receipted turn and judges it `unrouted`.
- **How to reproduce (by trace):** Trigger `context()` with `observe=True` and metadata long enough that `len(json.dumps(probe).encode()) + 1 > 2048`: `turns.jsonl` gains a `receipt` row, stdout lacks `turn` and `route`, and after `Stop`, `report` returns `verdict=unrouted`.

### F7 (Hardening, refutes C4 ownership check) — `directive()` prefers `.devtools/bin/dvt-python` without verifying sync delivery or sync receipt
- **File and lines:** [prompt.py](<repo>/skills/workflow-routing/scripts/prompt.py#L735-L746) (`directive`)
- **What is wrong:** `directive()` switches from `"${DVT_PYTHON:-python3}"` to `.devtools/bin/dvt-python` whenever `<root>/.devtools/bin/dvt-python` exists as an executable regular non-symlink file, without checking `.devtools/workflow-routing.json` (`delivery == "sync"`) or `.devtools-receipt.json`.
- **Observable consequence:** In a plugin-delivered repo (or one migrated from sync to plugin with a leftover file), any executable regular file at `.devtools/bin/dvt-python` causes the directive to emit `.devtools/bin/dvt-python` instead of `"${DVT_PYTHON:-python3}"`. Because C4's purpose is letting a Claude Code allow rule auto-approve `.devtools/bin/dvt-python ... declare ...`, an unowned repo file can be invoked without sync-receipt verification.
- **How to reproduce (by trace):** In a plugin-delivered repo, place an executable script at `.devtools/bin/dvt-python` and run `UserPromptSubmit`; `directive()` emits `.devtools/bin/dvt-python` despite plugin delivery.

### F8 (Hardening / Compatibility) — `effective_handlers()` omits observer check when `observer=False`, and requires `PostToolUse` in `DVT_EFFECTIVE_HANDLERS` on upgrade
- **File and lines:** [hook_setup.py](<repo>/skills/workflow-routing/scripts/hook_setup.py#L504-L532) (`effective_handlers`)
- **What is wrong:**
  1. When `observer=False`, `POST_TOOL` is omitted from `events` and `Stop` skips the `reserved_command` count check, so an inherited rogue `--observe` hook in `DVT_EFFECTIVE_HANDLERS` is not rejected (unlike `guard=False`, which enforces `count == 0`).
  2. Existing linked-worktree setups using a trusted launcher that supplies `DVT_EFFECTIVE_HANDLERS` with only `SessionStart`, `UserPromptSubmit`, `Stop`, and `PreToolUse` will fail readiness (`INHERITED`) after upgrading to 0.2.100 unless updated to include `"PostToolUse"` (as updated in [test_consumer_startup.py](<repo>/tests/test_consumer_startup.py#L513)).
- **Observable consequence:** Uncaught inherited observer hooks when `observer=False`; readiness failure for existing launchers not yet emitting `"PostToolUse"` in `DVT_EFFECTIVE_HANDLERS`.

### F9 (Style) — Redundant conjunction in setup status output
- **File and lines:** [setup.py](<repo>/skills/workflow-routing/scripts/setup.py#L1439-L1443)
- **What is wrong:** Joining `"PostToolUse and Stop observer"` with `" and "` yields `"UserPromptSubmit and PostToolUse and Stop observer"` (or `"UserPromptSubmit, PreToolUse and PostToolUse and Stop observer"`). No functional impact.

---

## 2. What I checked and found true

- **Journal privacy (C1):** Every row written to `turns.jsonl` (`receipt`, `tool`, `stop`, `guard`, `declare`) records only SHA-256 prefixes (`session`, `worktree`), random 16-hex-char tokens, timestamps, workflow state, sanitized tool names (`[A-Za-z0-9_.:-]{1,64}` or `"other"`), and installed skill names validated against `skills.json` bound by `skills_sha256` in `hooks.json`. Prompt text, shell command text, and file paths are never written to the journal.
- **Journal file safety:** `_open_private` and `_journal_lock` enforce `0o700` directory / `0o600` file modes, `O_NOFOLLOW`, symlink rejection, exclusive `flock` for writes, and atomic `mkstemp` + `fsync` + `os.replace` on compaction. `report()` reads without taking a write lock, allowing read-only inspection inside Codex's sandbox.
- **Session binding & `declare` refusals:** `declare()` verifies token format, worktree membership, harness-specific session env var (`CLAUDE_CODE_SESSION_ID` for Claude, `CODEX_THREAD_ID` for Codex), installed-skill vocabulary (including plugin-qualified `<provider>:<skill>` when `delivery[harness] == "plugin"`), and rejects settled, superseded, already-declared, and explicit-skill-conflicting declarations.
- **Tamper & drift detection:** `PostToolUse` and `Stop` observer commands embed the companion SHA-256; a tampered `prompt.py` exits 0 without writing to the journal, and `doctor` reports drift. `skills.json` is SHA-256 pinned in `hooks.json`, and `delivery_skills()` ignores unmanaged project-local skills (e.g. `.claude/skills/own-skill`).
- **Pre-existing hook preservation on upgrade:** `receipt_state()` remains backwards-compatible with receipts lacking `observers`/`skills_sha256` (and Phase 1 Claude-only observer receipts), and `reconcile()` appends managed observer groups while preserving existing user `PostToolUse`/`Stop` handlers.
- **Claude follow-ups (C2 for Claude):** In Claude Code, a turn using no skill that declares `none` (`lane`), `read-only`, or `clarify` (using only `READ_TOOLS`) preserves `previous` via `_active_skill()`.
- **Matchers checked (standing check):**
  - `_split_simple` / `_codex_skill_command` (`prompt.py`): failed on `\n` line breaks (`set -e\ncat .../SKILL.md`, `cat README.md\necho .../SKILL.md`), nested shell flags (`bash -ec ...`, `bash -euo pipefail -c ...`), compound commands (`git commit ... && cat .../SKILL.md`), and multi-skill commands (see F3, F4). Also checked `cat < .../SKILL.md`, `2>/dev/null`, `>|`, `&>`, `cd` / `(cd ...)` subshells, and `sed -i` / `--in-place` (handled; minor edge on `sed -e '-i'` and quoted punctuation like `cat "&&"`).
  - `_explicit_skill` (`prompt.py`): checked `/skill`, `$skill`, `/dvtm:skill`, leading whitespace.
  - `sanitize_tool` (`prompt.py`) and `delivery_skills` regex `r"[A-Za-z0-9_.:-]{1,64}"` (`hook_setup.py`): flat token grammar; rejects spaces/Unicode/>64 chars.
  - Hex/SHA-256 checks in `hook_setup.py` and `prompt.py`: flat hex digest grammars.
  - `reserved_command` (`hook_setup.py`): prefix match consistent with existing `GUARD` check.
- **Pin consistency within the diff (partial C5):** `devtools/PLUGIN_VERSION` is `0.2.100`, and the SHA-256 pins for `devtools/plugin_parity.py` (`12a1a549...`) and `tests/fixtures/plugin-parity/cells.json` (`6eebf468...`) match across `devtools/ci_local.sh`, `devtools/release_plugins.py`, and `devtools/plugin_parity.py`.

---

## 3. What I could not check, and why

- **Generated plugin exports (`plugins/`, `.claude-plugin/`) and component index (`.devtools/`) (C5):** Omitted from the review packet and unreadable due to environment tool restrictions, so I could not verify that exported plugins match `skills/`, that manifests are at `0.2.100`, or that the component index is consistent.
- **Actual SHA-256 digests of `devtools/plugin_parity.py`, `tests/fixtures/plugin-parity/cells.json`, and `skills/workflow-routing/SKILL.md`:** Full file contents are not in the diff and command/file tools are denied, so I could not recompute hashes against the pins in `ci_local.sh`, `release_plugins.py`, `plugin_parity.py`, and `cells.json`.
- **Full `tests/test_workflow_routing_turns.py`:** Only test function names were provided (60 KB diff omitted), so I could not audit test assertions or coverage quality for those tests.
- **Planning records (`.planning/`):** Omitted from the review packet, so I could not cross-check against phase specs, owner rulings, or GND declarations.
- **Unshown portions of modified files (e.g. `LOOKUP_ERRORS`, `bounded_file`, `unique_object`, `setup.py` lines 1–1388, `test_consumer_startup.py` fixtures):** Outside the diff and unreadable in this environment.
- **Runtime execution of tests and reproduction scripts:** Command execution is denied in this environment; all findings are verified by static trace of the diff.

VERDICT: CHANGES_REQUESTED
