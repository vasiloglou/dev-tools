<!-- Edited by review_tool.py sanitize: 3 temporary local file link(s) replaced with chunk names. The reviewer's words are otherwise unchanged; run.json holds the SHA-256 of the original. -->
### Findings

1. **Blocking — HTML comment in `AGENTS.md` turns a following indented routing example into paragraph text (`skills/workflow-routing/scripts/setup.py:360-386`, mirrored in `plugins/dvtm` and `plugins/dvtp`; part0_20.txt)**  
   In `instruction_lines()`, line 321 terminates a list at `<!--` and sets `paragraph = False`, but line 360 guards HTML-comment block handling with `if imports and ...`. When `section_offsets()` scans `AGENTS.md` with `imports=False`, the HTML comment line falls through to lines 381–386 where `boundary` does not recognize `<!--`, setting `paragraph = True`.  
   - **Reproduction (`AGENTS.md`, no blank line after `<!-- note -->`):**
     ```markdown
     -   Item
     <!-- note -->
         <!-- dev-tools workflow routing -->
         example
         <!-- /dev-tools workflow routing -->
     ```
     (Also reproduces without the list: `<!-- note -->` directly above the 4-space block, or immediately after `<!-- /dev-tools workflow routing -->`.)
   - **Observed vs expected:** `instruction_lines(agents, imports=False)` yields the 4-space-indented code block, `section_offsets()` returns its byte offsets instead of `None`, and `setup.py apply` overwrites the adopter's indented example in place (or exits 1 with a duplicate-section `Conflict` if a real managed section also exists). `test_pr135_empty_list_preserves_routing_example` (`tests/test_workflow_routing_setup.py:953-961`, part0_27.txt) missed this because its prefix includes a blank line (`"-   Item\n<!-- note -->\n\n"`), unlike the matching `CLAUDE.md` case in `test_pr135_markdown_boundaries` (`"-   Item\n<!-- c -->\n    @AGENTS.md\n"`).

2. **Non-blocking (standing-check finding, unrelated to round-16 verdict) — Empty quoted `gate`/`gates` scalar accepted as recorded (`skills/workflow-routing/scripts/prompt.py:78-90,184-186`; part0_19.txt)**  
   - **Reproduction:** Milestone record frontmatter with `gate: ""`, `gate: ''`, `gates: ""`, or `gates: ''`.
   - **Observed vs expected:** `frontmatter()` decodes `""`/`''` to `""`, colliding with the empty-string sentinel used for block mappings and valid inline `gates` lists, so `milestone_facts()` returns `("phase-2", "recorded", ...)` instead of `("unknown", "unknown")`.

### Verified (static trace of diff and four specs)

- **Round-16 cases passing:**
  - *Gate comments* (`prompt.py:78-80,98-100`, `test_b5_milestone_revision_and_scope`): `gate: # note` accepted; `gate: '# note' # comment` rejected.
  - *Escaped quoted branch & comments* (`prompt.py:78-90`, `test_pr135_quoted_frontmatter`, `test_pr135_branch_comments`): `"phase\/01"` decodes to `phase/01`; `'feat/bob''s' # note` to `feat/bob's`; `"plan_approved"#junk` rejected.
  - *Malformed registration comments* (`prompt.py:81-86,140-151`, `test_pr135_branch_comments`): `{"01":["phase/01"]} # ok` accepted; unspaced `#junk` and quoted trailing `# junk` rejected.
  - *Gate lists* (`prompt.py:91-97`, `test_b5_milestone_revision_and_scope`): `[A]`, `["Gate #1"] # note`, `["Gate [1]"]` accepted; `[A # comment]` and `[ ]` rejected. (Conservative style note: unquoted `gates: [Gate#1]` without space before `#` returns `unknown`.)
  - *`CLAUDE.md` boundaries vs Claude Code 2.1.322 probe* (`setup.py:316-335,360-372,418-467`, `test_pr135_markdown_boundaries`): list termination at `<!--` (`imports=True`), unordered item + `100.` + blank + 4-space example, parenthesized imports and titled links (`(?<![\w@/(])`), whitespace-only and backslash-newline labels, escaped reference titles (`(?s:...)` on title only), and short `<!-->` / `<!--->` ends (inline and line-start) all match the probe observations.
- **Other standing-check matchers tested (no breaking input found):** `frontmatter()` single/double-quoted values with quotes inside trailing comments (`'feat/01' # don't`, `"phase/01" # "note"`); `reference` multiline titles with trailing text (`[g]: page.md\n"Title" @AGENTS.md`); `claude_imports()` inline comments/code spans and line-start `<!--> @AGENTS.md -->`.
- **Packaging & metadata:** `devtools/PLUGIN_VERSION`, `plugins/dvtm/.claude-plugin/plugin.json`, and `plugins/dvtp/.claude-plugin/plugin.json` are `0.1.105`; `.devtools/ontology-policy.json` retains `.devtools/ontology/mappings.json` and sets `devtools-ontology-grace/1` for #126; docs, sync, and plugin copies match canonical `skills/` sources inspected.

### Missing Coverage and What Could Not Be Checked

- **Missing coverage:** No test for `AGENTS.md` with `<!-- note -->` directly preceding an indented routing example (no blank line); no test for `gate: ""` / `gate: ''`; all 40 Gate D native Claude Code slots remain pending as documented.
- **Could not check:** Could not run pytest, `devtools/build_plugins.py --check`, `components_index.py --check --strict`, or live Claude Code 2.1.322 / Codex probes (all shell execution denied).

VERDICT: CHANGES_REQUESTED
