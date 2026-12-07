---
milestone: reliable-phase-checks
station: "phase-4"
skill: process-phase
scope: phase-4
date: 2026-12-06
gates:
  - command: "uv run --offline --no-project --python 3.11 --with pytest python -m pytest -p no:cacheprovider tests/test_commit_checks.py tests/test_search_views.py tests/test_search_rules.py tests/test_plugins.py -q --tb=short"
    exit: 0
  - command: "uv run --offline --no-project --python 3.11 --with pytest python -m pytest -p no:cacheprovider tests/test_tools.py -k 'component or rules or index' -q --tb=short"
    exit: 0
  - command: "python3.12 devtools/build_plugins.py --check"
    exit: 0
  - command: "python3.12 plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
  - command: "python3.12 plugins/dvtm/skills/components/scripts/components_index.py changed --base d5a5972 --strict"
    exit: 0
  - command: "python3.12 skills/commit-checks/scripts/check.py --staged"
    exit: 0
  - command: "python3.12 skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/reliable-phase-checks/notes/phase-4-reach-start.json --summary"
    exit: 0
  - command: "python3.12 skills/commit-checks/scripts/check.py --range origin/main..e90e793ace9c69d7b894560540c68de3d4080ed5"
    exit: 0
  - command: "python3.12 coders_tool.py check --base d5a5972"
    exit: 0
evidence:
  - path: .planning/milestones/reliable-phase-checks/notes/phase-4-spec.md
    sha256: 2f65f12f8d897ea8097463d3537515a4debc9201601e35a8c6718857fa0ef953
  - path: .planning/milestones/reliable-phase-checks/notes/phase-4-owner-ruling.md
    sha256: 49e71453c0e03005c3cda904b22613b66307e79f11475a1f7a4cfc4c09460e90
  - path: .planning/milestones/reliable-phase-checks/notes/phase-4-readiness.json
    sha256: e9a223abb4b44333c4b4a38610b17da02babf2037117daaf7dbf370d12b2db9a
  - path: .planning/milestones/reliable-phase-checks/notes/phase-4-reach-start.json
    sha256: 444a7c66836137609aeb8f8688bb30e9bec58baaeb7bda59e7dcdb7f41a35c9e
  - path: .planning/milestones/reliable-phase-checks/notes/phase-4-amendment.md
    sha256: 349c35fea255b701050821a2be7a943754b8051c6ac5084edfc0f01ec659eb56
  - path: .planning/milestones/reliable-phase-checks/notes/phase-4-reach-report.json
    sha256: e2c057b69539b8eb10346a7203d6045354ae73391c1e4c0c26cd224dbfc0efc2
  - path: .planning/milestones/reliable-phase-checks/notes/reviews/phase-4-r1/BRIEF.md
    sha256: 0af894f706ce67d80c4fbfb1d18fd9960281658bd80325ecff3a76a40debf674
  - path: .planning/milestones/reliable-phase-checks/notes/reviews/phase-4-r1/brief.json
    sha256: ac78fc9594f5768c9e77be60cc00936657bbb49353575e336526b3e6d2b1048c
  - path: .planning/milestones/reliable-phase-checks/notes/reviews/phase-4-r1/diff.patch
    sha256: fcf616e237885d7024639cb4a9f6c9557ca51920d553c8ff761b7fb8294bfcd9
  - path: .planning/milestones/reliable-phase-checks/notes/reviews/phase-4-r1/review.md
    sha256: eb6ad6269373f0da63383256ef23ab35d4cb0e20cbfafc840e6f38ca5628e337
  - path: .planning/milestones/reliable-phase-checks/notes/reviews/phase-4-r1/FINDINGS.md
    sha256: 9c81b1464d7ee85eb25674c1da76dbecadfdc9200a29e80ee079fde4f54114df
  - path: .planning/milestones/reliable-phase-checks/notes/reviews/phase-4-r1/run.json
    sha256: 2539ca53b811373db444694edd21d96be90ef7719805d7584fa5cfac907aed55
  - path: .devtools/reach-evidence.json
    sha256: 1ff33336d8d184e9102e6108abd6c964721cc909a392722442feffa192ef4872
---

# Claim

Phase 4’s P4.1 gates exited 0 at implementation commit `e90e793ace9c69d7b894560540c68de3d4080ed5`. The staged and historical commit checks emit the same prior-component lead for the same changed public callable. The chosen ownership rule distinguishes the permitted direct write from a write by a second component.

## Approved input and implementation

The [phase 4 spec](notes/phase-4-spec.md) and [delegated ruling](notes/phase-4-owner-ruling.md) bind C1–C5. The first corpus exited 1 at `0b08a4b` before implementing the capability and direct-store facts. The gate uses prior Git blobs, public definition shapes and the existing lexical ranking. Its lead provides the counterpart, owning component and matched terms. The example uses a GND rule over modules with direct attribute stores. The [amendment](notes/phase-4-amendment.md) filters boilerplate terms, ranks matching identifier terms first, and includes direct stores from unassigned counted modules. The underlying strict-index, search receipt and project-rule gates preserve their authority. Component reuse decision `9bd180b9b3964751ba9fe48372e30903` records the adaptation. Both plugin distributions were rebuilt at 0.1.58.

## Gate output

    80 passed
    54 passed, 222 deselected
    enforced cumulative: 23 obligations, 0 missing
    enforced local: 3 obligations, 0 missing
    component index exited 0
    search rules: no new findings
    component search exited 0
    check: 2 commit(s) checked, 0 refused

The feature fixture compares the same patch staged and committed while a working edit disagrees with the staged bytes. The ranked match is a different function in the same component, even with a verbose competing docstring. An unrelated method edit has no lead. Against the same installed GND, a direct allocation-counter write from the indexed owner exits 0 and the second component’s write exits 1 with its module as the binding. An existing unassigned writer also exits 1. The corpus uses the existing GND report’s rows and variable-binding keys.

## Independent review

One reviewer is one reviewer. [Review findings and dispositions](notes/reviews/phase-4-r1/FINDINGS.md). Claude Opus requested changes. The recorded fixes have focused tests and the gate results above. The original opinion applies to its pinned inputs and the run record retains its digest.

## Boundary

The capability score is advisory. The demonstration rule matches the reserved attribute spelling on direct AST store operations. Runtime receiver identity, reflective writes and computed names are outside that rule.

## Open questions

- No new requirement blocks Phase 5.

## Refuted premises

- Having a public name in common is insufficient to identify the best prior capability. The positive fixture uses distinct names and common capability terms, and the comparison excludes the changed definition’s own identity.

## Refactoring review

Reused public symbol traversal, existing search scoring, the index’s immutable base and the GND module vocabulary. Kept capability output out of mandatory search verdicts.
