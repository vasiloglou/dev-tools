# Repair follow-up disposition

Fable returned READY on the exact repair commit. The previous two blockers and the withdrawn-state regression were confirmed fixed by the static review. This round found no new blocker.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| H1 | Malformed null locator digest could compare equal to missing source | no | hardening | deferred | | The lookup that issues current receipts rejects malformed locators. Imported artifact strictness remains an admission hardening follow-up. |
| H2 | Receipts with an empty mapping list stay eligible | yes | completeness | rejected | | Exact lookup intentionally records abstention with an empty list for the same catalogue and snapshot. |
| H3 | Omitted withdrawals trust the prior snapshot | yes | hardening | deferred | | The prior verified snapshot is the trust boundary for reconciliation. Tightening authentication of operator-supplied prior files is a follow-up. |
| H4 | Structure is optional and a malformed structure may fail | yes | hardening | rejected | | The signed zero-source snapshot may omit structure. The complete exception clause catches AttributeError for malformed non-object inputs. |
| H5 | Padded identifiers in older hand-authored records need migration | no | completeness | deferred | | Padded IDs failed exact matching. A migration path for historical malformed IDs remains a follow-up. |
| H6 | Retirement invalidates previously active ownership on upgrade | yes | completeness | deferred | | Verification fails closed. A reviewed withdrawal or new ruling restores currentness. Broader upgrade rehearsal remains a Gate E residual. |
| H7 | Receipt validation rereads the catalogue | yes | hardening | deferred | | This keeps the selected-view read explicit. A cache can be evaluated with a measured high-receipt benchmark. |

The focused tests, generated plugin verification and cumulative replay remain separate executable evidence. A supplemental public replay exercises positive and negative checks in both staged and committed views while keeping the consulted snapshot digest identical. It also checks the coder brief with current Rust evidence and after a cited Rust edit. The retired search branch, withdrawn CLI replay and wider delivery matrix remain coverage follow-ups.
