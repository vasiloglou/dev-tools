# Phase 2 review round 1

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | Conflicting sidecars and empty populations counted as generated | yes | blocking | fixed | 1e52b20acd94cb3a16dc6bf476503c12e0326262 | test_challenge_sidecar reproduced seven false counts, including a boolean baseline seed, wrong target, failed isolation and contradictory verdict. Check nonempty fact rows and the typed prediction before counting. |
| F2 | Uniqueness assumed a single copy | yes | blocking | fixed | 1e52b20acd94cb3a16dc6bf476503c12e0326262 | Five test_challenge_grouping cases exercise shared and separate branches, a violation on either copy and a false prediction. Group every copy before projecting one checkout. |
| F3 | Mixed method records hid supplied challenges and produced unrelated notes | yes | blocking | fixed | 1e52b20acd94cb3a16dc6bf476503c12e0326262 | Both test_challenge_mixed_methods cases reproduced. Use the method keys already in trial_facts for advisory selection. Required mode retains the all-method check. |
| F4 | The installed probe could miss rejection of every valid manifest | yes | completeness | fixed | 1e52b20acd94cb3a16dc6bf476503c12e0326262 | test_parity_challenge_valid_manifest reproduced both providers accepting that mutation. Exercise a valid frozen case and malformed evidence in both modes. |
| F5 | A conflicting report left a false run summary | yes | blocking | fixed | 1e52b20acd94cb3a16dc6bf476503c12e0326262 | test_challenge_conflict reproduced the partial write beside a retained report. Inspect all destination names before writing and keep exclusive creation. |

Gemini 4 Neon High reviewed ecddd4c. One reviewer is one reviewer. All fifteen focused and both mutation regressions exited 1 before repair. The reviewer checked the decision table, canonical IDs, file bindings and documentation by reading. The packet cut off during generated copies. The reviewer could not run the code, verify the dependency revision or see all surrounding functions. The installed checks cover both deliveries separately.

The budget for this diff is two rounds. Stop after round two or earlier if over half of findings concern the preceding repair, or if the same reviewer count stays flat or rises twice while severity falls. Round one had five findings and no prior repair. Keep repairs after the last review explicitly identified.
