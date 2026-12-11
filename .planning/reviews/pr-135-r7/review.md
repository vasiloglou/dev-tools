<!-- Edited by review_tool.py sanitize: 13 temporary local file link(s) replaced with chunk names. The reviewer's words are otherwise unchanged; run.json holds the SHA-256 of the original. -->
### Findings

1. **High — `roadmap_gate` blocks post-approval phases, registered branches, and detached HEAD** (`skills/workflow-routing/scripts/prompt.py:222-238`, part0_17.txt).
   - *Post-approval statuses:* With committed `STATE.md`/`ROADMAP.md` at `phase_status: verified` (or `implemented`/`complete`), line 230 (`status != "plan_approved"`) returns a pending-plan denial for writes to `src/` or `docs/components/COMPONENTS.md`, breaking Verify/Close and post-completion edits. Only pre-approval statuses (`not_started`, `context_approved`, `tests_approved`, `gaps_found`) have a pending plan gate.
   - *Registered branches:* On a secondary branch listed in `registered_branches["01"]` (`phase_status: plan_approved`), `roadmap_facts` accepts the branch (lines 95-102) but `roadmap_gate` (line 236) requires `branch == state["phase_branch"]`, denying valid writes.
   - *Detached HEAD:* When `phase_branch != base_branch` on a detached HEAD, `git symbolic-ref` raises `CalledProcessError`; line 222 catches only `(FileNotFoundError, ValueError)`, so `main` exits 1 (`onFailure: "block"`) and blocks all writes instead of returning `None`.

2. **High — `native_targets` denies Claude planning edits through symlinked workspace ancestors** (`skills/workflow-routing/scripts/prompt.py:335-355`, part0_17.txt).
   - Input: repo opened at `/tmp/proj` on macOS (`/tmp` -> `/private/tmp`), `cwd="/tmp/proj"`, Claude `Write`/`Edit` sends `file_path="/tmp/proj/.planning/ROADMAP.md"` during a pending gate.
   - `cwd` resolves to `/private/tmp/proj`, but `cwd / name` keeps `/tmp/proj/...`, failing `path.is_relative_to(root)` and `path.resolve() != path`. The guard denies the permitted planning write instead of resolving the logical workspace prefix.

3. **Medium — Markdown matchers in `setup.py` misparse legal CommonMark** (`skills/workflow-routing/scripts/setup.py:292-338`, part0_18.txt).
   - `claude_imports` (line 337): on ``Use ``@AGENTS.md `example` `` for syntax.``, `re.sub(rb"(`+)[^`]*\1", b"", line)` strips `` `` `` as an empty 1-backtick span, exposing `@AGENTS.md`. Setup either omits adding `@AGENTS.md` (silently breaking Claude routing) or exits 1 (`ambiguous AGENTS.md imports`) if a real import also exists.
   - `instruction_lines` (line 307): on a line starting with an inline code span ```` ```code``` ```` (legal CommonMark since fence info strings cannot contain backticks), setup opens an unclosed fence and exits 1.

4. **Medium — `prompt.py` regexes fit fixtures and reject legal workflow artifacts** (`skills/workflow-routing/scripts/prompt.py:56-66,135-138,262,287-293`, part0_17.txt).
   - `milestone_gate`: rejects a valid delegated ruling with backticked SHA-256 (``SHA-256 `<hex>` ``), ISO date (`2026-12-11. Under auto=true...`), wrapped line, or letter-suffixed scope (`phase-1a`), denying approved writes.
   - `milestone_facts` / `frontmatter`: rejects inline YAML `gates: [A]` or trailing YAML comments (`phase_status: context_approved # note`), returning `UNKNOWN`.

5. **Medium — Codex-only sync path gap** (`skills/dev-handoff/SKILL.md:14`, part0_14.txt; `devtools/sync.py:210-218`, part0_06.txt).
   - `dev-handoff/SKILL.md` still hardcodes `.claude/skills/dev-handoff/scripts/handoff.py` (unlike `dev-takeover`), breaking Codex-only `.agents/skills` syncs. Also, whole-folder sync (`source="skills/phase"`, `dest=".agents/skills"`) computes `parent=".agents"`, falling back `skill_root` to `.claude/skills`.

6. **Style** — `tests/workflow_routing/run_write_guard.py:70-71` (part0_30.txt) checks `'"deny"' in payload` instead of `json.loads` (`run_hook_smoke.py:313`).

### Matchers Checked (Static Trace)
- `setup.py`: `instruction_lines` (```` ```code``` ````), `claude_imports` (`` ``@AGENTS.md `example` `` ``), `section_offsets` (malformed/fenced delimiters).
- `prompt.py`: `frontmatter` (trailing comments, inline `gates:`), `roadmap_facts`/`roadmap_gate` (`verified`, `registered_branches`, detached HEAD), `milestone_gate` (backticked SHA-256, ISO date, wrapped line, `phase-1a`), `patch_targets`/`native_targets` (`/tmp/proj/...` on macOS).
- `hook_setup.py`: `known_group`, `reconcile` (lookalike vs edited handler, interrupted transition).

### Verified
- Read question.txt, all four specs (part1_00.txt–part4_00.txt), and all 31 diff chunks (part0_00.txt–part0_30.txt).
- Verified plugin version `0.1.94` across `devtools/PLUGIN_VERSION` and both `plugins/dvtp`/`dvtm` manifests, identical blob hashes for `setup.py`/`hook_setup.py`/`prompt.py`, Codex `agents/openai.yaml` metadata, atomic writes and transition receipts, `.devtools/ontology-policy.json` grace mode retaining `mappings.json`, and updated `README.md`/`docs/adopt.html`.

### Missing Coverage & Could Not Check
- **Missing coverage:** All 40 native Claude Code Gate D slots remain pending (`tests/workflow_routing/run_rehearsal.py:302` only supports `--harness codex`, part0_29.txt); native Claude Gate C write-guard execution is unverified; no tests cover `roadmap_gate` for `implemented`/`verified`/`complete`, `registered_branches`, detached HEAD, or symlinked ancestor `cwd`.
- **Could not check:** Command execution was disabled, so pytest suites, `build_plugins.py --check`, `components_index.py --check --strict`, and runtime reproduction of the traced inputs were not executed; files outside the packet (`phase-4-cells.json`, `marketplace.json`, unshown `checkout_root()`/evidence artifacts) could not be inspected.

VERDICT: CHANGES_REQUESTED
