---
milestone: ask-phase-capture-hooks
station: phase-1
skill: dvtm:process-phase
scope: phase-1
date: 2026-12-08
gates:
  - command: "python3.12 -B devtools/build_plugins.py --check"
    exit: 0
  - command: "python3.12 -B -m unittest discover -s tests -p test_usage_capture.py -q"
    exit: 0
  - command: "pytest -p no:cacheprovider tests/test_coders.py tests/test_plugins.py -q"
    exit: 0
  - command: "python3.12 -B plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
  - command: "python3.12 -B plugins/dvtm/skills/components/scripts/components_index.py changed --base origin/main --strict"
    exit: 0
  - command: "python3.12 -B skills/commit-checks/scripts/check.py --staged"
    exit: 0
  - command: "python3.12 -B plugins/dvtm/skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/ask-phase-capture-hooks/notes/reach-start.json --output /private/tmp/dvtm-capture-driver.ZzqIUp/reach-final.json --summary"
    exit: 0
  - command: "usage_capture.py arm --repo WORKTREE --journal PRIVATE_JOURNAL --milestone ask-phase-capture-hooks --phase phase-1"
    exit: 0
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE_JOURNAL --milestone ask-phase-capture-hooks --phase phase-1 --harness codex --session PRIVATE_SESSION"
    exit: 0
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE_JOURNAL --milestone ask-phase-capture-hooks --phase phase-1 --harness codex --session PRIVATE_SESSION --completed PRIVATE_RUN"
    exit: 0
evidence:
  - path: .planning/milestones/ask-phase-capture-hooks/notes/phase-1-spec.md
    sha256: 0c0894e62a578af0399f207c4c1ef27ae4479c38ccbf4a17c8b0a9120e83ade1
  - path: .planning/milestones/ask-phase-capture-hooks/notes/phase-1-ruling.md
    sha256: d88319d84f1ddea07c2ce8287e1c212c532bbbf3f79503b7199e98bf49c38dcc
  - path: .planning/milestones/ask-phase-capture-hooks/notes/capture-scenario-inputs.md
    sha256: 50027794b0541f77031c39c9898c00a64d1884b5ced2a0b71413436bf783a57d
  - path: .planning/milestones/ask-phase-capture-hooks/notes/capture-workflow-cases.md
    sha256: f29a6946541f737d519cfd317683c5790295eb702aa4f0253536940128febdf4
  - path: .planning/milestones/ask-phase-capture-hooks/notes/evidence/capture-checks.json
    sha256: ea552800030e4e7b02e186662a08aa257519a4c4f4b1d658cc2b5c90ec83e23d
  - path: .planning/milestones/ask-phase-capture-hooks/notes/evidence/reachability.json
    sha256: 49cf7ce5c28b5d35fa9fb2d2ba1b115b3d824f4adf9d8089d3fcc20f9147c025
  - path: .planning/milestones/ask-phase-capture-hooks/notes/reviews/phase-1-r1/review.md
    sha256: ec98b24cc0bf40598e27d6fa5aec8070c5f2ac35919abb042bed6b20a8ed6ae4
  - path: .planning/milestones/ask-phase-capture-hooks/notes/reviews/phase-1-r2/review.md
    sha256: 086a5c9859637589b4527f32b80dcb42c11c7998fb0bbd8de7a1df09a077234d
  - path: devtools/PLUGIN_VERSION
    sha256: 137f1344e0522a9a551a992207f6a8d132f6fcefb58c745e6ba4112ab8f373d8
  - path: skills/milestone/process-phase/SKILL.md
    sha256: 4736310964c2c3805457b5b8e5b5b2a471d377fd319f87e14feec994f975b164
  - path: skills/milestone/process-milestone/SKILL.md
    sha256: 5e18453fb10f39c6ba06da8b5257f31a103309321dd8e12f9801900cc0a20651
  - path: skills/coders/SKILL.md
    sha256: a63c91affc3b93a772ff62d68a5e38f9aed2ddbc3667fe3a7e080b093ff10793
  - path: docs/coders.html
    sha256: bd4aaaa52ea3ce018e00a0615a9b54f93a3135d099883cb54f06f507d6a050be
  - path: docs/milestone.html
    sha256: b923a35630faec477cd427bc569000a22ebb741c2234a63fd1f6dde8fcd63a2e
  - path: docs/token-accounting.html
    sha256: 7424a785706f2ccb8f1c4bb663ce320581ac00c23e6c7ca30b121aa20b2fb113
---

# Claim

Phase 1 implemented and verified capture setup consent and recovery in local candidate 0.1.82 against origin/main 2e40466, with product commit `6b649f12966a3101d75ef647a26800d10b46a235`.

## Gate output (verbatim)

Silence from the plugin build and strict index checks accompanies exit 0. Capture command arguments above redact the journal, session and run identifiers. All three implementation turns ran under the single authorized Codex App Server driver using gpt-6.2-sol.

    Phase entry check exited 0.
    Phase completion check exited 0 with 39 observed usage row(s).
    Phase entry check exited 0.
    Phase completion check exited 0 with 8 observed usage row(s).
    Phase entry check exited 0.
    Phase completion check exited 0 with 9 observed usage row(s).

    Ran 16 tests in 13.458s

    OK

    130 passed in 79.44s (0:01:19)

    component index exited 0
    search rules: no new findings
    component search exited 0

    enforced cumulative: 0 obligations, 0 missing
    enforced local: 0 obligations, 0 missing

## Independent review

One reviewer is one reviewer. Claude Code ran in plan mode with the owner's authorized model and effort ceiling. Round one replayed A–I and raised the version conflict, initial launch ambiguity, dvtp guidance gap and no-usage recovery gap. The latter reproduced with original entry 0, missing transcript 1, repeated Stop 1 and matching fresh entry and completion 0. Round two checked the integrated product bytes and found no product blocker. It requested corrections to the plan repair link and comparison-base evidence, which were committed at b84a1f9. The shared coders pointer was left as a documentation residual because both variants give the setup consent rule directly. The findings ledgers bind the dispositions. Round one reported a public tag lookup and an unreferenced Git tree write. The second brief explicitly limited examination to local reads.

## Refuted premises

- Origin main had advanced from 0.1.76 to 0.1.81. Candidate 0.1.77 conflicted in the version and two generated manifests. The authored hunks applied cleanly. The local plan commit was rebased onto 2e40466 with the original plan commit and phase reachability anchor retained, and the candidate was regenerated at 0.1.82.
- Trusting the native definitions did not by itself fire a hook in a chat rooted in the primary checkout. The authorized local App Server driver supplied the actual measured evidence in the linked worktree.

## Convergence

Two phase reviews ran. Round one found five issues, three blocking. Round two found three substantive issues, one blocking the evidence record and none blocking the product. Two of its three findings concerned the prior repair. No further product round was taken.

## Boundary

The live capture evidence is specific to the Codex App Server driver. Native Codex and interactive Claude Code hook firing remain unverified. The scenario replay and capture CLI tests establish those portions of the workflow separately. Local hook settings, session IDs and raw usage traces stay private. Full matrix CI remains triggered by the numbered close record reaching main. Merge and release remain owner actions.

## Open questions

- Live native capture for each client is a residual for the milestone close. Use the client's own verification turn before depending on it.
- The separate token-tracking close branch touches the site auto-mode wording. If both branches land, preserve both the native prompt boundaries and setup consent.

## Refactoring review

None needed. The phase changed prose and generated products, and reused the existing arm, entry and completion checks without changing runtime code.
