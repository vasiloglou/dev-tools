# Phase 3 · Review and repair boundary

December 14, 2026. Delegated approval (auto=true) for the [review](reviews/phase-3-r2/review.md) of d17ef2cd. Keep all seven answer groups. The [reviewer change](reviewer-change.md) records the interruption of the previous attempt, which produced no opinion. Gemini reported a 29,204-byte truncation after the full canonical diff, inside the additional copy of milestone_grants.py. It did not see the trailing measurement module. I ran the following reproductions with Upgrade on disposable accounts and inspected the routing companion and journal implementation separately.

- F1, blocking. With only routing in main, pairs in two sibling worktrees yielded `duplicate` from the first. Removing its pair yielded `foreign`. Separate visibility for the local pair from full impact when the inherited main pair is involved. Keep explicit coverage of inheritors.
- F2, blocking. Double quotes, consistent single quotes and repeated spaces each yielded `unknown` despite equal literal arguments. Support provable literal quoting including Unicode, without accepting shell syntax, substitutions, ambiguous escapes or running a command. Preserve the original spelling in the old command binding.
- F3, hardening. Each separately pinned unrelated matcher or timeout group yielded `unsupported`. A pinned `git status` yielded `unknown`. Accept known synchronous forms with verified independent classification, preserving their bytes. Reject unverified or ambiguous handlers and capture candidates even if labelled unrelated.
- F4, hardening. A 0600 journal in a 0755 home was eligible for comparison. Repair refused without a useful diagnostic. The actual usage writer also refused at arm with exit 1 and `usage journal directory must be private`. Retain the private parent requirement. Give an actionable private diagnostic, document the requirement and test it. Never infer permission to change a directory or new journal.

Both hardening findings concern this phase's capture diagnosis. Keep explicit quiescence and no restore of the preimage during the approval window. Client and external source attestation cannot be inferred from filesystem inspection. Retain the real-client residual. Run failing controls first, then a single repair bump and the affected gates. No live changes.

## Review convergence

Two substantive opinions at most. One follow-up is authorized to examine the blocking repairs. Stop after it or when more than half the findings concern earlier repairs, a majority are completeness, or two consecutive flat or rising counts accompany falling severity. Changed bytes inherit no opinion.

| Round | Seats | Per-seat counts | Self-inflicted / total | Blocking / total | Severity ceiling | Verdicts |
|---|---|---|---|---|---|---|
| phase-3-r1 | Claude Code | unavailable | n/a | n/a | n/a | interrupted, no opinion |
| phase-3-r2 | Gemini 4 Neon High | 4 | 0/4 | 2/4 | blocking | CHANGES_REQUESTED |
