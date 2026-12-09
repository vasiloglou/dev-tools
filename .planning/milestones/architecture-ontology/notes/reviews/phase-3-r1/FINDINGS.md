# Findings and disposition

| Finding | Disposition |
|---|---|
| 1. Delegate and delegator tied | Changed. Reviewed ownership, delegator and delegate target are different ranking authorities. Public replay puts sync.copies first and displays the separate from_gsd delegation. |
| 2. Unverified source provenance | Changed. Active claims need typed distinct endpoints, nonblank author and reviewer, review digest, assertion and source locators. Locators are reopened from the pinned Git tree and checked against source digests and line counts. Authenticating semantic review remains a Phase 5 boundary. |
| 3. Catalogue overriding reviewed assertion | Changed. Authority outranks catalogue term/label scoring, with the exact component ID queried as its own case. Display other matched reviewed assertions for reported endpoints. |
| 4. Eligibility persists over changed sources | Changed. An enhanced receipt needs matching snapshot bytes and source/canonical catalogue inputs in the comparison view. Legacy receipts retain the original rule. Confirmed with a synced CLI receipt regression. |
| 5. Empty receipt ambiguity | Changed. An ontology query needs a positive hit limit. A genuine abstention can record its observed inventory, like an empty existing component search. |
| Ambiguity and unknown coverage | Display matched alternatives and global unknown counts. Per-responsibility coverage detail remains future work. |
| Path, delivery and freeze | Require a proper relative snapshot path. Both generated plugin copies match the source. Freeze the implementation, catalogue, and public snapshot together. |

The public reviewer had the pre-fix diff only. The post-review focused selection exited 0, with 28 tests passing and 307 deselected. The reserve custodian received the frozen candidate digest after these repairs and has run no earlier candidate.
