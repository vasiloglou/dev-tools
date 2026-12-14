### Findings

#### F1 — `traceability(..., strict=True)` cell validator (`node` regex) accepts malformed single-backtick cells and silently drops/corrupts tokens via dual-matcher extraction

- **Files & lines:**
  - `skills/phase/process-phase/scripts/phase_tool.py` lines 1854–1863
  - Identical copies in:
    - `plugins/dvtm/skills/process-phase/scripts/phase_tool.py` lines 1854–1863
    - `plugins/dvtm/skills/process-roadmap-phase/scripts/phase_tool.py` lines 1854–1863
    - `plugins/dvtp/skills/process-phase/scripts/phase_tool.py` lines 1854–1863
    - `plugins/dvtp/skills/process-roadmap-phase/scripts/phase_tool.py` lines 1854–1863
- **Cause:**
  `traceability(..., strict=True)` validates `cells[2]` with:
  ```python
  node = r"`[^`:]+\.py(?:::\w+)+(?:\[[^`]*\])?`"
  separator = r"(?:\s*[,;]\s*|\s*<br\s*/?>\s*|\s+)"
  ...
  if (len(cells) != 5 or cells[-1] not in ("guard", "contract")
          or not re.fullmatch(rf"{node}(?:{separator}{node})*", cells[2])):
      return folder, None
  rows.append((number + text[:table.start(1)].count("\n"), TEST_ID.findall(cells[2]), cells[-1] == "guard"))
  ```
  There are two concrete grammar leaks in `node`, compounded by validating with `node` while extracting with a separate matcher (`TEST_ID.findall(cells[2])`) after removing the `or not TEST_ID.findall(cells[2])` check:
  1. **`[^`:]+` permits spaces, commas, and arbitrary prefix text (including another filename) before `.py::`:**
     - **Counterexample 1a:** Set a contract row's `Test` cell (`cells[2]`) to `` `broken, test_scan.py::test_skips_hidden` `` or `` `other.py, test_scan.py::test_skips_hidden` ``.
     - **What the code returns:** `re.fullmatch(rf"{node}(?:{separator}{node})*", cells[2])` **matches** (`[^`:]+` consumes `broken, test_scan` / `other.py, test_scan`, `\.py` matches `.py`, `(?:::\w+)+` matches `::test_skips_hidden`). `traceability(..., strict=True)` does not return `(folder, None)`. `TEST_ID.findall(cells[2])` extracts only `["test_scan.py::test_skips_hidden"]` (as evidenced by the test suite where `TEST_ID` matches bare node IDs inside comma-separated cells without consuming `, `), so `locked_contracts` validates `test_scan.py` against `files` and **freezes the contract while silently discarding `broken, ` / `other.py, `**.
     - **What it should return:** `traceability(..., strict=True)` should return `(folder, None)`, causing `locked_contracts` / `prototype_inputs` / `dedup_init` / `gate_problems` to reject the malformed cell (consistent with `` `test_scan.py::test_skips_hidden`, `broken` ``).
  2. **`(?:\[[^`]*\])?` permits `]` inside `[...]`, matching multiple nodes or trailing malformed tokens inside one backtick span:**
     - **Counterexample 1b:** Set a contract row's `Test` cell (`cells[2]`) to `` `test_scan.py::test_lists_files[a], broken[b]` `` or `` `test_scan.py::test_lists_files[a], test_scan.py::test_skips_hidden[b]` ``.
     - **What the code returns:** `re.fullmatch(rf"{node}(?:{separator}{node})*", cells[2])` **matches as a single `node`** (`[^`]*` consumes `a], broken[b` or `a], test_scan.py::test_skips_hidden[b`, and `\]` matches the final `]`). `traceability(..., strict=True)` does not return `(folder, None)`. Regardless of how `TEST_ID` handles brackets:
       - if `TEST_ID` stops at the first `]` (or omits brackets), it silently discards `, broken[b]` (or extracts two IDs from a single backtick span contrary to the single-quoted-node rule);
       - if `TEST_ID` matches greedily to the final `]`, `locked_contracts` only checks `name.partition("::")[0] in files` (`test_scan.py`), so it **freezes a corrupted, non-existent test ID** (`.../test_scan.py::test_lists_files[a], broken[b]`)—and on `` `test_scan.py::test_lists_files[a], other.py::test_x[b]` `` would even bypass the locked-file check for `other.py`;
       - if `TEST_ID` returns `[]` on that row while another row is valid, the removed `or not TEST_ID.findall(cells[2])` check allows `(lineno, [], False)` to be appended and the row's contract to be silently dropped.
     - **What it should return:** `traceability(..., strict=True)` should return `(folder, None)` and block freezing/registration.
- **Standing check note:** This is also a dual-matcher mismatch: `node` validates `cells[2]` with one regex while `TEST_ID.findall(cells[2])` extracts from `cells[2]` with another. Restricting `node`'s path segment to legal path characters (excluding whitespace/commas/etc.) and forbidding `]` inside `[...]` (`\[[^`\]]*\]`), and extracting directly from the validated backtick spans (or asserting exact 1-to-1 equality with `TEST_ID.findall(cells[2])` and non-emptiness), eliminates both leaks.

---

### What I Verified

1. **`roadmap_mvp` scalar and duplicate handling (`phase_tool.py` lines 799–822):**
   - Verified `versions` matcher `r"""^\s*["']?mvp_version(?=[:\s"']|$)"""` and `field` matcher `r"""mvp_version\s*:\s*("[^"]*"|'[^']*'|[^\s#'"]+)(?:\s+#.*)?"""` paired with `scalar(field[1]) == "1"`.
   - Inputs tested by hand against both matchers:
     - **Accepted:** `mvp_version: 1`, `mvp_version: "1"`, `mvp_version: '1'`, `mvp_version :  '1'  # phase`, `mvp_version:1`, `mvp_version:   1  `, `mvp_version:\t"1"\t# note`, `mvp_version: "1" #`, `mvp_version: "1"  # comment with "quotes"`.
     - **Rejected (fail closed):** `mvp_version: "1`, `mvp_version: 1'`, `mvp_version: ""`, `mvp_version: " 1 "`, `mvp_version: "1" trailing`, `mvp_version: "1 # note"`, `mvp_version: 1#note`, `mvp_version: "1"#note`, `mvp_version: # comment`, `  mvp_version: 1`, `"mvp_version": 1`, `mvp_version: 1\nmvp_version: 1`, `mvp_version: 1\nmvp_version : '1'`, `mvp_version: 1\n"mvp_version": 0`, `mvp_version: 1\n  mvp_version: 2`, `mvp_version: 1\nmvp_version`.
     - **Non-matching unrelated lines:** `# mvp_version: 1`, `mvp_version_extra: 1`, `note: mvp_version: 1`.
   - Verified legacy fallback still requires `receipt is None and not versions and nn not in initialized` and checks git history for removed `mvp.json`, so malformed/quoted `mvp_version` lines cannot silently fall back to legacy.
   - Style/edge note (not a finding for flat frontmatter): an indented continuation line in a multiline scalar beginning with `mvp_version ` would match `versions` and fail closed; flat frontmatter does not use multiline values.

2. **`traceability` section/table structure matchers (`phase_tool.py` lines 1843–1865):**
   - Verified `re.findall(r"^## Traceability[ \t]*$", text, re.M)` rejects duplicate `## Traceability` headings.
   - Verified detached-row boundary math `header <= number <= header + len(tables[0])` against `markdown_tables` (in `r2-context.md`): because `markdown_tables` collects contiguous `|`-prefixed lines and drops exactly one separator row (`table[:1] + table[2:]`), `header + len(tables[0])` equals the exact last line number of the table, so rows detached before or after a blank line (whether starting with `|` or containing `.py::`) are caught and return `(folder, None)`.
   - Verified `node` and `separator` matchers against:
     - Valid single and multi-ID cells (`test_scan.py::test_a`, `tests/acceptance/p01_scan/test_scan.py::TestCls::test_a[x-1]`, `,`, `;`, `<br>`, `<br/>`, `<br />`, whitespace separators).
     - Invalid cells that are correctly rejected: empty cell, unquoted ID, `` `broken` ``, `` `test_scan.py::` ``, `` `test_scan.py::test_a, test_scan.py::test_b` ``.
     - Invalid cells that escape validation: `` `broken, test_scan.py::test_skips_hidden` ``, `` `other.py, test_scan.py::test_skips_hidden` ``, `` `test_scan.py::test_lists_files[a], broken[b]` ``, `` `test_scan.py::test_lists_files[a], test_scan.py::test_skips_hidden[b]` `` (reported as **F1**).
   - Style note: `separator` matches `<br>` case-sensitively (rejects `<BR>`).

3. **`locked_contracts`, `prototype_inputs`, `dedup_init`, `check_prototype` (`phase_tool.py` lines 1274–1308, 1876–1934):**
   - Verified `locked_contracts` rejects `None`/empty `rows`, guard-only tables (`retained == []`), contract files absent from `files` (`TESTLOCK.json["files"]`), and—when `approved` is supplied—non-list or empty `approved["contracts"]` as well as any deleted approved contract (`set(frozen) <= set(retained)`).
   - Verified `dedup_init` validates `prototype_inputs(pl, nn)` before publishing `NN-DEDUP-CONTRACT.json`, and validates `prototype_inputs(pl, nn, contract)` before publishing a gap-plan base record during `gaps_found`.

4. **Plugin parity, SHA-256 pins, and metadata:**
   - Verified all five `phase_tool.py` copies in `diff.patch` carry identical git blob transitions (`68420160..16fececc`).
   - Verified both `plugins/dvtm/skills/commit-checks/references/phase_tool.sha256` and `plugins/dvtp/skills/commit-checks/references/phase_tool.sha256` equal `d5bbd9e6010827e45f1f79173cccd5110aba51db27bf15eb1691d6c82b185fb0`, matching the packet's SHA-256 for `skills/phase/process-phase/scripts/phase_tool.py`.
   - Verified `.devtools/components/modules/skills.md` line offsets match the hunk line deltas in `phase_tool.py`.

---

### What I Could Not Check (Coverage Limits)

1. **Truncated `skills/phase/process-phase/scripts/phase_tool.py` (truncated after ~line 1425, 2,331,142 bytes omitted):**
   - **`TEST_ID` definition and `traceability` lines 1836–1842:** Not present in the packet or `r2-context.md`. Could not verify the exact regex of `TEST_ID` (for example, whether `TEST_ID` correctly preserves parameterized test IDs containing spaces/commas inside `[...]`, or whether `table` regex terminates at `^## ` vs `^#{1,2} ` vs `^#`).
   - **`gate_problems` lines 4293–4366 and 4380–4395:** Not present in the packet. The repair adds an early `return problems` when `current and target == "tests_approved"` (line 4379); I could not inspect lines 4380–4395 to confirm that no other post-`before_gate` checks for `tests_approved` (beyond `missing_artifacts` and `check_testlock`) were bypassed by the early return.
   - **`check_prototype` lines 1933–1942:** Not present in the packet. `retained` changed from a `set` to a `list` (`locked_contracts` returns `sorted(...)`); I could not inspect the remaining lines of `check_prototype` to confirm `retained` is not used with set-only operators (`&`, `-`, `<=`, etc.), though membership checks (`in`) remain compatible.
   - **`cmd_advance` / `advance_locked` and `check_plans`:** Not present in the packet; relied on `tests/test_tools.py` and `r2-context.md` for their call flow into `gate_problems` and `dedup_init`.
2. **No code execution:** This review is read-only over the supplied packet without running Python/pytest; all matcher behavior and counterexamples were verified analytically against Python 3.11 `re` semantics.

VERDICT: CHANGES_REQUESTED
