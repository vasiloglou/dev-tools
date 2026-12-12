Both SHA-256 values match the brief, so I reviewed the named bytes. I changed nothing and wrote no plan file, because the brief forbids creating anything.

The owner should not approve this revision yet. Six of the seven round 2 findings are resolved, but N1 is only partly resolved (F1 below), and one live gate still has no failure path (F2). Both are small amendments.

Code citations are from the pinned baseline `476b7f00`, read with `git show`. "Plan" is `notes/automatic-workflow-routing-plan.md`; "spec" is `notes/phase-1-spec.md`. Nothing of this milestone is implemented, so every finding is from reading, with the commands I ran given as reproduction.

## 1. Findings

### Round 2 findings against the amended plan

| Id | Status | Where the amendment lands |
|---|---|---|
| N1 | Partly resolved | Plan line 31 and spec lines 69–71 name the discovery folders, rendered paths and receipt migration. Script settings and the planning folder still split by delivery: see F1. Paths inside the scripts: see F4. |
| N2 | Resolved | Spec line 73 names `agents/openai.yaml` and `policy.allow_implicit_invocation`; A0 (plan line 88, spec line 96) probes each harness's own control. The builder still excludes `agents/` (`build_plugins.py:59`), and the spec says it will narrow that. |
| N3 | Resolved | The only model-invocable addition is the read-only intake; `inspect` validates opt-in on every call and exits 1 (spec line 75). A-live cases 3 and 4 cover upgrade-without-setup and the unrelated repository. Wording limit: see F5. |
| N4 | Resolved | Gate A is offline only (spec line 98), A9 is static, and A-live is a separate grader over 24 traces (spec lines 113–128). The command as written does not run: see F3. |
| N5 | Resolved for the roadmap workflow | Roadmap `process-phase` stays explicit; `inspect` accepts no `auto` (spec line 75); A-live case 5 tests model-supplied delegation. The milestone workflow has no phase 1 live case: see F6. |
| N6 | Resolved | Plan lines 93–95 fix 8 cells × 2 scenarios × 3 runs = 48 and give a recovery rule. The arithmetic and the eight-entry scenario map are consistent. Coverage: see F7. |
| N7 | Resolved | Plan line 43 and spec line 83 order adopt-devtools, sync, then routing setup; A10 tests it. |

### New findings

**F1 — Mixed delivery checks one shared policy, but the two harnesses still read different script settings and possibly different planning folders.** (blocking, bears on C1)
- Where: plan line 31 ("resolve to the same project policy or surface the conflict"); spec line 69, A3, A7, A10.
- What is wrong:
  - A plugin copy of `phase_tool.py` reads `.devtools/phase_tool.settings.json`; a synced copy reads the settings file beside itself (`phase_tool.py:88–89`).
  - The milestone plugin has `.planning` fixed into its text (`build_plugins.py:57`, README line 237), while a synced copy takes `planning_dir` from `.devtools.toml`.
  - Neither file names settings or the planning folder among the things setup compares.
- Consequence:
  - Roadmap, Claude-sync with Codex-plugin: the two harnesses can run the same phase under different `planning_dir`, branch-check or paid-entry settings, with no diagnostic.
  - Milestone, Claude-plugin with Codex-sync, on a project whose planning folder is not `.planning`: the Claude side looks for state in the wrong folder. README lines 243–244 already tell such a project to pick sync.
- Reproduce: `git show 476b7f00:skills/phase/process-phase/scripts/phase_tool.py | sed -n '86,90p'`; `git show 476b7f00:devtools/build_plugins.py | sed -n '57p'`.
- Required change: add script settings and the planning folder to the mixed-delivery conflict check, with a nonzero-exit case in A3 or A10.

**F2 — A-live has no rule for what follows a failure.** (hardening, bears on C3)
- Where: plan line 90; spec line 128. The recovery rule on plan line 95 is written "For Gate D" only.
- What is wrong: A-live needs all 24 live traces to match, including the model choosing to load intake on a plain request. It says to retain failures, but not whether a rerun is allowed, who rules, or whether outcomes are kept.
- Consequence: one model miss blocks phase 1 delivery with no stated next step. This is round 2's N6, moved to phase 1.
- Required change: extend the line 95 rule to A-live, or state A-live's own.

**F3 — The A-live grader command names a launcher this repository does not have.** (hardening)
- Where: spec line 116.
- What is wrong: `.devtools/bin/dvt-python` is delivered into adopting projects by sync. In dev-tools it is neither tracked nor present; only `devtools/dvt-python` exists.
- Consequence: the gate command fails to start from the repository root, so the gate as written cannot exit 0.
- Reproduce: `ls .devtools/bin` (no such directory); `git ls-tree -r --name-only 476b7f00 | grep dvt-python`.

**F4 — The rendered-path design covers skill text, not the paths inside the scripts.** (hardening, bears on C1)
- Where: plan line 31; spec line 69 ("existing sync renderer", "Audit command and relative script paths"); spec line 136 (size).
- What is wrong:
  - The baseline has 84 `.claude/skills` references in 35 files under `skills/`, 18 of them in 9 Python files.
  - Examples: the `skill_roots` and `process_skill` defaults (`phase_tool.py:97`, `:102`) and the ontology admission lookup (`:704`).
  - Sync's token filler raises on a token with no value (`sync.py:109–120`), so the "legacy default" is new sync behaviour, not reuse.
  - The builder fails when a rewrite stops matching (`build_plugins.py:141`, `:274`), so tokenizing the source also changes the builder.
- Consequence: the Codex-only sync tree test will fail on the scripts until they change too, and the 280–480 line estimate probably understates the work. The spec's audit and test would catch this.
- Reproduce: `git grep -c "\.claude/skills" 476b7f00 -- skills`.

**F5 — Plan line 33 says the intake "cannot" mutate; the spec claims less.** (hardening, bears on C2)
- Where: plan line 33; spec lines 75 and 77.
- What is wrong:
  - A skill's tool list in Claude Code pre-approves tools; it does not remove the session's other tools.
  - README line 234 says Codex leaves the plugin variables empty, and I found no per-skill tool restriction for Codex.
  - Spec line 77 says general tool access "remains governed by the harness".
- Consequence: the owner would approve a mechanical-sounding claim whose only evidence is two runs each of A-live cases 3–5 showing no mutation.
- Required change: reword line 33 to what is granted and observed.

**F6 — Phase 1 ships milestone-workflow routing with no live evidence.** (hardening, bears on C2)
- Where: spec lines 121–126; plan lines 56 and 90.
- What is wrong:
  - All six A-live cases are roadmap cases.
  - The milestone skills are already model-invocable with no explicit-only switch (`skills/milestone/process-phase/SKILL.md` frontmatter; no `policy` key in any `openai.yaml`).
  - The milestone skills take `auto` from natural language.
- Consequence: the first observation that the guidance changes skill selection for the milestone workflow, which is #117's complaint, comes at Gate D in phase 4. Nothing before then tests model-composed `auto=true` on that workflow.

**F7 — Gate D's scenario list does not name the phase 2 and 3 behaviour that §1 assigns to it.** (completeness)
- Where: plan lines 21–22 (R3 and R4 map to 4/D), 59, 93–95.
- What is wrong:
  - The eight second scenarios name no hook-context observation and no guard refusal.
  - The owning-entry cells cover only milestone planning and roadmap intake.
  - Nothing live covers explicit roadmap execution from released artifacts, milestone execution, or the triage, PR review and hand-off routes that line 33 promises.
- Consequence: Gate D could exit 0 with hooks never installed in the rehearsal. The phase 4 spec can fix this, but the 48 runs are frozen here.

## 2. Checked and found true

- `origin/main` resolves locally to `476b7f00` with plugin version 0.1.86, as plan line 9 says.
- Roadmap `process-phase` carries `disable-model-invocation: true` and pre-approves `Edit`, `Write` and Git mutation commands; milestone `process-phase` has neither.
- Seven `agents/openai.yaml` files exist under `skills/`; roadmap `process-phase` has none, so spec line 73 adds one.
- Sync deletes a managed file that is no longer wanted only when its bytes match the receipt, and refuses otherwise (`sync.py:302–318`). That supports "migrate only managed copies".
- Sync already refuses two destinations that are one file through a link (`sync.py:205–217`).
- The milestone example carries the commented second entry for `.agents/skills` (lines 116–122).
- The A-live count is consistent: 6 cases × 2 harnesses × 2 runs = 24.
- The round 2 amendment mapping on plan line 105 matches where each change sits.

## 3. Could not check

- Any live behaviour of either harness, including which folders each discovers and whether Codex honours `allow_implicit_invocation`. A0 exists to settle these.
- Whether Claude Code treats a project skill and a plugin skill of the same name as a conflict.
- Whether `origin/main` has moved on the remote; I did not fetch.
- The Codex and Claude Code hook pages; I did not re-read them this round.
- Lines 766 and 3601 of `phase_tool.py` for the trial pointer; I relied on round 2's check.

VERDICT: CHANGES_REQUESTED
