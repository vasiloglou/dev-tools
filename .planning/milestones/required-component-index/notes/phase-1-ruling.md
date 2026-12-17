# Phase 1 owner ruling for #177

**Owner approved · 2026-12-16 · Evidence lane**

> Approve the revised phase 1 spec and decisions D1–D4 and D6 for #177. Record the owner gate locally and proceed to implementation.

This ruling supersedes the pending status on the [frozen spec](phase-1-spec.md) and [gate proposal](phase-1-owner-gate.md). The owner approved the amendment at `10f882a34348c2ed418b7bc18003e73166efc756`, presented at `0f6f25666d652341ee69ec15abdb06bdbf631143` on `codex/required-component-index`. The [plan ruling](../002-plan.md) stands. The [gate](phase-1-gate.md) binds the exact files. The [13 fixture stories](phase-1-corpus/README.md) are the approval instrument with a [separate answer key](phase-1-corpus/answers/README.md). Their Git tree is `719274e037c5c0d2c170c03030eeefcf3fc0c3aa`.

| Decision | Owner ruling on 2026-12-16 | Obligations |
|---|---|---|
| D1 | Approved. Use the version 1 result, exits 0–3, caller envelopes, one check per attempt and a clean check even without policy. | O1, O3 |
| D2 | Approved. Bind proof to the catalog inventory. Require complete probe sets on Update and replay before reuse. | O1, O2 |
| D3 | Approved. Require committed exclusion rulings and an independently provisioned local scope digest. No specific project exclusion is granted. | O2 |
| D4 | Approved. Adopt the corpus, estimates, focused selection and four walkthroughs, with separate authority for live sessions. | O1, O2, O3, O6 |
| D6 | Approved. Verify the project through the rebuilt dvtm and demonstrate recorded search and replay before phase 2. | O2, O6 |

D5 retains the owner's earlier selection of one independent review. Antigravity with Gemini 4 Neon high [requested changes](reviews/phase-1-spec-r1/review.md) on `a5340914`. The [ledger](reviews/phase-1-spec-r1/FINDINGS.md) identifies six spec repairs and rejects F5. Only the original draft has an independent opinion. The owner approved the revised design and its verification boundaries. No further round or implementation result is claimed.

## Implementation entry

The owner authorized phase 1 implementation. Start with the failing O1 demonstration in §8 on beast-3 after entry. Retain the first result and report at the first focused run or two implementation hours, whichever comes first. Keep phase 2 pending.

The released dvtm 0.2.45 selector returned milestone and exited 0. Native setup exited 1 with PLAN_REVIEW on the seven numbered findings from the original plan review ([#178](https://github.com/vasiloglou/dev-tools/issues/178)). Keep that review intact. Verify a compatible release or authorized recovery before issuing the native approval receipt. This record supplies the owner's decision only.

The commit-checks inspector initially exited 2 because this linked worktree had a hooks path inside its .git file. Removing the broken worktree override restored the repository's managed hook. The [repeat inspection](../evidence/phase-1/entry-readiness.json) exited 0 with reachability enabled. No hook exception was requested or granted. Private arming exited 0. The current prompt's entry check exited 1 with no matching open run in this worktree. Require a fresh measured implementation turn. No client settings change or stream controller launch is authorized by this ruling.

dvt-decision {"project":"e8a08fc66fcb11b91cdd3c46d2256863f9997e4a","planning_dir":".planning","milestone":"required-component-index","phase":"phase-1","scope":"spec","plan_sha256":"ae9863832b3676b08cebd774c93133f428551b1c4c2e2283f71472e6bd3659a8","spec_sha256":"dde2f6f9dc113c624e7acdfb263dfac04775c276ceeee43e966f031099db2cc5","decision":"owner approved","delegation_sha256":null,"hook_exception":null}

## 2026-12-16 · Owner approval of the formatting amendment and entry arrangements

> Approve the scoped local verifier recovery, the formatting-only spec amendment, and the proposed capture controller for #177 phase 1. Proceed to implementation.

The [original gate](phase-1-gate.md) binds the prior approved bytes at `3d3079ab`. The amendment appends the same 17 §8 commands in order as standalone lines with identifiers. The earlier content, D1–D4, D6, estimates, fixture tree, walkthroughs and verification selection remain intact. No change to the review opinion or permission for later phases.

The separate [verifier patch](../evidence/phase-1/plan-reader.patch) applies only to the exact original plan answer. It returned seven findings and native setup exited 0 with plan_approved. The [replay instructions](../evidence/phase-1/plan-reader.md) preserve the distinction between the original review and the approved amendment.

The owner approved the installed dvtm controller for the linked required-component-index checkout, phase 1 only. Use the existing account, Codex CLI 0.177.4 and gpt-6.2-astra, up to five launches including qualification, one hour each, scoped writes, read-only shell, private driver traces and usage accounting. No client hook edits or reviewer launches. Qualification recorded entry, stop and completion with one observation. Require separate measured implementation evidence.

dvt-decision {"project":"e8a08fc66fcb11b91cdd3c46d2256863f9997e4a","planning_dir":".planning","milestone":"required-component-index","phase":"phase-1","scope":"spec","plan_sha256":"ae9863832b3676b08cebd774c93133f428551b1c4c2e2283f71472e6bd3659a8","spec_sha256":"52eb3d5afafce2bcd7de6b210e14da96c09f9ffcea5f6511f99b8786aba45fdc","decision":"owner approved","delegation_sha256":null,"hook_exception":null}

## 2026-12-17 · D2 and scoped repairs

> Approve the scoped repairs, D2 amendment and follow-up review

The owner approved the narrow [D2 exception](phase-1-spec.md#source-scope-and-evidence-plan-r1-f4-f6-and-spec-r1-f6) for [finding 2](reviews/phase-1-refactoring/FINDINGS.md). Keep the other queries and replay the full set. The remaining decisions, original base, verification commands and four live observations stand. The owner authorized up to three additional measured launches including qualification, the scoped repairs and simplification, refreshed generated-file approvals and one compact follow-up review by Antigravity with Gemini 4 Neon high. The receipt also lists the previously authorized reviewer delivery and startup test paths.

dvt-decision {"project":"e8a08fc66fcb11b91cdd3c46d2256863f9997e4a","planning_dir":".planning","milestone":"required-component-index","phase":"phase-1","scope":"spec","plan_sha256":"ae9863832b3676b08cebd774c93133f428551b1c4c2e2283f71472e6bd3659a8","spec_sha256":"f2d6d9351b74d2e4bdaf2619e8c98603a172cf34a285345bd8bbd5f3f17b2258","decision":"owner approved","delegation_sha256":null,"hook_exception":null}
