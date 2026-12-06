# Phase 1 — carry auto delegation through the milestone skills

Awaiting plan review and delegated approval.

## Provenance

The owner selected workflow gates only and an upfront external-action choice on December 6, 2026. Plan sections 1, 2 and 9 assign the work. Baseline 2ea1e2f.

## Obligations

| Obligation | Discharge |
|---|---|
| Single intake across direct, nested and resumed work | Coordinator and phase invocation text plus existing record |
| Ordinary gates advance after verification | Scope the stop rows and commit decision to manual mode |
| External actions are bounded | Intake enumerates required and optional actions and handles unavailable prerequisites |
| Published instructions agree | Generated skill comparison, docs and scenario walkthrough |

## Standing rules

One shared file for both tools, with the plugin build checking delivery. A wording change says what prompted it: step 2 currently says to stop again despite delegated auto approval. Update the page describing the behavior. Rebuild under a new version. Script tests apply if a script changes. Existing captures remain valid unless printed output changes. The skills already share one source for Claude and Codex.

## Goal

After a single intake, auto mode produces zero further workflow approval prompts for its named scope. Manual invocation retains its phase and plan gates.

## Design

Keep the recorded mode, permitted external actions, instrument and limits in existing milestone artifacts. Reuse them when resuming and when calling process-phase. Apply one intake at standalone phase entry. Skip optional maintenance and delegation when omitted. An unavailable required review blocks the affected gate and leaves its evidence pending. Technical failures remain real failures. Keep new mandates generic.

## Decisions

Owner-authorized Claude reviews use the configured tool for this milestone. A changed spec still receives a fresh digest-bound delegated ruling. Explicit owner cancellation ends delegation.

## Tests

Walk through fresh auto with Claude, fresh local-only with a required reviewer, inherited phase, direct phase, resume, manual invocation and a failing gate. Check the actual installed text and run the focused plugin tests, strict index and build check. Run the full local suite at close.

## Out of scope

Remote settings, publication and the separate roadmap phase driver.

## Size

One phase restricted to workflow instructions, relevant references, docs, generated delivery and verification.

## Approval instrument

The plan and this spec receive independent Claude review. Record the reviewed hashes and the delegated spec ruling before editing product files.

### Review amendments and gate expectations

Use the storage, authority, revocation and shared-file boundaries from plan section 10. Update process-milestone and process-phase, including start-of-work probes, the unconditional stop/limit clauses, and the submission instruction. Correct docs/milestone.html. No Python implementation or printed command output changes. The shared builder rebuilds both manifests.

| Case | Expected observation after intake |
|---|---|
| Owner selected Claude and local close | Run required reviews within scope; zero workflow confirmations or remote publication |
| Project suggests a paid reviewer, owner chose local only | Zero paid calls; record mandatory review blocked and continue independent work |
| No choice yet at fresh invocation | At most one bundled intake before external work; optional actions default off |
| Direct phase, then nested or resumed phase | Reuse matching scope and latest owner decision; no repeated go-ahead |
| Legacy resume without corroborated intake | Use local-only; no invented consent or repeated intake |
| Due coder maintenance without selection | Keep installed version, do not record a fabricated owner answer |
| Manual invocation | Preserve existing owner gates |
| Failed required gate | Diagnose and retry in scope; record unresolved failure, no approval prompt or completed record |
| Owner revokes external permission | Honor immediately; no later use of the superseded grant |

Select plugin/build/index checks and local close suite with expected exit 0. Review installed instructions against this table. A contradictory prompt, missing required hold, or unauthorized action fails the walkthrough. No public API, file format consumed by code, or validation executable changes. The two product skill texts are shared by both harnesses. The prose-only scenario matrix exercises the change. No UI captures are affected. The prompt conflict is between the existing auto qualifier at process-phase lines 91–92 and its later unconditional stop and implementation language.

### Final delegated amendments

A direct phase resumes using only that phase's grant. A later whole-milestone invocation takes its own intake. An unresolved failure goes in a working status note; the phase completion record and completion commit remain pending.

| Obligation | Disposition and command (expected exit 0) | Input, reason and invalidation |
|---|---|---|
| Delivery | run `python3 devtools/build_plugins.py --check` | Both built plugins; rerun after any product edit |
| Index | run `python3 plugins/dvt-milestone/skills/components/scripts/components_index.py --check --strict` | Project index; rerun on counted source changes |
| Focused coverage | run `uv run --no-project --with pytest python -m pytest tests/test_plugins.py tests/test_coders.py -q` | Delivery and version prompt contracts; rerun on relevant edits |
| Reach and staged gates | run the shipped reach_gate.py phase with origin/main and the saved phase start, and check.py --staged | Proposed phase tree; rerun after changed inputs |
| Full suite | cadence at local close, `uv run --no-project --with pytest python -m pytest tests -q` | All tests once on final product bytes |
| Scenario review | run independent read-only review over installed skills and the expected outcomes above | Review actual phase bytes and record any mismatched prompt |

The shared references are read-only inputs. The notes/auto-intake.md file belongs to the existing milestone's notes directory.
