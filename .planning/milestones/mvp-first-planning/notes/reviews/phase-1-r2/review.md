### Findings

#### F1 · `declaration()` Markdown-link lookahead is fitted to inline `[text](url)` links and fails in both directions
- **Location:** `skills/phase/process-phase/scripts/milestone_state.py:92-107` (and identical copies in `plugins/{dvtm,dvtp}/skills/{process-phase,process-roadmap-phase}/scripts/milestone_state.py`)
- **Defect:** `container = r"\{|\[(?![^\[\]]*\]\([^)]*\))"` uses a negative lookahead that recognizes only simple inline Markdown links `[...](...)` without nested brackets. It rejects other legal Markdown link/reference forms as declarations, and it silently skips malformed/duplicate JSON array declarations whose string contents happen to match `](...)`.
- **Counterexamples:**
  1. *Legal Markdown reference-style link (false refusal):*
     ```markdown
     See dvt-mvp [above][core].
     dvt-mvp {"version":1}
     ```
     - **Returned:** raises `Refusal("BAD_PLAN", "bind exactly one dvt-mvp line")` (and with `optional=True` on `b"See dvt-legacy-base [upgrade guide][upgrade].\n"`, raises `Refusal` instead of returning `None`). `marker` matches `dvt-mvp `, `\[` matches `[`, and `(?![^\[\]]*\]\([^)]*\))` succeeds because `above]` is followed by `[core]`, not `(...)`. The same false refusal occurs on GFM footnotes (`See dvt-mvp [^1].`) and inline links with bracketed code spans (``See dvt-mvp [`core[0]`](#core).``).
     - **Expected:** ignore the prose line; return `{"version": 1}` (or `None` when `optional=True` with no declaration).
  2. *Invalid JSON array declaration bypassing the control (false negative):*
     ```text
     dvt-mvp ["see x](y)"]
     ```
     - **Returned:** with `optional=True`, `declaration(b'dvt-mvp ["see x](y)"]\n', "dvt-mvp", "INVALID", optional=True)` returns `None`; when placed alongside a valid `dvt-mvp {"version":1}` line, it is silently ignored and `{"version": 1}` is returned. `["see x](y)` satisfies `[^\[\]]*\]\([^)]*\)`, causing the negative lookahead to fail, and neither subsequent branch matches `[`.
     - **Expected:** raise `Refusal("INVALID", ...)` (just as `dvt-mvp []` does).

#### F2 · `declaration()` prefix/two-word prose matchers falsely refuse legal Markdown prose and miss decorated/non-double-quoted malformed declarations
- **Location:** `skills/phase/process-phase/scripts/milestone_state.py:98-100` (and identical plugin copies)
- **Defect:** The two fallback branches—`re.match(rf'\s*{label}(?:\s*$|\s+(?:"|-?\d|(?:null|true|false)\b))', line)` and `(not prose and re.fullmatch(rf"\s*{label}\s+[\w-]+\s*", line))`—are fitted to the specific scalar examples in `test_mvp_first_marker_text` (`"bad"`, `-1.5`, `null`, `true`) rather than full JSON values or full Markdown syntax.
- **Counterexamples:**
  1. *Prose starting with a marker followed by a quoted term or version/number (`re.match` false refusal):*
     ```markdown
     dvt-mvp "core" names the required prefix phases.
     dvt-mvp {"version":1}
     ```
     and (with `optional=True`):
     ```markdown
     dvt-legacy-base 0.2.14 migration note.
     ```
     - **Returned:** `re.match` matches the prefixes `dvt-mvp "` and `dvt-legacy-base 0`, raising `Refusal` (`bind exactly one dvt-mvp line` / `invalid dvt-legacy-base: invalid JSON...`).
     - **Expected:** treat both lines as prose; return `{"version": 1}` for the plan and `None` for the `PROJECT.md` note.
  2. *Two-word prose line / Setext heading under default `prose=False` (`re.fullmatch` false refusal):*
     ```markdown
     dvt-mvp contract
     ----------------
     dvt-mvp {"version":1}
     ```
     - **Returned:** `core_contract` and `close_selection` call `declaration` with default `prose=False`. `re.fullmatch(r"\s*dvt-mvp\s+[\w-]+\s*", "dvt-mvp contract")` matches line 1, raising `Refusal("BAD_PLAN", "bind exactly one dvt-mvp line")`.
     - **Expected:** ignore the heading and return `{"version": 1}`.
  3. *Malformed or decorated declarations missed by all three branches (false negative):*
     - Inputs: `b"dvt-mvp 'bad'\n"`, `b'~~dvt-mvp~~ {"version":1}\n'`, `b"- dvt-mvp null\n"`.
     - **Returned:** with `optional=True`, all three return `None`; alongside a valid `dvt-mvp {"version":1}` line, all three are silently ignored (`'` and `~` are outside the character classes, and leading `- ` breaks the anchored `re.match`/`re.fullmatch` for non-object values).
     - **Expected:** raise `Refusal("INVALID", ...)`.

#### F3 · `_pin_only()` allows splitting a CRLF separator (inserting a blank line) and allows an unnecessary leading newline on an empty `PROJECT.md`
- **Location:** `skills/phase/process-phase/scripts/milestone_state.py:24, 110-119` (and identical plugin copies)
- **Defect:** `LEGACY_PIN` matches after any `\r` or `\n` via `(?<=[\r\n])`, and `_pin_only` checks `before + after == old` without preventing a split across `\r\n`, and checks `not old.endswith((b"\r", b"\n"))` without requiring `old` to be non-empty.
- **Counterexamples:**
  1. *Splitting a CRLF in `old` to change a line ending and add a blank line:*
     - `old = b"a\r\nb\r\n"`
     - `project = b'a\rdvt-legacy-base {"commit":"' + base + b'"}\n\nb\r\n'`
     - **Returned:** `LEGACY_PIN.search(project)` matches at index 2 (immediately after `b"a\r"`) through the first `b"\n"`, leaving `before = b"a\r"` and `after = b"\nb\r\n"`. `before + after == b"a\r\nb\r\n" == old`, so `_pin_only(old, project)` returns `True` (and `re.split(r"\r\n?|\n", ...)` in `declaration` also accepts `project` as a valid pin line).
     - **Expected:** `_pin_only(old, project)` returns `False` (`BAD_APPROVAL: only the legacy pin may change the approved project`). Guarding `not (before.endswith(b"\r") and after.startswith(b"\n"))` prevents splicing across CRLF.
  2. *Empty `PROJECT.md` accepting an unnecessary leading blank line:*
     - `old = b""`
     - `project = b'\ndvt-legacy-base {"commit":"' + base + b'"}\n'`
     - **Returned:** `before = b"\n"`, `after = b""`. Because `not b"".endswith((b"\r", b"\n"))` is `True` and `b"\n".startswith(b"")` is `True`, `_pin_only(b"", project)` returns `True`.
     - **Expected:** `_pin_only(b"", project)` returns `False`—an empty file has no unterminated last line needing a separator. Guarding `bool(old)` in the separator branch fixes this.

---

### What I Verified (and Matchers Checked)

- **Claim 3 — Amendment dependency retention (original F3):** Verified in `r2-context.md:109-151` (`Milestone.state`) and `diff.patch` (no change to `Milestone.state`; line shift from 889 to 905 in `.devtools/components/modules/skills.md` matches the +16 lines added above it). Line 143 of `r2-context.md` enforces `all(row["dependencies"].get(k) == v for k, v in old["dependencies"].items())` across the entire approval history, raising `BAD_APPROVAL`. The new `test_mvp_first_amendment_keeps_dependencies` (`diff.patch`, `tests/test_tools.py:8930-8951`) exercises this directly on an amended plan whose new `dvt-mvp` core (`["phase-2"]`) would not itself require `phase-1`.
- **Previously omitted phase-1 controls (`r2-context.md`):**
  - `devtools/plugin_parity.py`: `SAMPLE_PLAN`, `milestone_setup` (checks `legacy: False`, `NO_PLAN`, `BAD_PLAN` on unselected `phase-3`, and zero project mutations), `Probes.milestone_state` (positive `LIST` binding and `DEPENDENCY` refusal on `phase-2`), and `route_observations`.
  - `skills/phase/process-phase/scripts/phase_verification.py`: `close_check` delegates to `close_selection(plan, BAD)` and verifies `proof.core == core` for the terminal core phase.
  - `tests/test_plugin_parity.py`: `test_parity_mvp_first_missing_proof` mutates `plugins/dvtp/skills/process-phase/scripts/milestone_state.py` to swallow `DEPENDENCY`, asserts parity failure, restores original bytes, and verifies both `dvtp` and `dvtm` against `cells.json`.
  - `tests/test_plugins.py`: `test_paired_invocation` pins the `dvtm` migrated suffix digest and preserves `allowed-tools`/policy checks.
  - `tests/test_tools.py`: `mvp` fixture parameterizes over all four combinations (`dvtp-claude`, `dvtp-codex`, `dvtm-claude`, `dvtm-codex`) covering listing, filter, manual and delegated approvals, broken-scanner repair, resume/stale evidence/amended command, legacy pin upgrade and refusals, and deferred export.
- **Plugin parity and scope of repair (`diff.patch`):** Verified that all five copies of `milestone_state.py` (`skills/phase/process-phase/scripts/milestone_state.py` and `plugins/{dvtm,dvtp}/skills/{process-phase,process-roadmap-phase}/scripts/milestone_state.py`) have identical index hashes (`0230fb28..72e8f621`) and identical hunks, and no permission, migration, `SKILL.md`, `cells.json`, `plugin_parity.py`, or release files changed in this repair.
- **`LEGACY_PIN` alignment with `declaration()` at `milestone_state.py:620`:** Verified that whenever `declaration(data, "dvt-legacy-base", ...)` succeeds and returns a JSON object, `lines[0]` must begin with `dvt-legacy-base ` followed only by JSON line whitespace `[ \t]*` and `{`, and no earlier line can match `LEGACY_PIN` without also triggering `declaration`'s duplicate check. Thus `LEGACY_PIN.search(data).group(1)` reliably selects the same unique pin line (avoiding the prior prose collision tested in `test_mvp_first_pin_prose`).
- **Matchers tested for the standing check:**
  1. `declaration()` `marker + container` (`milestone_state.py:95-98`): tested with `See dvt-mvp [above][core].`, `See dvt-mvp [^1].`, ``See dvt-mvp [`core[0]`](#core).``, `dvt-mvp ["see x](y)"]`, `~~dvt-mvp~~ {"version":1}`, `dvt-mvp ({"version":1})`, `dvt-mvp-extra {"version":1}`, `dvt-mvp_extra {"version":1}`, `hidden\u2028dvt-mvp {"version":1}`, `\ufeffdvt-mvp {"version":1}` (F1, F2).
  2. `declaration()` `re.match` scalar branch (`milestone_state.py:99`): tested with `dvt-mvp "core" names the required prefix phases.`, `dvt-legacy-base 0.2.14 migration note.`, `dvt-mvp 'bad'`, `- dvt-mvp null` (F2).
  3. `declaration()` `re.fullmatch` single-token branch (`milestone_state.py:100`): tested with `dvt-mvp contract` (Setext heading under default `prose=False`), `dvt-legacy-base is not configured.` (F2).
  4. `LEGACY_PIN` and `_pin_only()` (`milestone_state.py:24, 110-119`): tested with `old=b"a\r\nb\r\n"` + `project=b'a\rdvt-legacy-base {"commit":"..."}\n\nb\r\n'`, `old=b""` + `project=b'\ndvt-legacy-base {"commit":"..."}\n'`, `old=b"# Disposable project"` with `\n`/`\r`/`\r\n` separators and with/without trailing newline, `old=b"# Disposable project\r"` upgraded to `\r\n`, and prepended/inserted pins (F3).
  5. `close_selection` / `core_contract` (`milestone_state.py:122-145`): checked `PHASE`, `requirement` token regex `r"[a-zA-Z0-9]+(?:[_.-][a-zA-Z0-9]+)*"`, `type(mvp["version"]) is int` (rejects `bool`), and `core == phases[:len(core)]` (all sound).
  6. `verify_core` (`milestone_state.py:148-164`): checked single-phase core, multi-phase core chain walk, non-core consumer `terminal.core == mvp`, and amended-plan command mismatch (sound within visible code).

---

### What I Could Not Check

- **Truncated packet contents:** The packet was truncated (`<truncated 1142334 bytes>`) at `skills/phase/process-phase/scripts/milestone_state.py` around line 305 (`Checkout.read`). I could not inspect the full bodies of `Milestone.legacy` (lines ~610–640), `Milestone.binding`, `Milestone.completion`, `Milestone.coverage`, `Milestone.approval_at` (lines ~854–904), `run_command`, `observe`, `run`, or any files following `milestone_state.py` in the packet beyond the hunks in `diff.patch` and excerpts in `r2-context.md`. In particular, I could not confirm whether `Milestone.legacy` passes `prose=True` or `prose=False` to `declaration`.
- **Test execution:** Because this is a read-only packet review without execution tools, I could not execute `pytest`, `plugin_parity.py`, or reproduce the runs reported in `repair-red.md` and `usage-repair.md`; all counterexamples above were verified by exact step-by-step tracing of the Python code and regular expressions.

VERDICT: CHANGES_REQUESTED
