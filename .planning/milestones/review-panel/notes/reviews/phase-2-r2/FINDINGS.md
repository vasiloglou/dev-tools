# Phase 2 diff findings, round 2

One reviewer is one reviewer. Claude Fable 5.2 requested changes at high on exact source/test diff 775659039f93dd8871ab62fe037223bda6e7851f9fa7b42b27297091a75bec77.

- B1 blocking, reproduced: command-line storage paths let the caller substitute another coordinator. The command now uses only the configured project coordinator from review helper settings. Both installed copies run from that configured project and reject invalid claims.
- B2 blocking, reproduced: a one-character substring could stand as a citation. Require a complete substantive line and exact answer digest. Mark stance as the synthesizer's assertion; the result remains advisory.
- B3 blocking coverage, reproduced by controlled monotonic clock: the short-budget branch now uses one pending-round refusal transaction, retains terminal attempts and cannot leave insufficiently timed seats started. The zero-send case ends refused.
- B4 rejected as a packet-boundary limitation. The canonical skill and generated copies are present, and the local test invokes the actual helper successfully in both products.
- B5 blocking, reproduced: a bad scheduling argument could leave an admitted round pending. The adjusted path records refusals against the matching round and preserves existing outcomes.

B1, B2 and B3 all attack code changed during the first repair (3/5, above the project's one-half stop condition). Stop repeated review and use scoped local tests for final repair evidence. No external reviewer covered the final local repair bytes. No live provider traffic ran.
