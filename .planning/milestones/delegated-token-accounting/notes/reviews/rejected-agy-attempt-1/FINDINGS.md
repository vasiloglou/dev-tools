# agy findings on the first draft

The reviewer used numbers 1–6. The 0.2.45 helper recognized no finding IDs and `review_tool.py status` exited 1. The original [answer](review.md) and its digest in [run.json](run.json) remain unchanged. This ledger preserves the original numbering for human review. The rejected answer cannot establish the plan gate.

I reproduced the gaps against plan commit `dca1eb0a` and the source it describes. They are gaps in the proposed proofs. The review did not establish that existing helpers can satisfy driver verification.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes | Seat | Action | Obligation | Target | Why now | Prior repair |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Driver provenance and close gates | yes | blocking | open | — | §4 omits an armed driver with only external or review rows. Current check_phase filters by implementation role. The close selection lacks three §9 files. | agy | add | O3 | — | Prevent delegated writers from conferring driver authority. | none |
| 2 | Partial overlap, stream boundaries and retries | yes | blocking | open | — | §2 leaves both 40 and 150 possible for 40 detail inside a 150 aggregate. merge_capture uses intervals while review_result assigns run-local identities. §4 lacks mixed history and late UTC examples. | agy | add | O2 | — | The same workload can produce different subtotals. | none |
| 3 | Mixed-harness rollups | yes | hardening | open | — | Both §4 arithmetic examples have only Codex measurements. claude_observation keeps three input fields and unknown output. | agy | add | O5 | — | Exercise the first mixed phase before claiming counter fidelity. | none |
| 4 | Privacy and opt-in tests | yes | blocking | open | — | §6 names sentinels but §9 omits the disabled and expanded scopes, diagnostic surfaces and temporary-file controls. | agy | add | O3 | — | Privacy is a condition of #174 acceptance. | none |
| 5 | Recovery and incomplete inventory | yes | blocking | open | — | §4 lacks concurrent phase-switch and unwritable-journal examples. The existing capture adapter accepts a matching child stop without a launch census. | agy | add | O1 | — | A missing registration can look like full coverage. | none |
| 6 | agy registration and old readers | yes | hardening | open | — | In review_tool.py the packet_review call receives no usage journal. §5 does not test an older check_phase against the new representation. | agy | add | O7 | — | The unsupported attempt needs an observable producer. | none |

## Planning measurements

The initial plan at `dca1eb0a59c2fb37822a50bf80af9072f7cc0c5c` contains 2,348 words and seven obligations. SHA-256 `481810f5910d4a2f3f42c0e2b2e3f7d76ed013141f26a14a23820ad88a7f6a6e`. Phase 1 contains 253 words and four obligations (`d62b7468f745fd4df76096947ba2899c3574e1e9407b4f6259b419add9a08a22`). Phase 2 contains 217 words and three obligations (`806c3c3633a8ca77ffce3c3f28f1bb025c8b5fe4183b57bf5536b72115bdfdc0`). No previous draft or spec exists. The planning reader reported no growth or transfer warning.
