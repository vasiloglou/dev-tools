Receipt confirmed: `End of phase 3 evidence. Coverage marker GND3-244-19-56.`

### Findings

#### F1 — High — Plausible false refusals on non-regex imported calls and locally shadowed imports
- **Path & changed lines:** `skills/phase/process-phase/scripts/phase_tool.py:8716-8726`, `8729-8752`, `8808-8823`
- **Reproduction (outside fixtures):**
  1. Non-regex standard-library import using a method name in `methods` (`split`, `sub`, etc.):
     ```python
     import shlex

     def read_tokens(body):
         out = []
         for line in body.splitlines():
             out.append(shlex.split(line))
         return out

     def consume(body):
         return read_tokens(body)
     ```
     (`from os import path` with `path.split(p)` or `import operator` with `operator.sub(a, b)` reproduces the same refusal.) Because `_reader_imports` puts every imported name into `imports`, `_reader_regex` matches `expr.attr in methods and expr.value.id in imports` and refuses `shlex.split(line)` as `regex call in structured reader`.
  2. Local variable shadowing an import used elsewhere in the same module (e.g., a flat-token helper using `from re import match`):
     ```python
     from re import match

     def read_rows(body):
         out = []
         for line in body.split("\n"):
             match = line.strip()
             if match:
                 out.append(match.split(":"))
         return out

     def consume(body):
         return read_rows(body)
     ```
     `calls()` passes inherited module `self.imports` straight into `_reader_imports(nodes, self.imports)` without subtracting local bindings (`local`), so `match.strip()` and `match.split(":")` are both classified as regex calls.
- **Consequence:** Legitimate regex-free readers that use common stdlib imports (`shlex.split`, `os.path.split`, `operator.sub`) or bind ordinary local names (`match`, `split`, `path`) in a module that also imports those names for unrelated/flat-token code are falsely refused. The heuristic in `_reader_regex` is tuned to the fixture `from patterns import headings as compiled; compiled.findall(part)` rather than distinguishing regex APIs from unrelated imports.
- **General remedy:** Subtract local non-import/non-regex bindings (parameters and store targets not bound to regex expressions) from inherited module `engines` and `imports` inside `calls()`. Avoid classifying generic method names (`split`, `sub`, `match`, `search`) on arbitrary imported modules/objects as regex calls; narrow imported-object detection (e.g., exclude non-regex stdlib modules or report unresolvable external objects separately rather than labeling `shlex.split` / `operator.sub` a regex call).

#### F2 — High — Consumer can bypass calling the reader in its body via annotation (non-body AST walk)
- **Path & changed lines:** `skills/phase/process-phase/scripts/phase_tool.py:8808-8823`, `8838-8855`
- **Reproduction (outside fixtures):**
  ```python
  from __future__ import annotations

  def parse_records(body):
      return body.splitlines()

  def check_records(body: parse_records(body)):
      size = len(body)
  ```
  (Or `def check_records(body) -> parse_records(body): size = len(body)`.) `ast.parse` and `compile` succeed cleanly, and at runtime `check_records("a\nb")` never invokes `parse_records`. However, `calls()` walks `ast.walk(fn)` (which includes signature annotations and defaults), so `owner_call` finds `parse_records(body)` in `owners`. Because `owner` is not in any statement of `fn.body`, the `for stmt in fn.body:` loop finishes without breaking, `parents` is built from the last body statement (excluding `owner`), `while parent := parents.get(child):` runs zero iterations, and `reader-audit` exits `0` (`ok: true`).
- **Consequence:** Violates Spec §6 items 2–3 ("Require the consumer to call the reader once directly"; "unsupported inputs must not produce a clean result") by accepting a consumer that never calls the reader at runtime.
- **General remedy:** Restrict call extraction in `calls()` (or `owner_call()`) to statements in `fn.body` rather than the entire `FunctionDef` header, and track `owner_stmt = None` in `owner_call()`, refusing if `owner` is not contained in a statement of `fn.body`.

#### F3 — High — Example-specific first-parameter body assumption and incomplete alias/forwarding tracking miss direct second parses
- **Path & changed lines:** `skills/phase/process-phase/scripts/phase_tool.py:8755-8763`, `8856-8863`, `8869-8880`
- **Reproduction (outside fixtures):**
  1. **Example-specific parameter-0 assumption** (matches `check_sections(body, scope)` and every fixture, undocumented in CLI/spec/guides):
     ```python
     def parse_sections(scope, body):
         return body.splitlines()

     def verify_record(scope, body):
         sections = parse_sections(scope, body)
         extra = body.splitlines()
         return sections, extra
     ```
     Lines 8856–8860 always pick `parameters[0]` / `owner.args[0]`, so `bodies` tracks `scope` instead of `body`. `body.splitlines()` exits `0`, while an unrelated `scope.split("-")` would be falsely refused.
  2. **Backward alias in consumer:**
     ```python
     def parse_sections(body):
         return body.splitlines()

     def verify_record(raw_body):
         body = raw_body
         sections = parse_sections(body)
         extra = raw_body.splitlines()
         return sections, extra
     ```
     `_reader_body_names` only follows `source -> target` from `body`, never `target -> source`, so `raw_body` is excluded from `bodies` and `raw_body.splitlines()` (or `re.findall("^#", raw_body, re.M)`) exits `0`.
  3. **Expression-wrapped forwarding or derived alias:**
     ```python
     def parse_sections(body):
         return body.splitlines()

     def second_pass(text):
         return text.splitlines()

     def verify_record(body):
         sections = parse_sections(body)
         return sections, second_pass(body.strip())
     ```
     (Or `cleaned = body.strip(); cleaned.splitlines()`.) Line 8874 checks `isinstance(arg, ast.Name)` only, so `second_pass(body.strip())` (or `second_pass(body + "\n")`) has `forwards_body == False` and exits `0`.
- **Consequence:** Direct double-parsing of the reader body in the selected consumer passes `reader-audit` cleanly, and readers whose body argument is not parameter 0 silently audit the wrong argument.
- **General remedy:** Avoid silently assuming parameter 0 is the body (either accept an optional/explicit body parameter name or refuse/audit all `Name` arguments passed to multi-parameter readers when the body parameter is not designated). Compute the undirected equivalence class for `Name = Name` aliases in `_reader_body_names`, propagate simple string-preserving assignments (e.g., `strip`/`replace`/slicing on a tracked name), and inspect subexpressions of call arguments for `forwards_body` while keeping safe scalar wrappers (`len`, `bool`) exempt.

#### F4 — Medium — Module-level compiled regexes bound via tuple unpacking or containers bypass `_reader_imports`
- **Path & changed lines:** `skills/phase/process-phase/scripts/phase_tool.py:8730-8752`
- **Reproduction (outside fixtures):**
  ```python
  import re

  HEADING, FENCE = re.compile(r"(?m)^# (.+)$"), re.compile(r"(?m)^```")

  def parse_headings(text):
      return HEADING.findall(text)

  def consume(text):
      return parse_headings(text)
  ```
  Line 8742 filters assignment targets with `isinstance(target, ast.Name)`, so `ast.Tuple` targets are skipped. `HEADING` is never added to `engines` or `imports`, and `HEADING.findall(text)` exits `0` (`ok: true`). Module-level container literals (e.g., `PATTERNS = {"h": re.compile(r"(?m)^#")}; PATTERNS["h"].findall(text)`) and `ast.NamedExpr` bindings similarly bypass detection.
- **Consequence:** Static same-module compiled multiline patterns (explicitly in scope per Spec §6 item 3) evade the reader audit when written with standard Python unpacking or container bindings.
- **General remedy:** Unpack `ast.Tuple`/`ast.List` targets elementwise against matching RHS sequences (and conservatively taint all unpacked targets if the RHS cannot be unpacked elementwise but references `engines`), include `ast.NamedExpr`, and taint container/subscript expressions constructed from regex bindings (or refuse unsupported module-level assignments referencing `engines`).

#### F5 — Low — Flow-insensitive consumer check falsely refuses header/body splitting when reusing the body variable name and refuses `isinstance(body, str)`
- **Path & changed lines:** `skills/phase/process-phase/scripts/phase_tool.py:8869-8880`
- **Reproduction (outside fixtures):**
  ```python
  def parse_sections(body):
      return body.splitlines()

  def read_record(raw):
      body = raw.decode()
      header, _, body = body.partition("\n---\n")
      return header, parse_sections(body)
  ```
  Because `inspect_consumer` checks all calls in `fn` flow-insensitively against `bodies = {"body"}`, the pre-reader header split `body.partition("\n---\n")` triggers `divides_body` and is refused as `possible second parse of the reader body`. Likewise, a guard such as `assert isinstance(body, str)` is refused because line 8879 exempts only `{"len", "bool"}`.
- **Consequence:** Idiomatic header/body separation reusing a variable name or basic type checking triggers false refusals, conflicting with Spec §6 item 3 ("Do not mistake header handling or unrelated code for a second parse").
- **General remedy:** Track assignment order/versions (or exempt a dividing call whose assignment rebinds the body variable prior to `owner`), and allow safe non-parsing builtin predicates like `isinstance` alongside `len` and `bool`.

---

### What Was Verified (Static Inspection of Supplied Packet)

- **Section & fence semantics and first refusal (`skills/phase/process-phase/scripts/milestone_state.py:534-575`):**
  - `_record_lines` splits strictly on `"\n"` (so `\u2028` does not split physical lines), requires 0–3 leading spaces and `>= 3` backticks or tildes to open a fence, requires the same fence character of at least the opening width with 0–3 leading spaces and only optional trailing spaces to close, omits fence markers and whitespace-only captured lines, prefixes nonblank captured lines with 4 spaces, and raises `BAD_RECORD` (`unterminated output fence`) before section checks.
  - `check_sections` removes all `re` usage, terminates any active section on a column-0 `#`, matches canonical titles either exactly or followed by a literal space, trims section content at edges, preserves canonical heading check order for first refusal (`# Claim`, `## Gate output (verbatim)`, `## Boundary`, `## Open questions`, and `## Refactoring review` when `scope != "plan"`), and allows only `## Open questions` to be empty.
  - Documentation in `skills/milestone/process-phase/references/milestone-record-format.md` matches the implemented grammar.
- **Read-only parsing & path checks (`skills/phase/process-phase/scripts/phase_tool.py:8883-8902`):**
  - `cmd_reader_audit` parses raw bytes with `ast.parse` and validates scope syntax via `compile(..., "exec")` without importing or executing target code, rejects non-`.py`, anchored, escaping, symlinked, or non-regular paths, rejects identical or non-identifier function names, rejects wildcard imports and nested scopes, and traverses reachable same-module helper calls with cycle avoidance (`inspected` check).
- **Probe independence, Prove & flat tokens, packaging & pins:**
  - `devtools/plugin_parity.py` probes both installed workflow entries (`process-phase` and `process-roadmap-phase`) with paired positive/negative controls (`check_sections` fenced vs exposed `# Claim`, and `reader-audit` on independent `outline.py` / `headings` / `index_report`), distinct from unit-test fixtures.
  - Prove's stricter no-regex audit and existing `test_prove_parser_contract*` tests are untouched; `tests/test_phase_trials.py:2553-2565` verifies a whole-token regex on a separate identifier in a consumer while refusing it on the body.
  - SHA-256 pins for `devtools/plugin_parity.py` and `tests/fixtures/plugin-parity/cells.json` agree across `devtools/ci_local.sh`, `devtools/release_plugins.py`, and `devtools/plugin_parity.py`. All 36 hashes in `generated.sha256` match the updated guide digests in `cells.json` and show identical `milestone_state.py` and `phase_tool.py` across all four delivered script paths (`dvtm`/`dvtp` × `process-phase`/`process-roadmap-phase`). `devtools/PLUGIN_VERSION` is bumped to `0.2.48`.

### Supported Claims vs. Unmet Claims

- **Claim 1 (Section reader & historical outcomes):** **Supported** by static inspection of `milestone_state.py` and `test_gnd_first_reader_sections`/`test_gnd_first_reader_history` (modulo runtime execution limits below).
- **Claim 2 (Read-only audit within stated static limits):** **Not fully supported** due to F1–F5 (plausible false refusals on non-regex imports/shadowed names and direct static-scope bypasses of reader invocation, double parsing, and module-level compiled regexes).
- **Claim 3 (Workflow/package parity, flat tokens, Prove contract, independent controls):** **Supported** by the diff and pin consistency (with F1's caveat when flat-token imports like `from re import match` are locally shadowed inside a reader in the same module).

### Limits (What Could Not Be Checked)

- No commands, tests, or parity runs were executed; test outcomes, the 244-record historical manifest comparison, and parity exit statuses in `results.md` are accepted only as reported evidence, not independently executed.
- Unmodified surrounding code outside the diff was not included in the packet, including `_exposure_bindings`, `dedup_path`, `dedup_digest`, `pl.root` resolution behavior, `phase_tool.py`'s `--format md` renderer for `reader-audit`, `record_fields`, and the question-sweep caller of `check_sections`.
- Actual file contents of the 36 generated plugin artifacts, `history.json`, and existing Prove audit code were excluded under compact transport and verified only via the supplied diff and SHA-256 listings.

VERDICT: CHANGES_REQUESTED
