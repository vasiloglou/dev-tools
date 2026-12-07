# Phase 2 — Report the effective checks before phase work

**Status — delegated approval (auto=true), December 6, 2026 (ET).**

## Provenance and obligations

Phase 1 completed at 749a971 and is recorded in [002-phase-1](../002-phase-1.md). The Reliable phase checks plan assigns P2.1, P2.2 and review findings F1 and F2 to phase 2. P2.1 covers status, first advance and wave-start with managed, manual and missing hooks, and dvtm applies the equivalent decision before work. P2.2 covers absent, declined, enabled and broken reachability, including enabled-base enforcement through range replay.

| Source | Obligation | Proof |
|---|---|---|
| Plan §§0, 4, 5, 9 and #88 | Shared report distinguishes hook activity, configuration and enforcement. Phase entry refuses an ineffective hook with the recorded phase exception available. Existing phases still report at wave admission. | R1–R4 |
| Plan §§4, 6, 9 and #89 | Make skipped reachability visible. Preserve a base policy and phase-start anchor. Explain upgrade path on absence. | R1, R5, R6 |
| Plan review F1 | The dvtm skill invokes an executable gate with exit 0, 1 and 2 before phase work. | R1, R3 |
| Plan review F2 and §10 | A never-adopted project has an explicit missing status. An in-flight phase's next wave reports the condition. | R2–R4 |
| Phase 1 contract | Reuse launcher and current hook discovery, preserve manual chaining, scoped local GND and immutable base verifier. | R1–R6 |

## Standing rules

Apply all seven project standing design rules by name. **A script change comes with a test** through R1–R6. **The plugins are rebuilt, and released under a new version** through the release bump and build check. **A wording change says what prompted it** by citing #88 and #89. **Shared skills stay general** by keeping optional project rule and reachability choices in the project. **Both agents read the same file** through the synced and installed layouts. **Captures on the site are real output** using R1's recorded examples for updated commands. **The page that describes it is updated too** through the adoption, phase and milestone documentation.

## Design

The existing owners are commits.install for managed/manual detection, commits.check for effective tool and settings discovery, and phase.state for phase commands. Component searches used “inspect install commit hook”, “observe effective readiness checkout”, “resolve reachability gate policy decline” and “report phase entry and range skip”. Adapt their existing paths. Search receipts: 3e05e91f0d6f4730b36c9b8bc0b88854 and c49232c920304b77b51e576eeb07412a.

- `install.py --phase-readiness --root PROJECT --target REF` is read-only and returns a single JSON object with `hook`, `checks` and `reachability`. `hook.state` reports `managed`, `manual` or `missing`. Include a remediation string. The check summary names `index` and `project_rules` and states whether each is configured and installed. Reachability reports `enabled`, `not_enabled` or `declined` and the source of enablement. Use the existing reach-upgrade preference for decline. The command exits 0 for an effective hook, 1 for an ineffective hook, and 2 if it cannot inspect. It performs no hook installation or policy mutation.
- dvtp status, first advance, wave-start and completion surface readiness in the existing envelope. Status and wave-start preserve their ordinary diagnostic behavior. First advance refuses before changing phase state with an ineffective hook. An explicit `advance --allow-missing-hook DEC-NNN` using the existing decision register explicitly covers that phase's exception. dvtm records the JSON result before work and uses its existing owner ruling as the exception when applicable. Phase completion retains its existing evidence gate when reachability is enabled.
- Range checks report reachability absent/declined from the committed comparison, and staged checks report why configured project-rule judgment is skipped. An enabled base or existing phase anchor remains authoritative. A decline never disables enabled verification.

## Proposed delegated decisions

Keep reachability optional with a visible diagnostic. Require an effective hook or a phase-scoped exception at new phase entry. Report an ineffective hook at wave admission in an existing phase and retain its existing audit. Use no project-wide hook opt-out in this phase. Keep the structured results additive to existing JSON.

## Verification

| Case | Expected outcome |
|---|---|
| R1 | The normal installer readiness command reports managed and manually chained hooks at exit 0. Missing hook exits 1, invalid target exits 2. Neither modifies Git configuration. Exercise the plugin and custom synced layout. |
| R2 | A never-adopted checkout reports the missing hook and install command. Staged check reports that project rules are unset even with a checker on disk. |
| R3 | First dvtp advance and the documented dvtm pre-entry refuse with no effective hook. An authorized scoped exception permits entry, and an effective hook admits the normal case. |
| R4 | An already-active upgraded phase with no hook reaches wave admission with a diagnostic and must still meet the ordinary audit prerequisites. |
| R5 | Disabled or declined policy is visible in status, advance, complete and range. Enabled-but-invalid policy remains a visible error. |
| R6 | Removing policy at head does not bypass an enabled base or an existing phase anchor. The original verifier still refuses missing evidence and accepts valid evidence. |

Run focused installation, commit-check, phase-state and reach gate tests, followed by the generated build check, strict component index and applicable staged and reachability gates. Reserve the full matrix for milestone close.

## Boundary and gate instrument

This phase leaves wave override evidence, capability search and dispatch-context suggestions to their designated phases. Use a test-first corpus for the new exit and report contract. Delegate the spec and expected outcomes only after reviewing the exact implementation inputs.
