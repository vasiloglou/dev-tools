# Findings

| ID | Reproduced | Class | Disposition | Repaired at | Notes |
| --- | --- | --- | --- | --- | --- |
| F1 | yes | blocking | fixed | 46c2ec4 | The completed regression commits the receipt before Verify and refuses Complete after deletion. |
| F2 | yes | hardening | fixed | 46c2ec4 | The spec states that the verifier trusts the committed Git view for attribution. The owner authorized removal of the other mechanism. |
| F3 | yes | hardening | fixed | 46c2ec4 | The ontology regression makes expired and same-harness reviewer data refuse. |
| F4 | yes | completeness | deferred | | The owner approved the revised artifacts. The plan record preserves the original ordering rather than backdating approval. |
| F5 | yes | completeness | fixed | 4776aee | Existing reviewer ID grammar retained and documented in the ontology guide. |
| F6 | no | completeness | deferred | | By owner ruling, defer automatic wave auditing after a later gap replan. |
| F7 | yes | completeness | fixed | 46c2ec4 | Correct the runtime message. Clean up remaining documentation terminology with the review record. |
