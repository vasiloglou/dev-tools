# Reliable phase checks

**Awaiting owner ruling · December 6, 2026.** Claude Opus returned `CHANGES_REQUESTED` on the [original plan](reviews/plan-r1/reviewed-plan.md), SHA-256 `e3b0da992d2d046d26393d94821f1df60dc1f7bf3f2ab1327e3b3fddbe45e3eb`. This revision incorporates the [findings ledger](reviews/plan-r1/FINDINGS.md). Independent review covers the original bytes. The amendments are before the owner. Baseline is dev-tools `main` at `7a3b194a9386903ecfbd4d3e97ba9d4b29da4c15`, plugin version `0.1.54`.

A project should be able to tell which checks will run before it starts a phase, reproduce them with the intended tools, and see the evidence behind a refusal or an owner override. A developer investigating duplication or an inconclusive reachability result should get a specific component or source location to inspect.

## 0. Binding design rules

Every phase applies the seven [project standing design rules](../../../../.devtools/project.md#standing-design-rules). Test the shipped command in an adopter checkout. Use the same skill source for Claude Code and Codex. Keep repository-specific policy in the project. Preserve existing JSON consumers, sync destinations, owner-edited hooks and base-revision verification. Each phase owns its tests, documentation, component index updates and plugin rebuild.

## 1. Scope, sources and authority

All seven issues were open when this plan was drafted. The cases in their descriptions are reporter observations. The baseline column distinguishes facts checked in this repository. Each proposal has one phase owner.

| Issue | Baseline and obligation | Owner and criterion |
|---|---|---|
| [#87 · Python runtime](https://github.com/vasiloglou/dev-tools/issues/87) | On this Mac, Python 3.9.6 starts `phase_tool.py --help` but `reach_gate.py --help` raises `ModuleNotFoundError` for `tomllib`. Supply a configurable tool interpreter, a common 3.11 minimum, an early diagnostic and CI smoke coverage. | Phase 1, P1.1 |
| [#93 · GND revision](https://github.com/vasiloglou/dev-tools/issues/93) | Installation instructions, CI and the reach reference repeat a tested commit. `check.py::readiness` checks the version string. Keep one authoritative pin and show what revision the configured command actually resolves to when it can be established. | Phase 1, P1.2 |
| [#88 · Missing commit hook](https://github.com/vasiloglou/dev-tools/issues/88) | `install.py --doctor` recognizes managed and manually chained hooks, but can omit the hook row in a fresh clone. Phase entry and wave admission need that observation and a list of effective checks. | Phase 2, P2.1 |
| [#89 · Skipped reachability](https://github.com/vasiloglou/dev-tools/issues/89) | `phase_reach_evidence` returns early when policy and anchor are absent. The cumulative range has a similar branch. Surface the reason and the applicable upgrade action. Decide optional strict completion separately. | Phase 2, P2.2 |
| [#90 · Refused wave](https://github.com/vasiloglou/dev-tools/issues/90) | `wave_previous` reads `accepted.json` and replays frozen audits. Both the writer and reader must understand an owner decision for a specific refusal. | Phase 3, P3.1 |
| [#91 · Differently named duplicates](https://github.com/vasiloglou/dev-tools/issues/91) | The index already ranks capabilities, including matches in symbol text. Apply that search to changed public functions, surface close matches and document an enforceable GND ownership example. | Phase 4, P4.1 |
| [#92 · Dispatch context](https://github.com/vasiloglou/dev-tools/issues/92) | The reach worker already emits per-root gaps and validates declaration spans. Help an adopter turn those sites into reviewed context and measure what it explains. | Phase 5, P5.1 |

Phases 1 and 2 inherit the owner’s choice of roots and replay environment, the base verifier and the phase-start anchor. [Reachability upgrade close](../../reachability-upgrade/notes/close-sweep.md) · [Evidence close](../../reachability-evidence/notes/close-sweep.md)

Phases 3 and 4 inherit frozen wave evidence and independent judgment of semantic duplication. Phase 5 inherits the treatment of indirect calls as gaps and dead-code findings as advisory. [Duplication audit close](../../duplication-audit/notes/question-sweep.md) · [Python reachability close](../../python-reachability/006-close.md)

## 2. Proposed product behavior

1. Use the selected Python to start dev-tools. Report the tested GND revision, the observed revision and the evidence for that comparison. A matching version string alone leaves revision identity unknown.
2. Show hook readiness and reachability policy separately. A checkout can have a working hook with project rules disabled, or a working CI range check with no local hook. Say where each check runs.
3. An owner can accept a specific refused wave with a recorded decision. Keep the refusal visible on replay. Each later wave supplies its own audit evidence.
4. For a changed public function, show relevant existing components and why they matched. For an unresolved dispatch site, show its location, kind and the declaration the analyzer can support.

## 3. Dependencies and artifact homes

The table is a valid execution order. The prerequisite column identifies which phase outputs each phase actually consumes.

| Phase | Issues | Requires | Why |
|---|---|---|---|
| 1. Python runtime and GND pin | #87, #93 | Plan gate | Select the tool interpreter first. Use it to establish GND identity across installation, doctor and CI. |
| 2. Hook and reachability readiness | #88, #89 | 1 | Entry, status and range checks can now identify their tools before reporting what is active. |
| 3. Recorded wave overrides | #90 | 2 | A later wave must pass the same admission checks after replaying an overridden predecessor. |
| 4. Capability search at commit time | #91 | 2 | The staged and range paths have known coverage. The search and ownership rule can be exercised through both. |
| 5. Reachability through dispatch | #92 | 1 | Needs the tested GND worker and the existing reach query. It can start alongside phase 2. |

Phases 3 and 4 can develop independently after phase 2. Phase 5 can develop alongside phase 2. Phase 2 points to the existing `reach_upgrade.py inspect` command, and phase 5 owns any additions to its output. Integrate overlapping phases one at a time. Incorporate the latest integrated tree, rerun the version bump against that tree and the available release tags, regenerate both plugins and the component index, and rerun the affected gates on the resulting bytes. Close joins phases 3, 4 and 5. (F3) The [first draft spec](phase-1-spec.md) covers phase 1. Later specs and review rounds belong in this milestone’s `notes/` folder. Numbered records belong one directory above it.

## 4. Phases and completion criteria

**Phase 1 — Python runtime and GND pin.** P1.1 exercises the full entry-point inventory under 3.11, a supported configured interpreter and an unsupported interpreter. It covers the skill allowlists, hook, subprocesses and the GitHub Actions minimum-version smoke. P1.2 proves that a doctor can distinguish an exact revision, a different revision and an opaque installation. Change the authoritative pin in a fixture and verify the install commands, shipped workflows and docs follow it. Preserve the selected project environment for behavioral replay. Document and exercise how an adopter checks and updates its existing CI copy against the tested revision, preserving custom workflow edits. (F5)

**Phase 2 — Hook and reachability readiness.** P2.1 covers phase status, first advance and `wave-start` in clones with a managed hook, a manual hook and no effective hook, including a checkout that never ran the installer. The hook reports index and project-rule coverage, including unset `project_rules`. Identify cumulative reachability as a phase/PR check. Propose refusing phase entry for a missing hook unless the owner records a phase-scoped opt-out. Use the roadmap workflow’s DEC or the milestone workflow’s recorded owner ruling. Propose a read-only `install.py --phase-readiness --root PROJECT --target REF` command shipped with commit-checks. The `dvtm` skill runs it from the shipped plugin or configured sync unit before phase work and records its report. The command exits 0 when there is an effective hook, 1 for a missing or ineffective hook, and 2 if inspection cannot run. Use the recorded phase opt-out to disposition exit 1, and keep the original exit in evidence. The report includes hook and reachability status. Before recording completion, report reachability readiness and run the existing reach gate for an enabled policy. The hook refusal applies to phase entry. (F1)

The proposed upgrade rule applies refusal at the next new phase entry. An already-active phase without a hook gets a diagnostic at its next `wave-start`; the existing wave and audit checks still apply. A new phase in a project that never installed the hook gets an explicit missing-hook result and can use the same phase-scoped opt-out. The phase 2 owner gate settles this transition and whether a durable project decline is warranted. (F2) P2.2 exercises status, advance, complete and `check.py --range` with reachability absent, explicitly declined, enabled and broken. Reuse the existing decline/reconsider preference. Show `reach_upgrade.py inspect` with a usable project and target when adoption is available. An enabled base or phase anchor still requires verification after a head-side policy removal or decline.

**Phase 3 — Recorded wave overrides.** P3.1 starts with the reported cross-phase planning-file rename. Today the path check can stop before the individual or combined audits run. Collect those audits and retain the refused findings, affected paths, admitted base, candidate, tracks and the owner’s DEC. Propose `wave-accept NN W --candidate SHA --override --dec DEC-NNN`, with the existing `--track PLAN=SHA` arguments for a parallel wave. Extend `wave_previous` to validate that decision on replay. A two-wave replay must admit the successor and still refuse it when its own required individual or combined audit is missing. Exercise retry after interrupted publication, changed evidence, changed candidate and moved refs. Check compare-and-swap updates and read older ordinary receipts. For a branch already advanced by hand with no acceptance receipt, the plugin maintainer owns recovery under a future wave-recovery follow-up. Phase 3 carries this case to the close sweep with the #90 disposition and any follow-up reference. This phase’s new override covers a candidate admitted to the existing wave protocol. (F4)

**Phase 4 — Capability search at commit time.** P4.1 runs the existing index search against new or changed public Python functions and methods, using their docstrings and verbs. Report the closest prior component, matching terms, and a request for a reuse/adapt/reject note above a specified threshold. Include a differently named counterpart in the same component. Suppress the changed definition’s self-match. Pin the expected ranking and a low-match control before tuning. Show staged and range parity. Ground the worked GND rule in an observable operation, such as writing the ledger’s allocation counter. Its fixtures must accept a write by the designated owner and flag the same write by a second component.

**Phase 5 — Reachability through dispatch.** P5.1 ranks gap sites by kind and frequency for a selected root and snapshot. Use `reach_upgrade.py inspect` to lead to the suggestions. Cover a module-level stage table, a decorator registry and dynamic `getattr`. Propose register/read declarations with source spans when the premises can be established. Explain ambiguous cases at their sites. Ship two runnable context examples, for the stage table and registry, and compare the same reverse query before and after. On the controlled examples the handler gains a supported relationship. Unrelated gaps stay visible and the counts reconcile to the raw report. The reporter’s 12,033 sites describe one project and supply no acceptance threshold.

## 5. Documentation, skills and delivery

| Owner | Consumers and surfaces |
|---|---|
| Phase 1 | Source scripts, both workflow plugins, standalone and mapped sync, manual hook line, generated skill paths and allowlists, Actions and local CI. Update the runtime statements in `README.md`, install guidance, `references/rules.md`, `references/reach.md`, and the adoption and rules site pages. Include the procedure for receipt-managed and manually maintained CI copies. |
| Phase 2 | Exercise the `dvtp` phase driver and the `dvtm` skill’s invocation of `install.py --phase-readiness`. Update commit-checks, hand-off doctor guidance, and the adoption, phase and milestone pages. |
| Phase 3 | The phase workflow owns wave commands and stored evidence. Update its wave instructions and `docs/phase.html`. |
| Phase 4 | Components and commit-checks own search, staged/range output and the worked rule. Update `docs/components.html`, `docs/rules.html` and `skills/components/references/rules.md`. |
| Phase 5 | The reach worker and upgrade inspector own suggestions. Update `skills/components/references/reach.md` and the components and adoption pages with output from the example projects. |

## 6. Risks and controls

- A revision probe can inspect the wrong Python environment. Bind provenance to the executable actually selected, including custom commands. Passive doctor must avoid invoking a custom command.
- A temporary Git snapshot can appear to lack the author’s hook. Observe the hook in the working clone. Evaluate staged and historical code in their existing isolated views.
- A waiver can become broader on replay. Bind the decision to the exact refusal and candidate, and exercise a still-blocking later wave. Preserve the frozen review format used by active phases.
- Search scores can reward a common verb or a function’s own docstring. Use positive and negative fixtures, stable ordering and one candidate search per changed function. A match prompts human judgment.
- The current context validator requires a known callable and a supported handler reference at the registered span. Some module-level tables and decorators cannot be expressed that way today. Phase 5 owns a minimal compatible extension if the worked examples need it. Dynamic names without evidence stay unresolved.

## 7. Out of scope

Upstream GND redesign, automatic deletion or refactoring of adopter code, retrospective reconstruction of unaudited wave history, and bulk edits to adopter repositories belong to separate work. Issue closure and plugin publication are owner actions.

## 8. Execution, approval and review

This is an evidence-lane milestone. The configured plan and close instrument is `review_tool.py` with Claude Code reviewing a Codex-driven run. The owner requested one plan review, followed by amendments and a return to the gate. The plan gate records the original review digest and dispositions and binds the owner’s ruling to the amended plan digest. The review verdict applies to the original plan. Each numbered phase follows `dvtm:process-phase` with its spec, owner gate, implementation, focused verification, independent diff review, refactoring review and record. No delegation was given.

## 9. Verification and close

| Criterion | Evidence required from the phase |
|---|---|
| P1.1, P1.2 | A synced adopter, each isolated plugin and the minimum-version CI smoke exercise the normal launch routes. A configured Python succeeds, an old Python exits with a diagnosis, and doctor distinguishes matching, mismatching and unknown GND identity. A disposable adopter with a matching local GND and an older copied CI pin follows the documented comparison and update procedure. A custom workflow keeps its other changes. |
| P2.1, P2.2 | `dvtp` first advance and the `dvtm` pre-entry route let managed and manual hooks proceed. The `dvtm` command exits 0 with an effective hook, 1 for no effective hook, and 2 for an inspection error. Test refusal before phase work, the phase-scoped opt-out, and an already-active upgraded phase’s next wave. Test unset rules and absent, declined, enabled and broken reachability through the applicable phase and range paths. |
| P3.1 | First refusal leaves the branch at its admitted base. The recorded override installs the identified candidate once. The next wave starts, then fails its own missing combined audit until the audit is supplied. A changed decision or candidate refuses replay. |
| P4.1 | In staged and committed views the renamed duplicate yields the same prior component and the unrelated control is below threshold. The ownership rule distinguishes permitted and conflicting sites. |
| P5.1 | For both worked examples the suggested context validates and produces the documented relationship. A dynamic control remains unresolved. Group unique `(root, owner, site, reason)` rows by kind and verify the sum against the raw report. Two different reasons can share one span. |

Record actual commands and exits. Use focused cases in `tests/test_commit_checks.py`, `test_commit_install.py`, `test_tools.py`, `test_reach_gate.py`, `test_search_views.py`, `test_reachability.py` and `test_reach_upgrade.py` as applicable. Per-phase specs pin selectors and expected refusals. For changed skills run `python3 devtools/release_plugins.py bump`, rebuild the index and use the generated-plugin, strict-index and applicable commit/range gates from [project rules](../../../../.devtools/project.md#gates).

Close requires records for all five phases, the independent close review, a sweep of open questions, and one local full-suite exit from `uv run --no-project --with pytest python -m pytest tests -q`. A numbered close record merged into `main` triggers hosted Linux 3.11/3.14 and macOS 3.14 CI. The phase 1 smoke stays within the existing single Linux PR job. The execution budget is focused local fixtures per phase and the project’s normal full-suite cadence at close.

## 10. Proposed owner decisions

| Phase | Decision for its owner gate | Proposed default |
|---|---|---|
| 1 | Replace the published 3.9 support for some tools and define how doctor treats an unverified GND revision. | Adopt Python 3.11+ for dev-tools, provide an explicit interpreter selector and migration guidance. Report separate GND version and revision results. Keep revision drift diagnostic. |
| 2 | Set the missing-hook entry and upgrade policy, including never-adopted projects. Decide whether to support a durable project decline or require reachability enablement or decline before completion. | Refuse new hookless entry without a phase opt-out, report a missing hook at the next wave of an existing phase, and report unconfigured reachability. Carry a stricter policy to the phase 2 owner gate. |
| 3 | Which refusals may an owner waive? | Allow named audit findings and a documented cross-phase rename. Missing admission or review evidence, changed candidate identity, protected evidence changes and unsafe ref movement continue to refuse. |
| 4 | Does a high-scoring search result block a commit? | Prompt for a reuse/adapt/reject note. Projects can use a specific GND ownership rule for enforcement. |
| 5 | Which dispatch forms deserve new declaration support? | Cover the two required examples with the smallest evidence-backed extension. Arbitrary dynamic dispatch gets an explanation of the remaining gap. |
