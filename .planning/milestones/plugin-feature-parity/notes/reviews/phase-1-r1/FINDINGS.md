# Findings ledger: phase-1-r1

The reviewer inspected 1eab0828 and requested changes. Evidence below is from the coordinator and measured driver. The reviewed bytes have no opinion on subsequent repairs.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | One PR spanning migration and later edits cannot ship | yes | blocking | fixed | 538e435a | Tests migration_history, release_migration. The [separate reproduction](../../phase-1/migration-replay.md) observed exit 1 from the split comparison, exit 0 from the intermediate union and an unrecognized bootstrap at a two-parent merge. |
| F2 | The bootstrap runs the candidate builder | yes | blocking | fixed | 538e435a | Tests bootstrap_history, untrusted_bootstrap_runner. The runner path in the bootstrap clause points at the head file. Its digest 933da7cf0e64b3b1c01dccaad82a694f9999c1cf454963767f0dfc4748a2c4a5 is supplied by the same proposed workflow. |
| F3 | Extra operational fields bypass comparison | yes | blocking | fixed | 538e435a | Tests metadata_schema. Injected hooks, mcpServers and a skills path into dvtp metadata and hooks, commands and strict into the marketplace entry in memory. metadata_errors returned an empty list. |
| F4 | A tracked cache path escapes the check | yes | blocking | fixed | 538e435a | Tests tracked_cache. Committed plugins/dvtp/skills/__pycache__/SKILL.md in a disposable clone without a remote. Freshness and comparison with 1eab0828 exited 0. The new baseline exited 1 for an unregistered export. |
| F5 | An empty shared implementation can have an intact inventory | yes | completeness | deferred | — | In memory, clearing both copies of coders_tool.py returned no package errors. Phase 9 criterion 9B requires execution of each capability and 9C requires a negative control that preserves equal inventories. |
| F6 | Metadata readers reject equivalent YAML spellings | yes | hardening | fixed | 538e435a | Tests skill_header, closed_policy, union_permissions. Quoted and space-padded coders names and a comment line were refused. Both the inline boolean mapping and a trailing comment on the policy failed. Closed policy keys remain required. |
| F7 | Historical comparison lacks automated coverage | yes | completeness | fixed | 538e435a | Tests historical_release. The historical invocation exited 0. The three test modules had no case for 9d289256. The path remains reachable in a clone whose newest release is 0.1.96. |
| F8 | The alias matches a longer skill name | yes | hardening | fixed | 538e435a | Tests union_permissions. The reviewed target pattern extracted process-roadmap-phase from dvtp:process-roadmap-phase-v2. Canonical roadmap permissions belong only on the canonical entry. |
