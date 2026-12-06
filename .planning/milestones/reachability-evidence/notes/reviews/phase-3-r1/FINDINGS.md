# Phase 3 first review

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | First-enablement phase lacks an earlier anchor | yes | blocking | fixed | phase-3-r2 input | First-enablement compares the cumulative change and explicitly reports that the phase began before enablement. Established policies require an original start. |
| F2 | Automatic begin and trial paths lacked tests | yes | completeness | fixed | phase-3-r2 input | Added public advance, fresh adoption PR/phase and normal range tests. |
| F3 | Staging judged unrelated notes and missed runtime data | yes | hardening | fixed | phase-3-r2 input | Check Python, policy, evidence, metadata and configured runtime paths in the index and name unstaged inputs. |
| F4 | Phase completion discarded its report | yes | completeness | fixed | phase-3-r2 input | Atomically retain the comparison in the phase directory; verify the recorded head and outcome. |
| F5 | Runtime directory/out-of-selection symlink | yes | hardening | deferred | — | Only regular selected in-repository link targets are supported. Unsupported links refuse behavioral evidence visibly; model expansion requires an adopting use case. |
| F6 | Distinct local and cumulative revisions can require separate receipts | yes | completeness | fixed | phase-3-r2 input | Preserve distinct snapshots by design, document local_removals and evidence reuse. |
| F7 | Working-tree phase coordinator can change its own decision | yes | hardening | fixed | phase-3-r2 input | The phase driver runs coordinator bytes from the enabled policy base. A fixture replaces the working copy and still refuses. Protected CI definition and owner review remain the deployment boundary. |

The reviewer read the code. The driver exercised the configurations and normal entries locally. The first-enablement/unstaged-runtime counterexamples failed before repair.
