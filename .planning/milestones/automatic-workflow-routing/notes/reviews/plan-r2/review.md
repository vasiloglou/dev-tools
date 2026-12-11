Both SHA-256 values match the brief (`6276927c…954a` for the plan, `fe770728…1912` for the spec), so I reviewed the named bytes. I changed nothing. This session ran in plan mode; I wrote no plan file, since the brief forbids creating anything.

All code citations below are from `476b7f00`, the baseline the plan pins, read with `git show`. Plan-file line numbers refer to `notes/automatic-workflow-routing-plan.md`; "spec" is `notes/phase-1-spec.md`.

## 1. Findings

### Round 1 findings against the amended plan

| Id | Status | Where the amendment lands |
|---|---|---|
| F1 | Partly resolved | Plan line 33 and spec line 69 give phase 1 the entry change. The Codex side and two approval effects are open: see N2, N3, N5. |
| F2 | Resolved | Plan line 9 restates the baseline. `origin/main` is `476b7f00`, `devtools/PLUGIN_VERSION` there is 0.1.86. |
| F3 | Resolved | Gate A0 (line 88) runs before product delivery and returns to the owner on a gap. |
| F4 | Resolved | Gate B (line 90) adds preview, reapply, malformed, hand-edited and stale-path cases. |
| F5 | Not resolved | Per-harness delivery is stated, but it does not fit how sync delivers: see N1. |
| F6 | Resolved for Gate D | Line 92 fixes three runs, a grader command and no reruns. The same defect now sits in A9: see N4. |
| F7 | Resolved | Line 37 and Gate C (line 91) cover error, timeout, malformed result and re-trust. |
| F8 | Resolved | Obsolete names and setup order are in phase 1, PR check setup in phase 3 (line 65, spec lines 71, 75). |
| F9 | Resolved | Lines 3 and 82 cite round 1. |

### New findings

**N1 — "sync for one harness" is not something the sync can express, and the headline mixed case collides with the plan's own duplicate rule.** (bears on C1)
- Where: plan line 31, Gate A line 89; spec lines 52–53, 62, 67, A1, A3, A10.
- What is wrong: a `[[sync]]` entry is a destination path, not a harness.
  - Both shipped examples deliver every skill to `.claude/skills/…`, which is Claude Code's project skill folder.
  - Codex gets a second entry (`examples/milestone-project.devtools.toml:116–121`, commented out, `.agents/skills/…`), in addition to the first.
  - The synced skill text hard-codes `.claude/skills/<skill>/scripts/…` (for example `skills/phase/process-phase/SKILL.md:6`, `skills/milestone/process-phase/SKILL.md` twice).
- Consequence for `--claude plugin --codex sync`, the case F5 was raised for:
  - If the `.claude/skills` copies stay, Claude Code discovers both `process-phase` and `dvtm:process-phase`. Setup must then refuse under A3 ("unresolved duplicate skills … exit 1"), so A1 and A10 cannot exit 0 for that cell.
  - If they are removed, the Codex copy under `.agents/skills` names scripts that do not exist.
- Consequence for `--codex sync` on either shipped example: Codex has no skill at all. A4 would exit 1, but spec line 75 only adds the setup entry point to the examples.
- Reproduce: `git show 476b7f00:examples/milestone-project.devtools.toml | sed -n '110,125p'`; `git show 476b7f00:skills/phase/process-phase/SKILL.md | grep -c '\.claude/skills/'`. Read only; no setup exists to run.
- Required change: define each `sync` delivery value in terms of destinations, say how script paths resolve for a Codex-only copy, and say which folder Codex reads. The fetched Codex page names `.agents/skills` only, while `tests/test_sync.py:242` uses `.codex/skills`.

**N2 — the entry change names the Claude Code switch only; Codex's switch is elsewhere and is not shipped.** (bears on C2)
- Where: plan line 33; spec line 69 and A9 ("The baseline manual-only skill … fail the implicit-route assertion", "in both harnesses").
- What is wrong: the fetched Codex skills page documents `name` and `description` frontmatter, and puts implicit invocation in `agents/openai.yaml` (`policy.allow_implicit_invocation`, default true). `skills/phase/process-phase/` has no `agents/` folder, and `build_plugins.py:59` excludes `agents` from both plugins (0 `openai.yaml` files under `plugins/dvtm`).
- Consequence: under Codex the phase skill is probably already implicitly invocable. A9's negative control would then not fail in Codex, and the test has no working known-bad there.
- Evidence limit: the Codex page was read through a fetch summary, not word for word, and no Codex session was run.
- Required change: make "does Codex honour `disable-model-invocation`" an A0 probe, and name the Codex metadata in the phase 1 entry change.

**N3 — the opt-in has no stated mechanism, and the release reaches adopters who never ran setup.** (bears on C1 and C3)
- Where: plan lines 31 and 33; spec line 69 ("An unrelated repository must not start or advance a phase through implicit entry").
- What is wrong: frontmatter is one copy per plugin. Removing the flag makes the skill model-invocable in every dvtp install on upgrade, including the user-wide Codex install (README lines 236–237). Neither file says what checks `.devtools/workflow-routing.json` at entry: skill prose, or a `phase_tool.py` refusal.
- Consequence: if it is prose, the "must not" is a model-behaviour claim with only A9 behind it. An existing phase-workflow adopter gets the new entry behaviour from a version bump alone.
- Required change: name the enforcing component and add an upgrade-without-setup case.

**N4 — A9 puts live model sessions inside Gate A's pytest command.** (bears on C2)
- Where: spec lines 89 and 101; plan line 89.
- What is wrong: Gate A is `pytest tests/test_workflow_routing_setup.py -q`. A9 needs the skill to load "in both harnesses" and to respect a pending gate, which needs authenticated sessions. It fixes no run count and no rule for mixed results, which is round 1's F6 moved to phase 1.
- Consequence: at close, `.github/workflows/gates.yml:140` runs `pytest tests -q -rs` with no harness. A9 either skips, so the file exits 0 without showing it, or fails CI.
- Required change: keep a static A9 in pytest (flag absent in source, generated and synced copies) and move the live part to an A0-style recorded procedure with a grader over retained traces.

**N5 — loading the phase skill pre-approves writes and commits, and the plan has no case for it or for `auto`.** (bears on C3)
- Where: plan line 33 ("preserve existing state and approval checks"); spec line 69; `skills/phase/process-phase/SKILL.md:6` and `:12–18`.
- What is wrong:
  - Line 6 lists `Edit Write Bash(git add *) Bash(git commit *) Bash(git merge *) Bash(git stash *) Bash(git worktree *)` as allowed tools. Today the owner grants these by typing the slash command; after the change the model's own decision to load the skill grants them.
  - `auto=true` is "a skill argument" (line 14), which the owner types today. On implicit entry the model composes the arguments.
- Consequence: an implicit entry can commit or merge without a permission prompt, and nothing tests that `auto=true` appears only when the owner's prompt delegates.
- Required change: add both to A9 or Gate D as cases with negative controls, or narrow `allowed-tools` for implicit entry. I did not run a session; the allowed-tools effect is from Claude Code's documented behaviour.

**N6 — Gate D's size is not stated and it has no path after a failure.** (hardening, bears on C2)
- Where: plan line 92.
- What is wrong: eight delivery combinations give 12 active harness slots; times two workflows, fresh and upgrade fixtures, six example cases and three runs is up to 864 live sessions on my reading. All must meet the expected result and no reruns are allowed.
- Consequence: one model miss fails a completion condition (line 7), and the plan does not say what happens next.
- Required change: state which cases run in which cells, and the rule after a failed scoring (new frozen corpus, or an owner ruling).

**N7 — `adopt-devtools` is missing from §3.** (completeness)
- Where: plan lines 41–48; spec lines 43–45.
- What is wrong: `skills/adopt-devtools/SKILL.md` already owns surveying a project and writing its `.devtools.toml`. The plan proposes a new `skills/workflow-routing` setup without a reuse decision against it. It is also in neither plugin (`build_plugins.py:70–80, 105–116`).
- Consequence: two adoption entry points with no stated order between them.

## 2. Checked and found true

- Round 1's amendment mapping (line 100) matches where each change sits, as tabled above.
- `disable-model-invocation: true` and "Explicit invocation only" are at `skills/phase/process-phase/SKILL.md:5` and `:54`, and in generated `plugins/dvtp`. No test asserts the flag.
- The trial pointer is written at `phase_tool.py:766–768` and checked at `:3601–3604`, as plan line 46 and spec line 71 say.
- README on main documents the `dvt-phase` and `dvt-milestone` migration and the user-wide Codex install.
- No harness-hook installer exists today; `.codex/hooks.json` here pins `…/dvtm/0.1.86/…`, the stale-path case Gate B now names.
- The milestone skills are already model-invocable and state natural-language `auto` intake (`skills/milestone/process-phase/SKILL.md:125–127`).
- The fetched Codex hooks page (summary) supports the plan's trust and failure wording in line 37, and says plugins can ship hooks.

## 3. Could not check

- Any live behaviour of either harness: no sessions were run, and nothing of this milestone is implemented.
- The Codex pages word for word: both fetches returned a summary beyond the introduction.
- Whether Claude Code treats a project skill and a plugin skill of the same name as a conflict in practice; N1 relies on the plan's own duplicate rule.
- Whether `origin/main` has moved on the remote: `git fetch --dry-run` printed nothing, which I took as current.
- The Claude Code hooks page, which I did not re-read this round.

VERDICT: CHANGES_REQUESTED
