# Phase 5 findings

Fable 5.2 returned CHANGES_REQUESTED on the supplied static packet and separately accepted 17 of 17 public fixture mappings for the pinned excerpts. This is one independent review round. The disposition applies to the earlier packet, and the fixes below have local verification.

| Finding | Disposition | Evidence or remaining work |
|---|---|---|
| F1, pre-existing planning state | Fixed for bare phase commands | Setup, init and activate check admission even when artifacts exist. Already started phases can continue from their recorded state. New entry remains required. |
| F2, empty census and reviewer authority | Partially fixed | An entire-repository exclusion is refused, and an empty source census needs an independent signature naming every tracked path. The committed owner policy is still the trust root. Without owner-controlled changes to the policy, a committer could install their own key and claim independent authority. |
| F3, planning transition publication | Partially fixed | The bare phase tool serializes planning commands across worktrees. It writes authorization before the transition and confirms admission with a planning artifact afterward. Interruption after planning writes and before confirmation needs a complete rehearsal. The prose-driven milestone paths still need a common artifact completion contract. |
| F4, mutable exporter view | Fixed | Facts are extracted in a temporary checkout of the selected commit. A repository-local exporter must itself be tracked. The populated replay changed runtime identity and regenerated the same snapshot digest. |
| F5, operation IDs | Open in the mixed entry matrix | The guide and skills use NN for a standalone phase and MILESTONE/phase-NN for a milestone phase. Standalone setup uses phase-roadmap. Cross-entry coordination needs executable replay. |
| F6, unrecorded resume | Fixed | The pending record retains the original start intent before verification. Resume rejects a missing start. Cancellation keeps the ID and retires the intent. |
| F7, malformed state | Fixed for the reported failure modes | Scope shape is checked before iteration. Malformed request content reports a pending diagnostic and permits cancellation. |
| F8, observation changing configuration | Fixed | Status and cancel on a fresh repository leave it untouched. A legacy synced phase tool sees governance only when a policy or a start identity is present. |

The zero-source snapshot includes its tree and history fields. The standalone phase tests now cross Python and Rust with plugin and synced delivery, exercise the synced phase tool, and assert the specific census error for the omitted file. The cache still assumes its local Git administration directory is operator-controlled. A privileged actor able to manufacture matching receipt and snapshot bytes can misrepresent local verification. Complete tool, entry and mode coverage and mixed-source repair remain open. The component census attestation for the original fixture covers the public pinned checkout only.

[Verbatim review](review.md) · [Original packet](BRIEF.md) · [Public fixture census](census.json) · [Post-review replay](post-review-result.json)
