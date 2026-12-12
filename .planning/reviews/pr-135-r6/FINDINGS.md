# Findings at 2e8f9c6a

The Antigravity print argument was truncated in the model context. This partial review only covers the beginning of the diff. The missing text is a review limitation. All reproductions below use the PR head.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| 1 | Sync derives the wrong discovery root for directory layouts | yes | blocking | fixed | ca0cea9f | Regression test_pr135_sync_roots. desired_files with skills/phase to .agents/skills or skills/milestone to .codex/skills rendered .claude/skills commands. Copying the phase scripts subdirectory duplicated process-phase in gates.json. The full skills tree lacked a default. The parent traversal example is rejected by inside. |
| 2 | A standalone synced components directory can miss its adjacent index | yes | hardening | fixed | ca0cea9f | Regression test_pr135_standalone_index. Copied skills/components/scripts into .agents/skills/components/scripts without a phase tool. read_facts failed on missing scripts/components_index.py. The dvtm plugin overrides this default, and the example milestone sync installs the index under scripts. |
| 3 | Literal rewrite list misses two possible token targets | yes | hardening | fixed | ca0cea9f | Regression test_pr135_plugin_skill_token. rewrite left both synthetic paths under .claude/skills. No current source uses these tokens. |
| 4 | Native Claude coverage remains incomplete | yes | completeness | deferred | — | The saved full grade lists 40 pending Claude slots. The owner explicitly deferred these to the native Claude rehearsal. |
