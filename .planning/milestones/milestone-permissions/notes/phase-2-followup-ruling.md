# Phase 2 · Follow-up and final repair boundary

December 13, 2026. Delegated ruling (auto=true). The [second review](reviews/phase-2-r2/review.md) covered 7aeff0e5. It confirmed the three earlier blocking examples and identified five new cases. I reproduced these on disposable installations. Keep the eight approved expected outcomes. Execute the following repairs under the original delegation.

| Round | Seats | Per-seat counts | Self-inflicted / total | Blocking / total | Severity ceiling | Verdicts |
|---|---|---|---|---|---|---|
| phase-2-r1 | Claude Code | 7 | 0/7 | 3/7 | blocking | CHANGES_REQUESTED |
| phase-2-r2 | Claude Code | 5 | 5/5 | 2/5 | blocking | CHANGES_REQUESTED |

The revised installation payload scanner, hold, publication ordering, scope closure and paired signature probe all came from the first repair. Each is targeted once. 5/5 exceeds half and the two-round budget is consumed. The seat count fell from seven to five. Stop review. Prove the remaining fixes by executable negative controls. No follow-up opinion will cover their bytes.

- F1, blocking. The actual installed launcher running reach_gate.py --help wrote two compiled files in a disposable enrollment and broke inspect and revoke. The provisioning scanner included them. Reject Python caches and bytecode on provisioning and live verification. Prevent their creation through the shipped launcher and document how to authenticate a clean install. Keep unrelated code and path checks strict. Extend the file scope to the two identical launcher sources, skills/commit-checks/hooks/dvt-python and devtools/dvt-python, their generated exports, related pins and tests. Searches python launcher and bytecode interpreter produced receipts 780f7e546ddf4e3bba7548e23e09ffd3 and 2e1c1e2ad1b24f839ae9a8d9c41d7a21. Adapt the existing selector under decision a4a0556b259e431fb55c6258aa249270. Run tests/test_toolchain.py and affected launcher and sync consumers.
- F2, blocking. After emergency revoke with the witness offline, removing just the hold allowed check to succeed. Require positive durable corroboration for a healthy initialized store. Make a missing indicator fail closed. A missing or stale file must never lift an emergency denial.
- F3, hardening. A second fault publishing the recovery intent stranded direct recovery. Revoke then recover worked. Make this path reliable or explain and test the restrictive sequence.
- F4, hardening. A first interrupted once-only write could be replaced with a fresh standing choice for that name after signed restoration of the repository. Keep unknown lost restrictions closed until an explicit signed scope decision. Retain F4 from the first round for caller binding.
- F5, hardening. A verifier using check-novalidate instead of owner verification still satisfied all four probes. Require a signature over the right bytes by another key to fail. Include namespace confusion and mutation tests.

Retain red evidence for the specific cases. Use one repair bump because the payload changes. Rerun the focused phase gates, including launcher impact, and the original paired delivery and project gates. No new authority over keys, live host configuration, client trust or publication.
