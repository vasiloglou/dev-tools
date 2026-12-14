# MVP first, then add one outcome at a time

**Revised draft · December 13, 2026 · auto=false.** Claude Code (`claude-fable-5-2`, high effort) [requested changes](reviews/plan-r1/review.md) on SHA-256 `2252a0ee5f13fe66794539d3638a243959c80f11634113a2bbf02433fd501dc2`. The [findings ledger](reviews/plan-r1/FINDINGS.md) explains the revisions. These bytes have no independent review opinion. Awaiting the owner's plan ruling.

**Goal.** Get one useful result into the owner's hands as early as possible. Show it working, then use what happened to choose the next addition. Both `dvtm` and `dvtp` must do this for milestones and roadmaps.

**First demonstration.** Give each installed plugin a small project with a request to list files, then filter them, with CSV export suggested for later. List the files of one frozen directory through the public command. Compare the output with the expected list. A broken listing must hold back filtering. A working listing must let the approved filter proceed without another planning cycle. Keep the original example green alongside the new one. CSV stays out. Phase 1 shows this sequence using milestones in both plugins. The first addition repeats it using roadmaps in both plugins. At the first focused run after the minimal change, show whether the blocked and allowed paths differ. If they do not, hold further additions.

**Complete when** the demonstration works, all five phases meet §9, and the close review and question sweep account for all required outcomes. A working MVP establishes the first claim. Completion still requires the remaining approved work.

## 0. Binding design rules

Apply the [seven project rules](../../../../CONTRIBUTING.md#what-makes-a-change-easy-to-accept) and [plugin parity](../../../../CONTRIBUTING.md#every-feature-ships-in-both-plugins) in every spec.

| Rule | Failure prevented | Evidence in each spec |
|---|---|---|
| Prove the core first | Preparation consumes the delivery budget | Name the shortest real example, the first observable result and what waits. |
| Keep each obligation with its consumer | A first phase builds every later input | Give a producer, first mandatory consumer and reason for any earlier assignment. |
| Preserve the approved contract | Speed quietly drops commitments | Identify retained criteria, safety constraints, the ruling for a scope change and a refusal case. |
| Reuse existing evidence | Planning the smaller result creates another reporting system | Identify the existing artifact and reader. State what the check can establish. |

## 1. Scope, sources and authority

The owner requested [issue #146](https://github.com/vasiloglou/dev-tools/issues/146), the seven proposals as refined in discussion, both plugins and explicit emphasis on reaching an MVP quickly and building on it. This authorizes planning. The released workflow is 0.2.14 at `f1b498de`. Admission for `mvp-first-planning` exited 0 under the project's existing grace policy.

| Obligation and source | Baseline and reusable component | Owner and proof |
|---|---|---|
| O1 · Owner direction and #146 proposal 4 | Roadmap [Discuss §5](../../../../skills/phase/process-phase/references/discuss.md) already narrows goals. [Plan §3.2](../../../../skills/phase/process-phase/references/plan.md) already puts the prototype first. Extend `phase.state`. | Phase 1, C1–C2 and phase 2, C3 |
| O2 · #146 proposals 1 and 5 | [Planning](../../../../skills/milestone/start-milestone/SKILL.md) cites [convergence](../../../../skills/milestone/process-phase/references/review-convergence.md). `review.rounds` validates ledger cells. `phase.state` binds the owner ruling. | Phase 3, C4–C5 |
| O3 · #146 proposal 6 | [Spec design and tests](../../../../skills/milestone/process-phase/references/spec-note-contract.md), roadmap prove and test lock. Reuse `phase.state`. | Phase 4, C6 |
| O4 · #146 proposals 2, 3 and 7 | Spec §10 estimates, phase summaries, plan sets, existing `phase.codex_gate` line accounting and `phase.state` history. | Phase 5, C7–C8 |
| O5 · [Parity close](../../plugin-feature-parity/011-close.md) and [delegation boundary](../../auto-workflow-gates/003-close.md) | Reuse `plugins.build`, `plugins.parity` and existing permission checks. Prior live-client and publication decisions remain with the owner. | Every phase, §5 and §9 |

**Measured baseline.** In disposable projects using the `ProgressProject` fixture from `tests/test_tools.py`, both plugins returned `plan_approved` from `milestone setup` without a core path or review evidence. On both roadmaps, `check --plan` exited 0, `check --plans 01` exited 1 on unclaimed `test_skips_hidden`, and `advance --to plan_approved` exited 0. Preserve these as negative controls. The much larger run in #146 is owner-reported. Its 16 stages, 15 + 13 + 14 findings, 6,600 → 12,000 plan words and 330 → 1,186 words for phase 1 supply synthetic regression inputs. The original artifacts are unavailable here.

## 2. Contract proposal and product behavior

### MVP mode

Use this strategy by default when planning new work. It governs sequencing in manual and delegated runs. Existing approval, budget and execution permissions still apply.

1. **Pick one user outcome.** Before expanding a source into phases, ask what the owner could actually try first. Name one representative input, public action, observable expected result and cheap check. A library call, document or migration can be the deliverable when that is the owner's actual goal.
2. **Work backwards.** Start with one phase or roadmap plan. Remove each proposed prerequisite in turn. Keep it on the core path only if the example fails without it or a binding invariant requires it. Explain any extra core phase. Assign every source obligation to core, required later, or an explicit deferral with a destination. A source's chapter order confers no priority.
3. **Spend the first budget on the demonstration.** Set a first-result checkpoint in the existing plan or CONTEXT budget. Reuse the smallest real asset and focused test. Build only the fixtures and interfaces needed now. Keep later work to outcome, dependency and acceptance outlines. For new milestone plans settle review and scope before expanding the first spec. Preserve existing drafts. Roadmaps retain the required prototype, locked tests and full coverage of retained criteria.
4. **Stop expanding on a miss.** If the example fails or its checkpoint arrives without evidence, show the failure, remaining blocker and smallest recovery. Fix the core, simplify the method or seek a scope ruling. No speculative architecture, new features or repeated review to compensate for missing evidence.
5. **Show the result and grow it.** Report the example, observed output, evidence, time to first result and outstanding commitments. Choose the smallest ready addition that improves the outcome or satisfies the next required constraint. Give it one observable change and preserve the previous result as a regression. Repeat within the existing authorization. Reuse current results. Stop when all required outcomes hold or a decision is needed.

At each checkpoint a valid next action is to stop with the demonstrated subset **only after** the owner narrows remaining commitments. An optional improvement needs a separate selection. No automatic successor, recurring approval ceremony or broad suite per addition. Parallel work stays subject to existing permissions and cannot delay the demonstration.

## 3. Dependencies and artifact homes

Phase 1 is the whole core path. Required additions follow in order, 2 → 3 → 4 → 5, retaining the earlier examples as regression cases. Both plugins ship each addition together (r1 F4). Each phase owns its tests and fixtures when first needed. Canonical inputs remain the milestone plan, spec, findings ledger and numbered records, or the roadmap's CONTEXT, prove, TESTS, plans and summaries. Store measurements beside the digest they describe, outside the bytes being hashed. Keep historical evidence reproducible.

## 4. Phases, deliverables and criteria

### Phase 1 · Prove the milestone workflow in both plugins

**C1.** Require an ordered, dependency-complete core path with a named check and expected result. Refuse empty paths and optional prerequisites. Apply the compatibility rule in §5.

**C2.** Use the opening example and §2 to block expansion on failure and admit the filter after success. Direct entry and resume respect the same boundary. Teach both clients the checkpoint, recovery and delayed specification. Preserve final verification.

### Phase 2 · Add the roadmap workflow in both plugins

**C3.** Reuse the same example and the existing prototype. Require coverage of all retained contract tests at plan approval. Tie the first plan to a locked example. Require its observed success before the next product wave, including retries, adoption and gaps. Bind the result to candidate, first plan, test lock and case. Reuse the approved plan and wave evidence. Preserve guard cases, permitted independent leaf work and optional roadmap reviews. Keep phase 1 working.

### Phase 3 · Bound plan review

**C4.** For new plans and amendments under §5, pin the reviewed draft and classify every finding before editing. Extend the existing ledger with a planning action (add, simplify, cut, defer or reject) separate from disposition. Tie additions to an authorized obligation. Require reproduction, a reason for immediate completeness work and named deferral targets. Preserve every seat's IDs when grouping duplicates. Refuse missing rows, unresolved blockers and required reviews without evidence. An owner may approve repaired bytes with an explicit account of the difference from reviewed bytes.

**C5.** Default to one independent milestone plan review and zero roadmap reviews. One Full panel is one round. Keep history across amendments and resumes. Before any additional round require explicit owner selection, budget and stop criterion even under `auto=true`. Stop on majority completeness. For repeated reviews retain per-seat counts and severity plus citations to previous repairs for attributed findings. Compute the existing ratio and trend stops only with sufficient history. Missing inputs cannot establish convergence or justify another round. Check before dispatch and at approval. A stopped review leaves blockers open. Test 15 + 13 + 14 findings for accounting only. Use separate labeled fixtures for the stops (r1 F2).

### Phase 4 · Test premises that can change a gate

**C6.** For each decision-critical claim about existing behavior, distinguish measured evidence (revision or asset, command, result) from an assumption. Link only the premises a gate depends on. Require a matching authorized probe before spec approval or roadmap test lock, or remove the dependency. Reuse valid proof and oracle cases. An intended future outcome belongs in a test. An unavailable probe leaves the affected gate pending.

### Phase 5 · Learn from growth and actual cost

**C7.** At retained drafts, review and amendments, compare total and per-phase plan and spec words, gates and obligations with the initial and previous digest. Include verification rows and the whole roadmap plan set. Show additions, cuts, deferrals and earlier producer assignments with first consumers. Warn above 25% growth or at three new transfers into one phase. Show new and unknown baselines explicitly. Only scope beyond existing authority requires an owner ruling.

**C8.** Freeze added-line estimates by category in milestone spec §10 and the approved roadmap plan, separate from time budgets and per-round caps. Compare actual Git changes for source, tests, fixtures and generated files in the record or summary. Report missing estimates and unestimated work without inventing ratios. Above 2× a positive upper estimate, raise an open question for the next planning decision or close sweep. This includes the spec guidance's 3× example. Use observed costs to narrow the next addition (r1 F3).

## 5. Delivery and compatibility

| Phase | Shared sources and public pages |
|---|---|
| 1 | Milestone start, coordinator, direct phase, record reference, `milestone_state.py` and `docs/milestone.html`. |
| 2 | Roadmap protocol, phase-tests, affected templates and references, `phase_tool.py` and `docs/phase.html`. |
| 3 | Shared `review_tool.py`, review and record references, both plan gates and their callers, review-panel guidance where affected. Update both workflow pages. |
| 4 | Spec, verification selection, Discuss, Specify and proof readers. Both workflow pages. |
| 5 | Record and summary writers, existing status and planning readers, both workflow pages. |

Every phase checks `devtools/plugin_inventory.json`, paired installed expectations in `tests/fixtures/plugin-parity/cells.json`, `devtools/plugin_parity.py` and its pins in `ci_local.sh` and `release_plugins.py`. Preserve aliases, invocation controls, project settings and sync independence. No hand edits to generated plugins.

**Upgrade rule (r1 F1).** New milestone plans require a versioned core declaration. Omission never proves age. For an existing installation, the owner can pin the last pre-upgrade Git commit once in the project’s `PROJECT.md`. Grandfather only unchanged plan and ruling pairs verified in that history. An amended plan needs the current contract. Use the same boundary for new review requirements. Roadmaps bind the format at initialization. Preserve historical replay, disclose legacy status and refuse a downgrade. No automatic rewriting of old plans.

## 6. Risks and controls

- **R1 · Cosmetic MVP.** A scaffold or fixture census alone cannot establish the public example. Remove its output and watch admission refuse expansion.
- **R2 · Silent scope loss.** Retain mandatory tests, invariants and approval boundaries. A cut outside delegated scope needs the owner.
- **R3 · Bypass or stale evidence.** Check direct and coordinated paths, amended plans, retries, gaps and old evidence against the original inputs.
- **R4 · Process grows faster than product.** Use the existing artifacts. Mechanical checks verify declared links and measurements. The owner judges usefulness and scope. No mandatory prose quota.
- **R5 · One installation drifts.** Exercise isolated products, both clients and the shared source. Test a deliberate one-sided break.

## 7. Outside this milestone

Keep three separate problems outside every phase, acceptance criterion and dependency. They are interrupted token capture, review prompt transport over stdin, and warnings for mixed synced and installed versions. Continue using the released tools as governed today. No provider changes, live qualification, publishing or automatic migration.

## 8. Execution, approval and review

Use released `dvtm` with manual gates. The owner authorized one independent plan review through the project helper on December 13. All four findings were classified before revision. No further round is authorized. Keep reviewed and ruled digests separate. Record the plan gate only on a ruling. This release still calls for a [first draft spec](phase-1-spec.md) during planning.

For every phase obtain admission, harvest, spec ruling, red cases, implementation and focused verification, independent diff review, refactoring review and numbered record. Require private token capture with checked entry and completed observed turns. New setup and external actions retain their own permissions. Close separately with review, question sweep, residuals and owner ruling. No Git publication or commit authority follows from this draft.

## 9. Verification story

From the repository root use `uv run --no-project --python 3.11 --with pytest python -m pytest -q` with the files and selections below. All are proposed, expected exit 0. The new test names must first collect and expose the baseline defect. Each negative control must show the intended refusal and unchanged state.

| Phase | Selection and required observation |
|---|---|
| 1 | `tests/test_tools.py -k mvp_first` must show a failed milestone demonstration blocking expansion, a successful demonstration admitting one addition, unchanged legacy replay and refusal of a fresh omission in both plugins. |
| 2 | `tests/test_tools.py -k mvp_roadmap` must exercise the roadmap equivalent in both plugins, including the unclaimed test, failed first proof, filter, retry, adoption and gap cases. |
| 3 | `tests/test_review_tool.py tests/test_tools.py -k plan_triage` must refuse missing evidence, unclassified findings and unauthorized rounds and continuation after a measured stop, while accepting an optional-review roadmap and a properly repaired plan. |
| 4 | `tests/test_tools.py -k gate_premise` must reject unmeasured dependencies and accept a matching probe or an independent design. |
| 5 | `tests/test_tools.py -k planning_growth` must reproduce the reported growth, catch cumulative moves across small drafts and keep harmless expansion advisory. `tests/test_tools.py -k estimate_actual` must raise a question at 9,500 versus 2,700 fixture lines, none at exactly 2×, and report a missing estimate in both workflows. |

Every phase adds relevant impact checks, `uv run --no-project --python 3.11 python devtools/build_plugins.py --check`, `bash devtools/ci_local.sh parity` and project index gates. At close rerun the combined journeys and follow the project's full-suite cadence. The following selection is for native progress if explicitly adopted.

dvt-close {"phases":["phase-1","phase-2","phase-3","phase-4","phase-5"],"questions":[],"requirements":{"journeys":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py tests/test_review_tool.py -k 'mvp_first or mvp_roadmap or plan_triage or gate_premise or planning_growth'","parity":"bash devtools/ci_local.sh parity","estimates":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k estimate_actual"},"slow":{"command":"uv run --no-project --python 3.11 --with pytest python -m pytest tests -q","trigger":"numbered close reaches main","reason":"project close matrix"}}

## 10. Owner decisions and open questions

| ID | Proposed ruling | Gate |
|---|---|---|
| D1 | Make MVP-first sequencing the default for new plans. Keep the first proof separate from milestone completion. | Plan and phase 1 |
| D2 | Demonstrate milestones first, then roadmaps. Require both in both plugins. Protect unchanged old rulings using §5's owner-pinned baseline. | Plan and phase 1 |
| D3 | Apply the review limits to plan review only. Additional rounds and scope expansion outside the grant require the owner. | Plan and phase 3 |
| D4 | Probe gate-critical dependencies only. Use the provisional thresholds as warnings and assess false positives at close. | Plan and phases 4–5 |

All proposed rulings remain open. The owner can approve or amend this revised plan. Phase 1 still needs a separate spec ruling.
