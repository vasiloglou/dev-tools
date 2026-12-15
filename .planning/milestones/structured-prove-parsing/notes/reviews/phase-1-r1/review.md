### Packet Visibility and Truncation

Only the start of `.planning/milestones/structured-prove-parsing/notes/reviews/phase-1-r1/diff.patch` was visible before the packet was truncated with `<truncated 8195420 bytes>` mid-hunk at line 2985 of `plugins/dvtp/skills/process-phase/scripts/phase_tool.py`.

- **Fully visible in `diff.patch`**:
  - `.devtools/components/COMPONENTS.md`, `.devtools/components/modules/_root.md`, `.devtools/components/modules/skills.md`, `.devtools/reach-evidence.json`
  - `.planning/milestones/structured-prove-parsing/notes/phase-1-REACH-START.json`, `.planning/milestones/structured-prove-parsing/notes/phase-1-progress.json`
  - `devtools/PLUGIN_VERSION`, `devtools/ci_local.sh`, `devtools/plugin_parity.py`, `devtools/release_plugins.py`
  - `docs/phase.html`
  - `plugins/dvtm/.claude-plugin/plugin.json`, `plugins/dvtm/skills/commit-checks/references/phase_tool.sha256`, `plugins/dvtm/skills/process-phase/references/trials.md`, `plugins/dvtm/skills/process-phase/scripts/phase_tool.py`, `plugins/dvtm/skills/process-roadmap-phase/references/trials.md`, `plugins/dvtm/skills/process-roadmap-phase/scripts/phase_tool.py`
  - `plugins/dvtp/.claude-plugin/plugin.json`, `plugins/dvtp/skills/commit-checks/references/phase_tool.sha256`, `plugins/dvtp/skills/process-phase/references/trials.md`
- **Truncated / not visible**:
  - Remainder of `plugins/dvtp/skills/process-phase/scripts/phase_tool.py`
  - Canonical `skills/phase/process-phase/scripts/phase_tool.py` (line numbers in `.devtools/components/modules/skills.md` match `plugins/dvtm/.../phase_tool.py`), `skills/phase/process-phase/references/trials.md`, `tests/fixtures/plugin-parity/cells.json`, all unit/integration tests, and any subsequent files in the packet (including the Phase 1 spec document itself).

Line numbers below reference `plugins/dvtm/skills/process-phase/scripts/phase_tool.py` (identical in `plugins/dvtm/skills/process-roadmap-phase/scripts/phase_tool.py` and aligned with `skills/phase/process-phase/scripts/phase_tool.py` per `skills.md`).

---

### Findings

#### 1. Malformed quoted key without a colon silently drops selectors and misattributes trial pins (Wrong-Allow / Standing Check)
- **Location**: `plugins/dvtm/skills/process-phase/scripts/phase_tool.py:2957-2972` (`_front_entry`)
- **Cause**: When `line[start]` is `'` or `"`, `_quoted_scalar` decodes the key into `decoded` with closing index `end`. If there is no `:` anywhere on the line, `colon = line.find(":", start)` returns `-1`, making `end <= colon` (`end <= -1`) always `False`. The fallback strips only outer quotes from the whole line instead of using `decoded`.
- **Reproducible inputs**:
  1. Malformed selector in `04-CONTEXT.md`:
     ```yaml
     ---
     trial_home: trials
     "claim_controls" required
     ---
     ```
     - **Expected**: Malformed selector stops the check (`claim_controls needs one valid setting` at line 3, matching `trials.md` lines 68–69).
     - **Actual**: `key` becomes `'claim_controls" required'`, which does not match `modes`, so `_prove_settings` silently ignores line 3 (`settings.errors == ()`, `claim_controls` check is not enforced).
  2. Malformed duplicate fault plan pin in `04-CONTEXT.md` (advisory mode, with registered kept trial `EXP-001-a`):
     ```yaml
     ---
     trial_home: trials
     challenge: advisory
     "fault_plan_EXP-001-a" 0000000000000000000000000000000000000000000000000000000000000000
     fault_plan_EXP-001-a: 0000000000000000000000000000000000000000000000000000000000000000
     ---
     ```
     - **Expected**: Line 4 is attributed to `EXP-001-a`, placing `"EXP-001-a"` in `bindings.invalid` so `check_challenge` refuses to report `EXP-001-a` as `supported`.
     - **Actual**: `key` becomes `'fault_plan_EXP-001-a" 000...0'`, so `_resolve_pins` computes `trial = 'EXP-001-a" 000...0'` (not a valid `_trial_id`), adds that junk string instead of `"EXP-001-a"` to `bindings.invalid`, records `trial=None`, and **accepts line 5 into `bindings.faults["EXP-001-a"]`**. In advisory mode, `check_challenge` still evaluates `EXP-001-a` and reports `challenge EXP-001-a supported, ...`.

#### 2. Doubled leading quote on a malformed selector or pin collapses `key` to `""` and is silently ignored (Wrong-Allow / Standing Check)
- **Location**: `plugins/dvtm/skills/process-phase/scripts/phase_tool.py:2957-2972` (`_front_entry`)
- **Cause**: On a key with a doubled leading quote (`""...` or `''...`), `_quoted_scalar(line, start)` immediately closes an empty quoted string at `end = start + 2` and returns `decoded = ""`. Because `colon = line.find(":", start)` is `>= end`, `if decoded is not None and end <= colon:` evaluates `True` and sets `key = ""` instead of recovering the key name.
- **Reproducible inputs**:
  1. `04-CONTEXT.md`:
     ```yaml
     ---
     trial_home: trials
     ""claim_controls": required
     ---
     ```
     (or `''claim_controls': required`)
     - **Expected**: Malformed selector error at line 3.
     - **Actual**: `key` becomes `""`; silently ignored (`settings.errors == ()`).
  2. `04-CONTEXT.md` (with registered kept trial `EXP-001-a`):
     ```yaml
     ---
     trial_home: trials
     challenge: advisory
     ""fault_plan_EXP-001-a": 0000000000000000000000000000000000000000000000000000000000000000
     fault_plan_EXP-001-a: 0000000000000000000000000000000000000000000000000000000000000000
     ---
     ```
     - **Expected**: Line 4 invalidates `EXP-001-a` (or at minimum triggers a binding error and blocks replay proposals).
     - **Actual**: `key` becomes `""`; line 4 is completely ignored, `bindings.errors == ()`, `EXP-001-a` remains `supported`, and replay proposals are not blocked.

#### 3. `_prove_settings` leaks invalid/unclosed values into `ProveSettings.fields` and misses duplicate selector errors after an earlier malformed entry
- **Location**: `plugins/dvtm/skills/process-phase/scripts/phase_tool.py:3025-3052` (`_prove_settings`)
- **Cause**:
  1. Line 3046 defines `bad = key.column != 1 or token.kind == "error" or name in fields`, omitting the enum check `modes[name] and token.text not in modes[name]`.
  2. Duplicates are detected via `name in fields`, which misses a prior occurrence whose `bad` was `True`.
  3. Unclosed frontmatter (line 3026) prepends `SettingError(1, 1, "unclosed frontmatter")` without clearing `fields`.
- **Reproducible inputs**:
  1. `"---\nchallenge: bogus\n---\n"` (role `"context"`):
     - **Expected**: `occurrences` marks the value token as `kind="error"`, and `fields` does not contain `"challenge": "bogus"`.
     - **Actual**: `errors` has line 2 error, but `occurrences[0][1].kind == "scalar"` and `fields["challenge"] == "bogus"`.
  2. `"---\nchallenge: \"\"\nchallenge: required\n---\n"` (role `"context"`):
     - **Expected**: Both line 2 (empty value) and line 3 (duplicate `challenge`) are reported, and `fields` does not expose `"challenge": "required"`.
     - **Actual**: Line 2 is not added to `fields`, so line 3 passes `name not in fields`, emits **no** duplicate error, and sets `fields["challenge"] = "required"`.
  3. `"---\nclaim_controls: required\n"` (unclosed frontmatter):
     - **Actual**: `fields` still contains `{"claim_controls": "required"}` despite `unclosed frontmatter`.

#### 4. Order-dependent false error attribution in `_resolve_pins` across `inheritance_` and `fault_plan_` for the same trial
- **Location**: `plugins/dvtm/skills/process-phase/scripts/phase_tool.py:3064-3071` (`_resolve_pins`)
- **Cause**: The error condition checks `trial in invalid` together with per-entry validity, so once one pin family marks `trial` invalid, any subsequent **valid** pin in the other family for the same trial also emits a false `SettingError` pointing at the valid line.
- **Reproducible input** (with `"EXP-001-a"` in `trials`):
  ```yaml
  ---
  trial_home: trials
  challenge: required
  inheritance_EXP-001-a: not-a-digest
  fault_plan_EXP-001-a: 0000000000000000000000000000000000000000000000000000000000000000
  ---
  ```
  - **Expected**: `EXP-001-a` is in `bindings.invalid` (omitted from both `faults` and `imports`), with a single error at line 4 (`challenge invalid evidence for inheritance bindings`), regardless of line order.
  - **Actual**: Emits **two** errors — line 4 (`inheritance bindings`) AND a false error at line 5 (`challenge invalid evidence for fault plan bindings`). Swapping lines 4 and 5 emits only one error (line 5, inheritance).

#### 5. `check_challenge` no longer returns `prove` issues on malformed CONTEXT settings when called directly
- **Location**: `plugins/dvtm/skills/process-phase/scripts/phase_tool.py:4212-4222` (`check_challenge`) and `3093-3099` (`trial_home`)
- **Cause**: `check_challenge` removed its own error return on invalid `challenge` / `challenge_replays` settings and reads `settings.fields` without checking `settings.errors`, then calls `trial_home(pl, nn)` which raises `ToolError("TRIAL_HOME", ...)`.
- **Reproducible input**: Direct call `check_challenge(pl, "04", methods, facts=facts, notes=[])` with:
  ```yaml
  ---
  trial_home: trials
  challenge: bogus
  ---
  ```
  - **Expected**: Returns `[issue(".planning/phases/04/04-CONTEXT.md", 3, "prove", "challenge needs one valid setting")]` (consistent with `check_prove` and prior `check_challenge` behavior).
  - **Actual**: Raises `ToolError("TRIAL_HOME", "CONTEXT line 3: challenge needs one valid setting")`. (When invoked through `check_prove`, `check_prove` catches `settings.errors` first at lines 4323–4326 and returns `prove` issues.)

---

### Refactoring and Style Notes

- **Overall refactoring**: Replacing `_trial_bindings`, `_challenge_settings`, `TRIAL_ID`, and repeated `parse_frontmatter` / `split_frontmatter` reads with a single `_front_tokens` -> `_prove_settings` -> `_resolve_pins` -> `_prove_document` pipeline is cleaner, enforces ASCII-only trial IDs, and avoids re-reading documents within a command. Extracting `_measured_verdict` and `_selected_goals` simplifies `check_prove`.
- **Minor/style items (no breaking input found)**:
  - `plugins/dvtm/skills/process-phase/scripts/phase_tool.py:2995`: `_front_tokens(text, *, role)` takes a `role` keyword argument that is unused inside the function.
  - `plugins/dvtm/skills/process-phase/scripts/phase_tool.py:3076-3090`: `_prove_document` caches by `path` rather than `(path, role)`. Currently context and proof filenames are distinct, and `None` is only used for `"context"`, but keying by `(path, role)` avoids any latent cache-role mismatch.
  - `plugins/dvtm/skills/process-phase/scripts/phase_tool.py:2991-2992`: On `trial_home: 'trials'#comment` (no whitespace before `#`), `_front_entry` marks the scalar as `"error"` as required, then still emits a `comment` token for `#comment`.
  - `plugins/dvtm/skills/process-phase/scripts/phase_tool.py:4350`: Legacy `version != "2"` trigger broadened from checking `challenge`, `challenge_replays`, and `inheritance_` to `any(key.text != "trial_home" for key, _ in settings.occurrences)`, which now also catches a dangling `fault_plan_` pin on non-v2 `prove.md` (an improvement in consistency).

---

### What Was Verified (Static Analysis of Visible Diff)

All matchers/parsers added or changed in the visible diff were inspected and traced on both normal and adversarial inputs:

1. **`_trial_id(value)`** (`phase_tool.py:2906-2910`): Traced `"EXP-001-a"`, `"EXP-001-a-1"`, `"EXP-001--a"`, `"EXP-001-"`, `"EXP-٠١٢-a"` (non-ASCII digits now rejected), `"EXP-1000-trial"`, `"EXP-001-A"`, `123`. Confirmed consistent use in `read_trials`, `trial_folders`, `cmd_trial`, `_challenge_inheritance`, `check_challenge`, and `branch_facts` (`ident[4:7]` safe after validation).
2. **`_pin_prefix(key)`** (`phase_tool.py:2913-2920`): Traced `"fault_plan_EXP-001-a"`, `"fault_plan_"`, `"fault_plan_notes"`, `"inheritance_EXP-001-a"`, `"inheritance_exp"`, `"inheritance_EXP1"`, `"inheritance_exp_001"`, `"inheritance_experiment"`, `"inheritance_notes"`, `"inheritance_EXPé"`. Matches `trials.md` reservation rules.
3. **`_quoted_scalar(line, pos)`** (`phase_tool.py:2923-2943`): Traced `'trials'`, `'a''b'`, `"a\"b\\c"`, `"a\nb"` (rejected), `"unclosed` (rejected), `"trailing\` (rejected), `''`.
4. **`_front_entry(line, start, number)`** (`phase_tool.py:2952-2992`): Traced plain/single/double-quoted keys and values, `data/#04`, `data/a #04`, `'trials'#comment`, `'trials' #comment`, `claim_controls:required`, `trial_home: #comment`, `trial_home:#comment`, YAML flow/block/alias prefixes (`|`, `>`, `&`, `*`, `!`, `[`, `{`), NUL byte (`"\x00"`), `'claim_controls": required`, `"fault_plan_EXP-001-a: "<64hex>"`, `"claim_controls" required` (**Finding 1**), `"fault_plan_EXP-001-a" <64hex>` (**Finding 1**), `""claim_controls": required` (**Finding 2**), `""fault_plan_EXP-001-a": <64hex>` (**Finding 2**).
5. **`_front_tokens(text, *, role)`** (`phase_tool.py:2995-3011`): Traced LF, CRLF, mixed LF/CRLF, single-line `"---"`, empty frontmatter, unclosed frontmatter, body settings after closing `---`, indented comments.
6. **`_prove_settings(text, *, role)`** (`phase_tool.py:3014-3052`): Traced `challenge: bogus` (**Finding 3**), `challenge: ""` followed by `challenge: required` (**Finding 3**), unclosed frontmatter (**Finding 3**), misplaced `prove_format: 2` in CONTEXT and `claim_controls` / `fault_plan_` in `prove.md`, indented continuations under selectors, pins, and unrelated metadata, and `body_line` computation.
7. **`_resolve_pins(settings, *, trials)`** (`phase_tool.py:3055-3073`): Traced valid pins, duplicate pins, invalid digests (non-hex, uppercase hex, wrong length), unregistered valid trial ID vs unrecognizable trial ID (`trial=None` blocking `allow_proposals`), and mixed valid/invalid `inheritance_` + `fault_plan_` in both orders (**Finding 4**).
8. **`_measured_verdict(value)`** (`phase_tool.py:4287-4292`): Traced `"Go"`, `"Go "`, `"Pivot: x"`, `"Pivot:x"`, `"Pivot:  "`, `"Kill"`, `"Kill: reason"`, `"Killed"`, `"Kill_1"`. Matches prior regex on single-line table cells.
9. **Cross-file consistency (visible portion)**: Verified matching `PLUGIN_VERSION` (`0.2.35`) and `phase_tool.sha256` across `dvtm` and `dvtp`, identical `trials.md` additions across `dvtm` (both skills) and `dvtp`, identical `phase_tool.py` diffs in both `dvtm` skills, and matching `plugin_parity.py` / `cells.json` SHA-256 pins across `devtools/ci_local.sh`, `devtools/release_plugins.py`, and `devtools/plugin_parity.py`.

---

### What Could Not Be Checked

- **Phase 1 spec document**: Truncated out of the packet; spec conformance could only be checked against `trials.md`, `docs/phase.html`, `COMPONENTS.md`, and the prompt summary.
- **Canonical source and `dvtp` script parity**: `skills/phase/process-phase/scripts/phase_tool.py` was truncated out, and `plugins/dvtp/skills/process-phase/scripts/phase_tool.py` was truncated mid-file at line 2985.
- **Tests and parity catalog**: `tests/fixtures/plugin-parity/cells.json` and all new/modified tests (e.g., `test_challenge_quoted_mode`, `test_prove_configuration_isolation`, configuration corpus) were truncated out of the packet.
- **Unmodified callers in `phase_tool.py`**: Could not inspect unmodified functions (`cmd_check`, `check_claim_controls`, `trial_facts`, `_claim_markdown`, `parse_frontmatter`, `_premise_notes`, `cmd_status`, `cmd_advance`, etc.) to verify whether any other Prove consumers still bypass `_prove_document` or are unexpectedly broken by `trial_home` raising `ToolError` on non-`trial_home` CONTEXT errors.
- **Runtime execution and hash recomputation**: No code execution environment is available; all findings were established by static trace, and committed SHA-256 digests (`phase_tool.sha256`, `plugin_parity.py`, `cells.json`) could not be recomputed against full file bytes.

VERDICT: CHANGES_REQUESTED
