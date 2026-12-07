# Phase 6 · Document Python safety contracts on GitHub Pages

**Status — delegated approval (auto=true), 2026-12-07. See the [spec gate](../014-phase-6-spec.md).**

## Provenance and obligations

C6, the plan’s §5 and §9, and the owner’s explicit selection of Claude Code Fable 5.2. Use the Phase 1–4 public commands and Phase 5 observed evidence. Treat the seeded fresh-checkout regression as a fixture and the single journal observation as an already known case. Local close requires the completed GitHub Pages source and preview. The release maintainer checks the hosted page after an owner-authorized merge.

## Standing design rules

- A script change comes with a test. The phase adds no scripts to the product. Reuse the navigation assertion, live replay fixture and pilot.
- The plugins are rebuilt, and released under a new version. No skill or agent source changes in Phase 6. Check package parity.
- A wording change says what prompted it. Missing hand-off state, stale reports and weakened tests are the concrete Phase 4 controls behind the guide.
- Shared skills stay general. Keep dev-tools-specific piloting claims in the example and preserve adopters’ selectable policy.
- Both agents read the same file. The new guide uses the existing shared workflow and navigation for both harnesses.
- Captures on the site are real output. Scope factual claims to observed outcomes and label illustrative configuration and commands. Cite the pilot and seeded fixture.
- The page that describes it is updated too. Link the dedicated guide from the documentation index and relevant guides.

## Design and exact write scope

Fable authors `docs/python-safety-contracts.html` and may add reader-facing links to `docs/index.html`, `docs/milestone.html`, `docs/components.html`, `docs/adopt.html` and `docs/handoff.html`. Reuse navigation and shared CSS from the existing guides. Show the concrete reasons a phased assistant needs the evidence, the advisory queries, a minimal adopter manifest and trial, protected test inputs and exits, how to resume from a fresh checkout, and how to troubleshoot missing, stale or unresolved results. Explain the staged and cumulative comparisons with the Phase 4 fixture and interpret the measured Phase 5 pilot and both workload recipes.

## Verification and ownership

Record Fable’s model through the phase authoring run. Independent review uses Codex explicitly. Run the following gates and check the guide’s paths, required sections and outcome explanations against the public implementation. Verify relative page links, assets and anchors from `docs/`, independently walk through the opt-in and replay instructions, and preview at 1440 and 390 CSS pixels wide.

```sh
uv run --offline --no-project --python 3.13 --with pytest python -m pytest \
  tests/test_disk_cleanup.py::test_t83_every_page_has_the_same_navigation \
  tests/test_python_safety_workflow.py::test_workflow_recovers_after_rename_without_believing_candidate_report \
  tests/test_python_safety_workloads.py -q
uv run --offline --no-project --python 3.13 --with pytest python examples/python-safety/pilot.py --repo .
python3 devtools/build_plugins.py --check
```

 Keep exact phase completion and deployed publication distinct. The release maintainer owns checking `/dev-tools/python-safety-contracts.html` after merge; close records the pending hosted observation.
