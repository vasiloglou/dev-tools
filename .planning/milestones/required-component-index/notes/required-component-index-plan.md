# Required component index

**Amended draft · 2026-12-16 · Evidence lane · auto=false · Plan gate pending.** Codex drafted this plan. The owner selected Antigravity after Claude Code reached its limit. Gemini 4 Neon high [requested changes](reviews/plan-r1/review.md) on SHA-256 `0cb646ce76a9a9a65f3e3e500bab57cdebc2fc1b95c6cac083a4d97fccdd6289`. This amendment addresses F1, F3, F4, F6 and F7. It has no independent review opinion. No phase has started.

**Goal.** A developer starting either workflow can find existing code by capability on the first search. A missing, stale or incomplete catalog triggers the components Build or Update procedure before work depends on it.

**First example.** Start milestone `demo` in the [#177](https://github.com/vasiloglou/dev-tools/issues/177) project. Its empty `host/__init__.py` and `host/greet.py` implement one greeting capability. Ownership is disabled. The selector prints `milestone` and warns on stderr with the resolved path to `.devtools/components/COMPONENTS.md`. The workflow builds the index without a separate user request. The owner can run `components_index.py search welcome visitor` through the selected launcher and see a component describing the greeting with both files assigned. Neither search term occurs in the source.

**Complete when** C1–C4 hold, each phase has its evidence and record, and the close gates, independent close review, question sweep and owner ruling are recorded.

## 0. Binding design rules

Every spec discharges each rule by name in [CONTRIBUTING.md](../../../../CONTRIBUTING.md#what-makes-a-change-easy-to-accept) and [project rules](../../../../.devtools/project.md#standing-design-rules). Pair every script change with a failing test. Rebuild and version both plugins. Cite #177 or a reproduced failure for wording. Keep shared skills general and check the same file with both clients. Capture real output and update the describing page in the same change.

- **One coverage decision.** Reuse the components reader and structured results. No parsing terminal prose or separate inventories that can disagree. Exercise every outcome and a counterexample on a second package with different names.
- **Authority stays separate.** A catalog cannot grant ownership, execution, monitoring or publication. Keep read-only paths free of writes including caches. Never import consumer code to discover capabilities.
- **Coverage must be useful.** Compare against the resolved source set and demonstrate retrieval by purpose. A populated graph or a zero exit alone cannot establish either fact.

## 1. Scope, sources and authority

The owner selected evidence-lane planning for #177. No delegation. The [roadmap](../../../ROADMAP.md) assigns no prerequisite here. [#54](https://github.com/vasiloglou/dev-tools/issues/54) and [#142](https://github.com/vasiloglou/dev-tools/issues/142) supply existing checks and setup guidance. Keep those milestones closed.

**Observed baseline.** On 2026-12-16 on beast-3, Python 3.11.18, generated dvtm from `e218f4fb8d8854fc47954e4c18044f1fd2a58fbd`, the issue fixture returned `milestone` and `admitted` with ownership skipped and no index warning. The missing catalog and then the generated starter each gave strict exit 1. Restoring the default baseline policy and recording both modules gave strict exit 0 at 0/2. This checkout's catalog reported 49/49. Review flagged only `cleanup.scan` as older than its code, outside the selected capabilities.

| ID and source | Observed component or inherited constraint | Required proof |
|---|---|---|
| O1 · #177 reproduction and criteria 1–2, [planning harvest](../../../../skills/milestone/start-milestone/SKILL.md#harvest-reconcile-and-partition) | `routing.setup` preserves selector stdout. `components.ontology` skips export in disabled mode. [Ownership close](../../ownership-modes/003-close.md#open-questions-sweep) retains separate modes. | Phase 1 C1, G1 |
| O2 · #177 criteria 2–3, [Build §§1–8](../../../../skills/components/references/build.md) | `components.index` already supplies draft, validation, coverage, pages, graph and search. Build §5 allows incomplete work with a baseline. | Phase 1 C2, G1 |
| O3 · #177 criteria 1 and 5, [roadmap admission](../../../../skills/phase/process-phase/SKILL.md#ontology-admission), [readiness sweep Q1–Q4](../../consumer-readiness/notes/close-question-sweep.md) | `phase.state` can skip ontology entirely. `commits.install` checks page presence. `sync.copies` can relocate the reader. | Phase 1 C1–C2, G1 and G0 |
| O4 · #177 criteria 1, 4 and 5, [milestone phase entry](../../../../skills/milestone/process-phase/SKILL.md#check-the-existing-spec-gate) | The phase guide explicitly skips all three index obligations when absent. Prior approval and startup silence cannot establish current coverage. | Phase 2 C3, G2 |
| O5 · #177 criteria 3–5, [held-by-checks close](../../held-by-checks/010-close.md#question-sweep-and-residuals) | `commits.check` judges staged and historical views when selected. `components.index` already compares changes with a base. Keep search receipts and reread duties. | Phase 2 C4, G2 |
| O6, O7 · [paired delivery](../../../../CONTRIBUTING.md#every-feature-ships-in-both-plugins) and project gates | `plugins.build`, `plugins.parity`, `plugins.release` and `review.rounds` cover packaging and independent evidence. | O6 phase 1 and O7 phase 2, G0 and close |

## 2. Contract proposal and product behavior

### Entry and recovery

Resolve the trusted workflow, client and delivery. Read plugin project settings or the sync receipt's selected script and adjacent settings. Preserve selector stdout and conflict exits. On a missing or unhealthy index warn on stderr with the resolved catalog path even without SessionStart. Stay quiet on a healthy index. Status, preview and inspection only diagnose.

Before admission, dependent planning writes, workflow searches, coder briefs or execution, run the shared components check in the selected view. Milestone `ontology_admission.py start` and roadmap `phase_tool.py setup` and `init` call it directly, including before policy shortcuts and reused admissions. The workflow's `components_index.py search` checks again before returning hits or recording reuse, even when invoked directly. Diagnostic Build probes use the underlying reader without authorizing reuse.

Return `Ready` only for a verified view, including verified zero sources. Return `Build` for a missing catalog or starter with source and `Update` for stale, incomplete or unverified content. Invalid settings, unavailable tools, unsafe paths, ambiguous scope or conflicting edits take priority as `Blocked`. For every non-ready result the entry command holds the transition with nonzero exit and emits JSON containing action, workflow, target, resolved catalog path when known, exact cause and recovery. Preserve existing command envelopes. Refuse malformed or mismatched requests. Name unresolved settings or roots. The active planning or execution skill consumes that result and runs the components Build or Update procedure automatically at the first authorized write. A bare command reports the request and stops. Blocked never triggers speculative edits.

Check write authority and paths independently of ownership. Resume an interrupted repair only after validating current inputs and protecting unrelated edits. After verification, retry the same target immediately if its admission prerequisites hold. If tracked edits or required committed evidence prevent admission, identify affected paths and the required authorized commit. Hold dependent work. After a clean authorized revision, recheck scope, coverage and ownership before retrying that target. Never auto-commit. The clean-tree check precedes even the disabled ownership shortcut. Do not change policy, hooks or baseline automatically.

### Scope and freshness

Rediscover candidate roots on every check. Include untracked, nonignored project source in the working view, tracked source even if ignored, and only the selected tree for staged or historical comparisons. Apply the existing Python source rules, configured package and counted extra roots. Reconcile candidates outside them even when `src` is missing. Require a committed owner ruling bound to each additional excluded root, its source inventory and reason. Verify that binding against the selected tree. Reject unexplained, stale or broadened exclusions. Stop on competing layouts or unsupported source without agreed scope. Initialize a zero-source catalog and graph only after an empty census.

Read code and tests, group capabilities, author concrete descriptions, verbs and assignments, and preserve custom paths, IDs, unrelated text and settings. Use drafts only as scratch. Generate module pages and graph. Require fresh strict verification, zero unassigned modules regardless of baseline, no placeholders, and an exact generated file set and bytes including no orphan pages.

Bind verification to a sorted inventory of paths and content hashes covering scope decisions, settings, source, catalog and generated outputs. Before dependent work compare the current inventory with the last verified inputs. Recheck immediately before releasing a result and stop on concurrent changes. Reassess changed capabilities even under folder assignments or after an earlier reread. Equality of signatures or a change since phase base cannot establish freshness.

### Evidence before reuse

For each capability on first verification and each reassessed capability thereafter, choose a purpose query from the source or tests independently of the entry wording. Require the intended component first among component hits and no component hit for an unrelated control. Retain probes for unchanged capabilities. Reject missing cases and empty queries. For the example use `welcome visitor` and `rotate bitmap`. At zero sources verify an empty result. The writable verifier runs these probes, rechecks the inventory and publishes the binding, queries, expected IDs and observed results atomically beside the catalog, excluding the evidence file from its own digest. Check this evidence and replay the probes before reuse. Missing or stale proof holds work even after an interrupted write. On first adoption verify valid entries in place and add only the missing evidence. Preserve existing project files on collision. An unchanged verified repeat writes nothing.

## 3. Dependencies and artifact homes

One core phase demonstrates the issue through the public workflow. The only addition depends on its recorded proof and tests changes over time. A static two-file example cannot establish that a resumed project discovers its first module.

Keep specs, approvals and reviews under this milestone's `notes/`, verification under `evidence/` and numbered records here. Preserve the existing catalog location, project policy, planning root and sync receipt. Keep private capture outside Git.

dvt-mvp {"version":1,"outcome":"Find the greeting capability at the first milestone search with ownership disabled","core":["phase-1"],"requirement":"O1","command":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_workflow_routing_setup.py -k required_index_first_search","expected":"The selector warns with the catalog path without writes, the workflow builds and strictly verifies 2/2 with module pages and graph, and welcome visitor returns the greeting component first","checkpoint":"First focused run or two hours of phase-1 implementation, whichever comes first"}

dvt-plan-review {"driver":"codex"}

## 4. Phases and criteria

### Phase 1 — Find a capability on first entry

dvt-obligation {"id":"O1","producer":"phase-1","consumer":"phase-1"}
dvt-obligation {"id":"O2","producer":"phase-1","consumer":"phase-1"}
dvt-obligation {"id":"O3","producer":"phase-1","consumer":"phase-1"}
dvt-obligation {"id":"O6","producer":"phase-1","consumer":"phase-1"}

**C1.** Exercise direct commands and routed planning through milestone start and roadmap setup and initialization. Test the warning, held transition and both retry paths in §2. In each workflow require verified ownership or a hold in required mode, a warning on advisory gaps, skipped ownership when disabled and a hold on expired grace. Valid grace allows entry without verified ownership only after coverage. Without a policy, roadmap entry still requires indexing and skips ownership. Milestone admission still requires committed policy. Monitoring grants no exemption.

**C2.** Verify Build, generated content, probes, valid catalog adoption and repeat stability. Block starter-only coverage with source, placeholders, baseline gaps, ambiguous roots, invalid outputs and interrupted writes. Include a truly empty control.

### Phase 2 — Keep coverage current through change

dvt-obligation {"id":"O4","producer":"phase-2","consumer":"phase-2"}
dvt-obligation {"id":"O5","producer":"phase-2","consumer":"phase-2"}
dvt-obligation {"id":"O7","producer":"phase-2","consumer":"phase-2"}

**C3.** After phase-1 proof, apply §2 to direct phase start, milestone execution coordinator, resume, takeover and upgrade. Remove a previously admitted index and corrupt a tracked page. Verify immediate retry for eligible repairs and a commit hold when tracked edits prevent admission. Preserve prior approvals, records, authored entries and custom paths.

**C4.** Exercise empty → untracked first package outside `src` → new capability under an assigned folder → second body-only edit with identical signatures → rename → removal. Recheck before further work and completion, including counted extra roots. Keep strict phase-base comparison. Reject stale staged and historical inputs independently of working-tree repairs. Require coverage without hooks.

## 5. Documentation, skills and compatibility

| Owner | Surfaces and pin sites |
|---|---|
| Phase 1 | Components skill and Build reference, workflow routing and setup, milestone start, roadmap intake and phase setup, admission, passive diagnostics, adoption guidance, `docs/components.html`, `docs/adopt.html`, `docs/ontology.html`, both workflow pages |
| Phase 2 | Both phase protocols, milestone coordinator, resume and hand-off instructions, commit checks, sync upgrade guidance, `docs/milestone.html`, `docs/phase.html`, `docs/handoff.html`, components and adoption pages |
| Both | Review shared sources, invocation limits, `devtools/plugin_inventory.json`, `tests/fixtures/plugin-parity/cells.json`, `devtools/plugin_parity.py` and pins in `ci_local.sh` and `release_plugins.py`. Keep transitional maps empty. Measure changed counts at execution. Use real captures. |

## 6. Risks and controls

- **False automation, phase 1.** The offline driver supplies only authored decisions after consuming the production request. It cannot generate pages or invoke Build after a generic refusal. Separately demonstrate one unprompted Build from the normal planning request in each client on each workflow, using isolated installed fixtures. Record four fixture walkthroughs showing source inspection, entry, probe results, hold and retry. Keep private session data out of Git. Judge semantic accuracy and skill invocation there. Offline checks alone cannot establish either. Missing client authorization leaves this evidence pending.
- **False freshness, both phases.** Interrupt between publication of catalog, pages, graph and evidence. Reject every incomplete state, repair without losing authored edits and verify repeat stability.
- **Delivery drift, both phases.** Refuse conflicting saved providers and missing companions. Exercise relocated sync without fallback or private consumer inspection.

## 7. Out of scope

No ownership migration, consumer-wide rollout, new language indexer, global ban on standalone baselines, new mandatory hook, commercial model service or authorization to edit source during Build. Leave historical gates and unrelated cleanup alone.

## 8. Execution, approval and review

Use released dvtm. The [ledger](reviews/plan-r1/FINDINGS.md) retains the seven classifications committed at `070d3ea2`. Keep the original response intact. The [review status](review-status.md) explains the manual mapping and [#178](https://github.com/vasiloglou/dev-tools/issues/178). Resolve evidence validation before accepting native approval. Another round requires explicit owner selection, budget and stop criterion. At the plan gate record the owner's ruling in `001-plan.md` with both digests and the owner's reason for the delta.

Only after that ruling and selection of execution may a phase harvest, prepare its spec and present its owner gate. Prefer fixture stories for refusal predicates. Bind focused gates, driver, estimates and slow cadence at each spec gate. Require private token arming and live driver verification before implementation, completed-run evidence before accepting its record, independent diff review, refactoring review and a numbered record per phase. Keep failed attempts. Missing evidence blocks advance. No automatic commit, push, posting, merge or tag.

## 9. Verification and close

Proposed selectors below name tests to add. Run local CI on beast-3 in a prepared environment with pinned GND. Record exact commands and exits. For ordinary success require exit 0. For negative cases assert the specific diagnostic, expected nonzero transition exit and unchanged dependent state. Read-only warning cases retain the selector's normal exit. Freeze exact refusal codes and additional affected tests in the relevant spec.

| Gate | Verification story |
|---|---|
| G1 · Phase 1 | Run O1 first. Assert selector warning without writes, structured Build request, no premature admission or reuse, 2/2 assignments, symbol page, graph membership, strict exit 0, probe evidence, retry and ranked search in order. Require failures for missing or wrong-target requests, generic refusal, premature direct search, bypassed verification, filename-only descriptions and skipped probes. Test C1 with a tracked repair held until commit. Report timing and recovery at the checkpoint. Require the four §6 walkthroughs before phase 1 closes. Hold phase 2 until proof. |
| G2 · Phase 2 | Retain G1. Run the lifecycle command below. Check C3–C4 after each change, unauthorized exclusions, interrupted output and re-entry. Compare settings, approvals, inventory, evidence, searches and write counts. Assert same-target recovery immediately when eligible and only after an authorized clean revision when held. |
| G0 · Both | Exercise C1–C2 then C3–C4 in 12 isolated combinations per applicable case, two clients × two workflows × dvtm, dvtp or sync. Require positive and refusal observations in every cell. Run the relevant routing, ontology, tools, sync, commit and parity tests. Maintain component search evidence, regenerate the project index, run strict and changed checks and both project build checks, then parity. Bump and rebuild changed skills before the final checks. Follow the staged and range gates and check required GitHub jobs when a PR exists. |

At close reconcile all cells, record limitations and the answers below plus every phase question. Retain exit evidence, a separate independent close review and the owner's close ruling. Full local CI runs once at close on beast-3. Check the hosted matrix after the numbered close reaches main.

dvt-close {"phases":["phase-1","phase-2"],"questions":["Which source layouts could not be resolved automatically?","What did the assistant walkthrough prove beyond the offline driver?","Which upgrade and source transitions were verified in each delivery?"],"requirements":{"first":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_workflow_routing_setup.py -k required_index_first_search","lifecycle":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_workflow_routing_setup.py -k required_index_lifecycle","parity":"bash devtools/ci_local.sh parity"},"slow":{"command":"uv run --no-project --python 3.11 --with pytest python -m pytest tests -q","trigger":"Once at milestone close on beast-3","reason":"Use focused checks during phases and the hosted matrix after merge"}}

## 10. Owner decisions and open questions

| Owner gate | Proposed ruling |
|---|---|
| Plan | Adopt the two phases and require full workflow coverage despite Build §5 and the current skip clauses. Keep standalone partial builds available. |
| Phase 1 | Confirm the §2 request and verification formats, exclusion authority and refusal codes against the fixture stories. |
| Phase 2 | Confirm view selection and recovery fixtures using phase 1 evidence, costs and unresolved questions. |

No plan or phase ruling has been issued.
