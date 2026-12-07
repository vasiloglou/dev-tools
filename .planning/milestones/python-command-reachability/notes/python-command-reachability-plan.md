# Python command reachability

**Draft for plan review · December 7, 2026.** This milestone extends the dispatch analysis in `reliable-phase-checks`. The planning baseline is predecessor commit `97e0c43`. Independent plan review and the delegated plan ruling are pending. The predecessor is integrated at `2259ecb`. The [intake](auto-intake.md) records the interface comparison and baseline controls. Phase 1 starts after the plan gate and its spec ruling. [Predecessor close](https://github.com/vasiloglou/dev-tools/blob/97e0c432212761fceab2da9710ee21a4b27e9ca8/.planning/milestones/reliable-phase-checks/008-close.md) · [PR #97](https://github.com/vasiloglou/dev-tools/pull/97) · [GitHub milestone](https://github.com/vasiloglou/dev-tools/milestone/1)

**Goal.** Given a Python console command, an argument vector and named target functions, an adopter can answer two questions. Which functions did this invocation enter? Which calls can the analyzer explain from the command’s source? When analysis stops early, the report identifies the limiting operation and what was left to explore.

**Completion.** From either shipped plugin, a generic adopter can run the same two-subcommand package through observation and static analysis. A checked-in answer key covers the selected and unselected handlers, an import without a call, a conditional wrapper, and an observed call the model cannot resolve. A separate fan-out fixture exercises the analysis limit. Close requires the §9 evidence for all four phases. An adopter’s private data or downstream trial is optional.

## 0. Binding design rules

Apply the seven [standing design rules](../../../../.devtools/project.md#standing-design-rules) in every spec. Three additional rules govern these reports.

- **Evidence has a scope.** Bind an observation to a revision, command, arguments, declared input bytes and interpreter. Express any negative observation within the instrumented execution only. Static witnesses cite the source spans and conditions that support each call.
- **The default query reads source.** Runtime observation requires an explicit invocation and trusted project policy. Preserve advisory dead-code semantics and the existing treatment of incomplete results by the evidence gate.
- **The product is project-independent.** Derive identities from packaging metadata, Python bindings and the supplied scenario. Exercise the public interfaces with a standalone fixture and a renamed variant.

## 1. Scope, sources and authority

| Source and baseline | Obligation | Phase / gate |
|---|---|---|
| Owner’s request and quoted downstream report. The CLI query had only general gaps, a direct build-entry query hit a limit, and a separate replay reproduced a refusal. The excerpt does not identify the limit code. | Produce independently attributable runtime evidence, explain supported CLI dispatch, and make bounded failures diagnosable. The replay is motivation, not a product answer key. | 1–4 / P1–P4 |
| [Reliable phase checks, Phase 5](https://github.com/vasiloglou/dev-tools/blob/97e0c432212761fceab2da9710ee21a4b27e9ca8/.planning/milestones/reliable-phase-checks/006-phase-5.md) and [question sweep, #92](https://github.com/vasiloglou/dev-tools/blob/97e0c432212761fceab2da9710ee21a4b27e9ca8/.planning/milestones/reliable-phase-checks/notes/close-sweep.md). Its two examples obtained conditional retention after supplying a declaration. | Keep register/read declarations, the conditional classification, raw gaps and both worked examples usable. New static edges need their own evidence. | 2–4 / P2–P4 |
| [Reach reference](https://github.com/vasiloglou/dev-tools/blob/97e0c432212761fceab2da9710ee21a4b27e9ca8/skills/components/references/reach.md), “Python reachability” and “Dispatch context suggestions”. Console roots, per-root inference, source spans and the 1,000-context ceiling already exist. | Reuse console resolution, model explicit invocation arguments, and report extraction and inference limits separately. | 1, 2, 4 / P1, P2, P4 |
| [Reach evidence, Phase 2](../../reachability-evidence/003-phase-2.md) and [runtime verifier](../../../../skills/commit-checks/scripts/reach_evidence.py). Snapshots, controlled execution and a file/line probe exist. | Extend the existing probe with console semantics and per-function entry observations. Preserve current verifier and gate behavior. | 1, 4 / P1, P4 |
| [Project rules](../../../../.devtools/project.md), Gates and Review instrument | Update both deliveries, their documentation and the index. Integrate against the merged predecessor. | Each phase / §9 and close |

Index searches at the planning baseline included “console entry”, “runtime evidence”, “behavioral probe”, “import binding”, “dispatch”, “call graph” and “context limit”. The relevant owners are `components.index` (query entry), `components.reach` (extractor and witness), and `commits.check` (snapshot, verifier and probe). Index review listed one older description, `review.rounds`. The source for the three components above was checked directly. [Component index](../../../../.devtools/components/COMPONENTS.md)

## 2. Proposed product behavior

A scenario names one `[project.scripts]` command, an ordered list of argument strings, and one or more indexed module-level Python functions. Phase 1 defines its versioned form. An omitted argument vector in an existing static query means unknown arguments. An explicit empty vector means the caller supplied no command arguments.

An explicit observation runs the console entry in the selected project environment against a disposable copy of the selected revision. The report records the command outcome, each target’s entry status, and the scope of the trace. The static query accepts the same command selection without running project code. The opt-in reports bind the resolved commit, ordered source directories, source-content digest, console command, ordered arguments and stable target identities. Phase 1 emits those bindings from the revision copy. Phase 2 emits them when the static request names a revision and explicit arguments. A working-tree query or omitted arguments remains usable on its own. It may establish a possible call, retain a prior conditional relation, report a gap, or report incomplete analysis. The same function can be observed in one execution and remain statically unresolved.

The integrated report presents both answers per target and retains their distinct provenance. A runtime-only investigation can finish when GND is unavailable. A combined request that cannot complete a requested lane identifies that lane and preserves usable evidence from the other. No change to the phase or PR acceptance rules is proposed.

## 3. Dependencies and artifact homes

Use the merged predecessor as the implementation base. Before Phase 1, record the merged revision containing the Phase 5 behavior, compare its worker, probe, packaging and policy interfaces with the planning baseline, and amend any affected assumptions. An equivalent squash merge satisfies this dependency. Planning can be reviewed during the predecessor’s merge.

| Phase | Depends on | Product owner and artifact |
|---|---|---|
| 1. Observe a console invocation | Integrated predecessor, plan gate and Phase 1 owner gate | `commits.check` console observation, shared console resolver and a dependency-free adopter fixture |
| 2. Follow a selected subcommand and literal module import | 1, including its scenario and oracle | `components.index` query interface and `components.reach` argument and import semantics |
| 3. Follow source-visible forwarding decorators | 2 | `components.reach` decorated-call witnesses, gap reasons and fixture extensions |
| 4. Explain limits and join the evidence | 1–3 | Extractor counters, diagnostics and per-target report through the shipped interfaces |

The [first draft spec](phase-1-spec.md) covers Phase 1. Keep the shared corpus and its separate answer key under `notes/command-corpus/`; extend that corpus across phases and generate the renamed variant from the same fixture. Later specs, review rounds and command transcripts belong in this milestone’s notes. Keep adopter-owned scenarios, repositories and results with the adopter.

## 4. Phases and named criteria

**Phase 1 · Observe a console invocation (P1).** Resolve a packaged console entry on a pinned revision. Observe multiple exact function bodies in a single execution with ordered arguments, expected exit, optional exact stdout and bound fixture inputs. Cover both routes, a module that is imported without entering its handler, a controlled nonzero exit and policy refusal before execution. Cross-check against an independently authored and launched console wrapper using explicit launcher cases. Capture process stdout independently of the probe reply. Select the environment by invoking the tool with the project interpreter and verify a dependency available only there. Preserve existing function/script replay.

**Phase 2 · Select a route and follow an import (P2).** Model common direct comparisons of known, unmodified `sys.argv` indices and slices to literal tokens or lists. Resolve a literal absolute `importlib.import_module` call, including a bound alias, using the existing module index and initializer semantics. Follow a subsequent named callable on that module. Cite the guard, import and invocation. Prune provably excluded routes before scheduling their contexts. With unknown or invalidated arguments keep possible alternatives. A dynamic module name, shadowed loader, ambiguous binding, and import without invocation must each have a control. Reuse the existing conditional registry tests.

**Phase 3 · Follow forwarding decorators (P3).** Model a locally resolvable decorator that returns a synchronous wrapper closing over the decorated function. Cite the decorator application, wrapper invocation, and call to the captured function. Preserve a guard around forwarding and model ordinary positional and keyword forwarding for the supported form. Recognize a supported `functools.wraps` usage without treating metadata as evidence of a call. Include a wrapper that returns early, one that never forwards, one that rebinds the captured name and an unsupported stack of decorators. Unsupported forms keep an identifiable gap.

**Phase 4 · Explain limits and join the evidence (P4).** For a context limit, report the configured ceiling, admitted distinct contexts, top contributing functions with counts and the site of the next attempted expansion when available. For a GND output limit, name the relation and bound and report only counts available from the engine. Keep infrastructure failures distinguishable. Exercise a selected route that fits the existing budget while an unrestricted root exhausts it. Combine the two evidence lanes by snapshot, scenario and target. Reject a cross-revision or argument-mismatched join. Exhibit both “entered / unresolved” and “unseen / possible” in a successful scenario. A still-incomplete static query keeps exit 2 and can carry valid observation rows. Before changing limit reporting, pin the existing verifier’s bounded routing for each typed limit code.

**Inherited boundary.** Conditional retention and qualified absence remain advisory. The predecessor left ambiguous dispatch sites visible. This extension narrows three defined source patterns. Exhausting a budget still leaves an open static question.

## 5. Documentation, delivery and compatibility

Each phase updates the [reach reference](../../../../skills/components/references/reach.md) and the relevant [adoption guide](../../../../docs/adopt.html) or [component guide](../../../../docs/components.html). Phase 1 documents execution prerequisites and observation scope. Phases 2 and 3 show a witness and an unresolved control. Phase 4 shows how to read both lanes and diagnose a limit. Published captures come from the shipped commands. Preserve the v1 context and gate evidence formats, legacy invocation forms and existing exit codes. Introduce new report fields in the opt-in interfaces. Verify both rebuilt plugins and the supported sync delivery of changed companions.

## 6. Risks and required controls

| Failure mode | Control |
|---|---|
| Importing a module, constructing a callable or attaching wrapper metadata is mistaken for entering its body | Separate event types, exact definition identity, import-only and never-forward controls |
| The analyzer prunes a real path after arguments are mutated or the import helper is shadowed | Invalidate the assumption at the write or escape, retain uncertainty, test aliases and shadowing |
| A different installed package or dirty file supplies an observed target | Compare resolved code origins against the revision copy. Change the working tree after pinning it and run again |
| Runtime observations are mistaken for exhaustive coverage or static proof | State process/thread scope and run identity. Missing instrumentation or failed completion yields an incomplete observation |
| Increasing the limit hides a scaling regression | Pin a fan-out size and expected limit kind before tuning. Compare unrestricted and selected runs using the same default budget |
| Extending reports breaks existing gate clients | Replay old query, declaration, evidence and disabled-policy fixtures through their original entry points |

## 7. Scope boundary

Arbitrary reflection, dynamic installation of plugins, whole-program reachability, cross-process tracing, and changes to dead-code or merge policy fall outside this milestone. A downstream team can replay its own scenario after Phase 4. Downstream commands, function names, input documents and expected line counts belong in that team’s evidence.

## 8. Execution and review

Use the released milestone workflow with the owner’s December 7, 2026 delegation (`auto=true`). Record the plan review over its exact bytes and the delegated plan ruling. Each numbered phase has its own spec, owner gate, focused implementation gates, independent diff review, refactoring review and record. Use the project’s cross-tool review helper with Claude Opus for a Codex-driven review, as authorized in the milestone intake. Apply the installed workflow’s review convergence rule to each repair round. Budget one initial review round and one repair round per artifact before applying the workflow’s convergence rule. The predecessor’s approvals are scoped to its own milestone. The owner controls publication.

## 9. Verification and close

| Gate | Required evidence and expected result |
|---|---|
| P1 | A single scenario runs once, matches its control command’s exit and stdout, and correctly classifies every requested body. A denied scenario executes zero project code. A broken or timed-out run cannot yield a completed observation. Compare both routes and the renamed fixture. Check actual process stdout for print, buffered and descriptor writes, and verify the project-only dependency. Cover integer returns, `None`, and a string-valued `SystemExit` against the independent launcher. |
| P2 | Only the selected literal route yields the handler witness for the supplied argv. Unknown argv preserves alternatives. An import alone yields no handler call. The unbound module name, shadowed import helper and ambiguous binding remain unresolved. An argv write retains the alternatives in its invalidated region. A bounded fan-out control verifies that selection avoids creating excluded contexts during extraction. |
| P3 | Compare the source spans for a forwarding call against the fixture answer key. The unconditional and guarded wrappers produce the intended witnesses. Unsupported, never-forward, rebound-capture and early-return cases yield zero false handler witnesses on the excluded paths. A metadata-only wrapper produces no handler witness. |
| P4 | At a fixed budget, the fan-out run returns the expected typed limit, deterministic contributor ordering and exit 2. The selected run completes. Exercise a separate relation-limit control and a missing-engine control. Preserve the existing verifier’s bounded routes for both limit codes. For every target, compare the joined results to the independent lane outputs and reject mismatched identities. |

Use focused tests in `tests/test_reach_evidence.py`, `tests/test_reachability.py`, `tests/test_reach_gate.py`, and relevant delivery tests. Per-phase specs pin the exact selectors and expected exits, including negative cases. For changed skills, bump and rebuild both plugins, regenerate the repository index, and run generated-build, strict-index and applicable reach/commit gates from the project rules. Close collects the four records, fixture revision, run commands, reports and independent close review, sweeps open questions and runs the full local suite once. The merged close record triggers the hosted matrix. No implementation or acceptance measurements are claimed by this draft.

## 10. Owner decisions and open questions

| Gate | Proposed ruling |
|---|---|
| Plan | Accept four phases. Use the generic adopter fixture as the release criterion and downstream trials as optional evidence. |
| Phase 1 | Scope observation to synchronous module-level functions in the invoking process’s traced thread. Use the project’s trusted runtime policy and interpreter. Accept an expected nonzero application exit. [Draft decisions](phase-1-spec.md#7-decisions) |
| Phase 2 | Limit the first argument model to provable values and literal absolute imports. Defer computed module names and CLI-framework-specific adapters. |
| Phase 3 | Support source-visible synchronous forwarding. Decide the exact bounded wrapper grammar against the positive and negative corpus before implementation. |
| Phase 4 | Keep the current budgets. Use the pinned fan-out result to decide whether a follow-up should pursue target-directed analysis. |

All rulings in this table are proposed. The plan is ready for review. Phase execution starts after the integration check and the applicable owner gates.
