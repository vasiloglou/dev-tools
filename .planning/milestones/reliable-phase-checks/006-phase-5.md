---
milestone: reliable-phase-checks
station: "phase-5"
skill: process-phase
scope: phase-5
date: 2026-12-06
gates:
  - command: "uv run --offline --no-project --python 3.11 --with pytest python -m pytest -p no:cacheprovider tests/test_reachability.py tests/test_search_views.py -q --tb=short"
    exit: 0
  - command: "uv run --offline --no-project --python 3.11 --with pytest python -m pytest -p no:cacheprovider tests/test_reach_upgrade.py tests/test_reach_gate.py tests/test_plugins.py -q --tb=short"
    exit: 0
  - command: "python3.12 devtools/build_plugins.py --check"
    exit: 0
  - command: "python3.12 plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
  - command: "python3.12 plugins/dvtm/skills/components/scripts/components_index.py changed --base 7107377 --strict"
    exit: 0
  - command: "python3.12 skills/commit-checks/scripts/check.py --staged"
    exit: 0
  - command: "python3.12 skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/reliable-phase-checks/notes/phase-5-reach-start.json --summary"
    exit: 0
  - command: "python3.12 skills/commit-checks/scripts/check.py --range origin/main..2f6dabeeff660ee511cd82ba38d79983146c6e45"
    exit: 0
  - command: "python3.12 coders_tool.py check --base 7107377"
    exit: 0
evidence:
  - path: .planning/milestones/reliable-phase-checks/notes/phase-5-spec.md
    sha256: a4fd337386056e93d961eadfaae5503917be1e548cca8f44fad251785c122af5
  - path: .planning/milestones/reliable-phase-checks/notes/phase-5-owner-ruling.md
    sha256: 4dd2e073677c3428dbb5ad2c72c7b29365865d2d472c38d65a28debf703fc01e
  - path: .planning/milestones/reliable-phase-checks/notes/phase-5-readiness.json
    sha256: e9a223abb4b44333c4b4a38610b17da02babf2037117daaf7dbf370d12b2db9a
  - path: .planning/milestones/reliable-phase-checks/notes/phase-5-reach-start.json
    sha256: 06dcedd2e88695ce279970b1115b0fefa38e1f16e7c1aa801f3cff87875c1054
  - path: .planning/milestones/reliable-phase-checks/notes/phase-5-amendment.md
    sha256: 02f7d4ee1d0986a32bdb0ea65572954ef4c64860385f4c3367cbd52bff123eee
  - path: .planning/milestones/reliable-phase-checks/notes/phase-5-reach-report.json
    sha256: b9d2502cfd5cdb4d3a8d7c8ec0fb6c551f820fd3ecf5b40b4b95d6fd0b1dd325
  - path: .planning/milestones/reliable-phase-checks/notes/reviews/phase-5-r1/BRIEF.md
    sha256: f338e2488be75acbde9d8b49f3bddc04692af7d71c6938246b9e1aae5b5028e7
  - path: .planning/milestones/reliable-phase-checks/notes/reviews/phase-5-r1/brief.json
    sha256: 2b6108d942b7f796187ba38ada24e46fb0f0485d7170bdc3f5b8cc6f9964ac97
  - path: .planning/milestones/reliable-phase-checks/notes/reviews/phase-5-r1/diff.patch
    sha256: 0bfc19b8019bdb4f02c1814e23ed13483877ff0be21b8beb59e314f24a196481
  - path: .planning/milestones/reliable-phase-checks/notes/reviews/phase-5-r1/review.md
    sha256: 7646447cdaf7dc41dd763da8e1733ec36ab6475a93c975fe3ae2e9665018560a
  - path: .planning/milestones/reliable-phase-checks/notes/reviews/phase-5-r1/FINDINGS.md
    sha256: 9d85f254f7f0ee284bb8a4d51c3d56a72b6e3add856a3341353c856de998e646
  - path: .planning/milestones/reliable-phase-checks/notes/reviews/phase-5-r1/run.json
    sha256: 9609827d02dfb88e758e37d03940b95256a8227af3b93223d81e58fb87dec81e
  - path: .devtools/reach-evidence.json
    sha256: c276a99de29c7e4db3c114166356689b96042136a87e022d6a9af57ce6115741
---

# Claim

Phase 5’s P5.1 gates exited 0 at implementation commit `2f6dabeeff660ee511cd82ba38d79983146c6e45`. A selected committed root produces grouped dispatch gaps and reviewable context suggestions. The two supplied contexts change the same reverse queries from no result to a conditional handler relationship.

## Approved input and implementation

The [Phase 5 spec](notes/phase-5-spec.md) and [delegated ruling](notes/phase-5-owner-ruling.md) pin cases D1–D5. The first corpus at `077f14a` exited 1 with four missing-feature cases. The analyzer uses the existing root-local GND registry relation and extends version 1 declarations with structurally recognized module initialization spans. The inspector uses the existing immutable snapshot, selected root and worker. The [amendment](notes/phase-5-amendment.md) rejects registry and factory escapes in the suggested and applied context. Both plugin distributions were rebuilt at 0.1.59.

## Gate output

    100 passed
    65 passed
    enforced cumulative: 25 obligations, 0 missing
    enforced local: 2 obligations, 0 missing
    component index exited 0
    search rules: no new findings
    component search exited 0
    check: 2 commit(s) checked, 0 refused

The stage-table example reports four distinct gaps before and after context. The decorator registry reports six. Both report `conditionally-retained` with context for the documented handler and keep the dynamic `getattr` case visible. Counts reconcile to unique root, owner, site and reason tuples. A committed-root fixture verifies that an invalid working copy is outside the query. A changed declaration, conflicting registration and table or factory escapes have controls. A separate same-span worker run reported two distinct external-call reasons at one site, and the external-call group counted both.

## Independent review

One reviewer is one reviewer. [Review findings and dispositions](notes/reviews/phase-5-r1/FINDINGS.md). Claude Opus requested changes on the pinned source and examples. The driver reproduced the alias and factory cases, repaired them, and reran the selected gates. The run record preserves the original review digest.

## Boundary

Suggestions identify supported source forms and exact spans. The report retains uncertainty about runtime dispatch and leaves other dynamic calls visible. It preserves the configuration and evidence behavior of earlier phases.

## Open questions

- The milestone close sweep carries the historical no-receipt wave recovery issue for the plugin maintainer.

## Refuted premises

- A valid module-scope registration requires a module initialization anchor rather than a callable-body span. The bounded examples verified this path through the existing relation.

## Refactoring review

Reused the AST index, source spans, committed Snapshot, root selector and the existing GND condition. Kept suggestion collection opt-in.
