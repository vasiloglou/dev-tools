# GND-first and MVP-first in both dev-tools plugins

**Draft · 2026-12-15 · Evidence lane · auto=false.** The owner authorized submitting the plan for hand-off. Independent plan review awaits the next session so the reviewer can assess the committed draft. The plan gate is pending. No phase has started.

**Goal.** Make the first useful result and its governing rules visible before implementation. In an existing project, improve one decision at a time without requiring a rewrite. Both `dvtm` and `dvtp` must do this in the milestone and roadmap workflows.

**First demonstration.** An existing file scanner can already list two files. A proposed plan makes CSV export a prerequisite for listing. Run the installed plan check with GND selected. It must identify the unsupported dependency. Remove that dependency, leave export deferred and show that listing can proceed. Filtering must wait for evidence that listing returned both names. Keep listing working when filtering arrives.

**Complete when** C1–C5 hold in both installations, the existing-project replay preserves everything outside the approved change, and the close review, question sweep and exit gates are recorded. A working first example earns the next required addition.

## 0. Binding design rules

Apply these six rules to this milestone and deliver them as standing rules in both workflows. Each spec names the evidence for each rule or explains why it does not apply. Preserve the seven [project rules and paired delivery](../../../../.devtools/project.md#standing-design-rules).

| Rule | What the owner can inspect |
|---|---|
| GND-first | Map each affected decision to facts, constraints, operations and effects where supported. Name the source and completeness of each observation. Explain any unsupported expression and bound the smallest host predicate. Keep a single decision owner. |
| MVP-first | Name one real input, public action, expected output, cheap check and checkpoint. Remove each prerequisite in turn. Keep it only with evidence of necessity or a binding constraint. Hold additions on a miss. |
| Structured inputs | Parse once with a format loader, language parser or reviewed grammar. Pass typed values between consumers. Never recover data by matching rendered output. Limit regex to complete flat tokens where permitted. Preserve the stricter Prove grammar. |
| General repairs | State the failed invariant. Reproduce it and vary names, shape or representation independently. Reject branches tailored to one example, filename or message. |
| Reuse first | Search existing readers, components and pinned GND capabilities. Identify what is reused, adapted or missing before proposing a new implementation. |
| Executable evidence | For each material decision show an allowed case, a refusal and a control that fails if the decision is bypassed. Keep expectations independent of the implementation. |

## 1. Scope, sources and authority

The owner requested this milestone after discussing 0.2.45, one-off repairs and existing repositories. The targets below are proposals. Baseline `31a88c748421527cfab973edaedd1bf3bc7d737a` on main, released `dvtm` 0.2.45. Admission under the repository's ownership grace produced receipt `dbf3340340cb197b81c96791e0dc745dfa3d54ab83dec2384453b9f3611a1f04`. The [roadmap](../../../ROADMAP.md) assigns no dependency on command reachability.

| Obligation and source | Observed baseline and reuse decision | First proof |
|---|---|---|
| O1 · [MVP sequence](../../mvp-first-planning/007-close.md#what-shipped) and [plan rules](../../../../skills/components/references/rules.md#rules-about-plans) | Reuse `phase.state` for core evidence and `components.rules` for GND. The optional roadmap check can warn on missing reuse. Milestone selection skips that plan rule. Preserve the independent MVP checks. | C1 |
| O2 · Owner request for existing repos and [adoption](../../gnd-application-adoption/004-close.md#claim) | Adapt `routing.setup` and `sync.copies` for project selection. The [existing application skill](../../../../skills/gnd-existing-applications/SKILL.md) already requires explicit adoption and a baseline. Preserve the [new application guard](../../../../skills/gnd-application/SKILL.md). | C2 |
| O3 · [Standing rules](../../../../skills/milestone/process-phase/references/standing-rules.md#code-fitted-to-its-examples) and [Prove boundary](../../structured-prove-parsing/notes/structured-prove-parsing-plan.md#7-outside-scope) | Reuse `phase.state` and the parser audit pattern. Prove has explicit readers. Milestone `check_sections` still matches multiline Markdown. Inspect `components.reach` for Python call evidence. | C3 |
| O4 · [Challenge limits](../../prove-experiments/009-close.md#boundary) and [review rules](../../../../skills/milestone/process-phase/references/review-convergence.md#plan-rounds-and-approval) | Adapt `review.rounds` and `components.index`. Keep bounded review and independent labels. Incomplete coverage remains visible even if all seeded faults are detected. | C4 |
| O5 · [Adoption example](../../../../tests/fixtures/gnd-existing-applications/library/README.md) and [extension](../../gnd-application-extension/004-close.md#claim) | Reuse the original application, recovery, policy and extension cases. Demonstrate the path from ordinary planning to a verified change. | C5 |
| O6 · [Paired delivery](../../../../CONTRIBUTING.md#every-feature-ships-in-both-plugins) | Reuse `plugins.build`, `plugins.parity` and `plugins.release`. Start with the first decision and extend the same installed checks with each addition. | C1–C5 |

The component review flagged only `cleanup.scan` as older than its code. No selected capability depends on it. Prior closes assign no open question here. Their offline evidence leaves live clients, wider inputs and new revisions unverified.

## 2. Contract proposal and product behavior

Keep workflow, plugin, delivery and GND adoption separate. Show the effective mode and source before the plan gate. Selecting a plugin, updating hooks or finding GND on PATH changes no mode.

| Mode | Proposed behavior |
|---|---|
| Legacy | Existing projects without a selection keep current gates, approvals, records and resumable work. Offer a read-only adoption preview at new planning. Existing MVP obligations still apply. |
| Incremental | Recommended when an existing project opts in. Cover new and materially changed decisions. Freeze the baseline first. Leave unrelated debt alone. |
| Native | Recommended for new projects at setup. Apply the rules to all applicable decisions in newly approved work. Confirm the selection before relying on the pinned runtime. |

For selected work, expose the input, rule, result and location of a refusal. Missing GND, an incomplete required fact set, an unknown mode or a changed selection cannot produce success. Restore the approved inputs or obtain a new ruling. Preserve an in-flight unit's original contract through resume. Reverting a selection applies prospectively and cannot erase obligations.

**No new debt in selected work.** At planning, identify each affected decision and its first consumer. At the spec gate, require the reuse choice, rule owner and any exception. At verification, compare the changed paths with the baseline. Block a new structured-text matcher, duplicated decision or example-specific patch until repaired. An untouched legacy finding cannot block an unrelated addition. Distinguish a reproduced defect from a reviewer's suspicion.

The planner inventories affected behavior, readers and checks. Distinguish facts supplied by the host from decisions owned by GND. Ordinary decoding, I/O and observation stay in the host. A predicate needs a named unsupported capability, input and result contract, unavailable case, owner and regression. An unsupported decision stays unresolved until the owner rules on a bounded alternative. Never infer acceptance from an empty population.

## 3. Dependencies and artifact homes

One core phase, then 2 → 3 → 4 → 5. Each addition consumes the preceding proof and preserves the original example. Scope each change to its first consumer. Keep this plan, future specs, reviews and records in this milestone. Use existing project settings, plan or CONTEXT, evidence and approval locations. Resolve exact fields at the responsible spec gate. Keep private captures outside Git.

dvt-mvp {"version":1,"outcome":"Reject a needless CSV prerequisite and let the existing scanner prove listing before filtering in both workflows and plugins","core":["phase-1"],"requirement":"O1","command":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k gnd_first_core","expected":"Each installation and workflow rejects the unsupported dependency, accepts its removal, holds filtering for partial output and allows it after a.txt and b.csv are listed in order","checkpoint":"First focused run or two hours of phase-1 implementation, whichever comes first"}

dvt-plan-review {"driver":"codex"}

## 4. Phases and completion criteria

### Phase 1 — Prove one prerequisite decision

dvt-obligation {"id":"O1","producer":"phase-1","consumer":"phase-1"}

dvt-obligation {"id":"O6","producer":"phase-1","consumer":"phase-1"}

**C1.** Use the [frozen scanner input](../../mvp-first-planning/notes/phase-1-corpus/README.md) in a disposable existing project. Select the check explicitly. Feed the same GND rule typed facts from each workflow. Read proposed edges and scoped evidence before plan approval. Recheck the approved inputs before an addition starts. Keep the planning verdict separate from permission to execute. A retained dependency requires a linked failed omission check or an applicable approved constraint. Replaying `python scan.py sample` without export yields `a.txt` then `b.csv`. Reject the export edge, accept its removal and retain a genuinely necessary input reader. Verify the existing proof gate still holds filtering when a scanner exits 0 after printing one name. Record elapsed time, output and remaining obligations at the checkpoint. On a miss stop expansion and show the smallest recovery.

### Phase 2 — Make adoption part of ordinary planning

dvt-obligation {"id":"O2","producer":"phase-2","consumer":"phase-2"}

**C2.** Present all three modes, the affected scope and a reversible preview. Carry selection and evidence through approval, amendment and resume. Route an approved first adoption, extension or new application to its existing skill with explicit permission. Preserve scope limits, review stops, estimates and advisory growth. Prove that an upgrade alone leaves a legacy project unchanged.

### Phase 3 — Replace one fragile reader and guard new changes

dvt-obligation {"id":"O3","producer":"phase-3","consumer":"phase-3"}

**C3.** Use dev-tools as the first adopter. Freeze milestone record behavior and replace multiline section matching with a shared structured reader for the supported grammar. Compare historical records and demonstrate a genuine ambiguity refusal. Guard changed structured readers against regex substitutes and duplicate parsing. Keep legitimate flat identifiers working and Prove's stronger restriction intact.

### Phase 4 — Make reviews distinguish repairs from patches

dvt-obligation {"id":"O4","producer":"phase-4","consumer":"phase-4"}

**C4.** Carry the six rules through spec, implementation, review and verification. Require evidence for reused logic and exceptions. Seed a literal-only fix and a second Python decision that bypasses the model. Show a changed input and a changed model exposing them. Record findings in the existing ledger, preserve stop rules and accept a general repair.

### Phase 5 — Adopt one decision in an existing consumer

dvt-obligation {"id":"O5","producer":"phase-5","consumer":"phase-5"}

**C5.** Start from the unmodeled library fixture in §1. Follow ordinary incremental planning, recover renewal behavior and prove equivalence on the frozen cases. Only then implement the reserved-loan change. Retire the duplicate host decision. Preserve overdue priority, summaries, callers and unrelated files. Demonstrate rollback on a disposable copy. Repeat through both plugins and synced delivery.

## 5. Documentation, skills and compatibility

| Owner | Surfaces to update and check |
|---|---|
| Phase 1 | Milestone and roadmap planning, phase facts, component rules, `docs/milestone.html`, `docs/phase.html` and `docs/components.html`. |
| Phase 2 | Setup, sync, adoption guidance, both GND skills and `docs/adopt.html`. Keep existing invocation permissions. |
| Phases 3–4 | Standing rules, implementation references, review briefs, record reader, audit and review examples. Keep aliases consistent. |
| Phase 5 | `docs/gnd-application.html`, worked upgrade and rollback example, offline consumer instructions. |

Each phase owns its changed pages, real captures, index, inventory, independent parity cases and release pins. Change shared sources once. Rebuild both packages through the release tool when skills or agents change. Leave transitional maps empty. Exercise Codex and Claude Code paths with each saved workflow in each isolated installation. Synced consumers must work without a dev-tools checkout.

## 6. Risks and required controls

- A reason written in prose can be invented. Bind omission evidence to the relevant approved input, command and revision. Missing or stale proof must hold the decision. The owner judges whether a constraint is legitimate.
- A passing fixture can conceal a hard-coded answer. Vary identifiers, quoting, fences, nesting and file order. Test a valid neighbor and a single invalid change. Use semantic review for intent and executable checks for observable behavior.
- A changed reader can invalidate history. Keep original bytes and digests. Stop on unexplained differences. Never silently rewrite old approvals or locks.
- A broad migration can consume the MVP budget. Report unaffected debt separately. For 50 existing validators with two affected, only those two enter the adoption assessment.

## 7. Out of scope

Repository-wide conversion, blanket regex bans, new GND language features, mandatory model generation for simple I/O, automatic edits to other projects, live consumer rollout, additional review ceremonies and changes to earlier rulings. No automatic waiver, publication or merge.

## 8. Execution, approval and review protocol

Use the project's `review_tool.py` with Claude Code for one independent plan round against the committed draft's digest. Classify findings before repair. Further rounds require explicit selection, budget and stop condition. Record the owner's plan ruling against the exact bytes and account for any review delta. Only then detail the first spec.

For each phase check admission and hook readiness, harvest obligations, search the component index, verify critical premises and select driver, focused gates and slow cadence at the spec owner gate. Require private token capture, live driver verification and completed-run evidence. Implement only within the ruling. Review the diff independently, review refactoring and retain the numbered record. Keep phase and close attestations distinct. No earlier delegation carries over.

## 9. Verification and affected consumers

Use beast-3 for local tests and CI with an isolated Python 3.11 environment and the [pinned GND with synth](../../../../CONTRIBUTING.md#how-a-change-gets-in). The new test selectors are proposed deliverables. Freeze remaining exact commands at each spec gate. An absent or skipped case earns no credit. Expect the focused test runner to exit 0 only when the specified public outcomes occur.

| Criterion | Verification and expected outcomes |
|---|---|
| C1 | Add `gnd_first_core` cases in `tests/test_tools.py` for both workflows × both packages. Assert the GND rule ID and rejected edge, exit 1 for unsupported or stale proof and exit 0 for the corrected plan and necessary reader. Remove GND or alter the rule to show the check depends on it. Replay the listing and filtering controls. |
| C2 | Extend workflow setup, plugin and sync tests. Compare pre/post inventories for upgrade and declined preview. Exercise all modes, missing runtime, an interrupted unit and conflicting settings. Require zero unauthorized writes. |
| C3 | Extend record and Prove parser tests. Compare all selected baseline records, report the denominator and explain every difference. Hide a heading in a fence, duplicate a visible section and reintroduce a multiline matcher. Require the audit to catch the mutation. |
| C4 | Extend review and rule tests. Refuse an unsupported exception and both seeded patches. Accept the general solution and an evidenced external predicate. Confirm a changed model changes the public decision. |
| C5 | Extend `tests/test_gnd_application_adoption.py` with a `gnd_first_adoption` planning-to-adoption replay. Compare every L1–L5 observation before the policy change. Afterward only current reserved loans newly exit 1 with `denied reserved`. A regression or occupied destination must stop application. Compare restored files to baseline. |

At each phase run applicable [project gates](../../../../.devtools/project.md#gates), including build, strict index, parity against the merge base, installed behavior and affected consumers. Retain commands, exits, revisions, expected and observed results, skips and limits. At close replay the core and integrated selection including the planning-to-adoption replay, review all records independently and sweep every question. Check hosted results separately. The baseline [hosted gates](https://github.com/vasiloglou/dev-tools/actions/runs/49626950688) were cancelled.

dvt-close {"phases":["phase-1","phase-2","phase-3","phase-4","phase-5"],"questions":["Which project selection and rollback boundaries were verified?","Which decisions still require host logic and why?","What historical inputs and consumer layouts remain unverified?"],"requirements":{"core":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k gnd_first_core","adoption":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_gnd_application_adoption.py -k 'installed_adoption or gnd_first_adoption'","parity":"bash devtools/ci_local.sh parity"},"slow":{"command":"uv run --no-project --python 3.11 --with pytest python -m pytest tests -q","trigger":"Once at milestone close on beast-3","reason":"Keep the first result and each addition focused"}}

## 10. Owner decisions and open questions

| Ruling | Proposed decision |
|---|---|
| Plan gate | Accept the six rules, one core phase, two-hour checkpoint and four required additions. Keep planning and execution authorization separate. |
| Phase 1 owner gate | Settle the exact installed check, admissible evidence and refusal diagnostics before implementation. |
| Phase 2 owner gate | Confirm project selection, the legacy default for unselected upgrades and the rules for switching future work. |
| Phases 3–5 owner gates | Approve the supported record grammar, evidence for exceptions and the precise renewal change respectively. |

At close answer the three questions in the close declaration with evidence or an owner-assigned disposition. Preserve any additional open questions raised by the phase records.
