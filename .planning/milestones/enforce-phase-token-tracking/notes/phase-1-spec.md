# Phase 1 spec — require observed token capture

Approved under the delegated plan and spec rulings on December 7, 2026.

## Intent and boundaries
Make per-phase capture the default on the dvtm numbered phase path. The earlier accounting milestone closed with a working stream controller and optional private journal. The local test on December 7 showed that a completed native CLI turn can leave an armed journal empty.

## Contract and reuse
Extend skills/coders/scripts/usage_capture.py with a default per-user private journal and a read-only phase check. Keep explicit paths and legacy journals usable. On phase entry establish a binding and preserve its activation boundary across same-phase retries. Check current checkout, project, phase, milestone and a completed measured driver run from that activation. Refuse an unarmed, stale or unmeasured phase and give the operator a concrete recovery. Call the check before implementation and before recording completion. In milestone planning and orchestration name the same prerequisite and commands. Use released coders.capture and coders.usage representations.

## Acceptance and impact
Exercise the CLI from the worktree with no explicit journal and with the existing explicit option, across two phases, a switch back, other worktrees, unsupported capture, review-only events, interrupted events, retries and a positive observation. Verify access restrictions and compatibility with replay. Update generated artifacts, component entries and public docs. Use the plan section 9 gates. A fresh native hook requires client trust. A real turn from a supported stream integration can supply equivalent phase evidence.

## Standing design rules
A script change comes with a test in tests/test_usage_capture.py. The plugins are rebuilt and released under a new version through release_plugins.py bump. Wording changes follow the witnessed empty journal. Shared skills stay general through checkout and user-relative resolution. Both agents read the same file and use their supported event sources. Site captures use real output when changed. Update the token accounting page that describes the new behavior.

## Ruling
Pending review of the milestone plan.

### Review amendment
The plan amendment governs timing. Bind worktree and harness before the first development prompt. Check an open run before implementation; check completed observed driver work after its turn, including a partial row carrying a numeric counter. A supervised implementation turn permits a one-turn orchestrator. A driver running in its own prompt stops at the necessary boundaries. A phase completion test excludes earlier activations, different harnesses, review or child-only usage. On retry preserve activation for the same binding. Add a timestamp to the binding and copy it through start_run; retain v1, initialize legacy bindings on first arm. Explicit journal arguments override the shared private default. Use the same option in configured hooks. Supply a trace root; unsupported writers must remain unmeasured. Both installed plugin and synced commands must resolve the shared script. Test arm and the new check via test_usage_capture.py; run pytest for the three usage suites. Update docs/coders.html, docs/token-accounting.html and docs/milestone.html. Existing site screenshots require no change. Record live verification as a count and supported version.

Delegated approval (auto=true), December 7, 2026. The check takes harness and session on entry and returns the exact run ID. Completion requires that ID and the same harness, session and activation. Completed means status completed; exclude failed, interrupted, child-only and review-only. Print capture issue names for a measured-turn refusal, including unsupported writers. Retain original prompt attribution on switches. This ruling supersedes the initial timing proposal.
