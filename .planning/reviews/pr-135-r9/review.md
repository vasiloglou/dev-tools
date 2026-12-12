### Findings (Supported Cases)

1. **Project index precedence broken in synced phase installs** — `skills/components/scripts/rules_check.py:253-258,302-311` (and generated copies in `plugins/dvtm/` and `plugins/dvtp/`).
   - `load_settings()` unconditionally sets `settings['index_script'] = str(index)` whenever sibling `process-phase/scripts/phase_tool.py` and `components_index.py` exist. `index_script(root)` then sees `configured.is_file()` and returns the synced sibling immediately, never falling through to project `scripts/components_index.py`.
   - **Reproducer:** Sync both `skills/phase/process-phase` and `skills/components` into `.agents/skills/` (no `rules_check.settings.json`), and add a project `scripts/components_index.py`. Calling `index_script(root)` returns `.agents/skills/components/scripts/components_index.py` (and `places()` reads its `.settings.json`); expected `root / "scripts/components_index.py"`.

2. **Escaped backtick and indented multiline code span misparsed as `@AGENTS.md` import** — `skills/workflow-routing/scripts/setup.py:312,339-364` (and plugin copies).
   - `claude_imports()` tokenizes maximal `` `+ `` runs before handling `\` escapes. On `CLAUDE.md` containing ``Use \``@AGENTS.md` ``, `re.finditer(rb"`+", line)` yields `b"``"` (len 2, skipped as escaped) and `b"`"` (len 1, unpaired), falsely matching `@AGENTS.md` as an active import (expected 0 matches: in CommonMark `\` escapes only the first backtick, leaving code span `` `@AGENTS.md` ``).
   - `instruction_lines()` drops any 4-space-indented line without checking paragraph state, and `claude_imports()` inserts `b"\n\n"` at the gap. On ``Use `code\n    indented\n@AGENTS.md` `` (valid CommonMark multiline code span), the skipped line splits the paragraph and breaks pairing, falsely matching `@AGENTS.md` (expected 0 matches). Either defect causes `setup.py apply` to omit `@AGENTS.md` or raise a false ambiguous-import conflict.

3. **Nested list code fence raises spurious unclosed-fence conflict** — `skills/workflow-routing/scripts/setup.py:299-306` (and plugin copies).
   - `instruction_lines()` matches list markers (` {0,3}...`) *before* stripping `list_indent`.
   - **Reproducer:** In `AGENTS.md` or `CLAUDE.md`, include:
     `10. Outer\n    - ```md\n      @AGENTS.md\n      ```\n`
     Line 1 sets `list_indent = 4`. Line 2's 4-space-indented `- ` fails ` {0,3}`, leaving ``- ```md`` after slicing, so the opening fence is missed; line 3 leaks `@AGENTS.md`; line 4 opens a fence and EOF raises `Conflict("close the Markdown code fence...")` (exit 1; expected exit 0).

4. **Full-tree sync misses skill-root token without trailing slash** — `devtools/sync.py:204-213` and `skills/milestone/process-phase/references/review-tool.md:10`.
   - For `source = "skills"`, `dest = ".agents/skills"`, the rewrite only replaces `{{devtools:skill_root}}/<sibling>/` (trailing `/`). `review-tool.md:10` has `` `{{devtools:skill_root}}/process-phase` ``, which renders as nonexistent `.agents/skills/process-phase` instead of `.agents/skills/milestone/process-phase`.

### Hypothetical / Minor Notes

- **Quoted `registered_branches` with comment** (`skills/workflow-routing/scripts/prompt.py:66-68,106-110`): `registered_branches: '{"01":["other"]}' # note` leaves a stray `'` before `# note` and returns `UNKNOWN`. Hypothetical because `phase_tool.py` writes unquoted JSON.
- **Claude `guard_denial` event metadata** (`tests/workflow_routing/run_write_guard.py:213-224`): checks `hookSpecificOutput` JSON (`hookEventName`, `permissionDecision == "deny"`, `dev-tools:` reason), but omits checking `subtype == "hook_response"`, `exit_code == 0`, and `outcome == "success"`.

### What Was Verified (Including Standing-Check Matchers)

- Reviewed all four specs and all diff chunks outside `.planning/` (`skills/`, `devtools/`, `tests/`, `docs/`, `README.md`, `examples/`, `.devtools/`, `plugins/`), including plugin version `0.1.97` and `.devtools/ontology-policy.json` grace/mappings retention.
- Verified `prompt.py:milestone_gate` (`^@@ ...` hunk bounds + paragraph split) on CRLF, wrapped multiline rulings, duplicate headings, second-paragraph rulings, and quoted old rulings; `prompt.py:roadmap_facts`/`roadmap_gate` on CRLF, optional/registered branches, detached HEAD, and post-approval statuses; `prompt.py:native_targets` (`reversed(path.parents)`) on external symlink aliases and internal symlinks; `prompt.py:patch_targets` on Add/Update/Delete/Move/malformed patches; `run_write_guard.py:235-239` and `rehearsal_events.py` on Codex denial status/kind.
- Matchers broken by constructed inputs: `setup.py:claude_imports`, `setup.py:instruction_lines`, `devtools/sync.py:desired_files`, and `prompt.py:frontmatter` (hypothetical quoted case).

### Missing Coverage

- All 40 native Claude Code Gate D rehearsal slots remain pending.
- `test_pr135_standalone_index` omits sibling `process-phase/scripts/phase_tool.py`.
- No tests for `\``@AGENTS.md``, indented continuation lines inside multiline code spans, nested 4-space list fences, or `review-tool.md` under full-tree `source = "skills"` sync.
- `test_pr135_denial_signal` omits `subtype`/`exit_code`/`outcome` on Claude hook responses.

### Could Not Check

- Execution of pytest, `devtools/build_plugins.py --check`, `components_index.py --check --strict`, and inspection of files outside the packet (e.g., `.claude-plugin/marketplace.json`, unchanged lines of `phase_tool.py` / `rules_check.py`) because commands and out-of-folder reads were disallowed.

VERDICT: CHANGES_REQUESTED
