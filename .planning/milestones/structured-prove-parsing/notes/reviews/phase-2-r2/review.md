### End Marker Verification
- Verified `END OF FOCUSED MATERIAL` is present at the end of the supplied focused material.
- Note: `.planning/milestones/structured-prove-parsing/notes/reviews/phase-2-r2/diff.patch` in `files` is truncated (`<truncated 8362725 bytes>`) inside `.devtools/reach-evidence.json`.

---

### Findings

#### F1 — `_prove_lines` fails to close fenced code blocks on CRLF (`\r\n`) input
- **Location**: `skills/phase/process-phase/scripts/phase_tool.py` (`_prove_lines`, lines 3630 and 3638)
- **Evidence**:
  ```python
  for number, raw in enumerate(text.split("\n"), 1):
      ...
      if fence:
          marker, width, _ = fence
          tail = line.lstrip(marker)
          if indent <= 3 and len(line) - len(tail) >= width and not tail.strip(" \t"):
              fence = None
          continue
  ```
  `text.split("\n")` leaves a trailing `"\r"` on every line of a CRLF string. On a fence opener (`"```md\r"`), `"`" not in tail` is `True`, so the fence opens. On the closing fence (`"```\r"`), `tail` is `"\r"`, so `tail.strip(" \t")` returns `"\r"` (truthy) and `not tail.strip(" \t")` is `False` — the fence never closes.
- **Minimal reproducible case**:
  ```python
  text = "```md\r\n### Method record\r\n```\r\n\r\n### Method record\r\n| Goal |\r\n| --- |\r\n| G1 |\r\n"
  doc = _prove_blocks(text, _prove_settings("", role="proof"))
  ```
  - **Actual**: Line 3 does not close the fence; the visible `### Method record` at line 5 is swallowed; `doc.methods == []` and `doc.errors == [(1, "unclosed code fence or comment")]`.
  - **Expected**: Line 3 closes the fence; `doc.errors == []`; `doc.methods` contains the visible table at line 5.
- **Impact**: Violates §6 ("Scan LF or CRLF lines from the first body line"). `test_visible_methods` only passes on CRLF files if `_prove_document` normalizes line endings via universal-newlines `read_text()`; any direct caller of `_prove_blocks`/`_prove_lines` with CRLF text (or any byte-preserving UTF-8 decode) fails on every fenced block. Fix: strip trailing `"\r"` from `raw` (`raw = raw.removesuffix("\r")`).

#### F2 — Nested `Goals and targets` subsection overwrites `depth`, silently dropping subsequent sibling subsections under `claim_controls: required`
- **Location**: `skills/phase/process-phase/scripts/phase_tool.py` (`_prove_blocks`, lines 3672–3682)
- **Evidence**:
  ```python
  if level <= depth or (settings.role == "context" and not required):
      section = None
  ...
  if settings.role == "context":
      prefix, dot, rest = title.partition(".")
      if dot and prefix.isascii() and prefix.isdigit():
          title = rest.lstrip()
      if title == "Goals and targets" or title.startswith(("Goals and targets ", "Goals and targets\t")):
          section, depth = doc.goals, level
  ```
  When `required=True` and already inside `## Goals and targets` (`section is doc.goals`, `depth = 2`), a nested subsection whose heading also starts with `Goals and targets` (e.g. `### Goals and targets (core)`) satisfies `level <= depth` (`3 <= 2`) as `False`, then unconditionally overwrites `depth = 3`. At the next sibling `###` heading, `level <= depth` (`3 <= 3`) becomes `True` and resets `section = None`, prematurely closing the level-2 `## Goals and targets` section.
- **Minimal reproducible case** (`04-CONTEXT.md` with `claim_controls: required`):
  ```markdown
  ---
  trial_home: trials/04
  claim_controls: required
  ---
  ## Goals and targets
  ### Goals and targets (core)
  | Goal | Verdict |
  | --- | --- |
  | G1 | Go |

  ### Additional targets
  | Goal | Verdict |
  | --- | --- |
  | G2 | Go |
  ```
  With `prove.md` providing a method record and claim control for `G1` only (omitting `G2`):
  - **Actual**: `_prove_blocks(..., required=True)` overwrites `depth` from `2` to `3` on `### Goals and targets (core)` and drops `### Additional targets`. `G2` is absent from `doc.goals` and `selected`; `check --prove 04` fails to report `missing method record for G2` and can exit 0.
  - **Expected**: `## Goals and targets` remains bounded by `level <= 2` (its next peer or ancestor); both `G1` and `G2` are collected, and `check --prove 04` exits 1 citing `missing method record for G2`.
- **Impact**: Violates §6 ("Bound a section by its next peer or ancestor... Deeper goals remain inside their parent for required controls") and allows retained goals in sibling subsections to bypass required method-record and claim-control checks. Fix: only set `section, depth = doc.goals, level` when `section is None`.

#### F3 — Inline HTML comment stripping before heading detection allows non-heading text to synthesize ATX headings
- **Location**: `skills/phase/process-phase/scripts/phase_tool.py` (`_inline_row`, lines 3592–3624; `_prove_blocks`, lines 3669–3671)
- **Evidence**:
  `_inline_row` strips inline `<!-- ... -->` comments and concatenates surrounding slices directly into `visible`. `_prove_blocks` then parses `visible` for leading `#` characters and horizontal whitespace (`title = line.lstrip("#"); level = len(line) - len(title)`). Unlike table rows (`row = line.startswith("|") and not comment`), heading syntax is checked *after* comment removal rather than on the physical line prefix.
- **Minimal reproducible cases**:
  1. `#<!-- comment -->## Method record` (not a Markdown heading: `#` is followed by `<`, not whitespace)
  2. `###<!-- comment --> Method record` (not a Markdown heading: `###` is followed by `<`, not whitespace)
  - **Actual**: `_inline_row` returns `visible = "### Method record"` for both inputs, and `_prove_blocks` promotes both into controlled `### Method record` sections in `doc.methods`.
  - **Expected**: Neither line is a heading (`doc.methods == []`), because `#` / `###` is not followed by horizontal whitespace.
- **Impact**: Violates §6 ("Build an ordered section tree using one to six hash characters and horizontal whitespace"). Non-heading lines containing inline comments can be promoted into controlled `### Method record`, `### Claim controls`, or `## Goals and targets` sections, affecting selection or ambiguity.

---

### What Was Verified (Including Standing Check)

- **Standing check — matchers & parsers tested**:
  - `_tick_pairs(line)`: Checked equal/unequal backtick runs (`` ``a`b`` ``), multiple spans (`` `a` `b` ``), unmatched ticks (`` `a` | `b ``), escaped leading tick on multi-tick runs (`` \``a|b` ``, `` \```a|b`` ``), escaped single tick before span (`` \` | `a|b` ``), and backslash/unequal ticks inside spans (`` `a | \``b` ``).
  - `literal_cell(cell)`: Checked empty/degenerate spans (`"``"`), blank payloads (`"` `"`, `"`  `"`), single space-pair stripping (`"` a `"`, `"`  a  `"`, ``"`` ` ``"``), multiple spans (`"`a` `b`"`), literal hashes (`"`#hash`"`), and backslashes inside spans (`"`a\|b`"`).
  - `_inline_row(line, number, comment)`: Checked odd/even backslash escapes before `|`, `` ` ``, `<` (`\|`, `\\|`, `\\\|`, `\`a|b``, `\\`a|b``, `\<!--`, `\\<!--`), inline comments inside vs outside code spans (`| a <!-- | --> | b |`, ``| `a | <!-- ` --> | b |``), short empty comments (`<!-->`, `<!--->`), comment-prefixed heading/table lines (`<!-- x --> ### Method record`, `<!-- x --> | a | b |`), empty cells (`| a |  |`, `|  | a |`, `|`), optional closing pipe (`| a | b`), and inline comments breaking heading prefixes (**F3**).
  - `_prove_lines(text, body_line)`: Checked 0–4 space indentation, 4-column tab stops (`\t`, ` \t`, `   \t`), backtick/tilde fence openers (backtick forbidden in backtick info string, tilde allowed in tilde info string), closing fences with trailing spaces/tabs/NBSP (`\u00a0`), unclosed fences/comments reporting opening line, and CRLF closing fences (**F1**).
  - `_prove_blocks(text, settings, *, required=False)`: Checked levels 1–6, `### Method record` with suffix/tab, `####` subsection scoping, `### Claim controls` under `## 4. ` / `## 4.\t` vs `# Top` / `## 5. `, `## Goals and targets` with ASCII vs non-ASCII numeric prefixes, `required=False` vs `required=True` subsection handling, and nested `Goals and targets` headings (**F2**).
  - `_prove_table(rows, errors, label)`: Checked 1-row tables, empty header `|`, delimiter grammar (`-`, `---`, `:--`, `--:`, `:---:`, `:`, `::`, `::-`, `-::`, `""`, `--x`, `—`), repeated headers, and short/long rows.
  - `_method_selection`, `_selected_goals`, `_claim_bindings`, `_select_prove_evidence`, `_check_trial_evidence`, `check_prove`, `trial_facts`: Traced M1–M8 matrix paths, ambiguity withholding vs advisory notes vs unselected M6 behavior, legacy format 1 with/without explicit selectors, and draft proofs.
- **No-regex & single-parse contract**: Verified all new/modified Prove helpers in `phase_tool.py` (`_pin_digest`, `literal_cell`, `_tick_pairs`, `_inline_row`, `_prove_lines`, `_prove_blocks`, `_prove_table`, `_method_selection`, `_claim_bindings`, `_selected_goals`, `_select_prove_evidence`, `_check_trial_evidence`) use no regular expressions and no `markdown_tables`/`parse_frontmatter`/`split_frontmatter` fallbacks, and that `test_prove_parser_contract` audits their transitive call graph and observes single-parse counts per role.
- **Metadata & cross-file pin consistency**:
  - Verified `devtools/ci_local.sh`, `devtools/plugin_parity.py`, and `devtools/release_plugins.py` agree on the updated SHA-256 pins for `devtools/plugin_parity.py` (`03e7170a...`) and `tests/fixtures/plugin-parity/cells.json` (`7f5daae8...`).
  - Verified `tests/fixtures/plugin-parity/cells.json` updates both `process-phase` and `process-roadmap-phase` `trials.md` hashes identically (`18655d08...`).
  - Verified `docs/phase.html` and `skills/phase/process-phase/references/trials.md` document the visible-method grammar and ambiguity rules.
  - Spot-checked updated symbol names and line numbers in `.devtools/components/modules/skills.md` against the `phase_tool.py` diff hunks.

---

### What Could Not Be Checked
- **Execution of tests and verification commands**: No command/runtime environment was available; FOCUS, BUILD, INDEX, PARITY, MUTATIONS, and AUDIT could not be executed.
- **Omitted/unmodified context outside the supplied diff**:
  - `_prove_document` and lines 3346–3404 of `trial_facts` (not in diff), so exact file-reading newline behavior (relevant to F1) could not be directly inspected.
  - Lines 2138–2153 of `test_prove_parser_contract` (whether M10's duplicate-parse mutation injection already exists there).
  - The 40-case corpus files (`phase-2-corpus/inputs.json` and `answers.json`), generated plugin mirrors, phase templates, and `discuss`/`specify` references.
  - Full-file SHA-256 verification of `devtools/plugin_parity.py`, `tests/fixtures/plugin-parity/cells.json`, and `trials.md`, and the truncated portion of `.planning/milestones/structured-prove-parsing/notes/reviews/phase-2-r2/diff.patch`.

VERDICT: CHANGES_REQUESTED
