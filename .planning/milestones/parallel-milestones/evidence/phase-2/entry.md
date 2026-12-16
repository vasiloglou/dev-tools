# Phase 2 entry · 2026-12-16

Start at 9d71819898edf940b1be4a3bf2a321b7fb7f5d44 on codex/parallel-milestones after [002](../../002-phase-1.md). The staged record tree on beast-3 and the committed tree were both 878410cfb6c613206d7e13468e94d0212ea51df1. The post-commit coder check from bee7427f exited 0 with four counted commits and zero refusals. Earlier planning history is outside this range.

With P set to released dvtm 0.2.45 and PY to its bin/dvt-python, each entry command exited 0 in the linked worktree.

~~~sh
"$PY" "$P/skills/workflow-routing/scripts/setup.py" resolve --project . --harness codex --requested milestone
"$PY" "$P/skills/components/scripts/ontology_admission.py" --root . start --kind phase --target parallel-milestones/phase-02
"$PY" "$P/skills/commit-checks/scripts/install.py" --phase-readiness --root . --target origin/main
"$PY" "$P/skills/commit-checks/scripts/reach_gate.py" begin --target origin/main --state .planning/milestones/parallel-milestones/evidence/phase-2/reach-start.json
~~~

Milestone routing, admission c555afa5aa91a4c0a36fb6015e7f9ac75558b07d4bff88519f4128550227dda8 under the project grace policy, [managed hook and index](readiness.json), [reachability anchor](reach-start.json). Preserve the matching local ref for beast-3 replay. No grant or controller launch.

Component searches used uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py search --record --limit 2 with each query below. Coverage was 49/49 modules. Proposed decisions appear in [§6](../../notes/phase-2-spec.md). Retain receipts for the component decisions at implementation.

- milestone grants · 03f6b95198eb4e899e76d47f9d70520b.json

- installed plugin · 5f0a30f3ee8e4ad58e4bbe246c04e1d7.json

- milestone intake · 6ca16267716d48ceae6521809551084e.json

- roadmap preview · 796843eae1a740a0858d0e94e2e58d66.json

- milestone permissions · 79d35000220446bb93de890a80932142.json

- capture producer · 8213ba4c2a224f09b8710ee04840e245.json

- usage controller · 9f68750fb7ff44c1b5dda774c8f463fd.json

- occupied · a0c516b524924427b4d8a4c238dfb010.json

- wave reservation paths · b9ae4b2c91284b6883204a4e9148df04.json

- milestone evidence · d0f5aeda23fb4ca7af13300721b635eb.json

- plugin parity · e6c1b1ab4ec34ea7a14cdeec097dceb0.json

The released phase_tool.py status --planning --milestone parallel-milestones --phase phase-2 --format json exited 0 on each draft. The current spec has 2719 words and 15 counted gates. O3, O4 and O5 remain assigned here. No growth or transfer warnings or outside scope. The contention fixture separates the path wait from the third phase support dependencies. Manual ruling pending.
