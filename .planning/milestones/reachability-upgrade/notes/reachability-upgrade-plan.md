# Reachability on upgrade

Owner approved the four amendments on 2026-12-05. Review status and exact reviewed digests are tracked beside these drafts in reviews/plan-r1. Baseline is plugins-v0.1.46 at 698fa3d, with the adopting project's pin merged at ad0331a.

Review status: Claude Opus requested changes on round-one input SHA-256 `3bafab8483ce2d15ca4769e75931ea379c9f424d270235229406644f109fea55`. The current plan incorporates the owner’s rulings. See [verified findings](reviews/plan-r1/FINDINGS.md); the rulings below govern execution.

An existing Python project should discover missing checks during its usual project upgrade, pick meaningful entry points once, and see an actual adoption result before committing. Completion requires a legacy no-change sync, an independent plugin adopter, a repeat upgrade with zero tracked churn, and a subsequent enforced growth refusal.

## 0. Binding design rules

Use the existing Git/Python classifier, GND reachability and evidence models, snapshot verifier, and component index writer. Keep the default 30-line growth threshold, base-side deletion investigation, and advisory dead-code findings. The maintainer chooses roots and authorizes runtime replay in the project's test environment. Preserve local configuration, custom hooks/CI and existing decisions. Each phase discharges the seven standing rules in .devtools/project.md.

## 1. Sources, authority and obligations

| Source | Obligation | Owner and gate |
|---|---|---|
| Owner's upgrade request and evidence-lane ruling | Detect incomplete installations even when old files are current. Suggest entry points with evidence. | Phase 1 inventory fixture, phase 3 normal upgrade |
| devtools/sync.py cmd_apply and examples/{phase,milestone}-project.devtools.toml | after_apply runs conditionally. Existing mappings can omit newly shipped tools. Retain receipt conflict checks and project destinations. | Phase 2 repair fixture, phase 3 no-op route |
| skills/commit-checks/scripts/{install,reach_gate}.py and examples/components-check.yml | The plugin and the repo-local verifier serve different consumers. CI must run the cumulative range with the base verifier. | Phases 1 and 2, fresh-clone PR workflow |
| reachability-evidence/005-close.md and notes/close-sweep.md | Preserve advisory adoption, enforced comparisons, phase-local anchors and evidence limitations. Missing merge base or runtime dependencies stays visible. | Phase 3 positive and negative controls |
| CONTRIBUTING.md and .devtools/project.md | Generated copies, tests on real adopters, docs, independent reviews and close gates. | Each phase, then close |

Historical root transitions, classifier precision, abandoned-phase recovery and symlink limitations stay with the owners named at the prior close. The earlier request for permanent enabled-base workflow coverage applies here because this milestone changes upgrade wiring.

## 2. Proposed contract

On an explicit project upgrade, inspect effective configuration and actual files even when sync copied nothing. Show each missing, stale or ambiguous piece, its destination and why it matters. Show candidate roots with their source and runnable invocation or a clear limitation. Require a selection before creating a policy. Existing roots, custom threshold, scopes, runtime inputs and evidence path survive upgrades. Offer manual roots and an explicit decline. Persist decline project-locally only on an affirmative choice and offer a way to reconsider. Noninteractive automation receives structured next actions and can supply an explicit selection. A package-manager update outside a repository has no project context; the plugin instructions supply a project upgrade entry.

After selection, deliver missing companions, refresh and check the configured component index, then run the shipped verifier against the current target merge base and a frozen proposed project tree. Include the uncommitted upgrade files in that tree. Print both actual revisions, selected roots, scope, obligation counts, evidence status and remediation. Repeated runs must leave Git HEAD, refs used by the owner's branches, index, and unrelated working files intact. An adoption trial with missing evidence can complete with evidence_ok=false. Readiness errors refuse. A zero-obligation comparison is reported as such. Once enabled at base, an upgrade must expose the enforced verifier result.

## 3. Dependencies and artifact homes

sync.copies owns delivery and receipt conflict handling. commits.install owns hook delivery, commits.check the verifier and policy, components.index the writer and strict check, components.reach the Python entry conventions, phase.state the phase anchor lifecycle. Reuse these components. The phase-1 inspector ships with commit checks so sync and plugin workflows can share it. .devtools/reachability.json and the existing evidence path remain authoritative. Assessment output goes to stdout. Reserve a separate project-owned preference for an explicit decline, outside the enforcement policy. Choose its exact schema in phase 2. Trials in the project use its test environment and pinned GND.

## 4. Mandatory phases

| Phase | Deliverable | Prerequisite / exit |
|---|---|---|
| 1 | Read-only inventory and root suggestions, shipped in both plugins | Plan and spec gates. Distinguish a policy-only repo from one with recognized effective wiring. Exercise custom layouts and ambiguous candidates. |
| 2 | Project-scoped selection and repair plus index refresh | Approved phase 1 interface. Prove sync and plugin adoption preserve owner edits, retry interrupted operations and produce no tracked changes on repeat. |
| 3 | Normal upgrade entry points and automatic immutable trial | Both earlier phases. Run the complete upgrade and follow-up enforced PR in independent Git fixtures. Publish usage docs and measured results. |

## 5. Affected consumers

Phase 1 documents the inspection interface. Phase 2 owns manifests, installed companions, preference compatibility and the configured index writer. Phase 3 owns the normal sync apply path, the project-level plugin upgrade instruction for Claude and Codex, example workflows and docs/adopt.html. Bundle shared tools and rebuild both generated plugins on skill changes. Use actual CLI output for captures.

## 6. Risks and controls

Avoid prompting in generic CI or interpreting shell/YAML as proof of wiring. Preserve the successful no-op sync contract for existing callers; surface discovery without interactive input by default. An explicit upgrade with a missing selection reports action required. Do not overwrite a customized workflow to make detection green. Require a verified equivalent or leave manual integration visible. Validate paths within the project and refuse collisions. Recover from partial delivery, failed index writes or missing GND without claiming readiness. Compare owner files/index before and after in dirty-tree fixtures. Build snapshots with an isolated Git index, including only consented changes and the project's intended comparison. Require a preview with exact included paths and refuse ambiguous staged/unstaged overlap. Never execute code during discovery. Behavioral replay starts only on the configured test path after opt-in.

## 7. Boundaries

Python/Git projects and the shipped phase/milestone workflows are the initial scope. Static parsing of arbitrary CI, repository-wide background scans, package-manager hooks that mutate multiple projects, new graph semantics and publishing releases are outside this milestone.

## 8. Execution and review

The owner requested Claude review of this plan and the phase 1 draft, with findings verified before their plan decision. The subsequent process-milestone invocation delegates phase and close rulings under auto=true. The owner approved the amendments before phase execution. Each implementation phase has its own spec, gate, focused tests, independent diff review, refactoring review and numbered record. One independent Claude seat per round, normally up to two rounds on one artifact, with the released convergence rules. Release, merge and external posting require separate authority.

## 9. Verification and close

Phase 1 checks each inventory state and candidate source, evidence locations, stable ordering, failure and no mutation. Phase 2 checks explicit selection/decline, repeat and reconsider, safe repair, custom CI and hooks, index creation/update/refusal and retry without lost edits. Phase 3 runs both supported adopter routes. Grade missing tools vs missing evidence separately. With a no-op legacy sync, select a real root, retain an existing edited file, refresh the index and assert the trial tree includes the proposed policy. Make a second run and compare tracked bytes. After first enablement merges in the fixture, add 30 counted lines to one existing function and assert the delivered PR job refuses missing evidence, then accepts verified receipts. Exercise base runner selection by substituting a distinguishable head runner. Close requires phase records, independent close review, question sweep, local suite and the project CI protocol.

## 10. Owner decisions on 2026-12-05

1. Verify the effective files and workflow against the release and the verifier's real resolver in the proposed Git tree. Preserve edits and custom workflows. Report stale, unknown and procedural wiring explicitly.
2. Bind each selectable root to its path, callable, unambiguous source directory and classification scope on both sides. Record all origins. Head-only and ambiguous roots remain diagnostic. A legacy adopter with no reachability files is missing; the current example with files but no policy is partial.
3. “Enable these roots and run the trial in this test environment” is the explicit action. Ordinary sync only advises. Preserve an existing policy, respect unit-level declines, and store feature decline separately. Unattended discovery preserves sync exit codes; malformed explicit inspection refuses.
4. Use the PR base SHA, an explicit offline commit, or the live remote tip of a configured target. Never silently substitute the local default branch. Report target, merge base and proposed tree. A verified report includes separate evidence status and obligation counts.

The review ledger and original inputs preserve prior wording.
