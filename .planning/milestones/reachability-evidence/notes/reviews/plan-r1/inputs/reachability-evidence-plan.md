# Reachability evidence for growth and deletion

Draft, 2026-12-05. Plan review has not run. The selected instrument is the released review helper with Claude, subject plan. External review authorization and the owner plan gate are pending. Default auto=false.

A maintainer reviewing a growing function or a deletion should be able to see which entry points can reach it, which paths are uncertain, and what evidence supports the change. Completion requires the same missing or stale evidence to fail phase completion and PR verification; supplying adequate evidence must allow both to succeed even when reachability is inconclusive.

## 0. Binding design rules

Require evidence of investigation and a maintainer-readable disposition. Dead-code findings remain advisory. Keep project-specific roots and thresholds in project configuration. Preserve the seven project standing rules in .devtools/project.md. Use the released Python/GND analyzer as the investigation tool.

## 1. Scope, sources and authority

| Obligation and source | Phase and acceptance gate |
|---|---|
| Owner request, 2026-12-05: configurable 30-line growth threshold, deletion checks at base | 1: classify real Git changes; 2: verify the selected revision |
| Owner request: phase and PR gates require evidence | 3: run both normal entry points with missing, stale and valid evidence |
| Owner discussion: branch removals, relevant new dependencies and behavioral evidence | 1: identify declared removal; 2: inspect dependency and fallback; 3: exercise phase and standalone PR |
| python-reachability/006-close.md, D4 and residuals | 2: keep uncertainty visible and advisory; 3: replay published witnesses |
| CONTRIBUTING.md and .devtools/project.md, gates and release rules | Every phase: focused tests, index, product documentation and generated copies where affected; full CI at milestone close |

Baseline is plugins-v0.1.41, c4776d7. The existing PR runner judges each parent-to-commit change. The phase skill requires a refactoring review. Neither currently requires a reach report for these changes.

## 2. Proposed contract

Use a positive integer threshold, default 30 inclusive. Count added nonblank, noncomment Python source lines in the same existing function from the phase base to head or PR merge base to head, regardless of the number of commits. A removed line does not cancel an added line. Count methods and async functions. Deleting any existing definition or Python source module triggers at any size. Intentional removal inside a surviving definition is declared in the spec or standalone PR evidence and anchored in the base diff; a diff cannot establish intent by itself.

For growth, query the head for the changed definition and examine a relevant newly introduced call or dependency when present. Identify the test or observation that exercises the new behavior. For deletion, run the analysis against the base checkout, using base roots and the old identifier. Record which reachable callers migrate, remain, or retire. For partial deletion query the enclosing definition and affected dependency where supported, and cite branch-specific behavioral evidence.

Use configured roots or roots agreed in the phase spec; standalone PRs use the same project defaults. Record scope changes explicitly. Missing roots, an unsupported symbol, a gap or incomplete inference requires an explanation and a concrete fallback tied to the changed behavior (focused test, trace, or source-site inspection). A missing tool or corrupt input must be distinguishable from a legitimate analysis limitation. A candidate label alone never discharges an obligation or prevents deletion.

## 3. Dependencies and artifact homes

Reuse components.index and components.reach for source inventory, public CLI reports and witnesses. Reuse commits.check for immutable Git views and PR integration. Inspect phase.state and phase.codex_gate before adding any new checker. Python supplies Git diff and AST data, invokes the released analyzer, and validates evidence. GND supplies inference over the extracted program facts. Phase 2 owns one versioned evidence format shared by both gates.

Proposed evidence lives under the project's planning or configured evidence directory, with a standalone PR path independent of a milestone. Bind evidence to the base commit, affected source/configuration digests, analyzer version, roots, targets and analysis results. Exclude evidence files from the source digest so recording a result does not invalidate itself. A gate must independently determine the expected targets and validate evidence against the actual checkout; a self-reported success or a hand-edited witness is insufficient.

## 4. Phases and deliverables

1. **Classify obligations from a revision pair.** Produce deterministic growth and deletion subjects and their required analysis side. First draft in [phase-1-spec.md](phase-1-spec.md).
2. **Collect and verify evidence.** Exercise the shipped analyzer on isolated base/head source, record commands, results, reasons and fallbacks, and detect stale, missing and mismatched evidence. Keep tests for reached, unproved and unsupported subjects.
3. **Enforce in phase and PR workflows.** Share the verifier, integrate it at phase completion and on the complete PR range, enable it for dev-tools, and test installation in an independent project. Preserve existing per-commit checks. Ship documentation and generated artifacts with the relevant changes.

## 5. Documentation and compatibility

Phase 1 owns the counting contract; phase 2 owns evidence examples and the distinction between a witness and behavioral coverage. Phase 3 owns the phase skills, PR workflow/templates, adoption instructions, site pages and release rebuild. Proposal: explicit project enablement with default threshold 30 when enabled; enable in dev-tools. Existing consumers can adopt without retroactively backfilling old changes.

## 6. Risks and controls

Test split commits, renames, moved code, mixed scopes, whitespace/comments and stale evidence. A PR that relaxes its own threshold or shrinks its roots must not silently exempt itself: verify under base policy and surface policy changes for review. Analyze target source without importing it. Run any behavioral fallback under the project's existing test policy. Use immutable source inputs and a trusted verifier when checking a PR that changes the verifier itself.

## 7. Out of scope

Automatic deletion, universal dead-code proofs, a new language frontend, a second call graph, retrospective policing of existing code, and reopening the precision pilot or its deferred hardening.

## 8. Approval and review

One independent plan review using the released helper, followed by the owner plan gate. Each implementation phase needs its own approved spec, focused verification, independent diff review, refactoring review and numbered record. Close requires a close review, question sweep, owner ruling and close record. Publication is a separate owner decision.

## 9. Verification story

Phase 1: test 29/30/31, override and invalid settings, mixed additions/removals, split commits, base-only definitions and partial deletions. Phase 2: a target that exists only at base, new dependency reachable on head, stale digest, narrowed roots, missing evidence, an unsupported method with verified fallback, and a reachable deletion with a caller disposition. Phase 3: black-box phase and PR gates must agree on the same fixture; missing and stale evidence exit nonzero, complete and correctly scoped evidence exits 0. Include an ordinary small edit, an evidence-only follow-up commit, and adoption outside dev-tools. Report trigger counts and wall time on representative PRs. Replay the five public pilot witnesses; at close run the project CI matrix.

## 10. Owner decisions

The requested default, base-revision deletion checks, both gates, and advisory dead-code policy are binding requirements. Proposed for the plan gate: rollout through project enablement; conservative deletion handling for ambiguous moves; declared partial removals; and independently verified fallbacks for tool limitations. No implementation phase has been approved.
