# Launch ceiling decision

December 14, 2026 · [Plan §3 and §4, 4B](milestone-permissions-plan.md) · Decision D5

The owner ruled on the resumed milestone, “Keep the hard ceiling. Leave automatic reviewer reuse pending until a verifiable route is available.” This retains the approved scope and leaves A1 open. It grants no permission for a paid qualification, extra review, controller launch or persistent settings change. Existing one-time decisions retain their original scope.

## Evidence

- [Google's CLI credit controls](https://antigravity.google/docs/cli/credits/) describe the credit fallback setting. [Google's plans](https://antigravity.google/docs/plans/) explain the difference between baseline quota and credit overages. On the installed agy 1.5.30, the three read-only probes below established that the settings parser recognizes the switch. The quota response contained remaining limits without an attestation of billing identity, route or enforceable maximum. The review helper's init event verifies the model and review mode. That does not qualify the billing route.
- [Anthropic's CLI reference](https://code.claude.com/docs/en/cli-reference) describes an estimated cap that may be exceeded. The CLI flag alone cannot meet the required ceiling. Claude is also outside this milestone's current reviewer authorization.
- [Codex pricing](https://learn.chatgpt.com/docs/pricing) describes usage beyond included limits on eligible plans. A recorded turn or a usage estimate supplies no enforceable upper bound. No controlled driver route has demonstrated that property here.

| Local command | Exit | What it establishes |
|---|---|---|
| `agy --settings '{"useG1Credits":false}' usage --json` | 0 | A session-only setting is accepted by the quota command |
| `agy --settings '{"useG1Credits":"invalid"}' usage --json` | 1 | Invalid credit setting refused |
| `agy --settings '{"unsupportedFieldZZ":false}' usage --json` | 1 | Unknown setting refused |

No prompt was submitted to a reviewer for these probes. No account values, raw responses or client settings are retained here.

## Conditions to resume automatic dispatch

1. Bind a verifiable billing identity and route to the exact reviewer or controller invocation. Supply fresh evidence of an enforced zero-overage policy or a hard maximum covering the entire launch, including the final request and any automatic retries.
2. Verify the real control and its refusal path without buying an experiment. Confirm that changed identity, stale evidence or absent limits prevent launch. Obtain separate authority before any paid qualification.
3. Cover both the foreground and background paths. Reserve the maximum incremental cost and one launch atomically against the milestone and cumulative balances. Require fresh evidence at dispatch. Preserve ambiguous debits through interruption and resume.
4. Keep the independent requirements for receipt scope, review packet, private data and exact local commit restrictions. A valid grant or an available quota cannot substitute for any missing prerequisite.

The [plan](milestone-permissions-plan.md) requires this decision before implementing dispatch. Keep one-time approval and local preparation available. Do not mark 4B, phase 5 or close complete on the strength of the parser tests.
