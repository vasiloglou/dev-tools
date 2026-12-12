### Findings

**1. Defect (round 11 empty-list-line repair): empty initial list item persists across a blank line** — `skills/workflow-routing/scripts/setup.py:305-306, 320-326`
Under CommonMark §5.2, a list item can begin with at most one blank line; a blank line immediately following an empty marker (`-`, `10.`) ends the item. Because `instruction_lines` pushes `prefix.end() + 1` onto `containers` (line 325) and retains list containers across blank lines (`not ordinary.strip()`, line 305), subsequent 4-space indented top-level code is misclassified as list content:
- `CLAUDE.md` input `-\n\n    @AGENTS.md\n` (or `10.\n\n    @AGENTS.md\n`): CommonMark parses `    @AGENTS.md` as an indented code block (example), so `apply` should append `@AGENTS.md`. `instruction_lines` strips 2 (or 4) spaces and yields it; `claude_imports` treats it as an active import and omits `@AGENTS.md`.
- `CLAUDE.md` input `10.\n\n    ~~~md\n    @AGENTS.md\n`: valid top-level indented code block with no open fence. `instruction_lines` strips 4 spaces, opens `~~~` at line 332, and raises `Conflict` (exit 1) at line 345.
- `AGENTS.md` input `-\n\n    <!-- dev-tools workflow routing -->\n    example\n    <!-- /dev-tools workflow routing -->\n`: `section_offsets` (`setup.py:348-360`) treats the indented code example as the live routing block and overwrites it.

**2. Regression (round 11 container-exit repair): resetting `paragraph = False` on container exit breaks lazy continuations** — `skills/workflow-routing/scripts/setup.py:310-313`
Exiting a blockquote or list item unconditionally sets `paragraph = False` (line 312), even when the previous line was a non-blank paragraph line rather than a fence or blank line:
- `CLAUDE.md` input `> Use \`code\n@AGENTS.md\` here.\n` (or `- Use \`code\n@AGENTS.md\` here.\n`): CommonMark treats line 2 as a lazy paragraph continuation closing the code span (example import). Line 312 causes line 341 to emit `block_start=True`, splitting the span in `claude_imports` (`setup.py:366-370`) so `@AGENTS.md` is falsely detected as active and no import is added.
- `CLAUDE.md` input `> Note\n    @AGENTS.md\n`: CommonMark treats line 2 as a lazy paragraph continuation (active import). Line 312 resets `paragraph = False`, so line 337 drops `    @AGENTS.md` as indented code and `apply` appends a duplicate `@AGENTS.md`.

**3. Defect: Setext-underline boundary triggers without a preceding paragraph** — `skills/workflow-routing/scripts/setup.py:339-342`
Line 340 marks `rb" {0,3}(?:=+|-+)\s*"` as a boundary regardless of `paragraph`. On `===\n    @AGENTS.md\n` (or `--\n    @AGENTS.md\n`), CommonMark parses a single paragraph (active import), but `setup.py` sets `paragraph = False`, drops `    @AGENTS.md` at line 337, and appends a duplicate `@AGENTS.md`.

**Speculative extensions / deferred coverage (not defects):**
- Non-`1` ordered list markers (`2.`) interrupting a paragraph (`Use \`code\n2. @AGENTS.md\`\n`, `setup.py:298, 320`): broader CommonMark edge case, not introduced by the r11 repair.
- Unclosed fences at EOF inside quotes/lists (`> \`\`\`md\n> x\n`): intentionally rejected at `setup.py:344-345` per existing unclosed-fence policy.
- Native Claude Code Gate D coverage (40 slots) and non-native shell/MCP writes: explicitly deferred per phase-3/4 specs and documented in `README.md` and `docs/adopt.html`.

### Verified
- Static review of all four phase specs (`part1`–`part4`) and every changed path outside `.planning` (`devtools/build_plugins.py`, `devtools/sync.py`, `devtools/PLUGIN_VERSION` = `0.1.100`, `.devtools/ontology-policy.json`, `skills/`, `plugins/dvtm/`, `plugins/dvtp/`, `docs/`, `README.md`, `examples/`, `tests/`).
- Generated plugin script blob hashes match canonical `skills/` sources; `ontology-policy.json` keeps mappings and sets `devtools-ontology-grace/1`.
- Standing check matchers traced: `setup.py` (`quote`, `bullet`, `thematic`, `marker`, `heading`, Setext, `claude_imports` backtick pairing—spaced breaks `* * *`, `_ _ _`, `- - -`, `*\t*\t*`, `- * * *\n    @AGENTS.md\n`, and quote/list fence exits like `> \`\`\`md\n> x\n@AGENTS.md\n` and `> - \`\`\`md\n>   x\n> @AGENTS.md\n` pass; breaking inputs above fail); `prompt.py` (`frontmatter` plain/single/double-quoted `registered_branches` + comments, `milestone_gate` CRLF/wrapped rulings/`--unified=0` hunks, `patch_targets`/`native_targets` aliases); `hook_setup.py` (`document` duplicate keys/`NaN`, `reconcile`); `devtools/sync.py` (`skill_root` and whole-tree sibling rewrite); `rules_check.py` (`index_script`).

### Missing Coverage & Unchecked
- `tests/test_workflow_routing_setup.py:868-893` (`test_pr135_markdown_boundaries`) lacks cases for: empty initial list line + blank line + 4-space code/fence; lazy paragraph continuation leaving quotes/lists (both code spans and 4-space lines); spaced `- - -` thematic breaks; non-Setext `===`/`--` + indented continuation.
- Could not run `pytest`, `build_plugins.py --check`, `components_index.py`, or live Python reproductions because shell commands are denied; all behavior was traced statically.

VERDICT: CHANGES_REQUESTED
