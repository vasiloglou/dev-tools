# Plan round 3

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | Attempt and missing evidence conflict | yes | blocking | fixed | 97470e15 | An aborted slot cannot be replaced. §9 now distinguishes unattempted slots, observed failures and missing telemetry. All arms count. Driver capture remains mandatory. Test an aborted attempt and an absent slot in R3. |
| F2 | Conditional events and denominators | yes | blocking | fixed | 97470e15 | An independent worker has no use of the changed contract. §9 distinguishes absence, inapplicability and missing observation. In R3 give relay delay zero and vary the native denominator separately. |
| F3 | Review costs affect the treatment comparison | yes | blocking | fixed | 97470e15 | Adding equal reviews to 10,000 vs 11,500 tokens reduces 15% to 5%. R3 must show overhead unchanged when only post-run cost varies. |
| F4 | Missing publication in chain | yes | blocking | fixed | 97470e15 | Removing the middle publication leaves an apparent fork. R1 §8 now tests missing first and middle events against a manifest-validated chain. |
| F5 | Sender and recipient ambiguity | yes | blocking | fixed | 97470e15 | A forged sender could match its own row. R1 tests the literal driver and rejects mismatched receipt identities. |

The CLI stream reported gemini-4-neon-high. This was one reviewer. The review describes the plan and spec at d17b6522 only. No implementation results are claimed here.
