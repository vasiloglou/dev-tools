### Findings

F1. `skills/phase/process-phase/scripts/phase_tool.py` lines 2562–2571 (`_claim_markdown`): HTML comment stripping scans raw lines with `line.partition("<!--")` and `line.partition("-->")` without skipping Markdown inline code spans (and without handling `<!-->` or column-0 promotion after a stripped prefix).
- **Reproduction:** On an otherwise valid `claim_controls: required` phase (`prove_format: 2`, kept trial, valid `controls.json`/`inputs.json`/`expectations.json`, valid `### Claim controls` and `### Method record` tables), include an inline code span containing `<!--` before `### Claim controls` in `prove.md`—for example, a row in the §4 oracle table:
  ```markdown
  | C1 | Strip comment | `<!-- hidden` | empty | empty | trials/04/EXP-001-trial |
  ```
  or a prose note such as ``Uncomment the `<!--` block in PROVE.md.`` (the same failure occurs if a line contains a complete HTML5 comment `<!-->`).
- **Consequence:** `_claim_markdown` sets `comment = True` on the literal `` `<!--` `` inside the inline code span and blanks out every subsequent line until the next `-->` (for example, the template comment under `## 5. Smallest outcome contract`) or EOF. This erases `### Claim controls`, its binding table, and (when no later `-->` exists) `### Method record`, causing `check --prove NN` to exit 1 (`CHECK_FAILED`) on a valid Markdown document instead of exiting 0. Conversely, a line starting with `<!-- note -->### Claim controls` (no separating space) has its prefix stripped to column 0 and is promoted into a matched `### Claim controls` heading even though it is not an ATX heading in CommonMark.

F2. `skills/phase/process-phase/scripts/phase_tool.py` lines 2100 and 2552 (`markdown_tables` + `_claim_markdown`): 4-space indented code blocks are not excluded by `_claim_markdown`, while `markdown_tables` treats any line with `line.strip().startswith("|")` as a pipe table row.
- **Reproduction:** Under `## 4. Validated oracle cases` / `### Claim controls` in a `claim_controls: required` `prove.md`, either (a) replace the binding table with a 4-space indented code block containing the `| Goal | Trial id | SHA256 |` lines, or (b) leave the real binding table in place and add a 4-space indented example table (or a 4-space indented fenced block inside a numbered list item such as `10.`) under `### Claim controls`.
- **Consequence:** In (a), `_claim_markdown` passes the 4-space indented code block through unchanged and `markdown_tables` parses it as a live binding table, so `check --prove NN` exits 0 and accepts evidence hidden in a code block instead of exiting 1. In (b), `markdown_tables` sees two tables (`len(tables) != 1`), causing a false exit 1 on a valid document.

*(Non-blocking / style notes — no exit-code failure on tested cases)*:
- **Diagnostic precision (style):** In `skills/phase/process-phase/scripts/phase_tool.py` lines 2624–2631 (`_claim_cases`), `control["observed"]` is not checked to be in `("allow", "deny", "unknown")`. An invalid enum or non-string (e.g., `"yes"`, `123`, `None`) still exits 1 (meeting T2), but is reported as `mismatch` rather than `invalid claim files or digests`.
- **Heading matcher asymmetry (style):** `method_table` (line 2542) matches `^### Method record(?:[ \t].*)?$`, whereas `check_prove` (line 2745) counts `^### Method record\b`, which also matches a sibling heading like `### Method record: notes`.
- **Signature note (style):** Spec §6 sketches `check_claim_controls(pl: Planning, nn: str, methods: list) -> list`, whereas line 2668 defines `check_claim_controls(pl: Planning, nn: str, methods: list, *, facts, retained, text, path) -> list`. All public CLI paths invoke it through `check_prove`, so there is no CLI-observable consequence.

---

### What I Verified (Static Inspection of Supplied Packet)

1. **Ordinary HTML block comments, backtick fences, and tilde fences (`_claim_markdown`, lines 2547–2572):**
   - Verified by static trace that ordinary single- and multi-line HTML block comments (`<!-- ... -->`) wrapping `### Claim controls`, `### Method record`, tables, or fence markers are blanked out while preserving original line numbers (`offset + lineno` on line 2719 remains accurate).
   - Verified backtick and tilde fences (`r" {0,3}(`{3,}|~{3,})"`): 0–3 leading spaces, 3+ fence characters, closing fence requires same character of at least opening length with only trailing whitespace, backtick info strings containing `` ` `` (e.g., inline ```` ```code``` ````) do not open a fence, tilde info strings may contain backticks/tildes, nested shorter fences and `<!--` inside a fence do not terminate the fence or open comment state.
2. **Legacy compatibility (`check_prove`, lines 2702–2756):**
   - Verified that when `claim_controls` is absent (`mode is None`), `_claim_markdown` is not called, required-mode verdict checks (line 2731) and `check_claim_controls` (line 2742) are skipped, and existing legacy / format-2 / GND-optional / paid-trial paths remain unchanged.
   - Verified that any non-`None` value other than `"required"` (including empty `""` or `"optional"`), or `"required"` without `prove_format: 2`, returns an issue on lines 2736–2738 (exit 1).
3. **C1 structural binding and refusal paths (`_control_file`, `_claim_cases`, `_claim_bindings`, `check_claim_controls`, lines 2575–2693):**
   - Verified `trial_home` + `trials.jsonl` requirement (line 2743), `method_inside_home` check (line 2678), and all 7 trial-fact requirements (`trial`, `trial_folder`, `closed_trial`, `closable_trial`, `kept_trial`, `answered_trial`, `unchanged_conclusions`) on lines 2682–2686, including plain folders without GND.
   - Verified `_control_file` rejects symlinks, non-regular files, digest mismatches (and non-lowercase/non-64-hex digests via equality against `hexdigest()`), invalid UTF-8, duplicate JSON keys at all nesting levels (`object_pairs_hook=unique`), and non-object top-level JSON.
   - Verified `_claim_cases` enforces exact key sets, strict `type(version) is int` (rejecting `True`), `trial == folder.name`, matching `inputs`/`expectations` keys, nonblank input values, `allow`/`deny`-only expectations, nonblank claim fields, exact goal coverage, trial-wide unique control IDs matching all three files, both `allow` and `deny` sides per claim, distinct `inconclusive` (`unknown`) vs `mismatch` diagnostics with trial/goal/control IDs and no payload leakage.
   - Verified `_claim_bindings` enforces one `### Claim controls` heading under `## 4. `, one `["Goal", "Trial id", "SHA256"]` table, 1-to-1 match with retained (`Go` / `Pivot: ...`) methods and trial IDs, lowercase 64-hex digests, consistent digest for shared trials, and clean `ValueError` handling on wrong column counts.
4. **Tests, parity probes, and documentation (`tests/test_phase_trials.py`, `devtools/plugin_parity.py`, `tests/test_plugin_parity.py`, `tests/fixtures/plugin-parity/cells.json`, `devtools/ci_local.sh`, `devtools/release_plugins.py`, `docs/phase.html`, `references/discuss.md`, `references/trials.md`, `templates/PROVE.md`):**
   - Verified T1–T6 parametrized cases in `tests/test_phase_trials.py` (including replay determinism, mixed Go/Kill preserving `failed.txt`, synced `codex`/`claude` layouts, and 5 Markdown fence/comment cases).
   - Verified T7 parity probe `_claim_controls` in `devtools/plugin_parity.py` (12-column method table, valid pair exit 0 -> `["prove"]`, rebound missing-negative exit 1 -> `["Claim controls: EXP-001-trial G1 needs both allow and deny controls"]`), mutation test `test_parity_claim_controls` in `tests/test_plugin_parity.py`, and updated pins in `devtools/ci_local.sh`, `devtools/release_plugins.py`, and `tests/fixtures/plugin-parity/cells.json`.
   - Verified guidance wording, lending-only example scoping, visible limits, and `docs/phase.html` update.
5. **Standing check — matchers tested by static trace:**
   - `r" {0,3}(`{3,}|~{3,})"` + lines 2553–2561: tested 3/4 backticks & tildes, 0–3 spaces, inline ```` ```code``` ````, tilde info string with backticks, nested fences, `<!--` inside fences, 4-space indented code blocks (yielded F2).
   - `line.partition("<!--")` / `line.partition("-->")` (lines 2562–2571): tested single/multi-line block comments, inline code span `` `<!--` `` (yielded F1), `<!-->` (yielded F1), `<!-- note -->### Claim controls` (yielded F1).
   - `r"^### Claim controls[ \t]*$"`, `r"^#{1,2} .*$"`, `startswith("## 4. ")`, `r"^#{1,3} "`, `r"[0-9a-f]{64}"` (lines 2641–2657): tested trailing whitespace, duplicate headings, wrong section, `#` inside fences, bad digests, mismatched row arities.
   - `r"Go|Pivot:\s*\S.*|Kill(?:\b.*)?"` (line 2733) and `r"^### Method record\b"` (line 2745): tested `Go`, `Pivot: ...`, bare `Pivot`, `Kill`, `Kill: ...`, `Killed`, empty verdict, `### Method record: notes`.
   - `markdown_tables` `line.strip().startswith("|")` (line 2100): tested normal pipe tables and 4-space indented code-block tables (yielded F2).

---

### Scope, Limits, and What I Could Not Check

- **Read-only packet review (no execution):** I had no shell or file tools and could not execute `pytest`, `devtools/build_plugins.py --check`, `components_index.py --check --strict`, `devtools/ci_local.sh parity`, or run the reproductions dynamically. All findings and verifications are from static code tracing of the supplied packet.
- **Truncated diff tail:** `.planning/milestones/prove-experiments/notes/reviews/phase-1-r2/diff.patch` was truncated at 2,804,793 bytes inside the embedded historical `phase-1-r1/diff.patch`. Because of this truncation, I could not inspect the current revision's generated plugin copies (`plugins/dvtm/**`, `plugins/dvtp/**`), `devtools/PLUGIN_VERSION`, `.claude-plugin/marketplace.json`, or verify byte parity between `skills/phase/process-phase/scripts/phase_tool.py` and its rebuilt plugin copies or `phase_tool.sha256` digests.
- **Uninspected repository context:** I could not inspect callers of `trial_facts(..., methods=None)` outside the excerpt (e.g., `cmd_facts`), `trial_directory`, or `devtools/plugin_parity.py` SHA-256 digest matches against full file bytes. Note also that `.planning/milestones/prove-experiments/evidence/phase-1/verification.json` in the diff records round 1 (`d668165f`), prior to the Markdown repair commit noted in `phase-1-r1/FINDINGS.md`.

VERDICT: CHANGES_REQUESTED
