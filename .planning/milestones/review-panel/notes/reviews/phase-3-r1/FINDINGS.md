# Phase 3 review round 1 findings

Claude Code reviewed the exact Phase 3 source and test diff at high effort with
tools disabled. Verdict CHANGES_REQUESTED. This ledger records dispositions
against the open Phase 3 candidate. Its repairs are local and have no commit ID.

| ID | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | Checkout settings allow bypass and coordinator replacement | Yes | blocking | fixed locally | pending | Operator enrollment now pins external configuration by digest in local Git metadata shared by linked worktrees. Missing or edited pinned settings refuse. Successful dedup evidence names the round, packet, seat and purpose. The operator must protect the local Git metadata and coordinator paths from workflow writers. |
| F2 | The dedup path has no positive producer or check | Yes | blocking | partial | pending | An end-to-end test now prepares the structured brief, records a fixture coordinator round, writes its binding, verifies the independent answer and refuses a changed binding. A qualified production runner and publishing route are still required before activation. |
| F3 | PR base may be the wrong field or a branch name | No | hardening | rejected with verification | pending | The production parser requests baseRefOid and maps it to base, and reads headRefOid similarly. The test now uses that parser with the GitHub CLI response shape and exercises rejection after a base change. |
| F4 | Shared skill source move and generated plugin assets were absent from this review packet | Reviewed packet omitted generated and skill text | completeness | fixed locally | pending | The candidate includes the move, generated plugins and both example paths. The previous source path was never published. The complete plugin and sync suites were run after relocation. |
| F5 | Read of the coordinator may rewrite evidence | No | hardening | rejected with verification | pending | A gate read takes the same lock and persists state only if it changed. The fixture asserts byte-for-byte preservation of the database and separate witness. |
| F6 | Root canonicalization and error handling | Yes | hardening | fixed locally | pending | The caller canonicalizes the root, and the phase tool converts invalid runtime settings to its existing audit error path. Refusal tests assert the reason. |

The approved milestone requires live proof in both profiles. An independent
source diff opinion does not satisfy those live gates.
