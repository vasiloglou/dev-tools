# Unattended progress through measured phases

**Revised after plan-r1 · December 13, 2026 · Four required phases · auto=true.** The [independent review](reviews/plan-r1/review.md) requested changes to the original draft c8e9790f. The numbered plan record rules on these revised bytes. Only the original draft has an independent opinion.

**Goal.** After one scoped intake, an owner can leave a two-phase milestone running and return to a verified close or a specific blocker. The driver starts real turns in the intended worktree. The owner never has to send a message just to generate an event. Both `dvtm` and `dvtp` deliver this behavior.

**Completion predicates.** Score each installation independently. All four predicates must hold.

| ID | What the owner can verify |
|---|---|
| A1 · Progress | In each plugin alone, an authorized Codex run implements two dependent changes, checks live entry before edits and matching observed usage after every implementation turn, verifies and records both phases, advances once and completes the close checks. Zero owner messages between the end of intake and the terminal result. |
| A2 · Intake | Before promising unattended execution, identify the client and target, verify a usable way to start and finish measured turns, and resolve missing permissions or trust together. A hook alone cannot send the next turn. An unavailable route gives a specific limitation before implementation. |
| A3 · Checkout | Start the chat in A with the phase in linked B. An authorized driver in B succeeds. Without that route the owner gets one actionable correction. Zero credits from A to B, zero retries caused by repeated empty messages. |
| A4 · Limits | Preserve review, spend, data, invocation and worktree limits, one event producer per driver, genuine owner decisions and visible recovery from interrupted or unmeasured turns. A measured roadmap runs through its authorized phase only. Ordinary roadmaps retain their existing verification policy. |

## 0. Binding design rules

| Rule | Failure prevented | Required evidence in every applicable spec |
|---|---|---|
| R1 · Exact checkout | A chat attachment or shared Git history substitutes for the event source | Compare canonical Git roots, driver identity and active unit. Exercise linked A and B. |
| R2 · Fresh evidence | A prior turn, a reviewer, a successful launch or an empty response counts as implementation | Trace one fresh submit, entry before edits and matching observed completion after stop. Keep gaps until fresh verification. |
| R3 · Bounded authority | Delegation silently buys a call, edits trust or starts the next roadmap phase | Check scope before each effect. Demonstrate a denial with zero unauthorized effects. |
| R4 · Private observations | A diagnostic or hand-off exports a private trace | Keep identifiers, journal, raw streams and transcript data private. Inspect redacted output and retained artifacts. |
| R5 · Paired delivery | One namespace works by finding the other | Run the same success and refusal through isolated installations. Keep the original export floor and invocation controls. |

Apply all seven standing design rules in [the project rules](../../../../.devtools/project.md) by name, including tests before script changes, generated packages, real captures and matching site updates. Apply [Every feature ships in both plugins](../../../../CONTRIBUTING.md#every-feature-ships-in-both-plugins) to each change.

## 1. Scope, sources and authority

The owner selected milestone planning for [issue #145](https://github.com/vasiloglou/dev-tools/issues/145) and explicitly included `dvtp`. This plan requires the same behavior for either plugin on the same workflow. The subsequent named invocation delegates rulings for this milestone. The owner's separate [bounded authorization](auto-intake.md) controls every launch, demonstration and commit. Delegation alone grants no such authority.

**Baseline.** Released 0.2.14 at `f1b498de7c8d80d83f45ecbb13eaf9a70c10c516`. The project roadmap assigns no predecessor to #145. No earlier plan gate or question register exists for this milestone. The workflow resolver selected `milestone`. Admission exited 0 under the project's grace policy. The component review reported one older description, `cleanup.scan`, outside this scope. The index covers 38 of 38 modules. The managed commit hook is active. The passive GND check exited 0 with a report of required but unavailable on this shell’s PATH. Before phase gates, supply the [pinned GND executable](../../../../CONTRIBUTING.md#how-a-change-gets-in) and verify its revision. Use Python 3.11 or newer for the parity shell command. Paths below start at the repository root or, for prior records, at `.planning/milestones/`.

| Source and evidence type | Obligation or limit | Owner and proof |
|---|---|---|
| #145, observed report and acceptance 1–4 | Replace the empty-message dependency inside a previously authorized scope. The report describes Codex, with setup and reviews already covered. | 1A, 2A–C, 3A–C, 4A–C → A1–A4 |
| `skills/coders/scripts/usage_capture.py`, `arm`, `hook` and `check_phase`. Observed `coders.capture` and `coders.usage` | The event cwd selects the worktree. On December 13, a temporary private fixture with two real linked roots and one synthetic submit in A reproduced entry 0 in A, entry 1 in B and an empty B listing for both harnesses. The generic fresh-prompt advice in B does not distinguish that case. | 1A–C, G1 and G3. No live client claim. |
| `skills/milestone/process-milestone/SKILL.md`, Run the ready phases, and `skills/milestone/process-phase/SKILL.md`, Auto intake and Required phase token recording. Observed | Without an approved controller the released protocol waits for the next owner prompt. Keep the measured boundary while moving responsibility for the next turn to an authorized driver. | 2A–C and 3A. Verify with G2 and 4A. |
| `auto-workflow-gates/notes/auto-workflow-gates-plan.md` §2 and `003-close.md`, Boundaries and residuals. Inherited | Verifiable scoped intake, revocation, manual behavior and reviewer choice survive resume. A note cannot grant permission. Prior scenario readings did not observe live adherence. | 2B, 3B–C, 4A–C |
| `development-token-accounting/004-phase-3.md`, Boundary, and `notes/close-question-sweep.md`, TUI trust. Inherited | Earlier stream witnesses observed usage. The [witness](../../development-token-accounting/notes/phase-3-stream-witness.py) sent fixed replies without tools. It cannot establish implementation, trust or close. | 2C and 4A. Preserve unknown counters. |
| `enforce-phase-token-tracking/002-phase-1.md`, Refuted premises, and `003-phase-1-review-repair.md`, Review dispositions. Inherited | An armed phase may have zero observations. Early stop, stale writers and interrupted turns need explicit outcomes. Keep exact completion checks and gap history. | 1B, 2C, 3C, 4C |
| `ask-phase-capture-hooks/notes/ask-phase-capture-hooks-plan.md` §2 and `003-close.md`, Refuted premises and Open questions. Inherited | The desktop checkout previously differed from the measured one. Three approved App Server turns worked there. Native firing was unverified. Preserve consent, skip, both plugin pointers and the site's boundary wording. | 1A, 2A–C, 3A–B, 4A |
| `plugin-feature-parity/008-phase-7.md`, What shipped, and `notes/close-dispositions.md`, Usage and proof. Observed `phase.state`, `routing.setup` and `review.rounds` | Keep workflow-specific state, private live attestation, independent review and separate close. Public replay can check consistency only. | 3A–C and 4A–C, G2 |
| `CONTRIBUTING.md`, Installed behavior, and `plugin-feature-parity/011-close.md`, Boundary. Observed `plugins.build`, `plugins.parity` and `plugins.release` | Check each distribution in isolation, preserve the protected baseline, review every changed expectation and test refusals. | Every phase, G3–G5 |
| [#144](https://github.com/vasiloglou/dev-tools/issues/144), separate `milestone-permissions` plan at `ab3a259a` §§4–5. Adjacent proposal | That branch owns durable enrollment, migration and cross-milestone limits. Its proposed launch checks are not available on this base. Reconcile any merged changes at the actual dispatch point. | 2B and 3C. No dependency on a future merge. |

## 2. Contract proposal and product behavior

1. **Resolve before offering automation.** Use the saved workflow and provider guard. Identify the client, version, actual submit source, target Git root, branch, approved unit, journal and trace boundary. A shell working directory, attached checkout, config file or successful arm alone cannot prove where a turn runs.
2. **Offer one concrete choice.** Identify the exact measured driver and supervisor, executable, arguments, model, repository access, trace access, single producer, trust or reload action, review route, local effects and remaining limits. Ask only for missing choices. Decline or an unsupported route leaves the affected gate pending. Manual operation remains available by explicit choice. Do not silently fall back to asking for a fresh owner prompt.
3. **Prove capability.** Before promising unattended operation, use a bounded, authorized no-edit qualification turn in the intended checkout with a separate disposable binding and private state isolated from pending work. Require submit, entry and observed stop on the intended route. Never credit that turn to a product phase. If isolation or launch authority is unavailable, report the exact blocker. Bind the qualification to the target root, executable and source configuration. Use the same capture interface and trace boundary with a dedicated qualification journal when the controller is the sole producer. A new path, driver definition, trust change or producer requires revalidation.
4. **Run in the right place.** When the owner authorizes a driver in B, a supervisor outside the measured turn starts it there, even if the owner chat stays in A. Check the actual event root against B. Prefer one proven source. Never duplicate a native hook with a stream event or substitute the intended cwd for an unverified event cwd. If B cannot be reached, give one correction with the intended checkout and missing action. When no submit was recorded for A, use verified client location metadata if available. Otherwise state that the location is unknown and direct the owner to open the driver in B. Do not infer A from an empty listing. Do not count a foreign run.
5. **Advance on evidence.** Recheck authority and the approved phase, arm it, obtain a fresh driver turn and positively match its new run before releasing edits. Require the exact completed check after stop. The supervisor remains active to verify the result, run the applicable workflow checks and dispatch the next eligible unit. A driver cannot check its own future stop. Pin the latest observed run for the installed verification gate. Keep all earlier gaps.
6. **Recover without replaying effects.** On interruption inspect active runs and the last durable workflow state. Reconcile launches, charges, receipts and commits before retrying. Unknown dispatch or spend remains pending. Correct the cause and re-verify affected work in a new measured turn within remaining authority. No automatic retry of uncertain effects, no blank prompt, no erased gap. Stop for changed scope, exhausted limits or an actual owner decision.

## 3. Dependencies and artifact homes

All four phases are mandatory and serial. The dependency order is phase-1 → phase-2 → phase-3 → phase-4 → close. Phase 1 diagnoses the existing refusal. Phase 2 supplies a bounded way to drive a real turn. Phase 3 connects that capability to each workflow. Phase 4 exercises the installed result. Close follows the fourth record.

| Capability and component searches | Decision and home |
|---|---|
| `worktree binding`, `verify phase capture`, `worktree roots`, `coders usage` | Adapt `coders.capture` in `skills/coders/scripts/usage_capture.py`. Reuse `coders.usage` for identity, normalization and protected storage. |
| `stream controller`, `app server`, `controller launch` | Product search and Git searches on main and predecessor branches found a reviewer launcher and a planning witness, no production implementation controller. Propose one installed supervisor under `skills/coders/scripts/`. Reuse the existing capture interface. Check current components again before adding a module. |
| `resolve workflow`, `hook setup`, `milestone verification`, `roadmap completion`, `review rounds` | Reuse `routing.setup` for provider checks, `phase.state` for transitions and private checks, `review.rounds` for independently authorized reviews. Routing hooks alone supply no usage evidence. |
| `plugin parity`, `paired behavior`, `capture cli`, `release preflight` | Adapt `plugins.parity` and reuse `plugins.build` and `plugins.release`. Keep independent expectations in `tests/fixtures/plugin-parity/cells.json`. |

The phase 1 spec includes [planning search receipts](phase-1-search/receipts/) and [reuse decisions](phase-1-search/decisions/). Refresh and stage the applicable component evidence under the index at implementation.

Keep approved artifacts in this milestone's `notes/`, review rounds in `notes/reviews/`, redacted results in `evidence/phase-N/` and numbered records at its root. Raw streams, local settings, journals, credentials, launch state and private identifiers stay outside Git, prompts to reviewers and public reports.

## 4. Phases, deliverables and named criteria

### Phase 1 · Diagnose the wrong checkout

- **1A** One open implementation run for this driver under a current binding in a different registered worktree of the same project, with no current entry in the requested checkout, yields one actionable mismatch diagnostic. Preserve exit 1. Absent or ambiguous evidence must not assert where the chat is.
- **1B** Preserve exact entry, private listings, completed checks, activation isolation and the journal bytes. No foreign run IDs, counters, paths, settings changes, launches or prompts for “continue”.
- **1C** Prove both installed copies detect the case for both harnesses. Mutating either or both copies to restore the old advice must make the behavioral gate fail. Update diagnostics and guidance together.

Residual carried into phase 2 — “A journal can reveal a conflicting open run. It cannot prove that the current client can submit or stop a turn in the target worktree.”

### Phase 2 · Start and finish a measured turn

- **2A** Provide a passive intake check and an explicitly authorized controller path for Codex. Verify effective worktree, client version, invocation policy, isolation, trust and one producer, including inherited hooks. Detect missing, overlapping and unknown sources. Qualify before promising unattended execution. Never rewrite inherited settings as a side effect.
- **2B** At dispatch recheck verified current authority, target, allowed edits, account, model, call and time limits, any spend ceiling, remaining reviewer limits and revocation. Serialize competing starts and account for qualification, retries and repairs. One remaining call permits at most one launch. If a selected monetary ceiling cannot be enforced, block that route before spending. Token estimates cannot authorize spend.
- **2C** Demonstrate entry before the first write and observed completion after a real stop in B. Reconcile actual thread, turn and checkout with the submit and transcript. Require a fresh run even when re-arming the same phase preserves activation. Reject reused IDs and wrong roles. A controller crash, missing stop, early stop, interruption, unsupported writer or timeout cannot advance. Exercise recovery with a new measured turn and retain the original gap.

Proposed route — use a trusted Codex App Server supervisor with one authorized session in the target checkout. Test the ability to withhold writes until entry and to observe terminal events before adopting the adapter. The earlier witness sends submit after turn/start. Never rely on that race. Begin read-only and mediate the driver's edits through a capability held by the supervisor until an exact fresh check succeeds. Reject unsolicited or premature effects. Qualify this boundary first in a disposable pilot. If the client cannot enforce it, repair the adapter and repeat the pilot inside the agreed bounds. Otherwise block phase 2 with the exact incompatibility. A different scope needs fresh owner authority and an amended plan gate before resumption. There is no negative completion branch. Keep existing Claude Code hook and authorized stream integrations usable. Apply the same checks to either harness.

### Phase 3 · Connect both workflows

- **3A** Wire the supervisor into milestone intake and direct phase execution, including nested phases, review repairs and resume. An outer coordinator must remain able to check completion and advance after the worker stops. Prove two dependent phases through record, review, refactoring review, question sweep, separate close review and ruling. A direct phase ends at its own boundary. The installed program owns the loop. Inject scripted driver and workflow callbacks offline and observe an ordered event log of dispatch, entry, writes, stop, completion, gates, review, record, eligibility, owner interaction and close. Require precisely one eligible transition in a two-phase fixture. Remove the wake-up after stop, request a human prompt or skip the completion check and require the test to fail. Never rely on the measured assistant starting its own successor.
- **3B** For an explicitly invoked roadmap phase use its approved verification selection and existing `roadmap.NN` / `phase-MAJOR` binding, including inserted phases. With capture selected enforce the same lifecycle. Without it launch no capture helper and retain the usual regression and local close. Updating the next pointer grants no permission to implement that phase.
- **3C** Check changed inputs, hand-off, manual mode, revoked or absent approval, missing independent reviewer, required human re-lock, blocked gate and budget exhaustion. Preserve all required stops, settings and evidence. Verify disallowed effects stay at zero. Do not import decisions from #144 or another milestone.

### Phase 4 · Prove the owner experience

- **4A** Run an authorized, disposable two-phase milestone with each candidate installation alone. Begin from a chat in A, use a linked B, and require real edits and focused tests in B. Use an independent supervisor in A and a measured driver in B. The second change must depend on the first. The measured driver must make the edits and exercise the tests. A reply-only turn cannot qualify as implementation. Retain redacted evidence of the measured pairs, advancement, independent reviews and verified close. Repeat a wrong-checkout refusal without routing authority.
- **4B** Exercise one authorized measured roadmap phase per plugin with a real driver and both offline roadmap controls. Cover both workflows and clients in each installation offline. Enforce identical capability decisions for identical inputs. Identify all unverified client routes.
- **4C** Inject one interrupted or missing measurement in a disposable run, retain the gap, recover and finish with fresh evidence. Verify refusal without authority or capacity. Publish the bounded support table in the package and site guidance. No live evidence means A1 remains open.

## 5. Documentation, skill and compatibility surfaces

| Phase | Source, callers and pins |
|---|---|
| 1 | `skills/coders/scripts/usage_capture.py`, its `check` consumers, `skills/coders/SKILL.md`, `docs/coders.html` and `docs/token-accounting.html`. Explain one correction and what the journal can establish. |
| 2 | Controller and intake under `skills/coders/`, the capture setup guide and those two pages. Document precise access, supported routes, trust, refusal, cleanup and private recovery. Keep existing arm, hook, check, journal and review interfaces. |
| 3 | `skills/milestone/{start-milestone,process-milestone,process-phase}/SKILL.md`, `skills/phase/process-phase/SKILL.md` and `references/verify.md`, relevant hand-off and verification references, `docs/milestone.html`, `docs/phase.html` and README. Replace every unconditional owner-prompt instruction in the automated path. Preserve native manual guidance, synced behavior, routing and invocation restrictions. |
| 4 | Installed demonstrations, current support matrix, reproduction limits and recovery on all four pages. Only real redacted output may replace a capture. Recheck affected links. No new graphics required. |
| All | Check `devtools/plugin_inventory.json` and both generated trees. Preserve the historical union and empty transitional maps. Review the installed prose, `cells.json` documents and observations, `plugin_parity.py` probes and `CASE_SHA256`, and both caller pins in `devtools/ci_local.sh` and `devtools/release_plugins.py`. Register additions and update counts deliberately. Never edit generated plugins or derive expected answers from them. |

## 6. Risks and required controls

| Risk | Control and owner |
|---|---|
| F1 · A and B share a Git common directory | Phases 1–2 compare exact worktree and actual event, test foreign clones, stale runs and paths containing spaces, and leave foreign evidence private. |
| F2 · A stale open target run appears live | Phases 1–2 distinguish a read-only diagnostic from authorization to edit. Phase 2 matches the newly created run to the specific dispatch and blocks pre-entry writes. |
| F3 · Hook and controller both submit or stop | Phase 2 refuses unknown or overlapping producers. Exercise inherited hooks, duplicate events, client reload and controller failure. |
| F4 · A stale grant, retry or concurrent worker exceeds limits | Phases 2–3 reserve before each effect, recheck on dispatch and resume, keep uncertain reservations pending and test a competing attempt. |
| F5 · A supervisor waits for itself, calls itself recursively or advances on unmeasured output | Phases 2–4 separate supervisor and worker, bound wait and recovery, exercise delayed and absent terminal events and reject unobserved or superseded runs. |
| F6 · Identical package defects or a synthetic replay appear to prove success | All phases use independent negative controls. Phase 4 grades real client runs separately. The public record never authenticates private journal contents by itself. |

## 7. Out of scope

Cross-milestone grants and automatic hook migration (#144), blanket client trust, silent edits to local settings, merging usage from different worktrees, historical token reconstruction, a new price estimator, automatic multi-phase roadmap delegation, a new reviewer, changing repository policy and remote publication. No promise of unattended support for an unqualified client.

## 8. Execution, approval and review protocol

This plan selects the evidence lane. Review the plan before a ruling bound to its path and SHA-256. No numbered phase starts with this draft. Each phase needs its own admission, commit-hook inspection, harvest and component searches, spec and owner gate. Record the instrument, decisions, driver and focused selection. Under manual mode obtain the owner's ruling. Only explicit delegation for this milestone can supply a delegated ruling. No other milestone's authority transfers.

Use the released workflow to develop the feature. Do not depend on this candidate to measure its own implementation. Before editing in every phase arm the exact checkout with an authorized existing source, check a fresh actual driver turn and require its matching completed check after stop. Keep every gap and re-verify the affected work. Without a suitable route, implementation stays pending. After the spec ruling and before edits, establish the current reachability start and preserve its Git ref. Apply Python safety checks if enabled. Run tests red before code, then focused verification and the affected consumers. Regenerate components and bump both plugins with each skill change. Record each actual command and exit and bind evidence to the tested bytes.

Use the project's `review_tool.py` with the independent other tool, Claude Code for Codex, configured model and at most high effort. Select `--subject plan`, a phase diff per phase, and a distinct `--subject close`. Propose one round per subject, no optional spec review. An additional round needs explicit scope and budget within the released [review convergence rules](../../../../skills/milestone/process-phase/references/review-convergence.md). Reproduce and classify each finding before repair, retain the ledger, test each repair and state exactly which bytes carry an opinion. A missing mandatory review blocks its gate. Include a separate refactoring review in each phase record. Commits, review launches, paid trials, controller use, setup, posting, push, merge and publication each respect the owner's actual scope.

For installed native progress, retain v2 selections and use the committed plan gate, receipts, checkpoint, private verification input and attestation sequence. Preserve prior protocols where applicable. The following close selection fixes the required order, public checks and sweep. The live predicates above remain mandatory even if the public checks exit 0.

dvt-close {"phases":["phase-1","phase-2","phase-3","phase-4"],"questions":["Which client routes have live evidence in each plugin?","How were checkout mismatches and interrupted turns resolved?","Which approvals and limits constrained real launches?"],"requirements":{"build":"uv run --no-project --python 3.11 python devtools/build_plugins.py --check","paired":"bash devtools/ci_local.sh parity","index":"uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"},"slow":{"command":"uv run --no-project --python 3.11 --with pytest python -m pytest tests -q","trigger":"CI when the numbered close record reaches main","reason":"Focused gates cover changed behavior during each phase."}}

Close only after the phase records, independent close review, disposition of every inherited and new question, plan repairs with provenance, deferred refactoring sweep, separate owner ruling and numbered close record. Verify native close when selected. Keep the local result separate from hosted CI, merge and release.

## 9. Verification story

Run the following from the repository root. Each selected positive command must exit 0. Assert every intended refusal and its side effects inside the tests. Retain red attempts. Phase specs add exact new commands once their interfaces exist.

| Gate | Selection and affected consumers |
|---|---|
| G1 | `uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_usage_capture.py -q` for both harnesses, the existing journal and installed driver check. Add accounting and reporting cases if their inputs change. |
| G2 | `uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_tools.py -k verified_native -q` for milestone and roadmap completion, attestation, refusal and replay. Exercise routing and review tests where their contracts change. |
| G3 | `uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py -q` and `bash devtools/ci_local.sh parity` with Python 3.11 or newer on PATH. Require all eight single-installation and twelve dual-provider cases, reviewed export counts and zero skipped probes. |
| G4 | `uv run --no-project --python 3.11 python devtools/build_plugins.py --check` and `uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base "$(git merge-base origin/main HEAD)"`. On changes to parity callers also run `uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_ci_local.py tests/test_release_plugins.py -k parity_behavior -q`. |
| G5 | `uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict` and `uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged` with the applicable reach evidence. Run changed-index and commit-range gates per the project before a PR. |

| Phase | Required verification and expected outcome |
|---|---|
| 1 | Run G1–G5. In linked B refuse the A-only run with one correction, preserve exact local success and private recovery, and catch the old advice in either or both installations. |
| 2 | Run G1–G5 and controller tests. Exercise a permission-free passive probe, a denied launch, concurrent final reservation, a real qualified turn, failure before entry, a crash after dispatch and recovery. Verify no unapproved launch, no write before entry and one producer. |
| 3 | Run G1–G5 and workflow integration tests. Count prompts, launches, entry and completed pairs, reviews, records and decisions. Exercise direct and nested calls, two milestone phases, selected and ordinary roadmaps, wrong provider, revoked scope, interrupted hand-off and refused close. |
| 4 | Run G1–G5 and the installed journeys below against one fixed candidate. Verify all A1–A4 denominators. A partial or skipped live run leaves that claim open. |
| Close | Replay the three selected public commands on the terminal revision. Inspect the separate live evidence, exact phase records and reviews, answer the selected questions and sweep all later open questions. The full matrix remains on the project's close CI cadence. |

**Live acceptance design.** Agree the two tiny dependent changes, independent expected outputs, protected baseline, tools and budgets before launch. For each plugin, use an isolated disposable project with a main and a linked checkout. Copy just that generated package to a separate private installation outside the repository. Select the entry skill, resolver, launcher and supervisor by absolute path under its digest-checked root. Exclude ambient plugin providers from the driver and verify the actual selection. Exercise a missing or substituted provider as a refusal. No global installation or settings edit. This tests explicit installed invocation, with no claim about marketplace discovery. Start with a qualified target and one authorized intake for that scope. Use a first phase that implements a tested transformation and a second that consumes it through a tested command. Verify both effects from B and unchanged source in A. Require real plan, phase and close reviews inside each demonstration. Select only capture in addition to ordinary roadmap checks for the separate single-phase demonstration. No optional roadmap review. Exercise the interrupted turn and recovery separately before implementation in each disposable project, without creating another review subject.

Record the candidate digest, client build, producer, redacted checkout labels, authority boundaries, chronological entry/edit/stop/check outcomes, counts, gate exits, phase commits and terminal status. Count every human message and every request for one after intake, including synonymous prompts, through close. Do not count supervisor-issued work instructions as owner prompts. Record genuine blocker trials separately. A happy run that needed intervention remains a failed attempt.

- **Milestones** · 2 of 2 complete, 4 of 4 phases recorded, 2 of 2 transitions, 2 of 2 closes, zero intervening owner turns or requests. Every implementation and repair turn has matching evidence.
- **Roadmaps** · 2 of 2 measured phases completed, zero launches for the following phase. Offline, cover roadmaps with and without capture, mandatory milestone capture, both clients and both packages.
- **Negative controls** · Per installation show an A-only refusal with one correction, an exhausted limit with zero dispatches, one missing or interrupted observation with completion blocked and later measured recovery. Verify that deliberately skipping the completed check or accepting an A run makes the demonstration fail.

**Owner-only limits.** Use the client's exact launch, version, model, account, time, private data and no-extra-credit terms in the intake. Six reviews here (one plan, four phase diffs and one close) and four per demonstration (one plan, two diffs and one close) consume 14 of 14 attempts. No repeat round. Within 30 driver attempts reserve one initial qualification, eight development turns, two pilot turns, two installation qualifications, four interruption and recovery turns, four milestone implementations and two roadmap implementations. Seven remain for repairs and requalification. Reconcile actual consumption before every effect and protect remaining mandatory runs. No substitutions for missing proof. Only the owner can enlarge these bounds. Freeze concrete pilot and journey parameters at their gates. Keep live runs out of offline parity and CI. Separate the demonstration projects’ own reviews and spend from this milestone’s plan, phase and close rounds. Recheck both against the owner's actual authorization before launch. A pilot in this repository or synthetic stream output cannot satisfy the installed journeys.

## 10. Owner decisions and open questions

| ID | Proposed ruling or unresolved input | Needed by |
|---|---|---|
| D1 | Require live Codex milestones and selected roadmaps in both plugins. Exercise both clients offline. Preserve Claude Code routes and label live capability only when demonstrated. A second live client doubles the happy journeys and needs its own authority. | Plan gate |
| D2 | Use one correction only when the journal supports the diagnosis. A stale or absent signal warrants a neutral diagnostic. Keep completed and listing behavior unchanged. | Phase 1 owner gate |
| D3 | Select an external supervisor of the measured turn and the enforceable launch limits. Confirm the client can prevent writes until entry. If it cannot, keep the route unavailable. | Phase 2 gate and qualification within the owner's explicit authorization |
| D4 | Keep one-time decisions independent of #144. If both changes land, inventory shared consumers and reuse verified dispatch checks without making persistent enrollment mandatory. | Phase 3 owner gate |
| D5 | Approve concrete disposable projects, allowed driver and review actions, trace boundaries, time, call, spend and recovery limits before any live trial. No assumed allowance. | Owner only, before phase 2 pilot and phase 4 journeys |

The [first draft spec](phase-1-spec.md) and its [casebook](phase-1-corpus/README.md) are ready for discussion. Plan review and the plan gate precede phase admission. Local implementation is requested after those gates. No publication is authorized.
