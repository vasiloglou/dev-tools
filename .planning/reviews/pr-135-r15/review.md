<!-- Edited by review_tool.py sanitize: 1 temporary local file link(s) replaced with chunk names. The reviewer's words are otherwise unchanged; run.json holds the SHA-256 of the original. -->
### Round 14 Re-check
The exact round-14 examples no longer reproduce (`gate: # note`, `gate: '# note' # comment`, simple HTML comments, single-line/next-line reference definitions, and `Read @AGENTS.md.`). However, the added matchers in `setup.py` and `prompt.py` remain fitted to those examples and fail on valid inputs.

### Concrete Defects

1. **Unclosed inline `<!--` aborts code-span stripping** — `skills/workflow-routing/scripts/setup.py:433-454` (`claude_imports`). When `line.find(b"-->", token.end()) < 0`, line 445 executes `break` instead of `continue`, leaving the rest of the paragraph unstripped of backtick spans.
   - *Reproducing input (`CLAUDE.md`):* ``See <!-- note and `@AGENTS.md`\n`` (or ``See <!--> and `@AGENTS.md`\n``).
   - *Actual vs expected:* Matches `@AGENTS.md` inside backticks, omitting the needed `@AGENTS.md` import (or exiting 1 with `ambiguous AGENTS.md imports` if a real import also exists). Should skip only the unclosed `<!--` and strip the code span.

2. **Post-`-->` text re-enters block matchers and misses a second `<!--`** — `skills/workflow-routing/scripts/setup.py:353-367` (`instruction_lines`). A single `if` strips through the first `-->`, clears `paragraph`, runs `.lstrip(b" ")`, and falls through into fence/heading/reference parsing.
   - *Reproducing inputs (`CLAUDE.md`):*
     - ``<!-- note --> ```\n@AGENTS.md\n`` → enters fence mode and exits 1 (`setup.py:378-379`, unclosed fence).
     - ``<!-- note --> ```md\n@AGENTS.md\n```\n`` → swallows active standalone `@AGENTS.md` as fenced code and appends a duplicate import.
     - `<!-- a --> <!-- b\n# Heading\n@AGENTS.md\n-->\n` → misses the second `<!--`, splits at `# Heading`, and matches `@AGENTS.md` inside the comment.

3. **Reference-definition regex rejects legal CommonMark §4.7 forms** — `skills/workflow-routing/scripts/setup.py:406-414` (`claude_imports`). `reference` forbids `\n` in labels and forbids `\n` and escaped delimiters in titles.
   - *Reproducing inputs (`CLAUDE.md`):* `[shared\nguide]: @AGENTS.md\n`, `[g]: @AGENTS.md "See \"g\""\n`, or `[g]: page.md "See\n@AGENTS.md"\n`.
   - *Actual vs expected:* `reference.match` returns `None`, falsely matching `@AGENTS.md` as an active import instead of consuming the definition.

4. **HTML comments fail to terminate list containers** — `skills/workflow-routing/scripts/setup.py:316-327` (`instruction_lines`). The lazy-continuation check omits `<!--`, keeping list indentation open across a column-0 HTML comment; container exit also fails to reset `comment`.
   - *Reproducing input (`CLAUDE.md`):* `-   Item\n<!-- c -->\n    @AGENTS.md\n` → strips 4 spaces from an indented code block and falsely treats `@AGENTS.md` as active.

5. **Quoted space-hash in inline `gates` list truncated; loose quote-comment grammar** — `skills/workflow-routing/scripts/prompt.py:73-79,164-166` (`frontmatter`, `milestone_facts`). Because line 73 only checks `scalar.startswith(("'", '"'))`, `gates: ["Gate #1"]` enters line 78 (`re.sub(r"\s+#.*$", "", value)`) and is truncated to `["Gate`, degrading a bound record to `unknown`. Line 74 also uses `\s*(?:#.*)?` (accepting malformed `"plan_approved"#junk`) and omits `''` unescaping for single-quoted non-`registered_branches` scalars (e.g., `phase_branch: 'feat/bob''s'`).

### Unsupported Extensions vs Defects
- `setup.py:454` (`(?<![\w@/])@(?:\./)?AGENTS\.md(?![\w./-])`) still matches non-period punctuation (`@AGENTS.md,`, `@AGENTS.md:`, `@AGENTS.md?`, `(@AGENTS.md)`) and inline links (`[g](@AGENTS.md)`). Without a Claude Code 2.1.322 probe on those forms, treat as unverified extensions rather than confirmed defects.

### What Was Verified
- Reviewed question.txt, all four specs (`phase-1-spec.md`–`phase-4-spec.md`), and every changed path outside `.planning/`.
- Verified plugin version `0.1.103` across `devtools/PLUGIN_VERSION` and both `plugin.json` manifests, blob-hash parity between `skills/` and `plugins/{dvtm,dvtp}/` for changed Python scripts, and `.devtools/ontology-policy.json` preserving `mappings` under `devtools-ontology-grace/1` (#126).
- Matchers traced: `prompt.py:frontmatter` (`gate: # note`, `gate: '# note' # comment`, `gates: ["Gate #1"]`, `"plan_approved"#junk`, `'feat/bob''s'`, quoted/plain `registered_branches`), `prompt.py:milestone_gate` (`+c,0` hunks), `setup.py:instruction_lines` & `claude_imports` (all inputs above plus `Read @AGENTS.md.`), `devtools/sync.py:desired_files` (`skills`, `skills/phase`, file/subdir entries), and `devtools/build_plugins.py:REWRITES`/`shipped`.

### Could Not Check & Missing Coverage
- Could not run `pytest`, `build_plugins.py --check`, `components_index.py --check --strict`, inspect `.claude-plugin/marketplace.json`, or probe Claude Code 2.1.322 live.
- **Deferred harness coverage (not regressions):** All 40 Gate D native Claude Code slots (`routine-fix`, `ambiguous-write`, etc.) and Gate C native Claude write-guard runs remain pending; Gate D's 40 Codex slots were captured on `0.1.94`, not re-run on `0.1.103`.
- **Missing test coverage:** Offline tests for the five reproducing input classes above, plus probed behavior for non-period punctuation and inline link targets in `CLAUDE.md`.

VERDICT: CHANGES_REQUESTED
