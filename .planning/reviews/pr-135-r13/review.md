<!-- Edited by review_tool.py sanitize: 7 temporary local file link(s) replaced with chunk names. The reviewer's words are otherwise unchanged; run.json holds the SHA-256 of the original. -->
### Verification of Round 11–12 Markdown Repairs

None of the six reported Markdown failures from rounds 11–12 reproduce in the current bytes of `skills/workflow-routing/scripts/setup.py:290-414` (part0_20.txt). All six categories trace cleanly through `tests/test_workflow_routing_setup.py:868-916` (part0_26.txt):

- **Thematic breaks** (`setup.py:303,317,332,361`; tests `876-879,895`): `thematic` runs before `bullet`/`quote` at every depth, closing paragraphs (`***`, `___`, `* * *`, `_ _ _`, `- - -`) so following 4-space lines stay indented code and unclosed backticks do not span breaks.
- **Empty items + blank + indented code/routing examples** (`setup.py:296,310,329,340-346`; tests `880-881,886-888,909-916`): `empty_item` closes the container on an immediately following blank line, keeping `-\n\n    @AGENTS.md`, `10.\n\n    ~~~md\n    @AGENTS.md`, and `-\n\n    <!-- dev-tools workflow routing -->...` as indented code without triggering unclosed-fence or delimiter conflicts.
- **List/quote fence exits** (`setup.py:324-327,350-357`; tests `882-885`): container exit clears `fence = None` (blank lines exit quotes and continue list items), handling `> ```md\n> example\n\n@AGENTS.md`, `> ~~~md\n> example\n\n> @AGENTS.md`, `- ~~~md\n  example\n@AGENTS.md`, and `- ~~~md\n\n  @AGENTS.md\n  ~~~`.
- **Lazy paragraph continuation** (`setup.py:315-321,359`; tests `889-891,898`): non-interrupting lines continue quoted/list paragraphs (`lazy = True`) so `> Use `code\n@AGENTS.md` here.`, `- Use `code\n@AGENTS.md` here.`, and `> Note\n    @AGENTS.md` preserve paragraph membership while blocking lazy Setext underlines (`> Use `code\n===\n@AGENTS.md` here.`).
- **Ordered siblings** (`setup.py:299-300,316,337`; tests `896-897`): `bullet` closes list containers on siblings (`1. Use `code\n2. @AGENTS.md`` -> active), while `interrupting_item` prevents top-level `2.` from interrupting a paragraph (`Use `code\n2. @AGENTS.md`` -> inactive).
- **Setext underlines** (`setup.py:359-363`; tests `892-894,898`): `underline` requires `paragraph and not lazy`, so standalone `===` and `--` start paragraphs (`active=True`), `Title\n===` ends the paragraph (`active=False`), and lazy `===` does not underline.

### Findings

1. **Low / non-blocking (`standing_check`) — leading-zero start-1 ordered list interruption** (`skills/workflow-routing/scripts/setup.py:300`, part0_20.txt): `interrupting_item` matches `1[.)]` rather than `0{0,8}1[.)]`. On legal CommonMark input `Use `code\n01. @AGENTS.md`\n` (start value `1` interrupts paragraphs per CommonMark §5.2), `setup.py:337` keeps `paragraph=True`, `claude_imports` pairs backticks across `01.`, and `apply` appends a duplicate `@AGENTS.md` instead of preserving `CLAUDE.md`.
2. **Speculative extensions (not regressions)**: `section_offsets` (`setup.py:369-381`) skips code blocks but not multi-line inline code spans wrapping a standalone delimiter line (`Example:\n`\n<!-- dev-tools workflow routing -->\n`\n`), and `claude_imports` does not ignore HTML comments (`<!--\n@AGENTS.md\n-->`).

### Missing Coverage

- **Offline Markdown test gaps** (`tests/test_workflow_routing_setup.py:868-916`): Setext H2 (`--` / `-`) after a paragraph; `)` ordered markers and `01.` interruption; thematic breaks inside containers (`> ***`, `- ***`) and `---` exiting a quote/list; nested empty items (`> -\n>\n>     @AGENTS.md`, `- -\n\n    @AGENTS.md`); fence exit before a routing section in `AGENTS.md`; lazy `--` after a quote/list paragraph.
- **Previously deferred live coverage** (not a regression; accurately documented in `README.md` and `docs/adopt.html`): all 40 native Claude Code Gate D slots remain pending; the 40 Codex slots were recorded on `0.1.94`, before the `0.1.101` offline repairs.

### What Was Verified

- Read all four specs (part1_00.txt–part4_00.txt) and all 34 diff chunks (part0_00.txt–part0_33.txt).
- Verified version `0.1.101` across `devtools/PLUGIN_VERSION`, `plugins/dvtm`, and `plugins/dvtp`, plus exact Git blob parity between `skills/` and generated `plugins/` for `setup.py` (`c3a35a08`), `prompt.py` (`396ef3fb`), `hook_setup.py` (`caf7df1a`), `rules_check.py` (`28f06f1d`), `phase_tool.py` (`a9ed2d1a`), and `codex_gate.py` (`d5226a17`).
- Verified `.devtools/ontology-policy.json` (`devtools-ontology-grace/1` for `#126`, retaining `mappings`), `devtools/build_plugins.py`, `devtools/sync.py`, `examples/*.devtools.toml`, `README.md`, `docs/adopt.html`, `docs/milestone.html`, `.devtools/components/*`, `.devtools/reach-evidence.json`, and tests.
- **Matchers statically traced**: `setup.py` (`quote`, `bullet`, `interrupting_item`, `heading`, `opener`, `thematic`, `underline`, `claude_imports` backtick pairing) on `Title\n-\n    @AGENTS.md`, `> Use `code\n--\n@AGENTS.md``, `> ```md\n> x\n```\n@AGENTS.md`, `-\t\t@AGENTS.md`, `` \``a`` @AGENTS.md `b` ``, `Use `code\n01. @AGENTS.md``; `prompt.py` (`frontmatter`, `registered_branches`, `milestone_gate` hunk regex including `+N,0`, `patch_targets`, `native_targets`); `hook_setup.py` (`document`, `known_group`, `reconcile`); `sync.py` (`desired_files` whole-tree rewrite); `build_plugins.py` (`REWRITES`, `shipped`).

### What Could Not Be Checked

- No commands could be executed: pytest suites, `devtools/build_plugins.py --check`, `components_index.py --check --strict`, and live harness runs were not run.
- Files outside the supplied diff (e.g., `.claude-plugin/marketplace.json` and `.planning/` evidence files) were not inspected.

VERDICT: APPROVE
