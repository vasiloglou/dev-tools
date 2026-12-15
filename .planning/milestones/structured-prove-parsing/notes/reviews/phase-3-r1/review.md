### End Marker Verification
- Verified `END OF FOCUSED MATERIAL` is present verbatim at the end of the focused diff in the prompt.
- Note: the attached `.planning/milestones/structured-prove-parsing/notes/reviews/phase-3-r1/diff.patch` in `files` is truncated at 8,410,825 bytes inside `plugins/dvtp/skills/process-roadmap-phase/scripts/phase_tool.py`.

---

### Findings

#### F1 — `norm_phase` accepts non-ASCII Unicode decimal digits and silently coerces them
- **Location**: `skills/phase/process-phase/scripts/phase_tool.py` (lines 290–297; mirrored in `plugins/dvtm/...` and `plugins/dvtp/...`)
- **Evidence**:
  ```python
  def norm_phase(value) -> str:
      """Normalise up to four numeric segments, padding the first to at least two digits."""
      text = str(value).strip().strip('"').strip("'")
      parts = text.split(".")
      if len(parts) > 4 or not all(part.isdecimal() for part in parts):
          raise ToolError("BAD_PHASE", "invalid phase id %r" % value, "use one to four numeric segments, e.g. 12.5.5", 2)
      major, *rest = parts
      return ".".join(["%02d" % int(major)] + [str(int(part)) for part in rest])
  ```
- **Minimal reproducible cases**:
  - `norm_phase("０４")` (fullwidth U+FF10 U+FF14) → returns `"04"`; should raise `ToolError("BAD_PHASE", ...)`.
  - `norm_phase("٣.١")` (Arabic-Indic U+0663 U+0661) → returns `"03.1"`; should raise `ToolError("BAD_PHASE", ...)`.
  - `norm_phase("03.０１")` → returns `"03.1"`; should raise `ToolError("BAD_PHASE", ...)`.
- **Impact**: `str.isdecimal()` accepts all Unicode `Nd` decimal characters, not just ASCII `0-9`. Every other scalar validator in this change (`_prior_phase`, `_trial_decision`, `is_trial_branch`, `_replay_deletions`, `oracle`) explicitly guards with `.isascii()`. Although `_prior_phase` separately checks `previous.isascii()`, `norm_phase` (and `phase_key`) silently coerce non-ASCII phase identifiers into ASCII strings, violating §4 (*Use exact ASCII productions in Prove*; *Do not silently coerce malformed values*) and regressing against an ASCII `[0-9]` `PHASE_ID`. (Additionally, `norm_phase("9" * 5000)` passes `part.isdecimal()` and raises an uncaught `ValueError` from Python 3.11's `int` digit limit instead of `ToolError("BAD_PHASE", ...)`.)

#### F2 — AST `audit()` fails to follow delegated calls from nested functions, lambdas, comprehensions, generator expressions, or default arguments
- **Location**: `tests/test_phase_trials.py` (lines 2157, 2183–2185)
- **Evidence**:
  ```python
  scopes = {child.get_name(): child for child in symtable.symtable(source, str(TOOL), "exec").get_children()}
  ...
  if isinstance(node, ast.Name):
      assert node.id not in forbidden, (name, node.id)
      if node.id in functions and node.id not in external and node.id in scopes[name].get_globals():
          pending.append(node.id)
  ```
- **Minimal reproducible cases**:
  Define a top-level helper outside `[_trial_id, check_prove]`, e.g. `def _helper(v): return re.match("", v)`, and call it from `_trial_id(value)` via any child scope or default argument:
  - Generator expression: `any(_helper(c) for c in value)`
  - Lambda: `(lambda v: _helper(v))(value)`
  - Nested function: `def inner(v): return _helper(v)`
  - Python 3.11 list/set/dict comprehension: `[_helper(c) for c in value]`
  - Default argument: `def _trial_id(value, fn=_helper):`
  - **Observed**: `scopes["_trial_id"].get_globals()` only reports globals referenced directly in `_trial_id`'s own symbol table, not those in `scopes["_trial_id"].get_children()` (nor default arguments). Consequently, `"_helper" in scopes["_trial_id"].get_globals()` is `False`, `_helper` is never appended to `pending`, and `audit(source)` passes without raising `AssertionError`.
  - **Expected**: `audit(source)` must traverse `_helper` and raise `AssertionError` on its `re` reference (§4 *Inspect the source inventory and local callees with AST*; §8 *Refuse: delegated call*).
- **Impact**: Prove functions actively use nested functions (e.g., `_challenge_manifest`) and generator expressions (e.g., `_obligations` line 4217). Any helper defined outside `[_trial_id, check_prove]` called from a nested scope silently bypasses the AST audit. Recursively collecting `get_globals()` across `scopes[name]` and all descendant `get_children()` (plus checking defaults/decorators) closes this gap.

#### F3 — AST checks miss submodule imports inside functions/`experiment.py` and tuple-unpacked or annotated compiled-matcher bindings
- **Location**: `tests/test_phase_trials.py` (lines 2172–2174, 2186–2189, 2198–2203)
- **Evidence**:
  ```python
  if isinstance(node, ast.Assign) and any(isinstance(x, ast.Name) and x.id in forbidden
                                          for x in ast.walk(node.value)):
      forbidden.update(t.id for t in node.targets if isinstance(t, ast.Name))
  ...
  if isinstance(node, ast.Import):
      assert all(alias.name not in forbidden for alias in node.names)
  if isinstance(node, ast.ImportFrom):
      assert node.module not in forbidden
  ...
  for node in ast.walk(adapter):
      if isinstance(node, ast.Import):
          assert not {"re", "regex", "fnmatch", "glob"}.intersection(x.name for x in node.names)
      if isinstance(node, ast.ImportFrom):
          assert node.module not in {"re", "regex", "fnmatch", "glob"}
  ```
- **Minimal reproducible cases**:
  1. Top-level tuple-unpacked matcher: `compiled, _ = re.compile(""), None` followed by `compiled.search(value)` in `_trial_id` → `node.targets` contains `ast.Tuple`, not `ast.Name`, so `compiled` is not added to `forbidden` and `audit(source)` passes.
  2. Top-level annotated matcher: `compiled: object = re.compile("")` followed by `compiled.search(value)` in `_trial_id` → `ast.AnnAssign` is skipped, so `audit(source)` passes.
  3. Submodule import inside a Prove function or `examples/prove-lending/experiment.py`: `from re._compiler import compile as c` or `import re._parser` → neither check normalizes with `.split(".")[0]` (unlike module-level line 2170), so both pass.
  4. Dynamic import bypass: `import importlib; importlib.import_module("re")` (both `audit()` and `experiment.py`) or `__import__("re")` (in `experiment.py`) passes without raising `AssertionError`.
- **Impact**: Weakens the audit boundary guarantees required by §4 (*Check compiled objects, aliases and forbidden fallbacks*) and §8 (*Refuse: imported alias, compiled matcher*). Also note `functions` only scans top-level `ast.FunctionDef`, so methods added to classes inside `[_trial_id, check_prove]` would not be audited.

#### F4 — `_trial_decisions` splits on Unicode line separators inside table rows (standing check)
- **Location**: `skills/phase/process-phase/scripts/phase_tool.py` (lines 3095–3102; mirrored in `plugins/dvtm/...` and `plugins/dvtp/...`)
- **Evidence**:
  ```python
  def _trial_decisions(text):
      decisions = set()
      for line in text.splitlines():
          if line.startswith("|"):
              cell, separator, _ = line[1:].partition("|")
              if separator and _trial_decision(cell.strip()):
                  decisions.add(cell.strip())
      return decisions
  ```
- **Minimal reproducible case**:
  - Input: `text = "| DEC-007 | reason\u2028| DEC-008 |"` (single physical line containing Unicode Line Separator U+2028—or `\x0b`, `\x0c`, `\x85`, `\u2029`—inside a non-first cell).
  - **Observed**: `text.splitlines()` splits on `\u2028` and returns `{"DEC-007", "DEC-008"}`, fabricating a decision row from inside another row's prose cell.
  - **Expected**: `{"DEC-007"}` (consistent with physical `\n`/`\r\n` lines and prior `re.MULTILINE` `^` anchoring).
  - (Style note: `cell.strip()` also strips Unicode whitespace such as U+00A0 NBSP around `DEC-007`; `cell.strip(" \t")` would restrict cell padding to ASCII horizontal whitespace.)
- **Impact**: Violates the §6 literal first-column row production on legal Unicode text inside `DECISIONS.md` cells. Splitting only on `\n` (with trailing `\r` stripped) avoids false row extraction.

#### F5 — `_replay_deletions` raises `KeyError` instead of `ValueError` when `"events"` is absent and a step is a malformed `"remove-event-*"` string
- **Location**: `skills/phase/process-phase/scripts/phase_tool.py` (lines 3940–3946; mirrored in `plugins/dvtm/...` and `plugins/dvtp/...`)
- **Evidence**:
  ```python
  _execution_require(isinstance(step, str) and step.startswith("remove-event-"))
  digits = step.removeprefix("remove-event-")
  events = result["events"]
  _execution_require(isinstance(events, list) and len(digits) <= len(str(len(events)))
                     and digits.isascii() and digits.isdigit()
                     and (digits == "0" or not digits.startswith("0")))
  ```
- **Minimal reproducible case**:
  - Input: `_replay_deletions({}, ["remove-event-00"])` (or `["remove-event-"]`, `["remove-event-１"]`).
  - **Observed**: `step.startswith("remove-event-")` succeeds and `result["events"]` raises `KeyError: 'events'`.
  - **Expected**: Raises `ValueError` via `_execution_require` (previously `re.fullmatch(...)` returned `None`, short-circuiting before `result["events"]`).
- **Impact**: Minor exception-type regression on malformed inputs lacking `"events"`. Using `events = result.get("events")` ensures `_execution_require(isinstance(events, list) ...)` consistently raises `ValueError` whether `"events"` is missing or non-list.

---

### What Was Verified
- **Scalar validators & standing-check inputs tested by code inspection**:
  - `_prove_hex(value, sizes)` and `_pin_digest(value)` (`phase_tool.py` lines 3072–3077): checked `None`, `123`, `b"a"*64`, lengths `0/39/40/41/63/64/65`, uppercase `"F"*64`, Unicode `"０"*64` / `"ａ"*64`, trailing newline `"a"*63 + "\n"`. Correctly accepts only exact ASCII lowercase hex of requested lengths and returns `bool`. Used consistently across `read_trials`, `_obligations`, `_challenge_inheritance`, and `_challenge_manifest`.
  - `_prior_phase(previous, current)` (`phase_tool.py` lines 3080–3087): checked `"03"`, `"03.1"`, `"3"`, `"03.01"`, `"03."`, `".03"`, `"04"`, `"03.1.2.3.4"`, `" 03"`, `'"03"'`, `"０３"`, `None`, `"9"*5000`. Correctly rejects all non-canonical, non-ASCII, non-string, oversized, and non-earlier values.
  - `_trial_decision(value)` (`phase_tool.py` lines 3090–3092): checked `"DEC-007"`, `"DEC-07"`, `"DEC-0007"`, `"DEC-００７"`, `"dec-007"`, `"DEC-00a"`, `None`. Exact 7-char ASCII production.
  - `_trial_decisions(text)` (`phase_tool.py` lines 3095–3102): checked `"| DEC-007 |"`, `"|DEC-007|"`, `"| DEC-007"` (missing closing pipe), `"| DEC-007 \\|"`, `"  | DEC-007 |"`, `"| DEC-07 |"`, `"| DEC-００７ |"`, `"| `DEC-007` |"`, and `"\u2028"` line-separator injection (see **F4**).
  - `is_trial_branch(name, nn)` (`phase_tool.py` lines 3310–3315): checked `"trial/04/007"`, `"trial/04/７７７"`, `"trial/04/007/"`, `"trial/4/007"`, `"trial/04/07"`, `"trial/04/0007"`, `"trial/04/007\n"`, `None`. Exact 3-segment ASCII production.
  - `_replay_deletions(value, steps)` (`phase_tool.py` lines 3937–3949): checked `"remove-note"`, `"remove-event-0"`, `"remove-event-1"`, `"remove-event-2"`, `"remove-event-00"`, `"remove-event-01"`, `"remove-event--1"`, `"remove-event-１"`, `"remove-event-"`, `"remove-event-" + "9"*5000`, `None`, `1`, sequential index re-bounding against current `len(events)`, and missing `"events"` key (see **F5**).
  - `oracle.identifier(raw)` (`examples/prove-lending/experiment.py` lines 61–67): checked `0`, `12`, `True`/`False` (rejected by `type(raw) is int`), `"0"`, `"12"`, `"00"`, `"01"`, `"+1"`, `"-1"`, `"１"`, `""`, `" 1"`, `None`. Preserves integer policy and exact ASCII non-negative decimal text without leading zeros.
  - `norm_phase(value)` (`phase_tool.py` lines 290–297): checked `"03"`, `"3"`, `"03.1"`, `"1.2.3.4"`, `"1.2.3.4.5"`, `""`, `"03."`, `"０４"`, `"٣.١"`, `"9"*5000` (see **F1**).
- **Parity probes & mutation controls**:
  - `devtools/plugin_parity.py` (lines 1952–1955): checks exact `"0/1 detected"` for `inadequate_measurement` and `"1/1 detected"` otherwise via comma-delimited token membership `expected in m.split(", ")`, preventing substring false positives (e.g., `"10/1 detected"`).
  - `devtools/plugin_parity.py` (lines 1984–1993): exercises all three inheritance cases (`checkout=covered`, `checkout=changed`, `invalid evidence`) under both `required` and `advisory` modes, asserting exit code and presence in `issues` vs `notes`.
  - `tests/test_plugin_parity.py` (lines 1592–1606): adds `test_parity_prove_numeric_and_advisory` running both mutations separately on both providers (`SIDES`) with exact diagnostics (`"wrong score"`, `"inheritance: missing"`).
- **Audit `external` boundary list**:
  - `external = {"rel", "issue", "git", "trial_checker", "_premise_notes", "premise_issues", "judge_phase_facts"}` aligns with §4/§7 exclusions (utilities, subprocess adapters, premise checking).
- **Version, runner pins, docs, and component index**:
  - `devtools/PLUGIN_VERSION` and both `plugins/dvtm` and `plugins/dvtp` `plugin.json` versions bumped from `0.2.41` to `0.2.42`.
  - `devtools/plugin_parity.py` SHA-256 (`7d616e7f...`) is synchronized between `devtools/ci_local.sh` and `devtools/release_plugins.py`.
  - `tests/fixtures/plugin-parity/cells.json` SHA-256 (`e3fee799...`) is synchronized across `devtools/ci_local.sh`, `devtools/release_plugins.py`, and `devtools/plugin_parity.py` (`CASE_SHA256`).
  - `phase_tool.sha256` updated identically in both `dvtm` and `dvtp` commit-checks references (`6d79c414...`), and `cells.json` pins updated for `trials.md` in both `process-phase` and `process-roadmap-phase`.
  - `docs/phase.html`, `skills/phase/process-phase/references/trials.md`, `.devtools/components/COMPONENTS.md`, `.devtools/components/modules/_root.md`, `.devtools/components/modules/skills.md`, and `.devtools/reach-evidence.json` are updated consistently with the changes.

---

### What Could Not Be Checked
- **Live execution & §12 verification commands**: no shell or Python runtime was available; pytest suites, `build_plugins.py --check`, `components_index.py --check --strict`, `ci_local.sh parity`, and negative controls on the prior revision could not be executed.
- **Full file contents & SHA-256 verification**: only diffs were supplied (and `diff.patch` was truncated), so SHA-256 pins (`plugin_parity.py`, `cells.json`, `phase_tool.sha256`, `trials.md`), generated plugin mirrors beyond the truncation point (including `.claude-plugin/marketplace.json` and `plugins/dvtp/skills/process-roadmap-phase/...`), and `.devtools/reach-evidence.json` hash keys could not be independently recomputed or checked for drift.
- **Context outside diff hunks**:
  - Full body of `examples/prove-lending/experiment.py` (to confirm no remaining references to `re` after removing `import re`).
  - Prior definition of `PHASE_ID`, full body of `require_dec` (to confirm exact parity of `_require_trial_decision` error codes/exit codes), callers of `_replay_deletions`, the runtime `profile` guard in `test_prove_parser_contract`, and the bodies of the 7 functions listed in `external` (`rel`, `issue`, `git`, `trial_checker`, `_premise_notes`, `premise_issues`, `judge_phase_facts`).
  - Whether all Prove-owned functions in `phase_tool.py` fall within `[functions["_trial_id"].lineno, functions["check_prove"].lineno]` and whether any existing function in that range calls an external or non-audited helper through a nested scope.

VERDICT: CHANGES_REQUESTED
