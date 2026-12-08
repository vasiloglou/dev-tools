# Phase 1 evidence for independent review

Base d87dd092315d492f29704c3336759f6ce2e60a76. This phase changed planning and evidence files. The review packet is the phase 1 spec and ruling, the effective plan amendment, the public pilot evidence and mapping dispositions, and the two aggregate custody attestations. No sealed input, case-level output or custody location is part of the packet.

| Criterion | Evidence |
|---|---|
| A1 | custody-receipt-20261208.md records clean and verified inputs, 40 successful searches, and 20 byte-identical replay pairs. custody-manual-addendum-20261208.md records 20 independent ordered projections matching the custodian's. |
| A2 | The custody attestation reports 12 ownership, four related and four unsupported cases, three scored families, zero family intersections and zero unresolved labels. |
| A3 | The custody attestation reports that both readers resolved all scored endpoints. The public deliberately absent endpoint pilot.absent_component was found absent. |
| A4–A5, original route | The pinned GND trial escalated on incomplete source evidence. Its retained bundle verified twice, and the changed-evidence control refused. See pilot/trial.md. |
| A4–A5, amended route | The owner adopted the component-facts and reviewed-manual-mappings route in 002-amendment.md. The export replayed identically. The independent Claude mapping review returned two accepts and two narrower amendments. Gate B retains independent census, provenance, invalidation and replay. |

The focused public evidence digests matched. The released components checker with the pinned GND executable available ran changed --base d87dd092315d492f29704c3336759f6ce2e60a76 --strict and exited 0. Its first run without GND on PATH exited 2. No product runtime behavior changed, so there is no refactoring candidate from this phase's edits. The sealed evidence remains in restricted temporary custody. A durable custody copy must preserve the same access boundary before long-term replay can be relied on.

Review whether the measured evidence fulfills the amended phase criteria, whether the changed route preserves the downstream obligations, and whether the custody and replay limitations are stated accurately. Identify any missing or contradictory public evidence by file and line. Treat the aggregate checks as custodian attestations. Reproduce public findings where possible. Do not request sealed material.
