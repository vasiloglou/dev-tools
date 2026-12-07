# Phase 1 dev-tools pilot

The holdout covers December 6, 2026 UTC on the operator's machine. Its start is inclusive and its end is exclusive. The selected source labels are Codex active rollouts dated December 5–7 by file placement and Claude Code project and child transcripts for Git-listed dev-tools worktrees. Selection uses row timestamps for the final boundary. See the [spec](phase-1-spec.md) and [machine-readable result](phase-1-pilot.json).

| Harness | Candidate files examined | Distinct eligible sessions | With positive native counters | Model evidence |
|---|---:|---:|---:|---|
| Codex writer 0.174.0-alpha.17 | 50 | 15 | 15 | 15 with a declared context model |
| Claude Code writer 2.1.334 | 20 | 16 | 16 | 16 with a transcript-reported model |

The Codex scan rejected 27 candidate files on the checkout identity check. Both eligible sets fit under the 64-identity cap. This pilot had no measurement for detecting phase bindings or joining review records to usage. Counters establish shape availability during this interval. Their presence provides no measure of captured development effort, request completeness or phase coverage.

| Tracked review inventory at the pinned base | Completed | Failed | Ephemeral launches |
|---|---:|---:|---:|
| Codex | 50 | 0 | 50 |
| Claude Code | 62 | 3 | 0 |
| Unknown reviewer | 0 | 0 | 0 |

The tracked inventory includes milestone and PR rounds. A retained review result establishes a launch outcome. All 50 tracked Codex runs selected ephemeral mode. Review-to-trace matching was outside this pilot for both harnesses. The total number of dev-tools sessions in the holdout is unknown because private and deleted sources cannot be inventoried from surviving metadata.

The amended private snapshot produced byte-identical report output on replay. The allowlist check accepted the real aggregate fields and rejected an injected fictional prompt field. The earlier snapshot remains private and retains the result before the prerelease and denominator correction.

The [source matrix](source-contract.md) records the F9 differences. The two retained transcript shapes support historical adaptation, with the applicable version-specific counter semantics still to prove. Coordinated phase switching, failure and resume for each interactive path and usage from both automated reviewer launch paths remain Phase 3 evidence obligations. The holdout captured neither structured reviewer usage nor a binding that demonstrates those behaviors.

All 15 eligible Codex identities had latest and cumulative counter fields, the reasoning-inclusion flag and a native token_usage_record row. The counter rows had no request ID in the checked fields. Phase 2 must reconcile overlapping shapes. All 16 eligible Claude Code identities had a usage row with request and message identities. This establishes shape presence. It leaves terminality and resume behavior open. The pilot selected only the default local roots specified at the gate, regardless of alternate client settings.
