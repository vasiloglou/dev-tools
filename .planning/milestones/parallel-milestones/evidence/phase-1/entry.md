# Phase 1 entry · 2026-12-15

Branch `codex/parallel-milestones`, phase start `bee7427f5b2700cb680f87cb5271f88748b99b5f`. The [plan ruling](../../001-plan.md) is the sole numbered record. P below denotes released dvtm 0.2.45 in the Codex plugin cache. These are observations from planning in the linked worktree. No implementation gate has run.

| Command or observation | Result |
|---|---|
| `"$P/bin/dvt-python" "$P/skills/workflow-routing/scripts/setup.py" resolve --project . --harness codex --requested milestone` | Exited 0, milestone |
| `"$P/bin/dvt-python" "$P/skills/components/scripts/ontology_admission.py" --root . start --kind phase --target parallel-milestones/phase-01` | Exited 0, grace policy, no warning. Start ID `ee038f305b926488f13ec4845033f92304f7b8490542492b6dd3b2fd1e6018b6` |
| `"$P/bin/dvt-python" "$P/skills/commit-checks/scripts/install.py" --phase-readiness --root . --target origin/main` | Initially exited 2. The configured `.git/dvt-local-hooks` path traversed a file in this checkout. After comparing the managed hook and launcher, set `git config --worktree core.hooksPath skills/commit-checks/hooks` here only. Repeated command exited 0. [JSON](readiness.json) shows an active managed hook, index installed and reachability enabled. |
| `"$P/bin/dvt-python" "$P/skills/commit-checks/scripts/reach_gate.py" begin --target origin/main --state .planning/milestones/parallel-milestones/evidence/phase-1/reach-start.json` | Exited 0. Preserve [anchor](reach-start.json) and its associated Git ref through completion. |
| `"$P/bin/dvt-python" "$P/skills/process-phase/scripts/phase_tool.py" milestone setup --name parallel-milestones --phase phase-1 --harness codex --format json` | Read-only comparison after the ruling. Installed 0.2.45 exited 1 with PLAN_REVIEW on Gemini's numbered headings. With P set separately to the local dvtm and dvtp 0.2.46 builds each exited 0, plan_approved, seven findings. Neither build was published or installed. No native advance. |
| `"$P/bin/dvt-python" "$P/skills/process-phase/scripts/phase_tool.py" status --planning --milestone parallel-milestones --phase phase-1 --format json` | Exited 0. First draft 3,090 words. Clarifying the graph error order and uncertain host state brought the [spec](../../notes/phase-1-spec.md) to 3,140 words, 17 counted gates, O1, O2 and O8. No growth or transfer warnings and no outside scope. |

The component queries in §6 covered 48 of 48 modules, no external entries. The released reader and repository plugin script compared byte for byte. Repeated queries with the repository copy returned the same component choices. Keep search receipts for decisions with the future code change.

Only the owner can rule at the pending spec gate. The examples and answers are proposed expectations. The 90-minute implementation clock has not started.
