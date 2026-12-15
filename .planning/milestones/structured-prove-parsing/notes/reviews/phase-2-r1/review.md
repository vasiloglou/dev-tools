### Findings

#### F1 — False `"unclosed code fence or comment"` on a closed HTML comment line whose suffix has an unmatched backtick
- **Location:** `skills/phase/process-phase/scripts/phase_tool.py:3583-3615` (`_inline_row`), `skills/phase/process-phase/scripts/phase_tool.py:3656-3659` (`_prove_blocks`)
- **Evidence:** When a line starts with `<!--` or enters inside a multi-line HTML comment (`comment != 0`), `_inline_row` sets `block = True` and returns `visible = ""`. After finding `-->`, however, the loop continues scanning the remainder of the line and sets `unmatched = True` if it sees an unpaired backtick run. `_prove_blocks` then treats `(cells is None and unmatched and not line)` as an unclosed block delimiter (`doc.errors.append((number, "unclosed code fence or comment"))`), even though `comment == 0` and no fence is open.
- **Minimal repro:** Any otherwise valid `prove.md` (or `04-CONTEXT.md`) containing a prose line:
  ```markdown
  <!-- note --> `
  ```
  or a multi-line comment closing line:
  ```markdown
  <!--
  note
  --> see `x
  ```
  - **Actual:** `_inline_row` returns `("", None, 0, True)`; `_prove_blocks` records `(line, "unclosed code fence or comment")`; both `check --prove 04` and `facts --phase 04 --trials` fail with exit 1.
  - **Expected:** Closed comments do not report `"unclosed code fence or comment"`. Block-level unclosed fence/comment errors should be signaled explicitly rather than inferred from `unmatched and not line`.
- **Impact:** Legal documents with closed HTML comments followed by prose containing an unmatched backtick are spuriously rejected.

---

#### F2 — Escaped backtick immediately before a code span desynchronizes `_tick_pairs` and `_inline_row`, breaking pipe-cell splitting
- **Location:** `skills/phase/process-phase/scripts/phase_tool.py:3559-3574` (`_tick_pairs`), `skills/phase/process-phase/scripts/phase_tool.py:3595-3605` (`_inline_row`)
- **Evidence:** `_tick_pairs` groups consecutive backticks without skipping backslash-escaped backticks, whereas `_inline_row` consumes `\` + `` ` `` as an escaped pair outside spans. When an escaped backtick immediately precedes a code span's opening backtick(s), `_tick_pairs` combines them into a single run of width `w + 1` at the escaped backtick's index; `_inline_row` skips the escaped backtick and lands on `begin + 1`, which is absent from `pairs`.
- **Minimal repro:** A pipe table row with an escaped backtick adjacent to a code span containing a pipe:
  ```markdown
  | \``a|b` |
  ```
  - **Actual:** `_tick_pairs("| \\``a|b` |")` sees a width-2 run at index 3 and a width-1 run at index 8 (`pairs = {}`). `_inline_row` skips `\` and index 3, lands on index 4 (`4 not in pairs`), sets `unmatched = True`, splits on `|` at index 6, and produces two cells `["\\``a", "b`"]` plus `"unmatched code delimiter in table"` and `"row has missing or extra cells"`.
  - **Expected:** One cell `\\``a|b`` (pipe inside the complete code span `` `a|b` `` is not a separator, and `unmatched` is `False`).
- **Impact:** Legal Markdown table cells with an escaped backtick adjacent to a code span fail parsing and corrupt cell boundaries.

---

#### F3 — Malformed `Goals and targets` table does not stop `_select_prove_evidence`, allowing unearned challenge support/proposals on refusal
- **Location:** `skills/phase/process-phase/scripts/phase_tool.py:4442-4458` (`_selected_goals`), `skills/phase/process-phase/scripts/phase_tool.py:4514-4517` (`_select_prove_evidence`)
- **Evidence:** `_selected_goals` copies `context_text.errors` into a local list (`errors = list(context_text.errors)`) and passes that copy to `_prove_table(rows, errors, "Goals and targets")`. Table errors are appended to `issues`, but `targets.errors` remains empty. `_select_prove_evidence` only stops on `if targets.errors: return None, issues`, so it returns a `ProveSelection` and `check_prove` still calls `_check_trial_evidence` -> `check_challenge`.
- **Minimal repro:** `04-CONTEXT.md` with `trial_home: trials/04`, `challenge: required`, valid pin for supported trial `A`, and a malformed `Goals and targets` table:
  ```markdown
  ## Goals and targets
  | Goal | Verdict |
  | --x | --- |
  | G1 | Go: 1 |
  ```
  paired with a valid `prove.md` citing `A`.
  - **Actual:** `check --prove 04` exits 1 with `"Goals and targets has an invalid delimiter"`, **but still evaluates `check_challenge` and emits `challenge <A> supported, ...` (or replay proposals) in notes**.
  - **Expected:** Per §8 ("For a refusal assert the specific issue and absence of unearned support or proposals") and `_select_prove_evidence`'s contract ("Return a complete selection or stop before consulting trial results"), any `Goals and targets` table error must prevent trial evaluation, matching `prove.md` table errors on line 4511.
- **Impact:** Refusal emits unearned challenge support or replay proposals when a `Goals and targets` table is malformed.

---

#### F4 — `trial_facts` ignores `CONTEXT.md` `settings.errors` and passes unguarded `pl.phase_dir(nn)` to `_premise_notes`
- **Location:** `skills/phase/process-phase/scripts/phase_tool.py:3407-3422` (`trial_facts`)
- **Evidence:**
  1. `_select_prove_evidence` (lines 4498–4501) rejects both `settings.errors` and `proof.errors`, whereas `trial_facts` checks only `if proof.errors:` (line 3414) and never checks `settings.errors`.
  2. Line 3408 guards against `pl.phase_dir(nn)` being `None` (`pl.phase_dir(nn) or pl.dir / "phases" / nn`), but line 3412 passes raw `pl.phase_dir(nn)` to `_premise_notes(pl, pl.phase_dir(nn), nn)` without catching `(OSError, ValueError, RuntimeError)` as `check_prove` does (lines 4534–4537).
- **Minimal repro:**
  1. `04-CONTEXT.md` with unclosed frontmatter `---\ntrial_home: trials/04\nchallenge: required\n` (missing closing `---`, so `settings.errors` is populated and `settings.occurrences` is empty) and `prove.md` containing visible method `A` then visible method `B`.
     - **Actual:** `check --prove 04` fails (exit 1) on `04-CONTEXT.md`, while `facts --phase 04 --trials` ignores `settings.errors`, computes `explicit = False`, and exits 0 returning method `A` instead of refusing.
     - **Expected:** `trial_facts` fails on `settings.errors` with a located error, matching `check_prove`'s one-interpretation rule (§4).
  2. A phase directory at `.planning/phases/04/04-EVIDENCE/prove.md` where `pl.phase_dir("04")` is `None`:
     - **Actual:** `trial_facts` passes `None` to `_premise_notes`, crashing with `TypeError` instead of using the resolved `folder` and returning a `ToolError`.
     - **Expected:** Pass the resolved `folder` and handle `_premise_notes` errors cleanly.
- **Impact:** `facts --phase 04 --trials` diverges from `check --prove 04` on damaged `CONTEXT.md` frontmatter (silently exposing methods and bypassing ambiguity refusal) and crashes when `pl.phase_dir(nn)` is `None`.

---

#### F5 — `trial_facts` validates the Method record before checking `prove_format != "2"`, regressing legacy/draft format-1 `prove.md`
- **Location:** `skills/phase/process-phase/scripts/phase_tool.py:3416-3424` (`trial_facts`)
- **Evidence:** Previously, `trial_facts` returned `facts` with `methods = []` whenever `prove.md` did not have a 12-column format-2 table. Now `_method_selection` runs and raises `ToolError` on `errors` (such as `"To fill"` cells or a missing 11-column table) *before* line 3423 (`if proof.fields.get("prove_format") != "2": return facts`).
- **Minimal repro:** A phase with a legacy/draft format-1 `04-EVIDENCE/prove.md` (no `prove_format: 2`) whose template table still contains `"To fill"` (or no `### Method record` yet), running `facts --phase 04 --trials`.
  - **Actual:** Raises `ToolError("PROVE", ...)` and exits 1, even though format-1 proofs emit no `method_trial` facts.
  - **Expected:** Preserve existing format-1 behavior (exit 0 with non-method facts) or only enforce format-2 method selection errors when format 2 applies.
- **Impact:** Backward-compatibility regression on format-1 / draft phases calling `facts --trials`.

---

#### F6 — Standing check: heading matchers in `_prove_blocks` fit space-only examples and reject/drop tab-separated headings
- **Location:** `skills/phase/process-phase/scripts/phase_tool.py:3673`, `skills/phase/process-phase/scripts/phase_tool.py:3681` (`_prove_blocks`)
- **Evidence:**
  - Line 3673 checks `title == "Goals and targets" or title.startswith("Goals and targets ")` (space only), unlike line 3676 which accepts `("Method record ", "Method record\t")` and unlike the prior `_goal_section` matcher which accepted `Goals and targets[^\n]*`.
  - Line 3681 checks `parent.startswith("4. ")` (space only after `4.`), unlike line 3672 which uses `rest.lstrip()`.
- **Minimal repro:**
  1. `04-CONTEXT.md` with tab before suffix:
     ```markdown
     ## 2. Goals and targets	(phase 04)
     | Goal | Verdict |
     | --- | --- |
     | G1 | Go: 1 |
     ```
     - **Actual:** `_prove_blocks` skips the section (`doc.goals == []`); a missing method record for `G1` is silently missed (exit 0 without `claim_controls: required`).
     - **Expected:** Section is recognized and `G1` is validated.
  2. `prove.md` with `claim_controls: required` and `## 4.\tEvidence` above `### Claim controls`:
     - **Actual:** `parent.startswith("4. ")` is `False`, so `_claim_bindings` raises `ValueError`.
     - **Expected:** Recognized as under section 4.
- **Impact:** Legal Markdown headings using horizontal tab whitespace are silently dropped or rejected.

---

#### F7 — Test coverage gaps against Phase 2 §5 and §8 (`M7`, hidden-trial non-leakage, `M9`)
- **Location:** `tests/test_phase_trials.py:2345-2356` (`test_visible_methods`), `tests/test_phase_trials.py:2369-2385` (`test_prove_literal_rows`)
- **Evidence:**
  1. **M7 not constructed in `test_visible_methods`:** Line 2348 always builds `doc = "---\nprove_format: 2\n---\n" + prior + "\n\n" + ("" if shape == "table" else heading) + blocks[visible]`, placing the hidden block (`comment`, `indent`, `fence`) strictly *before* `blocks[visible]`. No case puts a hidden block *after* the visible block (M7: "Hidden B after A, one visible method").
  2. **Hidden-trial absence not asserted:** Lines 2354–2355 assert `f"challenge {ids[visible]} {status}," in result`, but do not assert that the hidden trial ID `ids[order[0]]` or unearned `" supported,"` (when `visible == "B"`) is absent from `result` (§5: "names only the visible verdict and emits no support for the hidden trial").
  3. **M9 omissions in `test_prove_literal_rows`:** The new test covers 1-backslash escaped pipe (`Ω\|π`), basic code spans, inline comment inside a cell, and 6 bad-row/block cases, but does not test consecutive backslashes (`\\|` vs `\\\|`), short empty comments (`<!-->`, `<!--->`), comment-prefixed headings/tables (`<!-- c --> ### Method record`), tab indentation (`\t### Method record`), empty cells (`| |`), or block/table truncation at token boundaries.
- **Impact:** Regressions in M7, hidden-trial suppression, or M9 boundary cases (including F1 and F2) would pass unnoticed.

---

#### Minor / Style Note (Standing check)
- **`skills/phase/process-phase/scripts/phase_tool.py:3628` (`_prove_lines`):** Fence closing uses `not tail.strip()`, which also strips non-horizontal whitespace such as `\u00a0` (NBSP), `\v`, or `\f`. Using `not tail.strip(" \t\r")` enforces §6's rule ("horizontal space alone after it closes the fence") while preserving CRLF support.

---

### What I Verified (Static / Analytical Trace)
- Reviewed all included diffs in the focused packet (`devtools/PLUGIN_VERSION`, `devtools/ci_local.sh`, `devtools/plugin_parity.py`, `devtools/release_plugins.py`, `docs/phase.html`, `skills/phase/process-phase/references/trials.md`, `skills/phase/process-phase/scripts/phase_tool.py`, `tests/fixtures/plugin-parity/cells.json`, `tests/test_phase_trials.py`) and the non-truncated portion of `diff.patch`.
- Verified SHA-256 pin consistency across `devtools/plugin_parity.py`, `devtools/ci_local.sh`, and `devtools/release_plugins.py`, version bump `0.2.38` -> `0.2.39` across `devtools/PLUGIN_VERSION` and `plugins/dvtm/.claude-plugin/plugin.json`, and documentation updates in `docs/phase.html` and `trials.md`.
- Verified standing-check matchers by tracing concrete inputs through each added/modified matcher:
  - `literal_cell`: tested `""`, ``"`"``, ``"``"``, ``"` `"``, ``"`  `"``, ``"` a `"``, ``"`  a  `"``, ``"`` ` ``"``, ``"`a` `b`"``, ``"``a`b`c``"`` — all behaved correctly.
  - `_pin_digest`: tested 64 lowercase hex vs uppercase/short/non-str — behaved correctly.
  - `_prove_table` separator check `set(c.removeprefix(":").removesuffix(":")) != {"-"}`: tested `"-"`, `"---"`, `":---"`, `"---:"`, `":---:"`, `":"`, `"::"`, `"::-"`, `"-::"`, `""`, `"--x"`, `"—"`, `":--:--"` — all behaved correctly.
  - `_prove_lines` indentation & fence matching: tested `"\t"`, `" \t"`, `"   "`, `"    "`, `"   \t"`, CRLF `"\r\n"`, ```` ```code``` ```` (backtick in info string), `~~~foo~bar`, `    ``` `, ```` ``` end ````, shorter closer ```` ``` ```` inside ````` `, and ```` ```\u00a0 ```` (noted above).
  - `_inline_row` + `_tick_pairs`: tested `| a\|b |`, `| a\\|b |`, `| a\\\|b |`, `<!-->`, `<!--->`, `<!-- c --> ### Method record`, `| a | x <!-- | --> y |`, `| `a\|b` |`, `| \``a|b` |` (broke — F2), and `<!-- note --> `x` (broke — F1).
  - `_prove_blocks` heading matchers: tested `## 2. Goals and targets\t(phase 04)` and `## 4.\tEvidence` (broke — F6), `#### Notes` inside `### Method record`, `# Top` resetting `parent`, and CRLF headings.
  - `_method_selection`, `_selected_goals`, `_select_prove_evidence`, `_check_trial_evidence`, `check_prove`, `trial_facts`: traced M1–M8 flows, malformed `Goals and targets` table (broke — F3), damaged `CONTEXT.md` frontmatter and `pl.phase_dir(nn) is None` (broke — F4), and legacy format-1 draft `prove.md` (broke — F5).

### What I Could Not Check
- Could not execute any commands or tests (no execution environment in this review), including `pytest`, `devtools/build_plugins.py --check`, `components_index.py --check --strict`, `devtools/ci_local.sh parity`, or SHA-256 recomputation of modified files.
- Could not inspect files or lines omitted/truncated from the packet:
  - Generated plugin mirrors and remaining sections of `.planning/milestones/structured-prove-parsing/notes/reviews/phase-2-r1/diff.patch` (truncated after 8 MB).
  - Untouched code in `phase_tool.py` (`_prove_settings`, `_premise_notes`, `premise_issues`, `check_challenge`, `cmd_facts`), so I could not verify whether `_prove_settings` rejects all invalid `prove_format` and `claim_controls` values before `_select_prove_evidence`.
  - Earlier lines of `test_prove_parser_contract` (e.g., whether a duplicate-parse mutation for M10 already exists above line 2121), `tests/test_phase_trial_rules.py` (e.g., M8 coverage), the 40-case corpus files (`phase-2-corpus/inputs.json` and `answers.json`), and phase templates / `discuss.md` / `specify.md` referenced in §4.

VERDICT: CHANGES_REQUESTED
