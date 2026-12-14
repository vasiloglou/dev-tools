# Phase 4 · fresh implementation turn

**Required input for the phase 4 harvest · 2026-12-13.** The owner selected fresh-turn enforcement under O5, P4A and G4 after the disabled-hook investigation. This note supplies regression criteria for that spec. The phase remains dependent on phase 3.

## Observed failure

[Baseline observations](../evidence/capture-entry-baseline.json) use the released 0.2.14 observer, matching the source at 5185bae6. In a disposable Git checkout arm a new private journal. Submit synthetic turn A using the Codex lifecycle handler. Enter A, omit its Stop and omit the submit event for the next prompt B. With the same session, invoke the documented entry check from B. The released checker exits 0 and returns A's run. Rearming the same phase preserves this failure. Another session is refused. Open-run completion is refused. A new submit C yields a distinct ID.

The observer cannot see a prompt whose submit never arrived. Current entry accepts the only open run matching the activation and session. That is consistent with both a repeat check inside A and a missed boundary before B. Neither a clock threshold nor the most recent journal row can distinguish them.

## Required outcomes

Bind live entry to evidence of the current turn obtained independently from the caller's last journal row. Use a trusted driver turn identity or an equivalent fresh per-prompt binding. Determine the available source on each harness before selecting the interface. If a native client cannot supply one, deny mandatory entry with a recovery action. Never infer the current turn by asking the journal which run is open. Preserve historical replay and diagnostic listing. Keep all private identities outside Git.

| Case | Controlled event sequence | Required outcome for the live gate |
|---|---|---|
| FRESH1 | Arm without a submit, including both hooks disabled | Entry exits 1. No usable run |
| FRESH2 | Submit A, check twice with current A evidence | Both exit 0 and return the same run |
| FRESH3 | Miss Stop A and submit B, same session, current evidence B | Exit 1 without returning A or closing it as observed |
| FRESH4 | Repeat FRESH3 after rearming the same phase | Exit 1. Retain the original gap for diagnosis |
| FRESH5 | Only A is open, current-turn evidence unavailable | Exit 1. No fallback to session-only entry |
| FRESH6 | Submit C after the gap | Entry for C exits 0 with a different ID. A is superseded and cannot satisfy completion |
| FRESH7 | Replay A's stop late, or change session, phase or worktree | No incorrect attribution to C. Mismatched entry and completion exit 1 |
| FRESH8 | Complete C with supported measured driver usage | Matching completion exits 0. Open, missing or unmeasured completion exits 1 |

Start with the existing capture tests in `tests/test_usage_capture.py`. Exercise the real CLI and the calling phase protocols, using isolated journals and synthetic events. Cover both plugins, both clients, sync, resume and hand-off. Check that no identifier, raw command or transcript is published. Require a negative control that restores the old session-only predicate and fails FRESH3. A synthetic submit cannot establish live capture for the milestone itself.
