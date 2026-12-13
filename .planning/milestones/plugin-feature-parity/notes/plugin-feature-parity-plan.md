# Plugin feature parity

**Status · 2026-12-12 · Revised proposal, auto=false.** One authorized read-only [Claude Code review](reviews/plan-r1/review.md) through review_tool.py, claude-fable-5-2 at high effort, requested changes on plan SHA-256 `968a60881b4b65a2e3016c63b445b0362b7a6d17ea73a6c72e9ba7686bd5b201`. The revisions marked r1 address the findings and have no independent review opinion. See the [milestone status](../README.md) and [findings ledger](reviews/plan-r1/FINDINGS.md). The plan gate is pending. No implementation has occurred.

**Goal.** A project installing either dvtp or dvtm can use every shipped feature. Changing the plugin changes the namespace and initial workflow preference. Legacy invocation constraints are specified below. Owners can retain the roadmap or milestone structure they already use.

**Completion predicates**

1. One source inventory produces the full union for both names, including both phase protocols, every supporting file and all five agent roles. No unexplained difference, missing baseline feature or temporary exception remains.
2. Each isolated plugin supports each workflow with Codex and Claude Code. All eight configurations complete the defined offline journeys and refuse their negative controls. Equivalent cases agree on effects, evidence and exit codes.
3. A project can retain its workflow on upgrade or switch plugin names without losing existing work. Existing sync and mixed delivery remain usable.
4. The ordinary PR and release checks reject a one-sided feature, a feature removed from both, and a feature present but unreachable in one installation. A new feature ships from one shared implementation with evidence for both.
5. Close reconciles the [comparison](comparison.md), phase records, reviewed evidence, residuals and new surfaces added since the baseline. The owner rules on close.

## 0. Binding design rules

- **Every feature ships twice from one source.** One-sided additions are forbidden from the first phase. Each spec identifies the common source, each entry path and paired positive and refusal cases.
- **Preserve both contracts.** Keep stable names and project data. Identify the active workflow explicitly. Do not reinterpret state, fabricate a roadmap for a milestone or relax approvals to achieve a match.
- **Verify an installation in isolation.** Resolve only its own roots and declared project settings. Every spec names the clients, inputs, outputs, refusals and observable side effects it covers.
- **Preserve authority.** Capability does not confer permission. Keep existing owner, delegation, cost, privacy, review, evidence and publication boundaries, including on resume.
- Apply the seven standing design rules in `.devtools/project.md` by name in every spec. No generated files edited by hand.

## 1. Scope, sources and authority

The owner's December 12 instruction establishes the enduring requirement for every feature in both plugins. The packaging design, sequence and gates below are proposed. Admission for `plugin-feature-parity` exited 0 under the repository's existing grace policy, ID `c2a66f0ba86b685d3c64e625f59309d24c3ed291e9f3dbc66dcff8001701eb64`. This supplies no plan or phase approval.

Use both snapshots in the comparison. The implementation base is 34a21502, with 49 paths unique to dvtp and six to dvtm. The 12 overlapping skill names include two distinct implementations of process-phase. Recompute against the integration base before phase 1 and at close. Account for all intervening features in both. The project roadmap assigns no prerequisite to this milestone.

### Obligation and reuse map

Rows link observed sources or inherited boundaries to the phase and its §9 gate. The third column is proposed work. Component IDs come from the project index. Its review found two descriptions older than code, `cleanup.scan` and `plugins.release`. Direct script and test evidence governs those rows.

| Source and section | Evidence or boundary | Delivery and gate |
|---|---|---|
| Owner request, comparison inventory, `devtools/build_plugins.py` PLUGINS and `release_plugins.py` cmd_tag | `plugins.build`, `plugins.release` regenerate two independent lists | Freeze the union and prevent drift, 1 and 9 |
| README plugin and directory sections, `skills/phase/`, `skills/milestone/`, agents and generated manifests | Conflicting process-phase names and package-specific references | Shared payload and safe discovery, 2 |
| `automatic-workflow-routing/006-close.md` residuals and `notes/close-sweep.md`, setup.py plugin_install and inspect_route | `routing.setup`, `routing.prompt`. Forty native Claude slots were deferred. Prior Codex observations cover old assets only | Rebind to the selected package, verify offline routing, 3 and 8 |
| `phase_tool.py` commands, milestone coordinator readiness, `held-by-checks/010-close.md` O55.3 | `phase.state`, `commits.check`. Local branches are checked in the clone | Native transitions and restart, 4 |
| Phase-tests locking, `gap-wave-admission/003-issue-132.md` gates, verification-selection reference | `phase.test_selection`, `phase.state`, `components.rules` | Bind tests, receipts and criteria to the correct unit, 5 |
| `agent-quality/008-close.md` C6/C7, `held-by-checks/010-close.md` O55.1/O55.4, `wave-adoption/002-verification.md`, `gap-wave-admission/004-issue-134.md` | `phase.coder_pool`, `phase.codex_gate`, `coders.attribution`. Old paid evidence has limits and cannot authorize launches | Isolated execution, wave recovery and cost controls, 6 |
| `ask-phase-capture-hooks/003-close.md` boundary, `enforce-phase-token-tracking/003-phase-1-review-repair.md`, `auto-workflow-gates/003-close.md` residuals, milestone phase and close rules | `coders.capture`, `coders.usage`, `review.rounds`, `commits.check`. Native capture was not proven by the earlier setup tests | Preserve privacy, verification, review and close gates, 7 |
| `reach_upgrade.py` phase check, `reach_adopt.py`, sync examples, hand-off contract | `sync.copies`, `handoff.notes`, `commits.install` | Compatibility, hand-off and migration, 8 |
| `.github/workflows/gates.yml` generated check, `tests/test_plugins.py`, comparison shared-skill table | Existing tests verify selected surfaces. Equal counts admit a different product | Paired public behavior, protected minimum and continuing enforcement, 1–9 |

Prior record paths are relative to `.planning/milestones/`. Closed milestones stay closed. Their deferred live measurements remain with their existing owners. No new claim of live model performance depends on them.

## 2. Contract proposal and product behavior

Ship the same skill catalog, executables, templates, instructions, references and agents in both. Keep one install sufficient. Keep the two marketplace IDs. The former dvtp default is roadmap and the former dvtm default is milestone. A saved project choice wins over the package default. An explicit selection in an unbound project wins over the default. If an explicit request conflicts with a saved choice or both histories are plausible without binding, report the choices and stop before writes. Changing workflow is a separate explicit operation. A plugin swap alone never converts files.

**Invocation (r1 F1).** Publish `process-roadmap-phase` and `process-milestone-phase` in both namespaces. Bind the former to explicit invocation only, including the existing Codex policy. Bind the latter to milestone discovery and its existing spec and owner checks. Give neither a union of the former tool permissions. Route coordinators and generated guidance directly to the selected canonical entry. A project with a different saved mode cannot run either entry against the wrong history.

Keep the two legacy `process-phase` names as thin compatibility entries. Preserve explicit roadmap execution via dvtp and model-opened milestone requests via dvtm in their original modes. The dvtp alias stays explicit-only and the dvtm alias gets no roadmap tool grants. Both aliases inherit no privileged tool allowlist. Cross-mode use returns the fully qualified canonical entry for explicit continuation without writing. Preserve argument text for that continuation, never forwarding a grant. This deliberately trades automatic tool allowances on the old roadmap alias for a safe route. The owner decides D7. Static invocation metadata on this alias is a narrowly tested difference alongside namespace and default. Both canonical entries must have identical policies across packages. Preserve direct script paths, project-local settings, owner-approved roots, existing argument forms and invocation restrictions. A read-only intake never authorizes execution. Make both protocols accessible in their entirety and integrate their execution capabilities with either native planning structure. An owner selecting locked tests on a milestone should never have to build a second plan.

Use the existing workflow's mandatory gates as the floor. Preserve the roadmap's final regression policy where applicable and milestone focused verification with explicit cadence. A named project policy takes precedence where allowed. An irreconcilable requirement blocks with the two sources named. Require evidence for any claimed gate. Never infer approval, issue a second paid run or activate capture because the package now includes a tool.

## 3. Dependencies and artifact homes

Execute 1 → 2 → 3 → 4 → 5 → 6 → 7 → 8 → 9, then close separately. Phase 1 guards the existing split during migration. Phase 2 removes package file asymmetry after establishing the following prerequisite.

**Mode before payload (r1 F2, F7).** Deliver and test mode resolution on the old and simulated union layouts first, within phase 2. Read a valid saved workflow and per-client delivery, with the existing receipt or a single unambiguous legacy default as fallback. Stop on conflicting sources. Store the selected namespace per client when binding a plugin. Reject two enabled providers with no explicit binding before discovery can trigger work. With a valid binding ignore the unselected copy, including on upgrade. Never use a sibling script's existence to select a workflow. Apply this to rules_check.py plan tests, check.py source choice, branch and override enforcement, coders_tool.py pool discovery and trials, and reach_adopt.py and reach_upgrade.py. Installation grants no automatic opt-in. Test both-mode behavior with the same files present. Only then generate the union, updating legacy assertions in tests/test_plugins.py for the explicitly selected mode and pool policy. Keep explicit pool access available to both. Preserve existing default checks and prevent new automatic pool use. Use the old stable entry points until routing is validated. Cross-mode delivery is not eligible for release before phase 3. Later phases establish behavioral parity. Do not advertise or tag a parity release until all behaviors are proven. Keep partial integration changes on topic branches or behind the existing stable path until their prerequisites are met.

The canonical plan, comparison and phase specs live in this folder. Keep review rounds in `notes/reviews/`, phase evidence under the milestone, private traces outside Git and numbered records at the milestone root. Author in `skills/`, `agents/`, `devtools/`, tests, examples and docs. Generate both packages and marketplace with the existing builder. Search before new definitions and record reuse evidence before creating modules. Honor the active ontology, reachability and Python safety policies.

## 4. Phases, deliverables and named criteria

| Phase | Deliverable | Criteria |
|---|---|---|
| 1 · Prevent further divergence | Independent inventory of current exported features and exact transitional differences. Apply at build and release validation. Add the project parity rule to contribution and review guidance. | 1A Preserve the measured union and both implementations. 1B Refuse unregistered additions, one-sided changes outside the frozen differences and bilateral loss. 1C Run through the ordinary generated check and pre-tag path. |
| 2 · Deliver the complete catalog | One catalog and two names. Resolve the phase skill collision with explicit entries and a compatible selector. Bundle all five agents, 23 templates, pytest support, references, scripts and invocation metadata. | 2A All 16 existing main skill names plus both explicit phase entries resolve in either installation. 2B No transitional path difference remains after the mode prerequisite. Retain only the declared identity and legacy alias policy differences. 2C Original-mode calls preserve arguments, settings and approval boundaries under D7. Cross-mode aliases perform no mutation. |
| 3 · Route either workflow | Update setup, guidance, inspection, callbacks and write guards to use the selected package and mode independently. | 3A All eight previews, apply and doctor succeed in healthy fixtures. 3B Wrong roots, obsolete, mixed-up or incomplete deliveries and ambiguous writes refuse. 3C Intake remains read-only and names the installed continuation. 3D Two enabled plugins use one verified provider or stop before writes. |
| 4 · Check progress in either structure | Adapt the existing state checks to native roadmap and milestone inputs. Cover setup, obligations, plan and spec gates, requirements, migration, branching, pause, resume and completion. | 4A Exercise both planning journeys including start-milestone and process-milestone via dvtp. 4B Same-number phases in separate milestones remain independent. 4C Missing, stale or cross-unit evidence cannot advance or overwrite history. |
| 5 · Lock and select acceptance tests | Adapt phase-tests, test selection, golden checks and lock transitions to roadmap criteria or approved milestone specs. | 5A Demonstrate meaningful red, lock, focused green and selection in each mode. 5B Reject collection errors, drift and foreign locks. 5C Explicit re-lock invalidates affected evidence and preserves unrelated units. |
| 6 · Share execution and recovery | Make the five roles, pool limits, scoped diff gate, isolated trials, rehearsal, waves, adoption and deduplication work with both structures. | 6A Complete serial and bounded parallel fixture runs. 6B Refuse out-of-scope edits, duplicate admission, unauthorized cost and mismatched receipts. 6C Resume interrupted work without replaying an accepted wave. |
| 7 · Share verification and review | Connect token checks, Python safety, evidence and verification selection, findings, refactoring, numbered records, question sweep, issue routing and close. | 7A Enforce selected gates with both structures. 7B Preserve stronger existing defaults and consent. 7C Missing required review, capture or unresolved blocking finding prevents completion. |
| 8 · Preserve existing projects | Adapt setup, reach adoption, upgrade, sync interoperability and hand-off. Document supported transitions and recovery. | 8A Upgrade existing projects and swap package while retaining mode. 8B Preserve local settings, locks, paths, receipts, history and pending decisions. 8C Mixed delivery works and conflicts leave owned files unchanged. |
| 9 · Prove and enforce parity | Exercise the full catalog using each plugin alone. Integrate paired behavioral checks into PR and release gates. Complete user and maintainer guidance. | 9A No migration exceptions. 9B Every capability has a positive and an applicable refusal or absence control in both. 9C Tampering, missing coverage or a one-sided implementation blocks shipment. |

## 5. Documentation, skill and compatibility surfaces

**Enforcement ownership (r1 F3, F5, F6).** Phase 1 owns the pre-existing generated check, a separate PR comparison against an independently loaded merge-base inventory and the preflight in `devtools/release_plugins.py`. Phase 9 owns permanent paired behavior checks in the phase job of `.github/workflows/gates.yml`, the local equivalent in `devtools/ci_local.sh`, and `cmd_tag` before any tag, dry run success, push or publication. Register these checks as focused tests outside the historical matrix. In phase 1 the trusted comparison uses the merge-base Git tree as a minimum. Bootstrap with the reviewed 34a21502 inventory and verify its entries against that tree. Once landed, run the comparator and read the minimum from the merge base, never from the proposed revision alone. Protect comparator invocation and the independent fixture in review. In later releases use the previous tag's public inventory, falling back to its actual tree for 0.1.96. Refuse an unavailable expected base. On a first release with no tags, require the reviewed bootstrap minimum. Preserve public entry names and capabilities when moving internals. The phase 2 migration must prove both old contracts through the new entries and retire the temporary digest restrictions without dropping a public feature.

For phase 9 add `tests/test_plugin_parity.py` and `tests/fixtures/plugin-parity/cells.json` as proposed homes. Build an independent required feature list with an owning path, selected-mode behavior, positive case and refusal or absence case per feature. Compare coverage against both the trusted minimum and the proposed exports. Require reviewed paired cases for changed behavior within existing paths too. A prose-only semantic change still needs human review. Use an offline command shared by CI, local rehearsal and release preflight. A missing runner, incomplete cases, an unexpected skip or a failed control blocks. Test a clean candidate and an equal-file candidate whose routing fails in just one cell using temporary Git projects and the real preflight. No recursive release calls in the focused behavior selection. Keep mutation tests of the caller separate. A change to gates.yml also triggers the repository's existing full CI on merge.

Phase 1 owns `CONTRIBUTING.md`, the repository rule in `.devtools/project.md`, developer guidance and the build check. Phase 2 owns builder rewrites, manifests, skill names, agent references, `README.md`, `docs/index.html` and `docs/adopt.html`. Phase 3 owns routing setup and its examples. Phases 4–7 own the corresponding sections of `docs/phase.html`, `docs/milestone.html`, `docs/coders.html`, cross-references and relevant rules. Phase 8 owns both example projects, migration, installation and recovery guidance. Phase 9 audits every pin and capture, including public diagrams and negative examples.

In each phase re-enumerate references to both plugin IDs, prior names, workflow paths, template tokens, agent prefixes, hook commands and hard-coded assumptions in tests. Update affected pages with behavior in the same change. Preserve actual captures or regenerate them from real commands. Regenerate the component index, plugin copies and applicable version together.

## 6. Risks and controls

| Risk | Control |
|---|---|
| R1 Two equally incomplete packages look identical | Maintain independent minimum inventory and feature fixtures. Delete from both as a negative control. |
| R2 One process-phase silently replaces the other | Exercise both contracts independently, including implicit invocation refusal and arguments through the legacy name. |
| R3 Checkout, sibling or stale cache masks missing files | Install in isolated temporary roots, including spaces, clear fallback environment and withhold the sibling. |
| R4 Cross-workflow state corruption | Use native identities and pre/post file inventories. Refuse conflicting roots, duplicate numbers, wrong revisions and replay. |
| R5 New tooling changes authorization or leaks private evidence | Test denial, interrupted runs and scoped consent. Never commit traces or treat stubs as paid or native proof. |
| R6 Guard becomes an allowlist for future drift | Freeze exact legacy paths, retire them with phase 2, test absence of escape switches and require paired behavior for new exports. |
| R7 A shared helper still depends on a particular namespace | Exercise actual generated commands and local evidence on each axis. Retain only documented identity differences. |

## 7. Out of scope

Removing either plugin, merging planning formats, converting existing projects automatically, redesigning unrelated sync features, changing external providers and publishing a release. Repository-only adoption and GSD conversion tools absent from both packages remain repository tools. Support for their existing outputs is in scope. Old deferred live experiments and unrequested paid or exhaustive lanes are excluded.

## 8. Execution, approval and review protocol

Use the released dvtm workflow. One independent read-only plan review via review_tool.py, Claude Code claude-fable-5-2 at high effort, was authorized on December 12. Budget one round. Reproduce findings, classify and disposition them. Additional paid rounds require a new selection. Changed bytes have no review opinion. Apply the released convergence rule before any further round. Record exact hashes and rulings in the plan-gate record only when ruled.

Each phase requires admission, harvest, a concrete spec, owner gate, measured implementation turns, focused gates, independent diff review, refactoring review and a numbered record. Arm private usage capture before implementation, check the actual worktree and driver at entry and check completed observed usage after each turn. Missing evidence blocks completion. Setup changes and paid runs require their own authority. Keep this milestone on manual gates. Commits, push, posting, merge, tag and publication remain separately controlled by the owner.

## 9. Verification story

Run from the repository root. B means `uv run --no-project --python 3.11 python devtools/build_plugins.py --check`. T followed by filenames means `uv run --no-project --python 3.11 --with pytest python -m pytest -q` with each listed file under `tests/`. These are proposed gates, expected exit 0. Negative cases must observe the specific refusal inside the tests. Test names for new journeys and exact additional commands belong in the corresponding spec before its gate.

| Phase | Gate and observable result | Consumers |
|---|---|---|
| 1 | B and T test_plugins.py test_release_plugins.py. Both exit 0 on the frozen inventory. Invalid inventory makes the builder exit 1 and the release wrapper exit 2 before writes or tagging. A matching deletion in the proposed inventory and packages fails the merge-base check (r1 F4–F5). | Builders, PR checks and release tooling |
| 2 | B and T test_plugins.py test_toolchain.py test_commit_checks.py test_coders.py test_reach_upgrade.py. Exercise mode-sensitive consumers before and after union. Verify canonical and legacy invocation policy, both isolated installations, and each reference, executable and agent (r1 F1–F2). | Both clients and marketplace |
| 3 | T test_workflow_routing_setup.py test_workflow_routing_hooks.py test_workflow_routing_guard.py. Compare all eight cells to the preview baseline. Reject invalid roots without mutations. For each client and workflow also test both providers enabled with each binding and with no binding (12 controls, r1 F7). | Setup and native hook handlers |
| 4 | T test_tools.py test_phase_branches.py test_ontology_admission.py. Start, pause, resume and finish both structures. Wrong-unit control leaves all approved bytes unchanged. | State, coordinator and branch checks |
| 5 | T test_phase_selection.py test_tools.py. Run isolated pytest with two identically numbered units and count selected cases. Demonstrate changed locks block and authorized repair restores only the intended unit. | Acceptance authors and CI |
| 6 | T test_phase_round_checks.py test_phase_trials.py test_phase_rehearsal.py test_coders.py test_tools.py. Prove peak execution respects the configured limit and unauthorized starts and duplicate writes are zero. | Coders and trial owners |
| 7 | T test_review_tool.py test_usage_capture.py test_python_safety_workflow.py test_plugins.py. Compare normalized evidence, exit and refusal outcomes. Offline tests cannot satisfy real independent reviews. | Reviewers and owners |
| 8 | T test_reach_upgrade.py test_handoff.py test_sync.py test_workflow_routing_setup.py. Build clean baseline fixtures from the pinned 0.1.96 and 34a21502 Git trees. Compare pre/post trees on upgrades from both in all eight target cells. Exercise both mixed delivery directions. | Existing projects |
| 9 | B and T test_plugins.py test_release_plugins.py test_plugin_parity.py. Use a new matrix with two plugins × two workflows × two clients, plus the 12 phase 3 provider controls. Keep the historical 80 cells untouched. Exercise the focused parity command through PR, local and tag preflight in disposable repositories. Require zero missing, skipped required or divergent cases. Break one route while preserving equal inventories. PR and local checks must fail and release must exit 2 without publication (r1 F3, F6). | Maintainers and downstream adopters |

Require actual local executions for executable paths and deterministic fixture readings for instruction-only paths. Record command, version, workflow, harness, expected and observed result, affected files and evidence digest. Keep live-client results distinct. Use repository gates for index, reach, search and generated files as applicable. Full CI follows repository cadence at close. Close requires the independent close review, question sweep, remaining risk owners and numbered close record, with verification of the release checks on the final candidate.

## 10. Owner decisions and open questions

| ID | Proposed ruling | Owner gate |
|---|---|---|
| D1 | Both names deliver both workflows. Keep their legacy defaults when unbound. Existing project choice wins. | Plan |
| D2 | Use an exact temporary difference inventory through phase 1, then require equal payloads with narrowly defined identity differences. No new one-sided feature is permitted during migration. | Plan and phase 1 |
| D3 | Keep mandatory defaults and offer the other workflow's execution controls through native inputs. Require explicit scope for stronger optional gates. | Plan, refined in phases 4–7 |
| D4 | Freeze an independently reviewed fixture corpus for the parity refusal rules before writing the checker. | Phase 1 |
| D5 | Qualify both client configurations locally. Treat any live, paid client qualification as separate evidence requiring explicit authorization. | Plan and phase 9 |

Additional rulings from phase 1 and the review are open.

| ID | Proposed ruling | Owner gate |
|---|---|---|
| D6 | Keep generated-check refusal at exit 1 and release refusal at exit 2. | Phase 1 |
| D7 | Preserve safe legacy invocation restrictions and route both canonical modes directly. Cross-mode aliases give the canonical continuation without acting. Remove implicit tool grants from the alias. | Plan and phase 2 |
| D8 | When both plugins are enabled require one bound provider per client. Reject ambiguity without mutating anything. | Plan and phase 2 |

All design decisions are open. The owner's parity requirement and permission for one plan review are recorded above. Neither is approval of this draft.
