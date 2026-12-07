# Phase 4 · Recover accepted Python safety evidence across phases

**Status — delegated approval (auto=true), 2026-12-07.** See [the Phase 4 spec gate](../010-phase-4-spec.md).

## Provenance and obligations

Draw on C4, the Phase 3 immutable comparison, and the plan-r4 recovery and trust findings. A fresh checkout must reconstruct the same decisions, applicable case IDs, last observed revision and next local replay command before it runs a test. Retain the seeded regression scenario or its exact reconstruction recipe for the Phase 6 guide.

## Standing design rules

Use actual public phase, standalone PR and takeover commands in disposable repositories. Preserve authority, decision provenance, narrow claim bounds and inherited unknowns. Test generated and synced delivery. Update the phase and commit hooks’ documentation with actual output. Ship changed skills under a new generated plugin version.

## Design proposal

1. Extend the shared Python contract runner with a staged phase comparison that uses the original phase-start record and ref. Distinguish cumulative changes from phase-local ones. Keep the cumulative target’s policy for both. Protect mandatory selection over staged bytes. A missing original ref makes the local claim unverified. A standalone PR can still compute its cumulative result.
2. Reuse the existing phase-start and Git snapshot helpers. Anchor verification to the original phase start and distinguish checkpoint metadata from a test observation. A candidate-written result, even with correct input identities or a second candidate-written record, cannot satisfy an obligation. A trusted re-run judges the current bytes before completion.
3. In a PR, check with the runner and policy pinned to the protected merge base when the policy was enabled there. A standalone PR needs no milestone files. On first enabling PR emit a prospective trial, then enforce future comparisons based on the accepted policy. Use the project’s explicitly selected test Python.
4. Use the existing hand-off and phase notes to surface a compact recovery inventory and one next local command. A missing result file despite a report ref is unverified during inspection. The verifier can recover through a current replay. An expired waiver restores the underlying case result; only the protected policy may authorize a scoped, time-limited waiver.
5. Update both delivered workflow entry points, commit-checks, takeover and the documented custom-job integration. Preserve existing policy and hook behaviours when disabled. Gate all paths with the same verifier.

## Corpus and approval instrument

Lock one fresh-checkout scenario with two phases before implementation. Introduce a shared-helper regression and a counterfeit passing checkpoint. Verify that the new chat can read the owner decision and last observed revision without running code, that replay catches the regression, and that changed test/configuration bytes cannot weaken the protected case. Exercise missing ref, branch rename, failed report publication, expired waiver, valid protected amendment, standalone PR, disabled project and enabled base. Pin exact exit expectations before implementation.

## Verification boundary and deferred work

Phase 4 claims the two plugin and synced layouts and black-box policy agreement. It does not establish fleet overhead or workload coverage. Phase 5 supplies adoption and cost measurements. Phase 6 publishes the user-facing walkthrough through the owner-approved GitHub Pages path.

## Public surfaces and verification

`python_contracts.py begin --target TARGET --state PATH` records the phase start. `phase --target TARGET --state PATH [--prior REPORT] [--inspect] [--output REPORT]` verifies staged bytes and both applicable comparisons. Use `check.py --range BASE..HEAD` for the standalone PR and `handoff.py takeover --safety-target TARGET --safety-state PATH --safety-checkpoint REPORT` for recovery. The normal phase tool uses a phase-local `NN-SAFETY-START.json` and `NN-SAFETY-REPORT.json`. Required results share the Phase 3 exit family. The direct selection is tests/test_python_safety_workflow.py with the original contract and affected phase, hand-off, install and release controls. Preserve a checkable fixture and exact invocation for the site guide.
