---
milestone: desktop-usage-capture
station: index-repair
skill: process-milestone-phase
scope: index-repair
date: 2026-12-16
gates:
  - command: "uv run --no-project --python 3.14 --with pytest python -m pytest tests/test_own_index.py::test_the_index_shows_which_script_runs_which -q --tb=short -rfs -p no:cacheprovider"
    exit: 0
    output: "1 passed in 5.03s"
  - command: "uv run --no-project --python 3.14 --with pytest python -m pytest tests/test_own_index.py::test_the_index_shows_which_script_runs_which -vv -q --tb=short -rfs -p no:cacheprovider"
    exit: 1
    output: "1 failed in 4.87s"
  - command: "uv run --no-project --python 3.14 --with pytest python -m pytest tests/test_own_index.py -q --tb=short -rfs -p no:cacheprovider"
    exit: 0
    output: "10 passed in 29.27s"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check && python3 devtools/build_plugins.py --check --parity-base origin/main && python3 plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: ""
  - command: "reach_gate.py phase --target origin/main --state .planning/milestones/desktop-usage-capture/notes/index-repair-REACH-START.json --summary"
    exit: 0
    output: "enforced cumulative: 0 obligations, 0 missing\nenforced local: 0 obligations, 0 missing"
  - command: "plugins/dvtm/skills/components/scripts/components_index.py changed --base 158b5ae6 --strict"
    exit: 0
    output: "search rules: no new findings\nchanged against 158b5ae6 (158b5ae): 7 file(s) differ; 0 to fix, 0 warning(s), 0 to reread"
  - command: "review_tool.py run .planning/milestones/desktop-usage-capture/notes/reviews/index-repair-r1 --reviewer agy --wait"
    exit: 0
    output: ""
slow_cadence:
  command: devtools/ci_local.sh
  trigger: milestone close on beast-3
  reason: one full matrix at close
evidence:
  - path: .planning/milestones/desktop-usage-capture/002-phase-1.md
    sha256: 3425182679d77c2417555bcdc3f6e0b8ac98bfa49338009d7110dd9e90ad52e2
  - path: .planning/milestones/desktop-usage-capture/005-repair.md
    sha256: f1df69d7a9764aa0ba856a30eb2836f8cd105364f1317b9db46da3559447e2ea
  - path: .planning/milestones/desktop-usage-capture/notes/desktop-usage-capture-plan.md
    sha256: 941546569572ac8ee6031695579b45843a94e78b5b58f8dc3411c0267fcfb932
  - path: .planning/milestones/desktop-usage-capture/notes/index-repair-REACH-START.json
    sha256: 0a1d06cb57d549dafc876d9cc95a26e057eb2badb5057617d6ef665d3f957fc1
  - path: .planning/milestones/desktop-usage-capture/notes/index-repair-gate.md
    sha256: 07b6ef781356dc34f372a2720394e6af587090e97ed4dd20e11b64ae64353f87
  - path: .planning/milestones/desktop-usage-capture/notes/index-repair-readiness.json
    sha256: d9578b733e93050a8e319e66780492602649cb36a9bf438a85f792462b8e14a6
  - path: .planning/milestones/desktop-usage-capture/notes/reviews/index-repair-r1/BRIEF.md
    sha256: 7324945326d9fc043f8f75793e9482575ae70291d1e13f62ae2bedf96c22269a
  - path: .planning/milestones/desktop-usage-capture/notes/reviews/index-repair-r1/FINDINGS.md
    sha256: 846e4de3d0c7dd7090d386024c90e70481f8aa7cabff65526bdd266db55f27a0
  - path: .planning/milestones/desktop-usage-capture/notes/reviews/index-repair-r1/brief.json
    sha256: 6582f72eca0701ffa732f3efdf37e3b957d54b817d7526fd852847f2a98acdf6
  - path: .planning/milestones/desktop-usage-capture/notes/reviews/index-repair-r1/diff.patch
    sha256: 16da740cd77b8dbb24f7f1a4529ede376a88d97f1b4b7340737af741173af702
  - path: .planning/milestones/desktop-usage-capture/notes/reviews/index-repair-r1/review.md
    sha256: 2320461ecd71ae2fcf2962a03e48bb54baa3ecf88acf8e7275799b58d73fa7da
  - path: .planning/milestones/desktop-usage-capture/notes/reviews/index-repair-r1/run.json
    sha256: f444377ccfd57b65244daafbe41df2ea9d9c5c24eba7db40ea5483b87d04ba92
  - path: .planning/milestones/desktop-usage-capture/evidence/index-repair/capture.json
    sha256: 6fd47f1b4df330f096cd9d16d79a37f234dce4806d6be349f7f2399105bc323c
---

# Claim

The component index at 5953f6ce names the governance check used by phase status. The forward and reverse dependency and the computed source path are covered by the repository checks.

## Gate output (verbatim)

    uv run --no-project --python 3.14 --with pytest python -m pytest tests/test_own_index.py::test_the_index_shows_which_script_runs_which -q --tb=short -rfs -p no:cacheprovider
    exited 0
    1 passed in 5.03s

    uv run --no-project --python 3.14 --with pytest python -m pytest tests/test_own_index.py::test_the_index_shows_which_script_runs_which -vv -q --tb=short -rfs -p no:cacheprovider
    exited 1
    1 failed in 4.87s

    uv run --no-project --python 3.14 --with pytest python -m pytest tests/test_own_index.py -q --tb=short -rfs -p no:cacheprovider
    exited 0
    10 passed in 29.27s

    uv run --no-project --python 3.11 python devtools/build_plugins.py --check && python3 devtools/build_plugins.py --check --parity-base origin/main && python3 plugins/dvtm/skills/components/scripts/components_index.py --check --strict
    exited 0

    reach_gate.py phase --target origin/main --state .planning/milestones/desktop-usage-capture/notes/index-repair-REACH-START.json --summary
    exited 0
    enforced cumulative: 0 obligations, 0 missing
    enforced local: 0 obligations, 0 missing

    plugins/dvtm/skills/components/scripts/components_index.py changed --base 158b5ae6 --strict
    exited 0
    search rules: no new findings
    changed against 158b5ae6 (158b5ae): 7 file(s) differ; 0 to fix, 0 warning(s), 0 to reread

    review_tool.py run .planning/milestones/desktop-usage-capture/notes/reviews/index-repair-r1 --reviewer agy --wait
    exited 0

## Refuted premises

The strict component gate alone did not expose the missing dependency. The repository test exited 0 on 31a88c74 and 1 on 0352f330. The status reader loads governed.py through a computed path. The index now declares phase.state also runs commits.check, and the test locates that call alongside the expected counts. All ten index tests exited 0 on beast-3 at 5953f6ce.

## Measured repair and review

The delegated gate covered the component declaration, generated graph and repository test. The controller verified entry and observed completion on attempt 16 with seven observations. Gemini via agy approved the diff. Its style note concerns the test matching two adjacent lines of source. This follows the existing source checks and will require updating the assertion if those lines are reformatted. The indexed dependency itself was checked against the actual source on beast-3.

## Boundary

The repair changes the catalog and tests only. The complete run at a29cffd0 and the separate parity runs are accounted for at close.

## Open questions

None.

## Refactoring review

None needed. The component reader already accepts also_runs for computed targets, so the repair uses its existing declaration and graph generator.
