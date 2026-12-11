# Gate D on 0.1.94

The approved Codex gate exited 0. All 40 Codex slots verified in a single fresh run on Codex CLI 0.174.0. The 24 routing cases exercised fresh and mixed plugin and sync delivery in both workflows. The 16 installed-artifact cases exercised milestone and roadmap execution, issue and PR handling, hand-off, takeover, prompt context and intercepted writes twice each. All six milestone planning runs preserved the pending plan and spec. The fixtures allowed workspace writes.

The original 80-slot grader exited 1 with 40 pending Claude slots. The owner deferred that coverage, including the routine-fix and ambiguous-write cases. Native Claude write behavior is pending. Earlier results of 15, 26 and 29 verified Codex slots remain in the [verification history](../verification.md).

The batch used the manifest digest in manifest.sha256. The collector checked each installed artifact and revision before the first live call. The Codex-only score replays the same evidence against the frozen Codex subset using the product grader. Raw transcripts remain private.

- [Preflight](preflight.log)
- [Codex results](codex-results.json)
- [Sanitized observations](observations.json)
- [Full-matrix result](full-grade.log)
- [Measured implementation](measurement.json)
