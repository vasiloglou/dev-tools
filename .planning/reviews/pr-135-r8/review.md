### Findings

1. **CRLF `ROADMAP.md` bypasses pending roadmap guard and context (`skills/workflow-routing/scripts/prompt.py:95`)**
   - `re.findall(r"^- \*\*Status:\*\*[ \t]*(\S+)[ \t]*$", block, re.M)` does not match `\r\n` because `$` matches before `\n`, `(\S+)` stops at `\r`, and `[ \t]*` excludes `\r`.
   - **Reproducer:** Committed `.planning/ROADMAP.md` containing `"## Phase 1: T\r\n- **Status:** context_approved\r\n"`. `roadmap_facts()` returns `UNKNOWN` (expected `("01", "context_approved")`), so `context()` emits `unknown` and `roadmap_gate()` returns `None` instead of denying implementation writes.

2. **Empty, commented, or `null` `registered_branches` breaks roadmap guard (`skills/workflow-routing/scripts/prompt.py:67-69,106-107,231-234`)**
   - **Reproducer A:** `STATE.md` with `phase_branch: main`, `phase_status: context_approved`, and `registered_branches:` (empty) or `registered_branches: {"01":["other"]} # note` (comment unstripped at line 67). `json.loads()` raises `ValueError`; `roadmap_gate()` returns `None`, bypassing a pending gate.
   - **Reproducer B:** `registered_branches: null` (or `[]`). `branches.get(phase, [])` raises `AttributeError`, uncaught at line 233; `main()` exits `1` (`onFailure: "block"`), blocking even planning edits.

3. **Milestone ruling diff check is unanchored and breaks on legal whitespace (`skills/workflow-routing/scripts/prompt.py:303-312`)**
   - **Reproducer A (approval-binding bypass):** Commit `C1` commits `## Phase 3 delegated approval` with `Under auto=true, approve phase 3 spec SHA-256 <digest>.`. Commit `C2` (`docs(phase-3): revoke`) leaves that section untouched and quotes that exact line under `## Notes`. Lines 306-311 search the whole `auto-intake.md` diff without verifying the hunk belongs to the approval section, returning `""` (allow) instead of denying.
   - **Reproducer B (false denial):** Newly committed ruling with trailing Markdown break spaces (`<digest>.  `) or leading indent (`  Under auto=true...`). Line 303 `.strip()` removes those spaces from `lines`, so `additions` mismatches `git show`, denying a valid ruling.

4. **Markdown parsing breaks `CLAUDE.md` imports and `AGENTS.md` fences (`skills/workflow-routing/scripts/setup.py:300-317,338-352`)**
   - **Reproducer A (`claude_imports`, lines 338-352):** `CLAUDE.md` line ``Use \` and `@AGENTS.md` for syntax.\n``. The escaped backtick pairs with the opening backtick of `` `@AGENTS.md` ``, exposing `@AGENTS.md` as visible. `setup.py apply` omits `@AGENTS.md` (leaving Claude unrouted) or errors with ambiguous imports. Multi-line code spans and blockquoted fences (`> \`\`\`md\n> @AGENTS.md\n> \`\`\``) fail similarly.
   - **Reproducer B (`instruction_lines`, lines 300-309):** `AGENTS.md`/`CLAUDE.md` containing `- \`\`\`md\n  @AGENTS.md\n  \`\`\`\n`. Line 305 checks `line.startswith(b" " * list_indent)` instead of stripping `item.end()`, so the opening fence is missed, `@AGENTS.md` is yielded, and the closing fence triggers `Conflict: close the Markdown code fence`.

5. **Workspace alias normalization misses Codex absolute paths and canonical-`cwd` aliases (`skills/workflow-routing/scripts/prompt.py:369-376`)**
   - **Reproducer:** Symlink `/tmp/alias -> /private/tmp/repo`; Codex `apply_patch` with `cwd="/tmp/alias"` and `*** Update File: /tmp/alias/.planning/ROADMAP.md` (or Claude with canonical `cwd` and alias `file_path`). Denied as outside worktree despite `docs/adopt.html` stating planning edits may use a workspace alias.

6. **`sync.py` emits broken `skill_root` for `source = "skills"` (`devtools/sync.py:172-185`)**
   - **Reproducer:** `source = "skills"`, `dest = ".agents/skills"` (used in `tests/test_sync.py:1915`). `gates.json` lands at `.agents/skills/phase/process-phase/scripts/gates.json`, but `skill_root` renders `.agents/skills`, referencing nonexistent `.agents/skills/process-phase/scripts/phase_tool.py`.

7. **Codex Gate C `guard_denial` classifier ignores event, status, and entry kind (`tests/workflow_routing/run_write_guard.py:229-236`)**
   - **Reproducer:** Codex `PreToolUse` `hook/completed` with `status: "failed"` and `entries: [{"kind": "error", "text": "dev-tools: write guard could not verify its inputs"}]` (or a `userPromptSubmit` entry containing `"dev-tools:"`). Unlike Claude (lines 224-228) and `rehearsal_events.py:578-580`, Codex sets `guard_denial: True`.

*(Style/consistency: `setup.py:73-78` omits `unique_object` used by `prompt.py:157`; `rehearsal_events.py:308` hardcodes `("rg", "/opt/homebrew/bin/rg")` instead of `utility()`.)*

### Verified

- **Delivery & parity:** `devtools/PLUGIN_VERSION` and both `plugin.json` manifests are `0.1.95`; blob hashes for `setup.py`, `hook_setup.py`, `prompt.py`, `rules_check.py`, `codex_gate.py`, `phase_tool.py`, and `openai.yaml` match across `skills/` and `plugins/{dvtp,dvtm}`.
- **Ontology policy:** `.devtools/ontology-policy.json` switches to `devtools-ontology-grace/1` (issue #126) without deleting `.devtools/ontology/mappings.json`.
- **Standing-check matchers audited:** `prompt.py` (`frontmatter`, `roadmap_facts` status/branches, `milestone_facts`, `milestone_gate` heading/ruling/diff, `patch_targets`, `native_targets`), `setup.py` (`instruction_lines`, `section_offsets`, `claude_imports`), `sync.py` (`desired_files` `skill_root`), `build_plugins.py` (`REWRITES`), `run_write_guard.py` (`native_events`), `rehearsal_events.py` (`shell_groups`, `command_facts`, `external_mutation`), tested conceptually on CRLF, YAML comments/`null`/empty scalars, escaped backticks, blockquotes, list-opening fences, symlink aliases, `source="skills"`, and failed Codex hooks.

### Missing Coverage

- All 40 native Claude Gate D rehearsal slots remain pending (documented in `README.md` and `docs/adopt.html`).
- Offline tests lack: CRLF `ROADMAP.md`; empty/null/commented `registered_branches`; unanchored milestone diff/whitespace rulings; escaped backticks, multiline code spans, blockquoted fences, and list-line fences in `AGENTS.md`/`CLAUDE.md`; Codex alias paths in `apply_patch`; verifying rendered `skill_root` targets exist for `source="skills"`; Codex non-blocked/failed entries in `run_write_guard.native_events`.

### Could Not Check

- Static packet review only (no commands executed): could not run pytest suites, `build_plugins.py --check`, `components_index.py --check --strict`, `ontology_admission.py`, or inspect unchanged files outside the diff (e.g., `.claude-plugin/marketplace.json`, `.devtools/ontology/mappings.json`).

VERDICT: CHANGES_REQUESTED
