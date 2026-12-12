<!-- Edited by review_tool.py sanitize: 8 temporary local file link(s) replaced with chunk names. The reviewer's words are otherwise unchanged; run.json holds the SHA-256 of the original. -->
### Findings

1. **Defect — `claude_imports` swallows real `@AGENTS.md` imports across Markdown block boundaries** (`skills/workflow-routing/scripts/setup.py:337-368`, generated copies in `plugins/dvtm` and `plugins/dvtp`; part0_19.txt):
   - `claude_imports` splits `visible_lines` only on `\r?\n[ \t]*\r?\n` (L346). Adjacent blocks without a blank line (list items, nested lists, ATX headings) or blockquote paragraphs separated by `>` are joined into one chunk, so unmatched literal backticks in separate blocks pair across the boundary and strip a real import between them.
   - **Reproducer A (nested list):** `- Note \`one\n  - @AGENTS.md\n- Note \`two\n` — `instruction_lines` yields all three lines contiguously; `claude_imports` pairs the backticks on lines 1 and 3 and returns `0` matches instead of `1`, causing `apply` to append a duplicate `@AGENTS.md`.
   - **Reproducer B (blockquote):** `> First \`a\n>\n> @AGENTS.md\n>\n> Second \`b\n` — `>\n` does not match `\r?\n[ \t]*\r?\n`; `claude_imports` returns `0` matches instead of `1` and duplicates `@AGENTS.md`.

2. **Defect — `instruction_lines` misclassifies indented code blocks after headings, tab-delimited list continuations, and fenced blocks inside quoted nested lists** (`skills/workflow-routing/scripts/setup.py:290-319`; part0_19.txt):
   - **Heading + indented code (L314-316):** `# Example\n    @AGENTS.md\n` sets `paragraph = True` on `# Example`, so the indented code block on line 2 is yielded as ordinary text. `claude_imports` returns `1` instead of `0`, leaving `CLAUDE.md` without a real import (or aborting with ambiguous-import conflict if a real import exists).
   - **Tab-delimited list continuation (L303):** `-\tShared rules:\n\n    @AGENTS.md\n` fails the space-only list regex ` {1,4}(?=\S)`, leaving `indents = [0]` and dropping line 3 as an indented code block. `claude_imports` returns `0` instead of `1` and appends a duplicate `@AGENTS.md`.
   - **Quoted nested-list fence (L297 vs L301):** `10. Outer\n    > \`\`\`md\n    > @AGENTS.md\n    > \`\`\`\n` runs blockquote stripping (` {0,3}>`) *before* stripping list indentation (`4` spaces), so the fence never opens. `claude_imports` returns `1` instead of `0`.

3. **Style / format limit — `frontmatter` only unquotes single-quoted `registered_branches`** (`skills/workflow-routing/scripts/prompt.py:66-70`, part0_18.txt):
   - Double-quoted YAML (`registered_branches: "{\"01\":[\"other\"]}"`) decodes via `raw_decode` as `str` rather than `dict` and returns `UNKNOWN` instead of `("01", status)`. Labelled minor/format limit because `phase_tool.py` emits JSON/single-quoted YAML.

---

### Verified (Static Inspection & Matcher Checks)

- **Project index & sibling fallback** (`skills/components/scripts/rules_check.py:251-258,299-308`, part0_14.txt): `load_settings` only sets `phase_script` for a sibling `phase_tool.py`; `index_script` consistently prefers `scripts/components_index.py` (or explicit setting) over adjacent `components_index.py` whether `phase_tool.py` is present or absent.
- **Escaped backtick runs within one paragraph** (`setup.py:348-367`): Traced `` ``a\`` @AGENTS.md `b` ``, `` \``a\` @AGENTS.md `b` ``, and `` `x\` @AGENTS.md ` ``; all retain `@AGENTS.md`.
- **Whole-tree skill targets** (`devtools/sync.py:172-214`, part0_06.txt): `source="skills"` to `.agents/skills` correctly rewrites workflow-sibling directory and file references (`phase/process-phase/...`, `milestone/process-phase`) while keeping shared siblings (`components`, `coders`) at the root.
- **Quoted registrations, stale plans, aliases, changed-line approvals, denial metadata**:
  - `prompt.py:67-69,110-120`: Single-quoted JSON with `#` and trailing comment (`'{"01":["fix/#42"]}' # note`) and `''` escapes parse cleanly.
  - `prompt.py:235-276`: `roadmap_gate` binds `STATE.md`, `ROADMAP.md`, and complete plan inventory across `plan_approved`..`complete`; catches working-tree and post-approval plan drift.
  - `prompt.py:364-397`: `native_targets` normalizes external checkout aliases shortest-prefix-first (`reversed(path.parents)`) while rejecting internal symlinks (`alias/sub/.planning/ROADMAP.md`).
  - `prompt.py:318-326`: `milestone_gate` binds full ruling paragraph lines to `--unified=0` `+offset,size` hunks; pure deletions (`+4,0`) evaluate `int(b"0") == 0` safely.
  - `tests/workflow_routing/run_write_guard.py:200-247` (part0_31.txt): Claude/Codex denial checks require exact event, status/outcome, exit code, and `dev-tools:` metadata.
- **Ontology & release metadata**: `.devtools/ontology-policy.json` (part0_05.txt) retains `mappings` and sets `devtools-ontology-grace/1` (`valid_until: 9999-12-31`); `PLUGIN_VERSION` and both plugin manifests are `0.1.98`.

---

### Missing Coverage & Unchecked Items

- **Coverage limits (documented, not defects):** All 40 native Claude Code Gate D rehearsal slots remain pending (`README.md`, `docs/adopt.html`, part4_00.txt), including routine-fix and ambiguous-write native Claude cases.
- **Missing offline tests:** No tests in `tests/test_workflow_routing_setup.py` cover real `@AGENTS.md` imports between unmatched backticks across block boundaries, indented code after headings, tab-delimited list continuations, or quoted nested-list fences; no test covers non-discovery whole-tree sync destinations.
- **Could not check (packet-only / no shell):** Could not execute `pytest`, `build_plugins.py --check`, `components_index.py --check --strict`, or inspect unchanged repo files (`.claude-plugin/marketplace.json`, `.devtools/ontology/mappings.json`, full `phase_tool.py:checkout_root`).

VERDICT: CHANGES_REQUESTED
