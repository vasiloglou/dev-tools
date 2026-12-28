# Automatic token attribution

**Status** — Amended after Claude Code (Fable 5.2, high) returned CHANGES_REQUESTED on SHA-256 `c97caaa0d36c5bf84accb6c8f161bdf2d5a22dd51e80df0be71ddff3fd3eeb80`. Only that draft received an independent review. A numbered plan record controls approval of these amendments. No implementation has started under this milestone.

**Goal** — Assign a measured turn to the work it actually names or to its one supported branch context. Preserve counts across hook upgrades and manual driver work. Judge the breakdown in replayed synthetic reports. Live event delivery remains unverified.

**First result** — On branch `topic`, an open approval points to `reader/phase-1`. Both milestones have plans and specs. Arm automatic reporting and submit `/dvtp:process-milestone-phase 2 other`. Stop the turn and replay the snapshot. Only `other/phase-2` should receive the observation. The reviewed head credited reader instead.

dvt-plan-review {"driver":"codex"}
dvt-mvp {"version":1,"outcome":"Credit a named turn to other/phase-2 despite an unrelated branch approval","core":["phase-1"],"requirement":"routing","command":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_capture.py::test_automatic_turn_routing","expected":"Each package reports one observation in other/phase-2 with 30 fresh input, 10 cached input and 5 output tokens, zero driver observations and none credited to reader","checkpoint":"First focused run within 60 minutes of authorized phase 1 implementation"}

Completion requires all three phase proofs on the integrated revision, the question sweep and a separate close review and ruling. The public PR stays under its own review gate.

## 0. Binding design rules

Follow AGENTS.md, .devtools/project.md (Standing design rules and Gates), CONTRIBUTING.md and .planning/PROJECT.md. Each spec discharges the seven rules by name. Test scripts through their public callers, rebuild and version both plugins, cite the incident behind each wording change, keep shared skills general, cover both clients, use only real site captures and update the corresponding pages in the same change.

Incremental comes from `.devtools/gnd-adoption.json`. Extend the connected model in `.devtools/automatic-usage/model.orm.yaml` using the project pin GND 0.8.0. The immutable input is [the synthetic turn](inputs/turn.json). Keep its directory unchanged. Construct plans, approvals, traces, clocks and private journals separately in disposable repositories. The first example needs no new service, live client, migration or prior implementation phase. Removing the later compatibility and restoration work leaves that example executable.

dvt-prerequisites {"version":1,"outcome":"routing","input":{"revision":"62c6a4447db715fa95a6f968ab84a3fd518b5d4d","path":".planning/milestones/automatic-token-attribution/notes/inputs","sha256":"672196b8fc12c1a6cc76cc50121feed5dbdd4c70f76429384f03f4966557f264"},"command":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_capture.py::test_automatic_turn_routing","edges":[],"adoption":{"mode":"incremental","decisions":["planning_root","invocation_scope","branch_eligible","attribute_milestone","attribute_phase","automatic_binding","restore_reporting","review_binding"],"consumer":"skills/coders/scripts/usage_capture.py:hook","application":"extend"}}

The first public consumer is the submit hook. The proposed decision owners and fixed examples are below. Inspect the approved route with the released phase tool and `adoption --milestone automatic-token-attribution --permit extend --route-only`. This is a multifact selection. Verify actual model use separately in each phase.

| IDs | First affected consumer and input facts | Independent expected result |
|---|---|---|
| planning_root | automatic_scope reads the installation layout, settings presence, directory agreement and path safety | Absent settings use .planning. Reject a supplied escape or conflicting roots. |
| invocation_scope | automatic_scope reads command form, prefix, requested labels and plan/spec/record presence | A valid named phase wins over topic. A missing spec yields at most the named open milestone. |
| branch_eligible | branch_scopes reads canonical branch, approval, progress, plan and spec digests and terminal records | A tag named topic never changes the branch. A paused unit gets no branch credit. |
| attribute_milestone, attribute_phase | unique_scope takes counts of eligible milestones and phases | Two phases in reader credit reader alone. Two milestones credit neither. |
| automatic_binding | arm and hook consume opt-in, binding type and supported journal state | An old reader cannot treat automatic mode as a manual assignment. |
| restore_reporting | Manual workflow finalization consumes previous mode, activation identity, open drivers and verified completion | A superseding assignment survives an older completion. |
| review_binding | capture_review takes review intent and explicit scope evidence | Automatic-only review never claims an explicit phase binding. |

## 1. Scope, sources and authority

The owner requested `start-milestone automatic-token-attribution auto=true` and authorized local planning commits and one Claude Fable 5.2 plan review on 2026-12-28. Delegation covers this plan ruling and in-scope repairs. It grants no phase execution, new paid calls beyond that review, hook registration, historical relabeling, publication or merge.

The baseline is [PR #322](https://github.com/vasiloglou/dev-tools/pull/322) at `3702285b1cf5ff3ebc5819a6b93378f0f0b07bfc` against `245bee819100f2178d633a8613f32a57ddc48ecd` (0.3.10). Its local pr-322-r1 review requested changes. The following reproductions summarize all ten findings so the private review directory is unnecessary. Previous green tests did not exercise all these cases.

## 2. Product contract

Automatic reporting remains opt-in per worktree. Freeze a single assignment at submit, correlate stop by worktree, harness, session and turn, and deduplicate evidence by observation identity. Reports count each measured row once at project level and within its applicable breakdown. Unknown usage stays unknown. Automatic attribution must never satisfy implementation entry or completion. Preserve unarmed behavior, intentional manual sessions and in-flight assignments.

Use an exact command first. Both shipped prefixes identify the same reporting grammar in either package. They confer no execution authority. Reuse the slash and dollar vocabulary of skills/workflow-routing/scripts/prompt.py. Its provider dispatch cannot serve a standalone hook. Also accept the exact bare and at-sign forms as text inputs. Treat other leading workflow commands, including start-milestone, process-roadmap-phase and review-pr, as project only. Test those three with a matching branch. For ordinary prose consider only eligible local approvals. Unsupported or malformed workflow requests, unsafe paths and conflicting evidence fail conservatively to project totals. Never infer from branch spelling, timestamps, recent work or arbitrary prose. Never persist prompt text.

## 3. Dependencies and artifact homes

The admitted index covered 55 of 55 modules. Its one older description was cleanup.scan, outside this work. Adapt coders.capture in skills/coders/scripts/usage_capture.py. Reuse coders.usage for normalized observations and rollups and the existing codex_hooks.py update path for compatibility tests. Follow phase.state for branch identity, settings and terminal records. Keep the two-script capture installation self-contained. Use plugins.build and plugins.parity for both installed exports. Preserve the supervised controller boundary.

Keep phase specs, rulings and reviews in this milestone's notes, verification under evidence and numbered records at its root. Keep traces and journal files outside Git. The desktop-usage-capture close record §Open-questions sweep left native delivery unverified. The enforce-phase-token-tracking plan §6 requires activation checks even when a saved binding exists. Preserve both boundaries.

## 4. Phases and obligations

### Phase 1 — Resolve the turn

dvt-obligation {"id":"routing","producer":"phase-1","consumer":"phase-1"}
dvt-obligation {"id":"branch","producer":"phase-1","consumer":"phase-1"}
dvt-obligation {"id":"planning","producer":"phase-1","consumer":"phase-1"}
dvt-obligation {"id":"model","producer":"phase-1","consumer":"phase-1"}
dvt-obligation {"id":"guidance","producer":"phase-1","consumer":"phase-1"}

Start with the one named example. Then prove the boundary cases below through the same public path. No release until the remaining phases are accepted.

| Source at the PR head | Obligation and observed failure | Acceptance in routing gate |
|---|---|---|
| F1, usage_capture.py automatic_scope | routing — dvtp fell through to reader | Both dvtp and dvtm prefixes work for milestone and phase calls including slash, dollar and at-sign forms, bare commands, phase-N and numeric arguments and supported auto suffixes. Invalid invocations never fall through. |
| D1, automatic_scope | branch — Git shortened topic to heads/topic when tag topic existed | With topic and heads/topic approved for different milestones, adding or deleting the tag leaves topic selected. Detached HEAD supplies no branch. |
| D2, branch_scopes | branch — malformed progress for an unrelated branch suppressed reader | Filter by approval identity before progress. Irrelevant broken progress leaves reader intact. An unreadable approval of unknown relevance or corrupt relevant progress makes the branch result project only. |
| F4, coders skill §Automatic attribution | planning — harvest before a spec lost all milestone credit | Exact phase request with an open plan but absent spec earns milestone only. Extra prose after a command, missing plan, closed milestone or completed named phase earn project only. |
| F7, phase_tool.py planning_dir | planning — configured planning root was ignored | Installed hooks read .devtools/phase_tool.settings.json at the worktree root. For synced projects resolve the adjacent process-phase/scripts/phase_tool.settings.json via the verified sync layout. Require agreement if both apply. Default only when settings or planning_dir are absent. Reject escapes, symlinks and invalid settings without probing another tree. |
| F8, model and test_automatic_scope_model_controls | model — only counts were modeled and directly tested | Model eligibility and precedence before the consumer. Prove selection through the installed CLI including simultaneous milestones and overlapping approvals. |
| F5, docs/coders.html and docs/token-accounting.html | guidance — both omit automatic reporting | Both pages explain opt-in, fallbacks and driver limits. Update them as later phases change behavior. |

Branch eligibility accepts an open matching approval before its first checkpoint or with current start, resume or amend evidence. Preserve the current plan and spec checks. Exclude paused, stale, completed and closed work. Named planning credit describes the request and does not grant execution authority.

### Phase 2 — Keep journals replayable

dvt-obligation {"id":"compatibility","producer":"phase-2","consumer":"phase-2"}

Depends on phase 1. F2 in arm and annotate. A 0.3.10 hook interpreted the proposed null binding as manual. Import exited 0 and replay refused inconsistent scope. Make automatic state invisible as an armed manual entry to older hooks while preserving their valid journals and existing manual work. Test upgrade, stale launcher fallback and rollback. Exercise all twelve isolated combinations of starting state (0.3.10 manual, 3702285b null automatic binding, candidate marker), hook pair (245bee81 or candidate) and harness (Codex or Claude). Manual assignments survive. Candidate hooks read the null form as automatic. Only explicit arming migrates that legacy state, without rewriting old runs. Before rollback from a null binding, explicitly migrate with the candidate and verify a subsequent old hook skips it. Keep the unmigrated old-hook collision as an expected negative control in a separate disposable journal. A legacy hook may omit an automatic observation. Surface that coverage gap in the workflow and never fabricate usage. Require lossless replay of already measured valid observations. Do not mutate live journals. In this phase also test review launch against the new marker. For optional unscoped review, allow the review to run with visible setup_unavailable and no measurement. Preserve required launch refusals. Never emit invented explicit bindings.

### Phase 3 — Leave manual work cleanly

dvt-obligation {"id":"restoration","producer":"phase-3","consumer":"phase-3"}
dvt-obligation {"id":"reviews","producer":"phase-3","consumer":"phase-3"}

Depends on phase 2. F3 in arm and the manual phase guide. After a successful final driver check an ordinary turn still received implementation credit. Have the manual phase guide call guarded restoration after all final checks and accepted completion, conditional on the same activation and absence of open drivers. Keep ordinary checks observational. Preserve deliberate manual-only setups. A stale, failed, interrupted or competing finalization must leave the current binding intact.

F6 in capture_review. Automatic-only synthetic reviews were recorded as explicit bindings. Require an explicit review scope for phase credit. Retain the phase 2 unscoped behavior and verify both harnesses, bound review observations and truthful coverage in the report. Never silently lose the review result.

## 5. Documentation, installation and compatibility

Each phase owns its source, focused tests, coders guidance, any affected phase or review instructions, site updates and generated exports. Review devtools/plugin_inventory.json and tests/fixtures/plugin-parity with the real callers. Keep transitional maps empty. Use the release helper to bump and regenerate both packages for skill changes. Do not edit generated copies directly. Check both providers for success and refusal, including changed document digests. Supply real command output for any new captures.

## 6. Risks and controls

Phase 1 owns the following controls and tests them under branch. Later phases rerun them. Keep metadata reads bounded, treat repository content as data and use existing private-path and locking controls. Test concurrent submits, identical turn IDs in different sessions, repeated stops, a branch switch and re-arming between submit and stop. Assert no prompt sentinel, credentials or transcript contents escape. Keep old and new hook scripts paired with their own accounting readers. Never weaken the launcher digest checks or the existing driver proof to make reporting succeed.

## 7. Outside scope

No retroactive reassignment, dashboard redesign, inferred billing, live client qualification, GitHub changes or automatic installation. A turn spanning several phases gets one assignment. Splitting it needs different evidence. Do not reopen earlier milestones.

## 8. Execution, approval and review

Codex authors the plan using released dvtm 0.3.9. One independent Claude Code plan round at high effort is authorized. Classify findings before repairs. Record any reviewed-to-ruled delta and delegated ruling separately. Stop on unresolved blockers. Future execution needs separate selection and permissions. No spend or reviewer capacity beyond this plan round is assumed.

For each phase harvest obligations, search the verified index, record required reuse decisions, apply the project's sampling rule before the spec gate and obtain the spec ruling. Require the actual measured driver entry and completed-run checks for every numbered phase. Keep supervisor journals isolated. Require focused verification, an independent diff review, refactoring review and a committed record before advancing. Use native progress with version 2 receipts, verified branch, prior phase evidence and close attestation. A missing prerequisite holds the affected phase. After the first run report elapsed time, expected and observed output, remaining work and cost questions. Narrow any overrun before proposing expansion.

## 9. Verification and close

Use beast-3 only, from the repository root in a Python 3.11 environment with pytest and the pinned GND. The eight selectors below are proposed tests to add. Keep GND on PATH when running uv. Require exit 0 with actual assertions for each named case. Bind each obligation to its matching requirement and exact command below. Run the named routing example first, then require every remaining phase gate before completion. A skipped or empty selection fails. Repeat earlier proofs on the integrated bytes.

| Requirement | Public exercise and expected result |
|---|---|
| routing | Per package, create the fixture in a disposable Git worktree with prompt and usage from turn.json. Feed supported Codex and Claude submit/stop events, import and report with --rollups in separate journals. Check only the named first result. Codex fresh input excludes cached input. Supply equivalent separate Claude counters. Compare each provider and harness individually. |
| branch | Exercise D1, D2, §6, pauses, stale evidence, completion and conflicting milestones. With reader/phase-2 and other/phase-2 require distinct rollups.phases rows. coverage.assigned_by_phase remains a label-only count. |
| planning | Exercise all F1 variants beyond the first example, F4 and F7, both settings layouts and the §2 command guard. |
| model | Exercise §0 decisions for this phase through the hook, including changed model controls. Apply the same proof in the owning gates for later decisions. |
| guidance | Check both packaged skills and both pages for mode selection, fallbacks and evidence limits, then for the later transition rules when introduced. |
| compatibility | Replay the §4 version matrix using Git objects from 245bee81 and the candidate packages. Include a preexisting measured manual turn, an automatic submit and a fresh measured turn after recovery. Reopen by digest. Require exact surviving identities and totals and zero inconsistent bindings on supported paths. Require replay refusal for the unmigrated negative control. Check phase 2 review fallback too. |
| restoration | Replay automatic to manual to completion to ordinary submit. Prove the last role is unknown with no extra driver observation. Repeat with an intervening assignment, a pending driver, failed completion, retries and manual-only setup. Read completion twice before restoration. For native and governed routes finish attestation and record acceptance first. A roadmap worker must consume its proof before releasing a manual assignment. Never switch supervisor state. After restoration the old live check must refuse, even on re-arm. Verify retained attestations remain usable without reopening stale evidence. |
| reviews | Exercise F6 with synthetic review executables and inspect the report. |

For each changed decision use independently expected examples, opposite inputs and a disposable rule reversal through the public consumer. Restore and repeat. Validate model and generated behavior with the pinned GND, verify the installed table matches, and preserve mutation failures as evidence. A route lookup or model conformance alone cannot prove use.

For integration require generated file checks, export comparison against the merge base, strict index and workflow checks, staged and per-commit replay including cumulative reachability. Distinguish packaging replay from behavioral evidence. Record exact commands and exits. Monitor required PR checks if publication is later authorized. At close retain verification and sweep evidence, resolve every question or assign its owner and destination, obtain independent close review and a separate ruling.

dvt-close {"phases":["phase-1","phase-2","phase-3"],"questions":["Which hook versions can safely record automatic usage?","Which live delivery assumptions remain unverified?","What assignments survived finalization and why?"],"requirements":{"routing":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_capture.py::test_automatic_turn_routing","compatibility":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_capture.py::test_automatic_hook_compatibility","restoration":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_capture.py::test_automatic_reporting_restoration","branch":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_capture.py::test_automatic_attribution_branch","planning":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_capture.py::test_automatic_attribution_planning","model":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_capture.py::test_automatic_attribution_model","guidance":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugins.py::test_automatic_attribution_guidance","reviews":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_capture.py::test_automatic_attribution_reviews"},"slow":{"command":"bash devtools/ci_local.sh parity","trigger":"after installed behavior changes and at close on beast-3","reason":"Focused offline parity for the two installed packages"}}

## 10. Decisions and open questions

Select milestone-only credit for exact pre-spec requests with an open plan (PR F4). Neither a phase ID alone nor extra instructions establish a phase. Propose deterministic selection over guessing from recent activity. Prefer an automatic marker separate from legacy manual bindings over a version warning alone because a verified launcher may fall back after setup. Prefer guarded workflow restoration over changing every completion read because checks may be repeated. Decide the concrete storage and transition protocol at the relevant spec gates.

At close answer the three questions in dvt-close with versioned replay evidence, the limits of synthetic delivery and a transition matrix. Live delivery and recovery of already malformed private rows require separate owner selection. No live claims depend on these tests.
