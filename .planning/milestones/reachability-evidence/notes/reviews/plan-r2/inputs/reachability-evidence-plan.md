# Reachability evidence for growth and deletion

Revised draft, 2026-12-05. The owner adopted round one's four recommended rulings. Claude requested changes on the earlier [plan and spec](reviews/plan-r1/inputs/reachability-evidence-plan.md); see the [verified ledger](reviews/plan-r1/FINDINGS.md). This revision is submitted for round two. The round record identifies the exact reviewed bytes; plan approval and phase approval are separate. Default auto=false.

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

**R1 — comparison and evidence reuse.** At milestone start record the target branch, its commit and the branch point. Both gates compute the cumulative comparison from the unique Git merge base of the target and proposed head to that head. A phase uses the current target ref (or its explicitly pinned CI equivalent) and phase head; a standalone PR uses the same rule. Record the resolved SHAs. A changed merge base requires recomputation. Refuse an unavailable or ambiguous merge base. Use the cumulative base's configured entry points and policy throughout, including on phase-local queries. A phase may add diagnostic roots, but cannot substitute them for the mandatory set. PR verification must work without a milestone.

At phase close also compare the recorded phase-start revision to its head for deletion subjects, querying the phase-start tree even for code introduced since the cumulative base. Keep these local receipts with the phase record. The PR independently judges cumulative obligations; local-only removals are part of phase history. At identical cumulative endpoints the two gates must agree. Reuse a receipt across gates or an evidence-only commit only when the subject, analyzed source snapshot, configured roots, policy, analyzer/model, and behavior evidence inputs still match. Keep the actual comparison revisions as provenance. Recompute the trigger and its diff anchors against each new pair. A matching name or identical function body alone cannot validate a dependency path.

**R2 — source scope.** Select tracked regular Python source through repo-relative include directories and exclusion globs in the cumulative base policy. Exclusions win. Match old paths for removals and new paths for additions; moving an in-scope definition outside scope triggers base investigation. For dev-tools start with canonical devtools/ and skills/; exclude generated plugins/, planning/evidence fixtures and other nonselected directories. Keep generated-copy consistency in the build gate. Source coverage and query entry points are separately configured; dependencies needed for a witness remain in the analysis snapshot. Invalid policy fails visibly. Apply scope changes prospectively after merge.

**R3 — analysis and fallback.** For growth at or above the positive integer threshold (default 30 inclusive), query the head and investigate a relevant newly introduced dependency where present. For deletion query the old identity and caller sites at the actual comparison base. Record how reachable callers migrate or which behavior retires. Missing paths never establish safe deletion.

First check that Git inputs, configured roots, analyzer, GND interpreter and model can execute a known supported control. An infrastructure failure is a gate error even if a subject also happens to be unsupported. Identify support using the tool's indexed target inventory or a validated adapter for the pinned version. Treat unexpected failures as errors; exit 2 alone never grants a fallback. For an unsupported subject, run the nearest supported enclosing function or module/file query on the required side, cite the exact old/new subject span and the limitation, and attach reproducible behavioral evidence or a verifiable owner ruling. A broader witness describes its enclosing target only. Apply the same disposition rule when gaps or incomplete inference prevent answering the question. Phase 2 must exercise positive and negative controls for each route. A test/trace must be reproducible with a pinned command, inputs and expected observation under project execution policy. A simple source inspection needs an owner ruling tied to the subject, snapshot and cited sites through an owner-controlled approval channel. An author-supplied approval string cannot pass. Owner judgment can settle a bounded analysis limitation; it cannot waive missing infrastructure.

**R4 — automatic and declared removal.** For each surviving function, flag any removed control-flow arm at any size or an aggregate of removed code lines at or above the configured growth threshold. Both trigger even without a declaration. Require a base-side investigation and disposition; record a replacement when the deletion was a rewrite. Any removed definition or source module triggers regardless of size. Declared smaller behavioral removals also trigger. The phase-1 spec sets the classifier boundary and tests. The gate judges evidence for the change. The owner decides whether to keep or delete code.

## 3. Dependencies and artifact homes

Reuse components.index and components.reach for source inventory, public CLI reports and witnesses. Reuse commits.check for immutable Git views and PR integration. Inspect phase.state and phase.codex_gate before adding any new checker. Python supplies Git diff and AST data, invokes the released analyzer, and validates evidence. GND supplies inference over the extracted program facts. Phase 2 owns one versioned evidence format shared by both gates.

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

Additional integration controls: two consecutive phases add 15 code lines each to the same existing function; the second phase and cumulative PR require evidence. Introduce a function in phase 1 and delete it in phase 2; phase 2 must replay deletion evidence on its local base. Exercise a moved merge base, an evidence-only commit, an undeclared one-line arm removal, canonical code copied into both plugin trees, an attempted root/threshold relaxation, a missing engine for an unsupported method, and a forged owner ruling. Each refusal must identify the subject and remedy.

## 10. Owner decisions

Adopted on 2026-12-05: R1–R4 in §2. The default threshold, both gates, base deletion checks and advisory dead-code policy remain binding. The plan as a whole still awaits the owner plan gate. The proposed rollout, classifier conventions in the first spec, and later phase-specific interfaces remain subject to their respective gates.
