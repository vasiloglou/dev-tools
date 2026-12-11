# Phase 1 — Admit verification and approval evidence for a gap wave

Awaiting owner review.

## Provenance

Issue #129, milestone plan sections 2, 4 and 9, reproduced at e647dced. Baseline 303aa99 changes ontology evidence only.

## Obligations

| Obligation | Discharge |
|---|---|
| Start after Verify, replay accepted history | Positive CLI case in Tests |
| Preserve boundaries, legacy behavior and file formats | Design and refusal cases |
| Release, docs, index and workflow evidence | Standing rules and phase record |

## Standing rules

- A script change comes with a test. Exercise wave-start through the existing phase fixture.
- The plugins are rebuilt, and released under a new version. Run release_plugins.py bump and build_plugins.py --check.
- A wording change says what prompted it. The description follows the Verify failure reproduced for #129.
- Shared skills stay general. Resolve the active phase and configured index for each consuming project.
- Both agents read the same file. Verify generated plugin and synced behavior from the canonical phase tool.
- Captures on the site are real output. This change calls for explanatory prose. If a capture changes, regenerate it from a fixture run.
- The page that describes it is updated too. Update docs/phase.html and the wave guidance in the implementation reference.

## Goal

After the preceding wave is accepted and the phase is implemented, commit its verification report, enter gaps_found, register and approve a successor plan, and start and accept the new wave with exit 0. A concurrent unrelated product change makes wave-start exit 1 with WAVE_BLOCKED.

## Design

| Capability | Index searches | Decision |
|---|---|---|
| Inter-wave branch movement | wave, receipt | Adapt phase.state, wave_approved_plan_additions and wave_unchanged. |
| Search evidence | receipt, wave | Reuse the accepted plan's searches and the configured components.index receipt location. |

Recorded searches are 42eded473ced4a92a6a00e9daae383ce and 2070a74be9b9471bb81804790dfa2495. Keep wave_boundary and wave_unchanged signatures. In wave_approved_plan_additions(pl, nn, old, current, changed), first establish strict manifest growth and verify the new plan blobs. Then recognize ordinary file additions or updates to NN-VERIFICATION.md and additions or exact byte-prefix appends to NN-DISCUSSION-LOG.md, in the active phase directory. Require ordinary, newly added receipt blobs directly under the configured receipts directory, with IDs and content matching the searches in committed approval evidence for the new plan. Resolve historical inputs from Git objects at the compared revisions. Keep existing supervisor-path checks. The implementation reference describes the public rule.

## Decisions

D1 (proposed) — Scope the exception to a proven approved addition. Extending it to every inter-wave interval would also admit verification or discussion edits on ordinary waves. The positive and negative cases below distinguish these outcomes.

## Tests

Extend the integration fixture with actual Verify entry, a recorded component search, a committed appended approval discussion and DEC, then gap registration, approval, wave-start, audit, wave-accept and replay through implemented. Run the positive case before editing product code and record the failure. Exercise default and configured receipt locations. Independently insert a product edit, foreign verification, log rewrite or deletion, unreferenced receipt, overwritten receipt, symlink or executable-mode substitution and require refusal. Keep ordinary-wave behavior and pre-existing plan approvals covered. The focused gate is pytest on tests/test_tools.py with the wave and approved-phase cases selected. Arm and check the live private phase token journal before implementation, then check the completed run before the phase record.

## Out of scope

Legacy adoption, pipeline overrides, schema migrations and final integration into main.

## Size

Estimate 40–90 lines in phase_tool.py, 70–150 test lines, brief reference and site edits, plus generated delivery and catalogue files.

## Approval instrument

Propose the CLI input and expected-exit cases in Tests for the owner's ruling. The executable regression will run red before the product edit. The plan and spec owner gates are pending.
