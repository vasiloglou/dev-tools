### Blocking Coverage Issue: Supplied Packet Truncated

The supplied packet in `.planning/reviews/pr-135-r6/diff.patch` is truncated mid-hunk at `plugins/dvtm/skills/review-pr/SKILL.md` (`<truncated 638176 bytes>`). Only the first portion of the diff (~25 of the 113 changed paths) is present; the remaining ~88 changed paths—including all of `skills/workflow-routing/`, `skills/route-roadmap-phase/`, `skills/phase/process-phase/`, `plugins/dvtp/`, and all test files—plus all four specs are missing from the packet. This alone prevents approving the PR's claims, in addition to the concrete defects found in the visible portion below.

---

### Findings

#### 1. `devtools/sync.py:172-181` — `skill_root` default breaks on valid workflow-folder, full-skills, and subpath sync entries (Standing Check: code fitted to per-skill fixture layout)

In `desired_files`:
```python
routed = {"phase", "milestone", "route-roadmap-phase", "workflow-routing", "components"}
source_parts = Path(entry["source"]).parts
if source.is_dir() and len(source_parts) >= 2 and source_parts[0] == "skills" and source_parts[1] in routed:
    parent = Path(dest).parent.as_posix()
    discovery = (".agents/skills", ".codex/skills", ".claude/skills")
    if any(Path(parent).is_relative_to(base) for base in discovery):
        defaults["skill_root"] = parent
    else:
        defaults["skill_root"] = ".claude/skills"
```

This assumes every `[[sync]]` entry maps a single skill directory directly under `<discovery>/<skill>`. Legal `sync.py` configurations fail as follows (static trace):

- **Workflow-folder sync to Codex discovery root** (`source = "skills/phase"`, `dest = ".agents/skills"` or `source = "skills/milestone"`, `dest = ".codex/skills"`):
  - `source_parts` is `("skills", "phase")` (`len == 2`, `source_parts[1] in routed`), so the branch runs.
  - `parent = Path(".agents/skills").parent.as_posix()` evaluates to `".agents"`.
  - `Path(".agents").is_relative_to(base)` is `False` for all three bases in `discovery`.
  - **Actual:** `defaults["skill_root"]` becomes `".claude/skills"`, rewriting every `{{devtools:skill_root}}` token inside skills delivered to `.agents/skills/<skill>/` to `.claude/skills`.
  - **Expected:** `".agents/skills"` (or `".codex/skills"`).
- **Subpath sync inside a skill** (`source = "skills/phase/process-phase/scripts"`, `dest = ".agents/skills/process-phase/scripts"`):
  - `parent` is `".agents/skills/process-phase"`.
  - `Path(".agents/skills/process-phase").is_relative_to(".agents/skills")` is `True`, and the code assigns `parent` rather than the discovery root.
  - **Actual:** `defaults["skill_root"]` becomes `".agents/skills/process-phase"`.
  - **Expected:** `".agents/skills"`.
- **Whole `skills` tree sync** (`source = "skills"`, `dest = ".agents/skills"`):
  - `len(source_parts) == 1 < 2`, so `defaults` remains `{}`.
  - **Actual:** `fill_tokens` (`devtools/sync.py:116-119`) raises `SyncError: ... needs values for: skill_root` on any skill file containing `{{devtools:skill_root}}`.
  - **Expected:** `defaults["skill_root"] = ".agents/skills"`.
- **Unnormalized relative `dest`** (`source = "skills/workflow-routing"`, `dest = "sub/../.agents/skills/workflow-routing"`):
  - `Path(dest).parent` is `Path("sub/../.agents/skills")` (not collapsed), so `is_relative_to(".agents/skills")` is `False` even though `inside(project, dest)` resolves inside `.agents/skills/`.
  - **Actual:** falls back to `".claude/skills"`.
  - **Expected:** `".agents/skills"`.

#### 2. `plugins/dvtm/skills/components/scripts/rules_check.py:252-257` — Sibling `components_index.py` auto-resolution is gated on `phase_tool.py` existing

In `load_settings`:
```python
sibling = Path(__file__).resolve().parents[2] / 'process-phase/scripts/phase_tool.py'
if sibling.is_file():
    settings['phase_script'] = str(sibling)
    index = Path(__file__).resolve().with_name('components_index.py')
    if index.is_file():
        settings['index_script'] = str(index)
```

- **Concrete input:** A Codex-synced **milestone** repository (or any synced repository installing `components` at `.agents/skills/components/` without the phase workflow's `process-phase/scripts/phase_tool.py`), invoking `rules_check.py` without an explicit `index_script` in settings.
- **Static trace:** `sibling` resolves to `<repo>/.agents/skills/process-phase/scripts/phase_tool.py`, which does not exist in the milestone workflow (`dvtm` only ships `review_tool.py` under `process-phase`, not `phase_tool.py`). Because lines 255-257 are nested inside `if sibling.is_file():`, `settings['index_script']` is never updated to `<repo>/.agents/skills/components/scripts/components_index.py` and remains at `DEFAULT_SETTINGS['index_script']`.
- **Expected:** Sibling `components_index.py` discovery should be independent of whether `phase_tool.py` is present (`if index.is_file():` unindented out of `if sibling.is_file():`).
- *(Caveat: `DEFAULT_SETTINGS` and `read_facts` are outside the visible hunk of `rules_check.py`, so the downstream failure mode depends on `DEFAULT_SETTINGS['index_script']`; however, the nesting is strictly inconsistent with resolving the component index beside the delivered skill across non-phase synced layouts.)*

#### 3. `devtools/build_plugins.py:57-58, 145-146` — `VALUES["skill_root"]` rewrite pattern omits shipped skills `commit-checks` and `review-panel` (Standing Check: literal allowlist)

In `devtools/build_plugins.py`:
- Lines 57-58 set `VALUES = {"skill_root": ".claude/skills", "planning_dir": ".planning"}`.
- Lines 145-146 rewrite `.claude/skills/(process-phase|phase-tests|components|coders|start-milestone|process-milestone|review-pr|handle-issue|dev-handoff|dev-takeover|disk-cleanup|workflow-routing|route-roadmap-phase)\b` to `${CLAUDE_PLUGIN_ROOT}/skills/\1`.

- **Concrete input:** A skill file containing `{{devtools:skill_root}}/commit-checks/scripts/check.py`, `{{devtools:skill_root}}/review-panel/SKILL.md`, or a bare `{{devtools:skill_root}}` reference (e.g., documenting where installed skills live). Both `commit-checks` and `review-panel` are shipped in both `dvtp` and `dvtm` (`devtools/build_plugins.py:74, 78, 112, 116`).
- **Static trace:** Token substitution produces `.claude/skills/commit-checks/scripts/check.py` (or `.claude/skills/review-panel/SKILL.md`), which does **not** match line 145 and is left as `.claude/skills/...` inside the built plugin instead of `${CLAUDE_PLUGIN_ROOT}/skills/...`.
- *(Note: Because the skill markdown sources are in the truncated portion of the diff, I could not verify whether any currently shipped skill file hits this gap today, but the matcher itself does not cover the full set of shipped plugin skills.)*

#### 4. `README.md:281-285` and `docs/adopt.html:701-705` — Supported Claude Code end-to-end rehearsal coverage is incomplete

Both documents explicitly state:
> "The installed-artifact rehearsal verified all 40 Codex cases on plugin version 0.1.94, including prompt context and intercepted writes in write-capable worktrees. All 40 native Claude Code cases remain pending, including every routine-fix and ambiguous-write case. Both callback adapters were tested offline."

While this is transparently disclosed in docs, it is an open verification gap against the PR claims for supported workflows ("Developers can use ordinary prompts...", "Native prompt hooks supply worktree context, and write guards protect pending approvals on supported tools").

---

### What Was Verified

From the visible portion of `.planning/reviews/pr-135-r6/diff.patch`:
- **Version metadata (`devtools/PLUGIN_VERSION:1`, `plugins/dvtm/.claude-plugin/plugin.json:3`):** Bumped from `0.1.91` to `0.1.94` (partial verification of claim 5; `dvtp` and `marketplace.json` were truncated).
- **Ownership policy (`.devtools/ontology-policy.json:102, 122-124, 229`):** Retains `"mappings": ".devtools/ontology/mappings.json"` and switches `"format"` to `"devtools-ontology-grace/1"` with `"owner": "vasiloglou"`, `"reason": "Owner disabled component ownership approvals for dev-tools. See issue #126."`, and `"valid_until": "9999-12-31"` (partial verification of claim 4; enforcement code was not in the visible diff).
- **Catalog, receipts, decisions, and reach evidence (`.devtools/components/*`, `.devtools/reach-evidence.json`):** Valid JSON in the six decision and six receipt files; `COMPONENTS.md`, `graph.md`, and `modules/*.md` register `routing.setup` and `routing.prompt`.
- **Examples and docs (`README.md:225-290`, `docs/adopt.html:626-706`, `docs/milestone.html`, `examples/{phase,milestone}-project.devtools.toml`):** Consistent preview/apply commands and synced skill entries; `plugins/dvtm/skills/{dev-handoff,dev-takeover,handle-issue,process-milestone,process-phase}/SKILL.md` and `routing-planning-root.md` reviewed.
- **Standing-check matchers tested by static trace:**
  1. `devtools/sync.py:173-181` (`Path(entry["source"]).parts` + `Path(dest).parent` + `is_relative_to`): tested with `source="skills/phase", dest=".agents/skills"`; `source="skills/phase/process-phase/scripts", dest=".agents/skills/process-phase/scripts"`; `source="skills", dest=".agents/skills"`; and `source="skills/workflow-routing", dest="sub/../.agents/skills/workflow-routing"` -> **Defect (Finding 1)**.
  2. `devtools/build_plugins.py:145-146` (`REWRITES` regex for `.claude/skills/(...)`): tested with `{{devtools:skill_root}}/commit-checks/scripts/check.py` and `{{devtools:skill_root}}/review-panel/SKILL.md` -> **Defect (Finding 3)**.
  3. `devtools/build_plugins.py:187-193` (`shipped()` literal folder allowlist for `agents/openai.yaml`): tested with `skills/milestone/process-phase/agents/openai.yaml` and `skills/workflow-routing/agents/openai.yaml` -> excluded by design per `COMPONENTS.md` ("preserves selected Codex invocation metadata for roadmap execution and intake"); style/scope observation only without the specs.
  4. `devtools/sync.py:109-121` (`fill_tokens` with `defaults`): tested with explicit override in `values`, missing token, and unused-value accounting (`used |= keys`) -> handles overrides and missing tokens cleanly.

---

### What Could Not Be Checked

- **638,176 bytes of `.planning/reviews/pr-135-r6/diff.patch` after `plugins/dvtm/skills/review-pr/SKILL.md`**, which omits roughly 88 of the 113 changed paths, including:
  - `skills/workflow-routing/scripts/setup.py`, `hook_setup.py`, `prompt.py`, and `SKILL.md` (claims 1, 2, 3, and all standing-check parsing/regexes inside them such as `instruction_lines`, `section_offsets`, `claude_imports`, `frontmatter`, `patch_targets`, `native_targets`, `roadmap_gate`, `milestone_gate`).
  - `skills/route-roadmap-phase/**` (including `agents/openai.yaml`).
  - `skills/phase/process-phase/scripts/phase_tool.py`, `codex_gate.py`, and `agents/openai.yaml`.
  - Source `skills/components/scripts/rules_check.py` and `plugins/dvtp/**` (including `dvtp` `plugin.json` version `0.1.94`, marketplace manifest, and parity with `skills/`).
  - All unit and smoke tests (`tests/test_workflow_routing_setup.py`, `tests/test_workflow_routing_hooks.py`, `tests/test_workflow_routing_guard.py`, `tests/workflow_routing/run_hook_smoke.py`).
- **All four specs** mentioned in the review question (truncated along with the rest of the JSON packet).
- **`.devtools/ontology/mappings.json` and `ontology_admission.py`** to verify grace-format parsing (`devtools-ontology-grace/1` / `9999-12-31`) and retained mappings.
- **`plugins/dvtm/skills/commit-checks/references/phase_tool.sha256`** digest parity against `phase_tool.py`.
- **Runtime execution** of unit tests, `build_plugins.py --check`, or live Codex/Claude Code hooks (no tools or external access).

VERDICT: CHANGES_REQUESTED
