### Findings (Concrete Reproductions Within Scope)

1. **`skills/workflow-routing/scripts/prompt.py:73-76` — Double-quoted YAML escapes not unescaped.**
   `frontmatter()` returns `quoted[1]` verbatim without unescaping `\"`, `\\`, or `\/`. On legal YAML `phase_branch: "phase\/01"` (or `"feat/bob\"s"`) on branch `phase/01`, `frontmatter()` returns `'phase\\/01'` instead of `'phase/01'`, so `roadmap_facts()` (`prompt.py:121`) returns `UNKNOWN` and `roadmap_gate()` abstains.

2. **`skills/workflow-routing/scripts/prompt.py:131` — Malformed `registered_branches` comments accepted.**
   `re.fullmatch(r"\s*(?:#.*)?", raw[end:])` uses `\s*` instead of requiring whitespace before `#`, and runs after single-quote stripping (`prompt.py:67-69`). Invalid inputs `registered_branches: {"01":["other"]}#junk`, `registered_branches: "{\"01\":[\"other\"]}"#junk`, and `registered_branches: '{"01":["other"]} # junk'` all return `("01", status)` on branch `other` instead of `UNKNOWN`.

3. **`skills/workflow-routing/scripts/prompt.py:79,170` — `gates` list regex accepts malformed lists and rejects quoted brackets.**
   `re.fullmatch(r"(\[[^\[\]\n]+\])(?:\s+#.*)?", scalar)` and `re.fullmatch(r"\[[^\[\]\n]+\]", ...)` accept malformed/empty lists `gates: [A # comment]` (closing `]` is commented out) and `gates: [ ]` as `"recorded"` instead of `UNKNOWN`, while rejecting valid `gates: ["Gate [1]"]` as `UNKNOWN`.

4. **`skills/workflow-routing/scripts/setup.py:317,319` — List termination regressions.**
   - Line 317 uses `bullet` whenever `width` is truthy, allowing non-`1` ordered markers to interrupt unordered lists: `- Use \`code\n2. @AGENTS.md\`\n` splits the code span and falsely marks `@AGENTS.md` active (should be inactive); `-   Item\n100. not a list\n\n    @AGENTS.md\n` replaces `width=4` with `width=5` and skips `    @AGENTS.md` as indented code (should be active).
   - Line 319 gates `<!--` termination on `imports`, so in `AGENTS.md` (`imports=False`), `-   Item\n<!-- note -->\n\n    <!-- dev-tools workflow routing -->\n    example\n    <!-- /dev-tools workflow routing -->\n` keeps `containers=[4]` and misreads the indented code example as live routing delimiters.

5. **`skills/workflow-routing/scripts/setup.py:461` — Inline link destinations with titles matched as active imports.**
   `(?<![\w@/])@(?:\./)?AGENTS\.md(?=$|\s|`)` only skipped `[guide](@AGENTS.md)` because `)` followed `.md`. On standard Markdown `[guide](@AGENTS.md "Title")\n` (or `Read (@AGENTS.md for context)\n`), `(` passes the lookbehind and space matches `\s`, falsely returning an active import instead of skipping it.

6. **`skills/workflow-routing/scripts/setup.py:412-414` — Escaped/multiline link reference definitions.**
   - `\\.` does not match `\n`, so valid CommonMark `[shared\\\nguide]: @AGENTS.md\n` and `[g]: page.md "See \\\nRead @AGENTS.md now"\n` fail `reference.match` and falsely mark `@AGENTS.md` active.
   - `<[^<>\n]*>` rejects escaped `\>`, so `[g]: <a\>b> "Read @AGENTS.md now"\n` falsely marks `@AGENTS.md` active.
   - `[^\[\]\\]{1,999}` accepts whitespace-only `[ ]: @AGENTS.md\n` as a reference definition (`active=False`; should be `active=True`).

7. **`skills/workflow-routing/scripts/setup.py:450` — Inline `<!-->` / `<!--->` swallows following import.**
   On `See <!--> @AGENTS.md -->\n`, `line.find(b"-->", token.end())` skips `<!-->`'s terminator and matches the later `-->`, falsely hiding `@AGENTS.md` (`active=False`; should be `True`).

### Unsupported Extensions (Out of Scope)

- Non-comment HTML blocks (`<div>`, `<pre>`) terminating lists in `CLAUDE.md`/`AGENTS.md`, and multi-line YAML block scalars in frontmatter; tracked as style/out-of-scope rather than regressions.

### Verified (Static Inspection of Packet)

- **Matchers checked & passing inputs:** `prompt.py:84` (`gate: # note`, `gate: '# note' # comment`), `prompt.py:79` (`gates: ["Gate #1"] # note`, `gates: ["Gate #1"]#junk`), `prompt.py:67-76` (`'feat/bob''s' # note`, `"plan_approved"#junk`), `setup.py:354-366` (`<!-- a --> <!-- b\n# Heading\n@AGENTS.md\n-->`, `<!-- note --> \`\`\`\n@AGENTS.md\n`), `setup.py:437-459` (`See <!-- note and \`@AGENTS.md\``, `See <!--> and \`@AGENTS.md\``), `setup.py:319` (`-   Item\n<!-- c -->\n    @AGENTS.md\n` in `CLAUDE.md`).
- **Other changed paths:** `hook_setup.py`, `devtools/build_plugins.py`, `devtools/sync.py`, `rules_check.py`, `phase_tool.py`, `codex_gate.py`, `.devtools/ontology-policy.json` (grace/1, mappings retained), plugin version `0.1.104` across `PLUGIN_VERSION` and both `plugin.json` files, byte-identical `hook_setup.py`/`prompt.py`/`setup.py` across `skills/` and `plugins/dvtm|dvtp`, and updated docs/examples.

### Missing Coverage & Could Not Check

- **Could not execute** pytest, `build_plugins.py --check`, `components_index.py --check --strict`, or inspect files outside the packet (e.g., `.claude-plugin/marketplace.json`, `.planning/` evidence).
- **Deferred live coverage:** All 40 native Claude Code Gate D slots remain pending; Codex Gate D rehearsal ran on `0.1.94`, not `0.1.104`.
- **Missing offline tests:** Escaped double quotes in `frontmatter`, malformed `#junk` / `[A # comment]` / `[ ]` / `["Gate [1]"]`, non-`1` ordered list interruption of `-` lists, `AGENTS.md` `<!--` list termination, `[guide](@AGENTS.md "Title")`, `\\\n` / `<a\>b>` / `[ ]` link definitions, and `<!--> @AGENTS.md -->`.

VERDICT: CHANGES_REQUESTED
