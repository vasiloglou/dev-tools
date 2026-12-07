---
milestone: python-safety-contracts
station: phase-6
scope: phase-6
skill: process-phase
date: 2026-12-07
gates:
  - command: "uv run --offline --no-project --python 3.13 --with pytest python /private/tmp/python-safety-guide-adopter.py"
    exit: 0
  - command: "uv run --offline --no-project --python 3.13 --with pytest python -m pytest tests/test_disk_cleanup.py::test_t83_every_page_has_the_same_navigation tests/test_python_safety_workflow.py tests/test_python_safety_workloads.py -q"
    exit: 0
  - command: "uv run --offline --no-project --python 3.13 --with pytest python examples/python-safety/pilot.py --repo ."
    exit: 0
  - command: "/Users/nikolaosvasiloglou/.local/bin/python3.13 devtools/build_plugins.py --check"
    exit: 0
  - command: "/Users/nikolaosvasiloglou/.local/bin/python3.13 /private/tmp/python-safety-pages-links.py docs/adopt.html docs/components.html docs/handoff.html docs/index.html docs/milestone.html docs/python-safety-contracts.html"
    exit: 0
  - command: "node /private/tmp/python-safety-preview.mjs docs/python-safety-contracts.html"
    exit: 0
  - command: "uv run --offline --no-project --python 3.13 --with 'get-nick-done[synth] @ git+https://github.com/vasiloglou/gnd-public@391db8dea8f0fd488d1e07fce7fae34d3579bb52' python -B skills/commit-checks/scripts/check.py --staged"
    exit: 0
  - command: "uv run --offline --no-project --python 3.13 --with 'get-nick-done[synth] @ git+https://github.com/vasiloglou/gnd-public@391db8dea8f0fd488d1e07fce7fae34d3579bb52' python -B /private/tmp/python-safety-refresh-reach.py 6"
    exit: 0
  - command: "git diff --check e4c2180..HEAD -- docs"
    exit: 0
evidence:
  - path: .planning/milestones/python-safety-contracts/014-phase-6-spec.md
    sha256: fc76c07b077377c7bd81b6bf2855bdf8f215e14b3f7a080e5c316305b912a4d5
  - path: .planning/milestones/python-safety-contracts/notes/phase-6-author.json
    sha256: 2f4832241c44b1639e34d8d509cee11c456f888bda9817b25c9b777cd6b39c4a
  - path: .planning/milestones/python-safety-contracts/notes/phase-6-reach-report.json
    sha256: 2c3941e1d12c2ff8b8e40c465758790e67a65ce9ff44cae9eb004db3d401c5ee
  - path: docs/adopt.html
    sha256: 794a2cdb5df716681cdbb387856d24c9b771c4a5d1acda19bb87ec7cb3d95cf5
  - path: docs/components.html
    sha256: b0b52854ed07a85c5b967cc7a8c55f9e60ae288e647fc5c2adb5eac35ee69012
  - path: docs/handoff.html
    sha256: 22582da0fc4fb95c3196b63deb27461def945c94539abdd0195bcd6cf6219b4c
  - path: docs/index.html
    sha256: bbe67c2977f78fd50c05ca14f85ac32c1b7e627532a75c881f00cb5f62b7991a
  - path: docs/milestone.html
    sha256: e64b401c265d2b4d4c482426ff90ba4ddb89004b842f0180aa557ad0ad49dc96
  - path: docs/python-safety-contracts.html
    sha256: 086747ad376f5b41c7b9919cbbed29b8eee4a25e08e3b948c9604ff8acf38aa2
  - path: .planning/milestones/python-safety-contracts/notes/reviews/phase-6-r1/review.md
    sha256: 4ae0a4254165f16507586722165850437fbc4eb38df1880aa152a5f3ba235839
  - path: .planning/milestones/python-safety-contracts/notes/reviews/phase-6-r1/FINDINGS.md
    sha256: 0fcae88c6eb6ca6ef8343ef06b7582edbbe3078a0c0f1536e68758113b1bf803
  - path: .planning/milestones/python-safety-contracts/notes/reviews/phase-6-r2/review.md
    sha256: d31591f158cff92ba00cce5b47ce1c27974086b57d7643fdd1a729366d447e4d
  - path: .planning/milestones/python-safety-contracts/notes/reviews/phase-6-r2/FINDINGS.md
    sha256: 736e572145fae63acdfe9ae34fe74b425bc26d77e6d7b7d681a7c7ef4e337c32
  - path: .planning/milestones/python-safety-contracts/notes/reviews/phase-6-r2/run.json
    sha256: 2c1f29e7caa6f02370281e4b22f675fb82b3b99892a5c6aa6773eebbd3f5f31b
  - path: .planning/milestones/python-safety-contracts/notes/reviews/phase-6-r3/review.md
    sha256: d7a2866651dfd678fde475652e28d7a27d9c2126d4cf0d70a77ed12f215a430c
  - path: .planning/milestones/python-safety-contracts/notes/reviews/phase-6-r3/FINDINGS.md
    sha256: 9b893ab119f137c22517a26d28e35440371c45fec8f2defbe2dce77557a3f039
  - path: .planning/milestones/python-safety-contracts/notes/reviews/phase-6-r3/run.json
    sha256: 15e2da68fe72bfc32a4c20b6a734d5da78a8568d0a49e463f3d12f6b16506e92

---

# Phase 6 · Document Python safety contracts on GitHub Pages

## Authorship and review

Claude Code reported model `claude-fable-5-2` and authored the guide and five incoming links. The authoring receipt retains the six draft digests. Codex added a wrapping opportunity for narrow screens and checked public command semantics. Independent Codex review requested a runnable correction and a recovery command with a trusted launcher outside the project. The repair addresses both, uses the same interpreter in inspect and replay, and corrects mode selection, advisory errors and the example count. The second round requested the trusted installation on the protected base, the exact recorded target for recovery, and separate labels for dvtp and dvtm. The final focused review found two inconsistencies introduced by the preceding repair. This met the declared three-round limit and the convergence rule. The final repair pins one trusted root and commits the original start file. The exact published setup and correction then completed in a live disposable Git fixture. The independent reviewer read the prior text and the ledger identifies the post-review repair.

## Gate output

Seven focused tests passed. All 144 relative page, anchor and asset references resolved. Chrome rendered 1440- and 390-pixel viewports with document widths of 1440 and 390 pixels. The staged gate exited 0. Reachability returned two cumulative obligations and zero missing, and zero phase-local obligations. The guide reuses the existing stylesheet, navigation and footer.

The exact published manifest and pytest example replayed in a disposable adopter. Disabled returned 0, trial replay satisfied the case with exit 0, required replay caught a staged violation with exit 1 and a staged correction returned 0. A separate run used the guide’s exact correction command in the same fresh clone after observing a missing begin ref (exit 2), inspection (exit 2) and a live violation (exit 1). The corrected case was selected and satisfied, exit 0. The pilot rerun reproduced both trial and enforced outcomes, both workload controls and medians within the declared timing ceilings. Published timing figures retain the measured Phase 5 run.

## Deployment boundary

The GitHub Pages guide is complete in this checkout. The release maintainer owns observing the hosted page at `/dev-tools/python-safety-contracts.html` after an owner-authorized merge. The close records this as a post-merge observation.
