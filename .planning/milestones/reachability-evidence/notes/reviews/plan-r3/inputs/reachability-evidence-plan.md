# Reachability evidence for growth and deletion

Third draft, 2026-12-05. The owner adopted the four first-round rulings and the three second-round refinements below. Claude requested changes on both earlier drafts. The [round-two ledger](reviews/plan-r2/FINDINGS.md) and [reviewed inputs](reviews/plan-r2/inputs/reachability-evidence-plan.md) preserve their provenance. This revision is submitted for round three. The owner plan gate remains open. Default auto=false.

A maintainer reviewing a growing function or a deletion should be able to see which entry points can reach it, which paths are uncertain, and what evidence supports the change. Completion requires the same missing or stale evidence to fail phase completion and PR verification; supplying adequate evidence must allow both to succeed even when reachability is inconclusive.

## 0. Binding design rules

Require evidence of investigation and a maintainer-readable disposition. Dead-code findings remain advisory. Keep project-specific roots and thresholds in project configuration. Preserve the seven project standing rules in .devtools/project.md. Use the released Python/GND analyzer as the investigation tool.

## 1. Scope, sources and authority

| Obligation and source | Phase and acceptance gate |
|---|---|
| Owner request, 2026-12-05: configurable 30-line growth threshold, deletion checks at base | 1: classify real Git changes; 2: verify the selected revision |
| Owner request: phase and PR gates require evidence | 3: run both normal entry points with missing, stale and valid evidence |
| Owner discussion: branch removals, relevant new dependencies and behavioral evidence | 1: detect automatic and declared removals; 2: inspect dependency and fallback; 3: exercise phase and standalone PR |
| python-reachability/006-close.md, D4 and residuals | 2: keep uncertainty visible and advisory; 3: replay published witnesses |
| CONTRIBUTING.md and .devtools/project.md, gates and release rules | Every phase: focused tests, index, product documentation and generated copies where affected; full CI at milestone close |

Baseline is plugins-v0.1.41, c4776d7. The existing PR runner judges each parent-to-commit change. The phase skill requires a refactoring review. Neither currently requires a reach report for these changes.

## 2. Gate contract (owner rulings, 2026-12-05)

**R1 — comparison and evidence reuse.** At milestone start record the target branch, its commit and the branch point. Both gates compute the cumulative comparison from the unique Git merge base of the target and proposed head to that head. A phase uses the current target ref (or its explicitly pinned CI equivalent) and phase head; a standalone PR uses the same rule. Record the resolved SHAs. A changed merge base requires recomputation. Refuse an unavailable or ambiguous merge base. Use the cumulative base's configured policy and logical root set throughout, including on phase-local queries; resolve those logical roots on each revision using the transition rule in R3. A phase may add diagnostic roots, but cannot substitute them for the mandatory set. PR verification must work without a milestone.

At phase close also compare the recorded phase-start revision to its head for deletion subjects, querying the phase-start tree even for code introduced since the cumulative base. Keep these local receipts with the phase record. The PR independently judges cumulative obligations; local-only removals are part of phase history. At identical endpoints the gates must agree on cumulative obligations. A local-only deletion can independently fail the phase gate. Re-evaluate at every gate; a changed Python file inside the analyzed snapshot invalidates its receipt even when the visible witness is unchanged. Reuse a receipt across gates or an evidence-only commit only when the subject, analyzed source snapshot, configured roots, policy, analyzer/model, and behavior evidence inputs still match. Keep the actual comparison revisions as provenance. Recompute the trigger and its diff anchors against each new pair. A matching name or identical function body alone cannot validate a dependency path.

**R2 — source scope.** Select tracked regular Python source through repo-relative include directories and exclusion globs in the cumulative base policy. Exclusions win. Match old paths for removals and new paths for additions; moving an in-scope definition outside scope triggers base investigation. For dev-tools start with canonical devtools/ and skills/; exclude generated plugins/, planning/evidence fixtures and other nonselected directories. Keep generated-copy consistency in the build gate. Source coverage and query entry points are separately configured; dependencies needed for a witness remain in the analysis snapshot. Invalid policy fails visibly. Apply scope changes prospectively after merge.

**R3 — analysis and fallback.** For growth at or above the positive integer threshold (default 30 inclusive), query the head and investigate a relevant newly introduced dependency where present. For deletion query the old identity and caller sites at the actual comparison base. Record how reachable callers migrate or which behavior retires. Missing paths never establish safe deletion.

**Readiness and root changes (second-round ruling 2).** First run a separate trusted known-positive engine/model control, independent of project roots. Validate the policy and resolve every logical root on the cumulative base. A root missing there, an unreadable revision, a failed control, or an unexpected tool failure is an infrastructure/configuration error. Record an evidence refusal. A project root present at base but missing on head is a transition to investigate. Always run its required base-side investigation. Follow a unique, exact-content file rename with the same entry identity (or a demonstrably equivalent translated script/module identifier). Otherwise require an explicit replacement or retirement row anchored in the base and head diffs. For replacement, run the head investigation from the replacement and replay a behavior check exercising the migrated entry. For retirement, prove the old public entry disappears using a head-side behavioral test/trace with a working positive control and an expected specific retirement outcome. A Git deletion or an arbitrary failing command alone is insufficient. Preserve every unaffected mandatory root. If every root retires, discharge each retirement separately and investigate any remaining head-side growth via a replayed subject-specific behavioral fallback. Never count an empty root set as success. Resolve transitions at phase-local snapshots as well, using the logical base-policy identities and source evidence on the relevant sides.

**Per required root, subject, relationship and revision (second-round rulings 1 and 3).**

| Verified observation | What discharges the evidence obligation |
|---|---|
| A supported positive witness | Replay the exact target's finite certificate, validate its source bindings, and record a disposition about that relationship. Other unanswered required relationships retain separate obligations. Growth still requires evidence of the changed behavior. |
| Complete query, no witness (no modeled path, general gaps, or target-linked gap) | Record the outcome and a source-bound disposition; replay a focused test or trace exercising the relevant behavior. A diagnostic explanation or zero exit status alone is insufficient. |
| Unsupported symbol or recognized bounded incomplete inference after successful readiness | Query the closest supported enclosing target on the required side, retain its result and precise limitation, then require the same behavioral replay. If the enclosing query is also bounded, retain that diagnostic and use the behavioral replay. A witness for the enclosing target is evidence only for that target. |
| Infrastructure/configuration failure or unknown failure | Fail with the failing input, command and remediation. A fallback cannot clear it. |

For deletion, tie the base investigation to the old subject and callers. A behavioral replay may compare base behavior with a migrated or retired head behavior; record the expected observation separately for each side. Bind the command, inputs, source revisions, observed outcome and subject to the receipt. The trusted verifier re-executes it under project test policy. v1 has no owner-ruling-only or source-inspection-only discharge. Owners still decide whether the change proceeds. Candidate labels are advisory in every route.

**R4 — automatic and declared removal.** For each surviving function, flag any removed control-flow arm at any size or an aggregate of removed code lines at or above the configured growth threshold. Both trigger even without a declaration. Require a base-side investigation and disposition; record a replacement when the deletion was a rewrite. Any removed definition or source module triggers regardless of size. Declared smaller behavioral removals also trigger. The phase-1 spec sets the classifier boundary and tests. The gate judges evidence for the change. The owner decides whether to keep or delete code.

## 3. Dependencies and artifact homes

Reuse components.index and components.reach for source inventory, public CLI reports and witnesses. Reuse commits.check for immutable Git views and PR integration. Inspect phase.state and phase.codex_gate before adding any new checker. Python supplies Git diff and AST data, invokes the released analyzer, and validates evidence. GND supplies inference over the extracted program facts. Phase 2 owns one versioned evidence format shared by both gates.

**GND responsibilities (phases 1–3).** Keep one Python producer for immutable Git, AST/token observations, identity, physical counts, hashes and actual test/trace execution. Use the pinned GND model for recursive call reachability and conditional retention. For positive relationships use complete targeted extensions and finite witnesses; persist or deterministically reconstruct the exact model, population, target tuple and certificate for independent kernel replay. The released CLI currently projects certificates to source sites and discards the temporary population. Phase 2 must add a bounded evidence-export interface or an equivalent trusted reconstruction path. Compare certificate roots to requested targets, bind source spans separately and verify population provenance from the trusted extractor. A valid proof over author-supplied facts cannot certify the checkout.

Use a second small GND policy model for the evidence gate, shared by phase and PR. Phase 1 supplies normalized observations and classifications; phase 2 joins required rows with independently verified witness/replay, behavioral observation, root-transition and disposition facts. Key rows by obligation, logical root, relationship and side, including policy/snapshot identity so evidence cannot cross scopes. Derive satisfied rows for the allowed routes in R3. Check complete required and satisfied extensions against the independently enumerated input subjects and roots. Missing rows, truncated or failed inference, or absent expected relations cannot produce a green gate. Require a finite witness and kernel replay for derived satisfactions in acceptance tests and gate evidence; verify exact ID/tuple correspondence. Store evidence-replay failures distinctly from an unproved program path. Do not feed candidate labels into satisfaction rules. Keep a single executable policy decision table in GND; Python validates external observations, checks envelope completeness and maps results to exit codes.

Use bounded, row-targeted GND why-not explanations for missing derivations where supported. A refused or limited explanation is diagnostic only; fall back to the recorded query/gap classification. Exercise recursive closure, compound joins, branch alternatives, certificate tampering and scope mismatches. Benchmark before adopting optional evaluation-session reuse or alternate backends. Retain the existing published paths and avoid expanding the extractor's precision under D4. In a scratch probe at the pinned revision, a two-edge chain yielded three reachable rows and one reachable gap; witness generation and independent replay exited 0, removing a premise caused replay to exit 3, and why-not described the absent target as blocked. Those probes establish engine capability, not a completed policy model.

Proposed evidence lives under the project's planning or configured evidence directory, with a standalone PR path independent of a milestone. Apply the reuse key in §2 R1 and preserve comparison SHAs and source anchors in every receipt. Exclude evidence files from the source digest so recording a result does not invalidate itself. A gate must independently determine the expected targets and validate evidence against the actual checkout; a self-reported success or a hand-edited witness is insufficient.

## 4. Phases and deliverables

1. **Classify obligations from a revision pair.** Produce deterministic growth and deletion subjects and their required analysis side. First draft in [phase-1-spec.md](phase-1-spec.md).
2. **Collect and verify evidence.** Exercise the shipped analyzer on isolated base/head source, record commands, results, reasons and fallbacks, and detect stale, missing and mismatched evidence. Keep tests for reached, unproved and unsupported subjects.
3. **Enforce in phase and PR workflows.** Share the verifier, integrate it at phase completion and on the complete PR range, enable it for dev-tools, and test installation in an independent project. Preserve existing per-commit checks. Ship documentation and generated artifacts with the relevant changes.

## 5. Documentation and compatibility

Phase 1 owns the counting contract; phase 2 owns evidence examples and the distinction between a witness and behavioral coverage. Phase 3 owns the phase skills, PR workflow/templates, adoption instructions, site pages and release rebuild. Proposal: explicit project enablement with default threshold 30 when enabled; enable in dev-tools. On first enablement the base policy is disabled: run the new policy prospectively on the enabling PR as a recorded adoption trial, with positive and negative controls. Mandatory enforcement begins for comparisons based on the merged policy. No historical backfill.

## 6. Risks and controls

Test split commits, renames, moved code, mixed scopes, whitespace/comments and stale evidence. A PR that relaxes its own threshold or shrinks its roots must not silently exempt itself: verify under base policy and surface policy changes for review. Analyze target source without importing it. Run any behavioral fallback under the project's existing test policy. Use immutable source inputs and a trusted verifier when checking a PR that changes the verifier itself.

## 7. Out of scope

Automatic deletion, universal dead-code proofs, a new language frontend, a second call graph, retrospective policing of existing code, and reopening the precision pilot or its deferred hardening.

## 8. Approval and review

One independent plan review using the released helper, followed by the owner plan gate. Each implementation phase needs its own approved spec, focused verification, independent diff review, refactoring review and numbered record. Close requires a close review, question sweep, owner ruling and close record. Publication is a separate owner decision.

## 9. Verification story

Phase 1: test 29/30/31, override and invalid settings, mixed additions/removals, split commits, base-only definitions and partial deletions. Phase 2: a target that exists only at base, new dependency reachable on head, stale digest, narrowed roots, missing evidence, an unsupported method with verified fallback, and a reachable deletion with a caller disposition. Phase 3: black-box phase and PR gates must agree on the same fixture; missing and stale evidence exit nonzero, complete and correctly scoped evidence exits 0. Include an ordinary small edit, an evidence-only follow-up commit, and adoption outside dev-tools. Report trigger counts and wall time on representative PRs. Replay the five public pilot witnesses; at close run the project CI matrix.

Additional integration controls: two consecutive phases add 15 code lines each to the same existing function; the second phase and cumulative PR require evidence. Introduce a function in phase 1 and delete it in phase 2; phase 2 must replay deletion evidence on its local base. Exercise a moved merge base, an evidence-only commit, an undeclared one-line arm removal, canonical code copied into both plugin trees, an attempted root/threshold relaxation, a missing engine for an unsupported method, a forged owner ruling, a missing/renamed/replaced/retired root, a complete but unproved row with general gaps, and behavioral evidence replayed against the wrong revision. Add a positive and negative certificate replay control and a multi-root case where only one relationship is supported. Each refusal must identify the subject and remedy.

## 10. Owner decisions

Adopted on 2026-12-05: R1–R4 in §2 plus second-round rulings 1–3 on behavioral fallback, root transitions and unproved relationships. The default threshold, both gates, base deletion checks and advisory dead-code policy remain binding. The plan as a whole still awaits the owner plan gate. The proposed rollout, classifier conventions in the first spec, and later phase-specific interfaces remain subject to their respective gates.
