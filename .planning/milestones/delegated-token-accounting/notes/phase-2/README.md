# Phase 2 fixture guide

Start with [the inputs](cases.json). For each story, decide which attempts contribute, where their counters belong and what the caller sees. Compare your predictions with the separate [answer key](answers.md) before ruling on [the spec](../phase-2-spec.md).

These are synthetic stories. No account, real prompt or provider invocation is needed. A Codex array gives inclusive input, cache reads, output and reasoning within output. Null means unavailable. Claude fields use separate buckets. The names are local fixture handles. The harness supplies unique private identifiers and fixed UTC times.

1. **Combined.** Replay the phase 1 family, deliver the new helper result twice across a collector restart and import twice. Include both reviewers and the interrupted helper.
2. **Helpers only.** Launch two equal calls with different identities. Remove the driver entirely, then repeat with an armed but unmeasured driver.
3. **Stream.** Deliver two increments and a covering total. Repeat with a truncated second turn and with a summary whose membership cannot be proven.
4. **Recovery.** Register before midnight, lose the collector and change phase. Try recovery first without a terminal receipt and then twice with the original receipt.
5. **Review.** Put legacy and delegated settings together. Exercise each reviewer with and without a driver, including a nonzero exit with measured usage.
6. **Mixed.** Combine a measured Codex driver and a partial Claude review. Compare a missing output with an explicit zero.
7. **Collision.** Join a stream to history by a proven call identity. Then change the amount, binding or identity alone.
8. **Consent.** Try an unapproved source, a journal alias, a failed initial write and a failed final write. Withdraw consent before a late delivery.
