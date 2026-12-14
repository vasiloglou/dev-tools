# Dependency exposure before parallel work

**Owner approved with anonymization · 2026-12-13 · auto=true.** Claude Code, Fable 5.2 high, requested changes on round 1 and approved round 2 on plan SHA-256 `7bdb68c2ac4a3209bf6925ad49d71e9e29395d4faf17eadf623f0c195b7f8bce`. This public copy implements the owner's attribution condition. [Plan gate](../001-plan.md) and [review history](../README.md#independent-plan-review) distinguish the reviewed bytes from this amendment.

Give a supervisor a useful answer before two plans start from the same commit. Which interface needs a conversation, what evidence points to it, and can the plans still proceed together? After integration, show which warnings matched the first candidate. Test whether a model can spot missing work that cheap checks miss.

Completion requires E1–E4 and the gates in §9, a public runnable example, documented skills working in both installations and sync, a reproducible offline experiment with an explicit result, a question sweep, independent close review and separate owner ruling. A useful negative result is sufficient. Live observations require separate consent and cannot hold up the offline deliverables.

## 0. Binding design rules

- **Advice only.** An alert never blocks admission, edits plans or receipts, creates a branch, orders work, authorizes spend or changes an owner gate. Absence of alerts does not certify independence.
- **Freeze before observation.** Bind inputs and attempts. Keep the first candidate, repaired candidate and missing evidence distinct. Keep private forecasts outside supervisor context and Git.
- **Show the witness.** Give the direction, evidence kind, path and location or declaration. Keep ownership clues, exact code links, schema failures and measured cost separate.
- **One contract across clients.** Use existing plan readers and scope rules. Apply every [project rule](../../../../.devtools/project.md) and [both-plugin requirement](../../../../CONTRIBUTING.md#every-feature-ships-in-both-plugins) at each phase. No project-specific names in shared logic.

## 1. Scope, sources and authority

Owner request of 2026-12-13 covers planning the capability, predictive work partitioning experiment, skills, GitHub Pages and an example adapted from an anonymized historical replay. Baseline `f1b498de7c8d80d83f45ecbb13eaf9a70c10c516`. Milestone admission `8e709d24a54c77c1778fbdabc37077573980e0b4bd21ab3b4818afd93af416f9` exited 0. The owner delegated the remaining milestone rulings with `auto=true`. Existing [roadmap](../../../ROADMAP.md) assigns no predecessor. No change to #112's disposition.

| Source and section | Observation, inherited limit or owner obligation | Delivery and gate |
|---|---|---|
| Owner request and [replay summary](replay.md), findings 1–3 | Directory ownership recovered two pairs. A strict reader rejected a planned key. Reproduce both mechanisms without exporting private material. | E1, E2, E3 |
| `skills/phase/process-phase/scripts/phase_tool.py`, parse_plan, overlap, dedup_declarations, wave_layout and wave_producers | Component `phase.state` already reads tasks, scope and declared candidates. Wave admission has side effects. Reuse the readers, leave transitions alone. | E1–E3 |
| `skills/phase/process-phase/references/implement.md`, “Admit work before dispatch” and “may also touch” | Caller grep, approved scope and branch admission already apply. Add an optional check at that point. | E2, E3 |
| `skills/components/scripts/components_index.py`, import_nodes and resolve_imports | `components.index` resolves package imports with its own settings. This experiment needs frozen blobs and source lines. Use Python AST, preserve different semantics explicitly. | E2, E3 |
| [Routing comparison](../../dependency-update-routing/004-phase-3.md) and [close](../../dependency-update-routing/006-close.md), question sweep | Two completed comparisons tied at zero stale edits. Keep failed attempts, fixed inputs and no routing rollout. | E4 |
| [Context amendment](../../agent-context-selection/004-plan.md), [comparison](../../agent-context-selection/005-phase-3.md) and [close](../../agent-context-selection/006-close.md), boundary | Median total savings 1.34% versus 15% target. No further trial delegated. `coders.usage` can retain cost observations separately. | E4 |
| [Project](../../../PROJECT.md) and CONTRIBUTING, “Every feature ships in both plugins” | `plugins.build`, `plugins.parity`, `plugins.release` govern paths, installed observations and release checks. Both harnesses and relocated sync need evidence. | E1–E4, §5 |
| Released start-milestone, process-milestone-phase and process-milestone, review and close | Preserve capture, approvals, focused tests, impact selection and separate review. | All phases, §8 and close |

Index review found one older description in unrelated `cleanup.scan`. No external components were indexed. Searches for forecast and the example's strict reader found no applicable implementation. The project search receipts accompany the plan. The previous milestones are closed. Their integration and publication decisions remain with the owner.

## 2. Contract proposal and product behavior

### Before dispatch

Offer an explicit read-only `dependency-exposure` skill and an optional invocation in the roadmap implementation protocol before `wave-start`. Proposed command shape is `phase_tool.py --format json wave-exposure NN W --base FULL_SHA`. Use an ordinary committed roadmap plan set and the saved planning root. Bind repository, full base, phase, wave, selected plan paths and byte digests. The check can preview committed drafts. Verify the binding against the actual admission before treating a preview as the dispatch snapshot. New attempts get a new identity. No changes to `wave-start` or its success criteria.

For each distinct pair A → B, A owns a potential producer. Show three independently selectable reasons in one row. B reads a path A owns, B names an identifier in A's declared additions, or a base Python file owned by B imports a module owned by A. Show existing prerequisites and overlap checks separately. Include tests and unit-test declarations, directory descendants and supported patterns. Retain ambiguous and shared paths as qualified evidence without asserting a unique owner. List unowned reads as context, never assume they need editing. A solo wave is valid with zero pairs.

For the first version use absolute Python `from module import name` statements and a declared source root. Display import sites, scope breadth and limitations. Keep common modules visible so their false alarms can be measured. An unsupported or incomplete analysis must distinguish unknown from empty. Never execute scanned sources, import a project package, follow links, invoke verification commands or read secrets into the report. Redact source contents and limit evidence to safe metadata. Missing or unsafe input refuses the standalone request. A separate human decides whether to coordinate, amend scope through normal gates or proceed unchanged.

### After integration

Offer a second explicit mode with frozen base, candidate and track identities. Compare the forecast with new top-level Python functions and classes directly imported across plans, once per ordered pair, preserving exact file and symbol witnesses. Report both planned ownership and actual track ownership with unmatched changes, ambiguous paths and exclusions. Keep the first assembled candidate before dedup repairs distinct from subsequent accepted code. No acceptance is inferred. Use the existing acceptance receipt for a retrospective comparison only where applicable. Missing first-candidate evidence stays unknown.

### Predictive work partitioning experiment

The experimental mode asks who might need a common primitive, which plan lacks a reader or writer, and whether a boundary change would help. Give the anticipated consumer, producer or missing role, proposed grouping or order, falsifiable reason and abstention option. Keep suggestions hidden while the work runs. No model writes a partition or steers a worker. §4 E4 defines the comparison.

## 3. Dependencies and artifact homes

Phase 1 → phase 2 → phase 3 → phase 4 → close. Each phase is mandatory. Live evaluation is a separate opt-in extension of phase 4. No private repository, hosted model, release tag or future wave is required for the offline gates.

Use `examples/dependency-exposure/` for the runnable story, `tests/fixtures/dependency-exposure/` for independent expected answers, `tests/test_dependency_exposure.py` for behavior, `docs/` for the public site, shared `skills/` for delivered protocols and scripts. Keep the scoring key outside all predictor inputs. Planning notes here, reviews in `notes/reviews/`, numbered records at the milestone root. Private raw trials and token evidence stay outside Git. Keep only consented aggregate evidence and synthetic cases in public records.

## 4. Phases, deliverables and criteria

### Phase 1 · A shared stop helper and a reader left behind

Build the [first draft spec](phase-1-spec.md). A fictional bookshop import stops at a spending limit. Show why independent catalog and translation edits share a stop helper. Then add a field to a saved run configuration and watch an unchanged reader reject it.

- **E1a** Two independently authored plan snapshots and an unrelated control exercise the existing parser. Separate base, first integration, repair and expected answers. No private data.
- **E1b** A standalone standard-library round trip shows the old success, policy-only failure, default failure after adding a notice, repaired success and unknown-key refusal. The same reader handles every key in each schema revision.
- **E1c** A linked GitHub Pages walkthrough uses real output and an accessible before/after diagram. A clean checkout reproduces it without credentials or a model.

### Phase 2 · Show dependency evidence before the wave

- **E2a** Ship the preview and explicit skill from §2. A user can run it against the example from a disposable checkout. Compare each signal, union, direction, line and control against the independent key. Extend the corpus at the phase 2 spec gate with a separately approved key. Include a declared symbol named in another plan with no read or import evidence, a similar but distinct identifier, renamed modules and alternate paths.
- **E2b** Prove read-only operation and stable evidence for the same commit with a dirty checkout. Test invalid roots, scope ambiguity, missing inputs, syntax failures, unsupported imports and a solo wave. No implicit gating, suppression or configuration migration.
- **E2c** Integrate the skill and optional roadmap prompt, document the unchanged milestone workflow and verify §5 distribution and Pages gates.

### Phase 3 · Compare the first candidate and the repair

- **E3a** Implement the comparison in §2. At the phase 3 spec gate extend the corpus with a separately approved track manifest and key. In disposable repositories construct separate sibling track commits and integrated snapshots from the same base, including unlisted and overlapping edits. Pin identities independently of the analyzer, then exchange two labels as a negative control. Reject mismatched identities and non-descendant candidates. Show a new cross-track import, an existing-name control, a new helper with no consumer and a duplicate use counted once. Separate exact import sites from plan-pair hits.
- **E3b** Run the example through both snapshots. A later corrective plan cannot earn first-dispatch credit. A missing owner is recorded separately. Include an unlisted consumer and overlapping tracks with a visible attribution limit.
- **E3c** Add the comparison to the skill, optional integration guidance and public example, with distribution gates. Keep schema checks as explicit project tests. The analyzer does not run them.

### Phase 4 · Test predictive work partitioning in shadow

- **E4a** Add a documented optional experiment protocol to the skill, plus a reproducible offline packet builder and scorer. Freeze method version, eligible roster, attempt, wave inputs and question before observation. Validate independent sealed submissions against hashes. Prevent later plans, answer keys, outcomes and reviewer findings entering inputs. A seal is an integrity check. Use separate access-controlled storage and a separate evaluator for concealment. No autonomous provider calls.
- **E4b** Compare current declared prerequisites and write overlap, the phase 2 rules individually and combined, forecasts alone and forecasts added to that union. Use the same snapshots. Score deterministic controls and prewritten synthetic forecast submissions including misses, abstentions, duplicate guesses, false alarms, flipped order, missing attempts, matched and unmatched missing roles and a later repair. In the second wave of E1 the missing reader forecast matches the documented repair only when its artifact, role and failure mechanism all equal the independent event key. Change each field alone and require no match. Neither outcome changes any pair count. Include the solo case offline even though the live sampling frame excludes it. Demonstrate a failed integrity check and both outcomes of each decision rule. Record synthetic results as instrumentation evidence only.
- **E4c** Deliver a ready-to-run prospective protocol, Pages example, paired checks and a decision record. Without an authorized, complete live sample the recommendation stays unproven. Never count a scripted answer as model performance.

#### Proposed prospective design and budget

With separate owner approval, preselect the next ten eligible multi-plan roadmap waves in named consenting projects. Count first working admissions once. Log every exclusion and restart. Freeze before dispatch and preserve the first integrated candidate before repairs. Keep both report and forecast hidden in this arm. The regular supervisor receives only the usual checks. Register model, prompt, access and fixed per-call input limit, price ceiling and total currency cap before any external transfer. Proposed maximum three independent no-tool forecasts per wave, 30 calls total, two risks per response, no replacements. Current live authorization and spend are zero.

A prediction names a directed pair among the initial roster or a missing role. Score only roster pairs on the first candidate. Report hits, extra alerts, misses, possible ordered pairs, precision and recall with zero denominators marked unavailable. For repeated forecasts report each separately and a prespecified two-of-three vote per pair. Never pool three calls as three waves. Keep missing-role predictions in the risk ledger only. An invented plan ID is invalid. Track later repairs separately. A reviewer unaware of the forecasting arm matches each risk to a documented amendment, duplicate finding, refused wave, gap or reader failure by affected interface and mechanism. Count each event once per method and wave. Require a second adjudicator for disputed matches. Record unverified claims, ties, unavailable outcomes, calls, tokens, elapsed time and review minutes. No savings claim from a hidden intervention.

Proposed cutoffs after ten complete waves, subject to owner ruling before launch. Stop the deterministic approach for revision if it flags over half of eligible ordered pairs or anticipates no verified repairs. Drop the model arm if it adds fewer than two distinct verified repair events beyond the deterministic union or fewer than one third of all submitted risk statements verify. For event credit, at least two distinct calls in the wave must independently identify the same documented repair by interface, affected role and failure mechanism. A single call naming two events earns no event credit. Subtract events already flagged by the deterministic union using the same predeclared witness-to-event key. Require a rule witness naming the affected interface and the relevant ownership or import relation. A pair alone cannot claim a schema failure. Lock this mapping before exposing predictions to adjudicators. Count a distinct event once per wave regardless of duplicate warnings. For statement precision count each submitted risk separately, including duplicates. Only a matching documented repair verifies a statement, even when just one call found it. A correct first-candidate pair without a repair counts only in pair metrics. Include boundary cases at one vs two votes, one vs two additional events, exactly one third verified and exactly half of possible pairs flagged. Zero submitted risks fails the model criterion. Missing required evidence or failed calls make promotion inconclusive, with failures retained. Stop on privacy or budget breach. If warranted, propose a separately approved visible comparison before considering scheduling. No automatic promotion.

## 5. Documentation, skill and compatibility surfaces

| Owner | Surface | Proof |
|---|---|---|
| E1 | `docs/dependency-exposure.html`, `docs/index.html`, example README | Readers can predict the break, run the command, reveal the cause and repair it. Use the shared site navigation unchanged and link from the index body. Include keyboard-accessible reveal, text alternative, narrow-screen check, valid links and regenerated captures. Describe only shipped behavior. |
| E2 | New `skills/dependency-exposure/SKILL.md`, roadmap `skills/phase/process-phase/references/implement.md`, canonical skill links, `docs/phase.html`, `docs/milestone.html`, site and example | Explicit invocation, how to decline, where it fits, permissions and unsupported cases. Both plugins expose the feature on the saved roadmap workflow. Saved milestone projects keep their own plan format and get an actionable explanation, with no fabricated roadmap. |
| E3, E4 | Same skill and roadmap reference, comparison and experiment references, site, example and sync instructions | A clean-room user can repeat a comparison and score synthetic forecasts. Label observations, forecasts, private data and costs. Never present a manual sample as a capture. |
| Each product change | Both generated plugins, sync examples and clients | Review shared SKILLS, inventory, invocation policy, sync destinations and independent `tests/fixtures/plugin-parity/cells.json` expectations. Exercise both plugins alone, both harnesses, both saved workflows, conflict refusal, opt-out and a relocated synced project. Keep transitional maps empty. |

Update the owning probes in `devtools/plugin_parity.py`, reviewed document digests, independent counts and pins in `ci_local.sh` and `release_plugins.py` together. Fail a mutation first. Preserve required cases and the guarded baseline. Count actual sites at each spec gate. Follow the contribution rule for rebuild, version bump, strict index, reviewed ownership and same-PR docs. Do not edit generated copies. No publication or tags.

## 6. Risks and controls

| Risk | Required control |
|---|---|
| R1 · hindsight or leaked key | Separate base, first attempt and repairs. Allowlist predictor packets. Reject changed inputs and replays under a different identity. |
| R2 · false assurance | Explicit partial coverage, unrelated control, negative mutations, ambiguous ownership and zero denominators. No independence certificate. |
| R3 · alert fatigue | One row per pair with witnesses. Measure common imports, false alerts and review minutes. |
| R4 · private data or spend | Synthetic public fixtures, no raw logs or private paths, no implicit tools. Owner selects each live budget and audience. |
| R5 · altered authority or packaging drift | No admission side effects. Exercise opt-out, existing workflows, isolated plugin refusals, sync and independent pins. |
| R6 · overfitting | Use existing readers and AST, vary identifiers and paths, test malformed input and unrecognized keys. Keep judgments separate from examples. |

## 7. Out of scope

No runtime, dispatch, automatic scheduling, agent messaging, general graph store, inferred schema registry, changed-signature test selection, content digest migration or replacement review. No rerun of the retired pilots. The other repositories' test selection and evidence invalidation needs merit separate evaluation. The shipped pilot targets roadmap waves in either plugin. Native milestone partitions would require their own evidence.

## 8. Execution, approval and review

Use released dvtm. Use `review_tool.py` with one independent reviewer in the other tool from the driver at configured high effort for plan, each phase diff and close. Codex drives this plan. Claude Code reviews it. Record the actual model and hashes. Budget two plan rounds total. Apply [the stop rule](../../../../skills/milestone/process-phase/references/review-convergence.md#the-stop-rule) and its majority-completeness condition before repeating. See the [convergence ledger](../README.md#independent-plan-review). Reproduce findings, assess consequence and preserve dispositions. Changed bytes get no inherited opinion. Unresolved blockers return to the owner.

Record the plan gate only after a ruling. Each phase requires phase admission, hook readiness, harvest, spec and separate owner gate, approved corpus where applicable, failing control, implementation, verification, independent diff review, refactoring review, record and authorized commit. Record required private token capture for every numbered phase, arm and check the live driver before implementation and verify completion before advancement. Proposed driver Codex. Select actual driver, paths, gates and slow cadence at each spec ruling. No approval, delegation or commit authority is assumed.

Close requires actual gate exits and impact evidence, all phase records, question sweep, independent close review, separate close ruling and record. D6 selects the existing record-based workflow for all four phases and close. Use the released phase and close instructions for that workflow. Do not invoke native milestone progress, create native phase receipts or mix protocols. The selection below specifies the required exit checks, questions and cadence as plan data. It does not opt into native commands. Require these same checks in the numbered close record. Any switch to version 2 requires an explicit plan amendment before phase 1 begins. The slow matrix runs once at close on main under project policy.

dvt-close {"phases":["phase-1","phase-2","phase-3","phase-4"],"questions":["Does forecasting add verified repair warnings beyond the deterministic union?","Who owns any authorized prospective evaluation?"],"requirements":{"example":"uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_dependency_exposure.py -q","experiment":"uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_partition_forecast.py -q","parity":"bash devtools/ci_local.sh parity"},"slow":{"command":"uv run --no-project --python 3.11 --with pytest python -m pytest tests -q","trigger":"numbered close merged into main","reason":"project close CI matrix"}}

## 9. Verification and impact

T means `uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_dependency_exposure.py -q`. P means the three commands in CONTRIBUTING “Every feature ships in both plugins”, plus focused `tests/test_plugin_parity.py`, `tests/test_plugins.py`, `tests/test_release_plugins.py`, `tests/test_sync.py` with the same pytest prefix. Expected outer exit 0. Inner refusals must be asserted. Use project index and change checks at each applicable boundary. Later CLI details and exact site checks are proposals to bind in their owning specs.

| Phase | Required proof | Affected consumers |
|---|---|---|
| 1 | T verifies parsed ownership, an unrelated control, all reader outcomes and public reproduction. Run the shared navigation test in the phase 1 spec. Separately retain keyboard, desktop and narrow layout observations. | Example users and Pages |
| 2 | T plus P and focused plan-order and admission cases in test_tools.py. Compare independent rows and hashes, refuse unsafe paths and show unchanged refs, plans and receipts. | Supervisors, sync and both clients |
| 3 | T plus P. Replay first and repaired candidates, compare exact witnesses and excluded scopes. Deliberately swap track and candidate bindings and require refusal. | Supervisors, reviewers and existing wave acceptance |
| 4 | T plus P and `uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_partition_forecast.py -q`. Test scoring boundaries, matched and unmatched missing roles excluded from pair metrics, attempt loss, access separation and a tampered forecast. | Experiment operators, reviewers and public readers |

## 10. Owner decisions and open questions

| ID | Owner gate | Proposed ruling and trade-off |
|---|---|---|
| D1 | Plan | Roadmap-first, advisory in both packages. This defers native milestone ordering and limits evidence to one workflow. |
| D2 | Phase 1 | Use a fictional bookshop under a spending limit and publish only synthetic inputs. Approve the independent corpus before implementing the demo. |
| D3 | Phase 2 | Keep broad imports visible with witnesses. Filtering common dependencies can reduce noise and hide true pairs. |
| D4 | Phase 3 | Grade first integration separately even if accepted code is easier to recover. Missing first candidates lose coverage. |
| D5 | Phase 4 | Treat offline qualification as the deliverable. Bind the event vote, statement precision and thresholds from E4 at the spec gate before any separately funded trial. The project owner retains prospective evaluation until a named operator accepts it. |
| D6 | Plan | Use existing numbered records throughout, with the mandatory checks in §8. Native v2 adds machine-checked receipt replay and would require adopting it before the first phase. No automatic transition. |

D1 and D6 approved by the owner. D2 requires anonymization. Resolve the phase details under delegation. At close explicitly answer the two questions in the close selection, including an honest unmeasured result where applicable.
