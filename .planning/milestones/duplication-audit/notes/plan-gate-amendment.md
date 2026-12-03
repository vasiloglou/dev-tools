# Amendment submitted with the duplication-audit plan

Proposed wording for the owner’s plan gate, 2026-12-03. It discharges plan-r3/F1 using the approved first design ruling. The independent APPROVE verdict covers the plan and spec digests in plan-r3/brief.json. This separate amendment was prepared after that review.

**Phase 3 deliverable (P3.2).** Route every adopted wave through a temporary integration branch, including a solo plan the supervisor executes. Update implement.md to permit concurrent work within the admitted wave and to require admission before any task of a later wave begins.

**Phase 3 acceptance (§9).** Record the phase branch SHA, commit a solo task on the integration branch, and attempt acceptance with its audit missing or unresolved. Require refusal and the same phase branch SHA. After resolution require one matching audit and a fast-forward to the reviewed tree. Attempt to dispatch a ready task of wave 2 while wave 1 is unresolved; require refusal, no dispatch and no wave-2 admission record.

## Items for the phase specs

- **Phase 1 (F2, F5).** Keep the original contract immutable. Specify and exercise a separate, plan-scoped gap baseline, including identical retry, conflicting retry, prior approved plan identities and explicit owner-supplied approved revision when needed. Include a case where the gap plan cites a definition introduced after the phase base.
- **Phase 1 (F4).** Test an empty plan inventory in both modes. An adopted phase returns a hard dedup refusal. An eligible legacy phase retains its existing missing-artifact override semantics.
- **Phase 3 (F3).** Rehearse upgrade after one wave of an already approved multi-wave phase. Exercise both next-wave admission and advance to implemented, preserving prior approvals while requiring evidence for added or edited plans.
