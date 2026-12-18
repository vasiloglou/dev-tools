# Findings ledger for plan-r1

Gemini 4 Neon High requested changes on the draft at `02048276`.
The [review](review.md) covers the text only. These reproductions use that
text and a separate inspection of the pinned trees.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes | Seat | Action | Obligation | Target | Why now | Prior repair |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| F1 | Pinned replay lacks a defined planning boundary and command | yes | blocking | fixed | f2d843193483c437ea2ae97117d45947cbd6be7a | §§2, 6 and 9 separate link classification from evidence access. O4 checks each alias and the public refusals with the pinned replay selector. | agy | add | O4 | | Require a falsifiable replay without granting writes through an alias. | none |
| F2 | Census visibility of a metadata-only or excluded target | yes | blocking | fixed | f2d843193483c437ea2ae97117d45947cbd6be7a | §2 requires a tracked regular descendant and rejects exclusion overlaps. O1 and O2 distinguish Markdown-only trees, ignored-only content and actual uncounted sources. | agy | add | O2 | | Clarify the eligibility predicate before choosing the implementation. | none |
| F3 | Requiring HEAD agreement prevents first verification | yes | blocking | fixed | f2d843193483c437ea2ae97117d45947cbd6be7a | §2 requires live agreement with the index. O3 stages the first link before proof and covers additions, changes, deletions, unborn branches and independent historical replay. | agy | simplify | O3 | | Specify one view rule covering initial, changed and deleted links. | none |
| F4 | Required controls missing from the acceptance matrix | yes | hardening | fixed | f2d843193483c437ea2ae97117d45947cbd6be7a | §9 now names each protected path, two aliases, both independent uncounted-source cases and link and parent changes during verification. | agy | add | O2 | | Bind the existing obligations to observable results in §9. | none |
