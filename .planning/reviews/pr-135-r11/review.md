### Verification of Reported Findings

None of the previously reported failures reproduce on these bytes; all `test_pr135_*` cases match the implementations:

- **Markdown block/container boundaries** (`skills/workflow-routing/scripts/setup.py:290-377`; `tests/test_workflow_routing_setup.py:831-841,869-883`):
  - *Unmatched backticks in separate list items* (`- Note \`one\n  - @AGENTS.md\n- Note \`two\n`), *quote paragraphs* (`> First \`a\n>\n> @AGENTS.md\n>\n> Second \`b\n`), and *headings* (`# Title \`note\n@AGENTS.md\n## Heading \`again\n`): each resets `paragraph = False` and emits `block_start = True`, so `claude_imports` inserts `\n\n` and splits blocks before pairing backticks.
  - *Indented code after a heading* (`# Example\n    @AGENTS.md\n`): heading sets `paragraph = False`, so the 4-space-indented line is skipped at line 323.
  - *Tab list* (`-\tShared rules:\n\n    @AGENTS.md\n`): `expandtabs(4)` yields `b"-   "` (width 4), matching `    @AGENTS.md` after the blank line.
  - *Quote nested under an ordered item with backticks or tildes* (`10. Outer\n    > ```md` / `~~~md`): `containers` stacks `[4, None]`, strips both prefixes, and tracks both fence characters.
- **Double-quoted & other branch registrations / lifecycle** (`skills/workflow-routing/scripts/prompt.py:56-73,83-123,237-278`; `tests/test_workflow_routing_guard.py:277-304,351-365,409-418`): `frontmatter` preserves raw `registered_branches` (unquoting single-quoted YAML scalars); `roadmap_facts` decodes plain JSON, single-quoted JSON, and double-quoted JSON strings (`raw_decode` + `json.loads` when `isinstance(branches, str)`) with optional `#` comments. Later statuses (`plan_approved`..`complete`), CRLF `ROADMAP.md`, and detached `HEAD` abstention all trace cleanly.
- **Approval anchoring** (`skills/workflow-routing/scripts/prompt.py:281-331`; `tests/test_workflow_routing_guard.py:318-334,368-379`): `milestone_gate` validates wrapped lines, backticked digests, CRLF, and exact hunk line coverage (`offset <= first` and `first + len(lines) <= offset + size`), rejecting quoted approvals elsewhere in `auto-intake.md`.
- **Workspace alias** (`skills/workflow-routing/scripts/prompt.py:366-399`; `tests/test_workflow_routing_guard.py:306-315,382-391`): normalizes only an outer checkout alias (`reversed(path.parents)`), while still rejecting symlinks inside the worktree.
- **Component index, sync targets & plugins** (`skills/components/scripts/rules_check.py:252-254,299-308`; `devtools/sync.py:109-121,172-216`; `devtools/build_plugins.py:57-58,186-196`; `tests/test_sync.py:1918-1936`; `tests/test_plugins.py:298-301`; `tests/test_workflow_routing_setup.py:844-859`): `index_script` prefers the project index before falling back to an adjacent synced copy; `desired_files` derives `skill_root` for workflow folders, subpaths, files, and whole-tree `skills` copies; `build_plugins.py` rewrites `{{devtools:skill_root}}` and ships `0.1.99` with identical blob hashes between `skills/` and `plugins/{dvtm,dvtp}/`.
- **Denial evidence, duplicate JSON keys & policy** (`tests/workflow_routing/run_write_guard.py:213-241`; `skills/workflow-routing/scripts/hook_setup.py:43-63`; `skills/workflow-routing/scripts/setup.py:73-78`; `.devtools/ontology-policy.json:103,124-125,229`): `native_events` parses Claude JSON `permissionDecision` and Codex `preToolUse`/`blocked`/`feedback`; duplicate keys fail; ownership mappings remain with grace mode disabling dev-tools approvals.

### Non-Blocking Findings (Speculative CommonMark Extensions)

Static tracing of `instruction_lines` (`skills/workflow-routing/scripts/setup.py:290-330`) found three CommonMark corner cases outside the reported inputs (non-blocking for this zero-dependency scanner):

1. **Thematic breaks (`***` / `___`)** (`setup.py:325`): `"***\n    @AGENTS.md\n"` leaves `paragraph = True`, so `claude_imports` returns 1 import instead of 0 (omits `@AGENTS.md`); `"Note \`one\n***\n@AGENTS.md\n***\nNote \`two\n"` pairs backticks across `***`, returning 0 imports instead of 1.
2. **Empty-first-line list items** (`setup.py:298`): `bullet` requires a trailing space, so `"10.\n    ~~~md\n    @AGENTS.md\n    ~~~\n"` yields lines 2–4 as paragraph text (returns 1 import instead of 0), and `"-\n    @AGENTS.md\n"` treats line 2 as indented code (returns 0 instead of 1).
3. **Container-closed fence** (`setup.py:302-310,329-330`): `"> \`\`\`md\n> example\n\n@AGENTS.md\n"` drops the quote container without clearing `fence`, raising `Conflict` instead of returning 1 import.

### Verified

Reviewed all four specs (`part1`–`part4`) and every diff path outside `.planning` (`part0_00`–`part0_32`), including docs (`README.md`, `docs/adopt.html`, `docs/milestone.html`), examples, `.devtools/*`, `devtools/*`, `skills/*`, `plugins/{dvtm,dvtp}/*`, and `tests/*`. Standing-check matchers tested statically: `instruction_lines`/`claude_imports` (above inputs + escaped backticks `` a `b\` @AGENTS.md `c` ``), `frontmatter`/`roadmap_facts` (plain/single/double-quoted JSON with `#` comments), `milestone_gate` (`@@ -3,1 +2,0 @@` deletion hunk, wrapped lines), `native_targets` (macOS `/tmp` alias, inner symlink loop), `desired_files` (nested discovery roots, `process-phase-extra` non-sibling), and `native_events` (non-denial/error payloads).

### Missing Coverage & Unchecked Items

- **Deferred live coverage** (disclosed in `README.md`, `docs/adopt.html`, `phase-4-spec.md`): all 40 native Claude Code Gate D slots and live Claude Gate C runs remain pending.
- **Offline test gaps**: no tests for the three speculative CommonMark inputs above.
- **Could not check**: could not run pytest, `devtools/build_plugins.py --check`, `components_index.py --check --strict`, or inspect unchanged repo files outside the packet (e.g., `.claude-plugin/marketplace.json`) because shell execution and external file reads were denied.

VERDICT: APPROVE
