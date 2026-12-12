# Phase 1 — Choose how ownership affects a start

Owner-decided (2026-12-11) by delegated approval (auto=true). See [phase gate](phase-1-gate.md) for the approved digest. Administrative updates and subsequent evidence carry no earlier review opinion.

## 2. Provenance

[Milestone plan](ownership-modes-plan.md) §§0–10, [issue #126](https://github.com/vasiloglou/dev-tools/issues/126), baseline `365052c6`. Gemini 4 Neon reviewed draft 3f16155031b02cdefef285eaaeb022ea7c8511ab20e647abbde3392d07ffd882 with the plan and requested changes. The r1 revisions below are outside that opinion. No prior phase.

## 3. Obligations

| Source | Discharge |
| --- | --- |
| #126, six files and protection beyond indexing. Plan §§1, 4D and 5 | §§4 and 6, adoption guide and contributor example. Test D. |
| #126, explicit modes and owner gates. Plan §§0, 2, 4A and 6 | §§6–7, tests A and B. |
| #126, pending recovery, re-enable and installation. Plan §§3, 4B–C, 5 and 9 | §6 callers, tests B–D. |
| Architecture ontology A4, #122 and #124 compatibility | §§6 and 9, legacy cases A and B. Prior measurement gaps stay open. |
| Project gates, plan §§7–10 | §§4, 7–11. Phase entry and completed usage, reachability, review, refactoring and record follow plan §8. |

## 4. Standing design rules

- **A script change comes with a test.** Exercise verify, operate and ontology_call through tests/test_ontology_admission.py before editing their scripts.
- **The plugins are rebuilt, and released under a new version.** Run release_plugins.py bump and build_plugins.py --check, regenerate the index and verify both distributions. Publication stays with the owner.
- **A wording change says what prompted it.** Cite the phase 2 refusal when explaining how to choose enforcement and recover.
- **Shared skills stay general.** The dev-tools example belongs in project guidance (r1). Shared instructions describe all modes.
- **Both agents read the same file.** Check Claude Code and Codex copies of the affected phase, milestone and components skills, including plugin root substitution and sync destinations.
- **Captures on the site are real output.** Use literal configuration examples. Any output capture comes from the test repository run.
- **The page that describes it is updated too.** Update docs/ontology.html and docs/adopt.html with the README and contributor guidance.
- **Preserve verification meaning and existing policies.** Separate workflow admission from verified publication in tests A–C. Keep the current behavior for legacy inputs.

## 5. Goal

For the same omitted path, required exits 3 before workflow writes, advisory exits 0 with a diagnostic and disabled exits 0 without an ownership check. All cases keep ordinary owner gates. Successful verification remains independently testable.

## 6. Design

| Capability | Recorded component searches at baseline | Decision |
| --- | --- | --- |
| Verify ownership and interpret policy | ontology `ccb27e9dbf164eb4a541b05837e4c591`, grace `8c45f397a98541ea916d5948b1b3188f` | Adapt components.ontology. Reuse components.index and the snapshot verifier unchanged. |
| Enter and resume | admission `b83bef36beb045a2925b7f3c13412ed1`, activate `34f74a7df2754d57812b79694c5e5912` | Adapt phase.state and existing request records. |
| Ship to both workflow families | sync `42f73c42be5548ff8988998061ea6b3b`, plugin `a0891586a3a2455a831b6f5266f8fa4b`, delivery `7fb396715a9e4bbb98196ace324534cd` | Reuse sync.copies and plugins.build. No new module or delivery path. |

### Policy and outcomes

The canonical public contract belongs in docs/ontology.html. Keep `.devtools/ontology-policy.json` as the repository switch. A minimal proposed fresh policy is

```json
{"format":"devtools-ontology-policy/2","repository":"sample","owner":"maintainer","reason":"Report missing ownership during adoption","mode":"advisory"}
```

Use the same flat fields for the existing census, rulings and mappings. The owner commits a change to mode to disable or re-enable. Leave evidence in place. Do not assign a synthetic expiry. Update readers before migration. Old readers refuse the new format. Keep an original policy available for rollback.

In `skills/components/scripts/ontology_admission.py` (about 115 changed lines), retain `verify(root: Path, state: Path, exporter: Path, identity: str) -> dict` and `operate(root: Path, exporter: Path, action: str, kind: str, target: str, *, defer_start: bool = False, artifact: str | None = None, admit_grace_at_start: bool = False) -> tuple[dict, int]`. Extract the existing ownership evaluation behind an internal boundary if needed. Apply these rules in order.

1. Keep request identity, locking, cancelled targets, tracked clean view and final Git stability checks. A missing committed policy at the milestone CLI remains pending. An absent standalone phase policy keeps its existing opt-in behavior.
2. Preserve legacy admission/1 and grace/1, including expiry. For policy/2 require a nonempty repository, owner and reason as strings and an explicit exact mode of required, advisory or disabled. Reject ambiguous duplicate keys, unknown mode or format, invalid JSON and a top-level expiry on policy/2. Return pending on control errors. Never derive permission from a working copy edit.
3. Disabled skips census, reviews and export. Required and advisory use the existing evaluation. A minimal advisory policy without coverage reports missing scope. With required this is pending. Missing or incomplete coverage, missing rulings, expired reviewer authority and stale or inconsistent evidence are ownership failures. Report the original path or diagnostic as a warning in advisory. Retain required refusals. Invalid policy field types, Git failures, failed exporter process, broken installation, state I/O or publication errors cannot be converted to advisory success. Separate ownership diagnostics from infrastructure exceptions at their source.
4. Add `mode`, `policy_sha256` and `ownership` to policy/2 successful request results. Use `verified`, `unverified` or `skipped` for ownership and a nonempty `warning` string for unverified. Include policy digest, revision, mode, result and any warning in the hashed receipt. Only verified may publish a snapshot or replace verified.json. Old cached proof cannot turn a skipped request into a verified one.
5. Re-read policy on start and resume. Preserve original admitted records. On a successful repeated start report current results separately under `current_mode`, `current_ownership` and optional `current_warning` alongside the current receipt digest. A newly required refusal returns 3 without rewriting an admitted record. Status reports historical state. For a deferred policy/2 start bind authorization to the committed policy digest and revision. Verify both on confirm before accepting the artifact. If changed return pending, require retry and keep the same ID. Keep the existing special grace path. Never admit an absent artifact.

### Classification and evidence (r1)

These refinements govern rules 2–5. Reject duplicate policy keys during decoding before format dispatch. For policy/2 validate all supplied field shapes before branching, even in disabled mode. Reject a top-level valid_until including null. Validate source arrays, exclusion and manual-source objects, review arrays and zero-source ruling objects, including member types and safe paths. An absent census field means missing coverage. A provided field of the wrong type is a policy error.

Only a dedicated ownership failure can become a warning. Classify at the point of use. Missing mapping files or review records, absent reviewer authorization, absent scope fields, missing or conflicting file classifications, stale evidence and digest disagreement with a well-formed ruling are ownership failures. A missing policy, malformed mapping or review JSON, invalid schema, invalid exclusion, untracked file under governed sources during evaluation, or missing or untracked required exporter or settings are control errors. Defaults still apply to optional absent settings. Check installation integrity before returning an advisory warning where a missing scope would otherwise mask it. Disabled skips evidence, scope evaluation and export. Never catch all Pending, KeyError, ValueError or process errors as ownership failures. Preserve legacy behavior on well-formed legacy files.

Keep verified.json as the existing cache of inputs, snapshot_sha256 and source_count. Bind format and policy digest in inputs. Wrap the verified result in the request receipt after cache lookup. Keep mode and outcome in the request, including on cache hits. The lookup consumes the referenced devtools-ontology/1 snapshot, not verified.json. Do not publish a new verified cache on warning or skip.

### Entry and delivery

In `skills/phase/process-phase/scripts/phase_tool.py` (about 15 lines), keep `ontology_call(pl: Planning, *command: str) -> None`. On successful start expose the current advisory diagnostic once on stderr for either output format. Preserve machine-readable stdout. Emit only on start. For reuse read only current_warning, even when absent. Otherwise read only warning. Never print the confirmation warning. Apply that selection to the milestone instructions too (r1). The milestone start, process-milestone and milestone process-phase instructions surface the current warning and continue on exit 0. Retain exit 3 recovery. Keep standalone phase completion separate from entry. Preserve independent owner gates, search requirements and verified-only lookups.

Rehearse advisory for dev-tools in a test repository with the policy copied from main, retaining mappings and owner-approved exclusions. Keep the live policy on the prior format until after reader rollout as specified in plan §5 (r1). Check any changes from #135 before integration. Document how the incident's setup module raises a responsibility question, how invocation controls and the planning template need an explicit scope decision, and how two guidance files can reuse an established exclusion. No new automated classifications.

## 7. Decisions

| ID | Proposed ruling and cost | Status |
| --- | --- | --- |
| D1 | Default new examples to advisory and schedule dev-tools activation after release (r1). Silent migration of existing enforcement would change exit 3 to 0 without consent. | Approved by delegation, 2026-12-11 (o) |
| D2 | Keep control or infrastructure errors blocking. Allow missing ownership in advisory. Treat disabled as an explicit indefinite choice. | Approved by delegation, 2026-12-11 (o) |
| D3 | Require updated readers before switching formats. This costs an upgrade but protects older installations from silently misreading policy. | Approved by delegation, 2026-12-11 (o) |

## 8. Tests

Use plan §9 commands. Each focused pytest invocation should exit 0 after repair. First show the unsupported policy refusal on the baseline.

| Gate and file | Cases and expected results |
| --- | --- |
| A, tests/test_ontology_admission.py | Identical omitted source in required 3, advisory 0 with path, disabled 0 without export. Missing scope, mappings, missing review, expired authority and stale evidence yield 3 or advisory warning. Valid required and advisory both verify. Check old snapshot bytes and presence or absence of new proofs. |
| A, same file | Invalid control fields, duplicate keys, malformed JSON, uncommitted policy, concurrent Git change and exporter failure refuse with 3. State write failure must exit nonzero. Legacy expiry, verified policy and absent-policy behavior stay as before. |
| B, same file | Retry a pending start after a mode change. Assert same ID, one artifact, cancellation 3, no stale warning on reuse, restored required 3 on new and previously admitted targets, preserved status. Confirm with missing artifact or changed authorization returns 3. Test real phase setup and init, warning in stderr and clean JSON, plus standalone completion. |
| B, tests/test_phase_branches.py and admission fixtures | Exercise a refused ordinary phase transition under disabled. Verify an existing branch or phase gate still refuses and no state advances. Check milestone instructions retain the owner gate. |
| C, admission fixtures and tests/test_plugins.py, tests/test_sync.py | Run both milestone and phase targets through plugin and synced scripts for A's three modes. Check fresh setup, upgrade from legacy, no policy rewrite, deployed instructions and both plugin builds. |
| D, tests/test_own_index.py, tests/test_ci_local.py and plan §9 | Index and CI wiring exit 0. Test the proposed policy in an isolated fixture and keep the actual candidate on its original format. Verify admission on the committed candidate before integration, validate guide examples against the CLI and reconcile all release files. |

Additional required cases (r1), using the files and gates above.

- A. For all modes refuse valid_until even in the future. Test each invalid shape from §6, missing scope versus wrong types, invalid evidence JSON, untracked governed source under advisory, missing or untracked synced exporter and referenced settings, untracked disabled policy, dirty edit from required to disabled, and Git read failure. Expect 3. Inject separate snapshot and cache publication failures and expect nonzero. Test lookup on the verified snapshot for both verifying modes, then repeat with a populated cache and require skipped or unverified after a policy change.
- B. For json and md exercise setup, init and activate. Check exactly one stderr warning through start and confirm and none after a repeat verifies or skips. Exercise an ordinary gate refusal under both advisory and disabled. With both defer flags require authorized before confirm for policy/2. Commit a revision with unchanged policy between authorization and confirm. Require 3 then resume and confirm under the same ID. Separately exercise policy change and missing artifact.
- C. For both plugin families and sync, exercise pending, repair by mode change and re-enforcement on a fresh target. Upgrade committed examples of admission/1 and grace/1 separately. Compare status and original receipt before and after migration.
- D. Verify the released pre-upgrade reader refuses the disposable policy/2 example while the updated reader admits it. Ensure original policy format and coverage remain viable for the live workflow before activation.

## 9. Out of scope

No historical snapshot migration, new installer command, authority delegation, review policy change or retroactive admission. Do not claim historical trial coverage.

## 10. Size

Estimate 190 changed Python source lines, 360 test lines (r1) and 90 guidance and policy lines before generation. Record observed changes separately.

## 11. Approval instrument

Gate on this prose and D1–D3 after independent plan review. The owner gate precedes product code. Delegated ruling recorded December 11, 2026 (o).

## 12. Implementation findings · December 11, 2026

These observations supplement the approved spec. The gate and the copy under plan-r2-agy preserve the earlier text.

- The legacy reader refused a policy/2 retry with exit 3. Retaining the old policy through delivery is necessary. The live assignment refresh has its own owner ruling in [auto-intake](auto-intake.md).
- The snapshot verifier reports several kinds of failure through ValueError. The admission boundary translates only the specific ownership diagnostics. Canonical paths matter. An overlong locator for src/core.py warns in advisory. The spelling ./src/core.py remains malformed and blocks.
- A deferred authorization can differ in revision and policy together. The implementation reports a policy change first. A second case moves only the revision. The guide fixture now checks a future top-level expiry as well.
- The [first diff review](reviews/phase-1-r1/review.md) exposed two compatibility regressions. Authority over managed settings comes from the committed receipt. A local receipt has none. A valid exporter path can include parent segments, including a path leaving the repository. Inspect repository links before resolving those segments. Six regression cases failed before repair. Three link controls continued to refuse.
- The source delta is 267 additions and 54 deletions and the test delta is 493 additions and 19 deletions against phase entry. The controls for input shapes, cache and confirmation boundaries and installation compatibility account for the increase over §10. There is no new product module.
- The [follow-up review](reviews/phase-1-r2/review.md) found a missing parent could mask a link and hidden settings could contradict the committed tree. Four new cases reproduced both directions of the settings error and the path error. Resolve exporters strictly and consult the selected revision for managed settings.
