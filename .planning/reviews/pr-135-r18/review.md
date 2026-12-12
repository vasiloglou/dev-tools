### Findings (non-blocking)

No material merge-blocking defects or user-visible regressions were found. Two minor edge cases were observed:

1. **Fixture-fitted delegated-approval regex (standing check)** — `skills/workflow-routing/scripts/prompt.py:333-335` (`milestone_gate`):
   - `pattern` requires literal unquoted `auto=true,` even though it allows backticks around `{digest}`.
   - **Input:** `## Phase 3 delegated approval\n\nUnder \`auto=true\`, approve phase 3 spec SHA-256 \`<digest>\`.` (valid Markdown matching `skills/phase/process-phase/references/specify.md:20`).
   - **Actual vs. expected:** `re.fullmatch` fails and the guard denies implementation writes as unapproved, though `skills/workflow-routing/SKILL.md:54-56` does not forbid backticking `auto=true`. Non-blocking because milestone write-guard is opt-in and documented as a narrow convention.
2. **Oversized `PreToolUse` stdin fails closed silently** — `skills/workflow-routing/scripts/prompt.py:482-496` (`main`):
   - If a Claude `Write` hook payload exceeds 1 MiB, `len(raw) <= 1024 * 1024` is false and `main()` exits `1` without calling `write_guard()` or printing a diagnostic, blocking writes under `onFailure: "block"` even when approved or outside a pending gate. Non-blocking (unlikely within normal tool-call sizes).

### Verified

- **Setup, upgrades, and adopter preservation** (`skills/workflow-routing/scripts/setup.py:97-278,472-605`, `hook_setup.py:21-208`): Plugin, sync, mixed, and single-harness routes validate plugin manifests (`>= 0.1.90`), sync receipts, shared policy paths, and effective settings (`phase_tool.py`, `review_tool.py`, `routing-planning-root.md`) before writes. Atomic writes with transition receipt (`hooks.json`) recover from interrupted applies and preserve unrelated hooks, instructions, and modes.
- **Intake authority and write gates** (`skills/route-roadmap-phase/`, `skills/phase/process-phase/agents/openai.yaml`, `setup.py:608-630`, `prompt.py:245-465`): `process-phase` remains explicit-only (`disable-model-invocation: true`, `allow_implicit_invocation: false`); `inspect` is read-only and rejects unknown flags (`--auto`).
- **Path resolution, ownership, and parity**: `devtools/sync.py:169-215`, `devtools/build_plugins.py:22-198`, `rules_check.py:250-316`, `phase_tool.py:90-106,710`, and `codex_gate.py:67` support plugin and relocated sync layouts. `.devtools/ontology-policy.json` switches to `devtools-ontology-grace/1` (#126) while keeping `mappings`. `devtools/PLUGIN_VERSION` and both `plugin.json` files are `0.1.107`; generated `plugins/dvtm` and `plugins/dvtp` hunks match `skills/` sources.
- **Matchers checked (static trace)**:
  - `prompt.py:56-96` (`frontmatter`): CRLF `STATE.md`, `phase_branch: 'feat/bob''s' # note`, `registered_branches: '{"01":["other"]}' # note`, and `{"01":["feat/issue#1"]}` parse cleanly; `gates: [PR#12]` returns `unknown` (non-blocking YAML boundary).
  - `prompt.py:333-348` (`milestone_gate`): ``Under `auto=true`, ...`` fails (finding 1); deletion hunk `@@ -5,1 +4,0 @@` evaluates `int(b"0") == 0` safely; quoted duplicate approvals elsewhere are rejected by hunk line bounds.
  - `prompt.py:355-419` (`patch_targets`, `native_targets`): `Add`/`Delete`/`Update`/`Move to`, symlinked workspace alias, and non-existent new phase plan path pass; empty context lines in `Update` fail closed.
  - `setup.py:290-469` (`instruction_lines`, `claude_imports`): CRLF `AGENTS.md`, fenced routing examples, `` `@AGENTS.md` ``, `Read @AGENTS.md.`, and `- item\n    @AGENTS.md` behave as intended; `<!-- note --> \`code\n@AGENTS.md\`` splits across blocks (non-blocking CommonMark boundary).
  - `devtools/sync.py:111-151` (`desired_files`): nested `.agents/skills/devtools/process-phase` resolves `.agents/skills/devtools`; whole-tree `source = "skills"` renders tokens, while `setup.py:168` intentionally requires flat single-workflow sibling skills.

### Missing / Deferred Coverage & Unverified Items

- **Deferred coverage (disclosed, non-blocking)**: All 40 native Claude Code Gate D slots remain pending at owner direction (`phase-4-spec.md`, `README.md`, `docs/adopt.html`). The 40 verified Codex Gate D slots ran on `0.1.94`, whereas this PR ships `0.1.107` after subsequent fixes (covered by offline pytest suites and builder dispositions).
- **Documented limitations (not defects)**: Roadmap write-guard permits only `STATE.md`, `ROADMAP.md`, `DECISIONS.md`, and `<phase>-*.md` before `plan_approved` (not Specify-step acceptance tests or `NN-TESTLOCK.json`); guard covers only root-cwd Codex `apply_patch` and Claude `Write`/`Edit`, excluding shell, MCP, `MultiEdit`, untrusted hooks, and detached HEAD.
- **Could not check**: No shell access to execute `pytest`, `devtools/build_plugins.py --check`, or `components_index.py --check --strict`; packet excludes `.planning/.../evidence/`, `.claude-plugin/marketplace.json`, and unchanged helpers (`phase_tool.py` `checkout_root`/`load_settings`, `review_tool.py` `load_runtime_settings`).

VERDICT: APPROVE
