---
milestone: gnd-application-extension
station: phase-1
skill: "n/a -- repository development, not a run of a project workflow skill"
scope: phase-1
date: 2026-12-14
gates:
  - command: "ruling: delegated (auto=true) approved .planning/milestones/gnd-application-extension/notes/phase-1-spec.md sha256 773d09ee9b7b380597bdd4cee9eece94e4fc5b093159f5382d538fd879009f9c"
    exit: "n/a -- ruling"
    output: "Delegated approval under auto=true for D1–D3 and the prose and test cases of phase-1-spec.md at SHA-256 `773d09ee9b7b380597bdd4cee9eece94e4fc5b093159f5382d538fd879009f9c`. The owner approved the plan personally. The licensed scope here is the independent fixture experiment. Both the phase admission and managed hook readiness exited 0. A worktree-specific hook path was unavailable, so each Git command uses the repository's managed hooks via process configuration. No persistent change. A Codex qualification turn verified entry and completion with observed usage before implementation. All CI runs on beast-3."
  - command: "usage_capture.py check --milestone gnd-application-extension --phase phase-1 --harness codex --session <private> (extensionEntry)"
    exit: 0
    output: "Phase entry check exited 0."
  - command: "usage_capture.py check --milestone gnd-application-extension --phase phase-1 --harness codex --session <private> --completed <private> (extensionEntry)"
    exit: 0
    output: "Phase completion check exited 0 with 4 observed usage row(s)."
  - command: "usage_capture.py check --milestone gnd-application-extension --phase phase-1 --harness codex --session <private> (extensionP1)"
    exit: 0
    output: "Phase entry check exited 0."
  - command: "usage_capture.py check --milestone gnd-application-extension --phase phase-1 --harness codex --session <private> --completed <private> (extensionP1)"
    exit: 0
    output: "Phase completion check exited 0 with 52 observed usage row(s)."
  - command: "usage_capture.py check --milestone gnd-application-extension --phase phase-1 --harness codex --session <private> (extensionFix1)"
    exit: 0
    output: "Phase entry check exited 0."
  - command: "usage_capture.py check --milestone gnd-application-extension --phase phase-1 --harness codex --session <private> --completed <private> (extensionFix1)"
    exit: 0
    output: "Phase completion check exited 0 with 19 observed usage row(s)."
  - command: "rules_check.py check --base cf581af66ceb6ddebc0a1a236ef104db2f304f43"
    exit: 2
    output: "rules_check: .devtools/components/rules.json is missing"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_gnd_existing_applications.py tests/test_gnd_application.py -q"
    exit: 0
    output: "........................................................................ [ 70%]\n..............................                                           [100%]\n102 passed in 39.08s"
  - command: "reach_gate.py phase --target origin/main --state .planning/milestones/gnd-application-extension/notes/phase-1/reach-start.json --output .planning/milestones/gnd-application-extension/notes/phase-1/reach-result.json --summary"
    exit: 0
    output: "enforced cumulative: 0 obligations, 0 missing\nenforced local: 0 obligations, 0 missing"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: "WARN `--no-project` was provided, but no project was found"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base cf581af6 --strict"
    exit: 0
    output: "WARN `--no-project` was provided, but no project was found\nsearch rules: no new findings\nchanged against cf581af6 (cf581af): 21 file(s) differ; 0 to fix, 0 warning(s), 0 to reread"
  - command: "review_tool.py status .planning/milestones/gnd-application-extension/notes/reviews/phase-1-r2"
    exit: 0
    output: "reviewed: tests/test_gnd_existing_applications.py (.planning/milestones/gnd-application-extension/notes/reviews/phase-1-r2)"
  - command: "review_tool.py status .planning/milestones/gnd-application-extension/notes/reviews/phase-1-r1 .planning/milestones/gnd-application-extension/notes/reviews/phase-1-r2"
    exit: 0
    output: "reviewed: tests/test_gnd_existing_applications.py (.planning/milestones/gnd-application-extension/notes/reviews/phase-1-r2)"
  - command: "coders_tool.py check --base cf581af66ceb6ddebc0a1a236ef104db2f304f43 --pending <private-message>"
    exit: 0
    output: "check: 2 commit(s) checked after cf581af66ceb6ddebc0a1a236ef104db2f304f43, 0 refused"
slow_cadence:
  command: uv run --no-project --python 3.11 --with pytest python -m pytest tests -q
  trigger: milestone close
  reason: Focused application and delivery gates cover each phase.
evidence:
  - path: .planning/milestones/gnd-application-extension/notes/auto-intake.md
    sha256: a12b579d1c38ba1119ddba19e7597b78bf8ce7254bfb6bd343dfb3c894b946af
  - path: .planning/milestones/gnd-application-extension/notes/gnd-application-extension-plan.md
    sha256: 6341e7637c9088703bd0f6f9754013f3fac8b78a941129cf3ad4ccde6c824b9b
  - path: .planning/milestones/gnd-application-extension/notes/phase-1/README.md
    sha256: 36a34c3a9a5315d423b0517d4bdd6d8672344d437250ba7ac7f0184ce1ec0c20
  - path: .planning/milestones/gnd-application-extension/notes/phase-1/admission.json
    sha256: 81c6d6e5c587caa6c9c8d6ac461ad22dbd5792d5e2988fccda7be981ca7f2fe5
  - path: .planning/milestones/gnd-application-extension/notes/phase-1/executed.txt
    sha256: 540863ce0a04be57df3dfd16859573110cf72b7615daba4e0572149c2c9f91ed
  - path: .planning/milestones/gnd-application-extension/notes/phase-1/hook.json
    sha256: 0f93c58f7997347aa38b3e5cc782127edbd3a5ae31bbd7fd156c349fc6fd4b0f
  - path: .planning/milestones/gnd-application-extension/notes/phase-1/observations.json
    sha256: ddc70fb8502b28dfe8de77a39a416d66d975e492bc1549868a4f019f782d73ec
  - path: .planning/milestones/gnd-application-extension/notes/phase-1/pytest.txt
    sha256: 6c7de65432e3e36d8c00e2ed6dc5f86ad0fb6e948d3d478440a04d912d3ec592
  - path: .planning/milestones/gnd-application-extension/notes/phase-1/reach-result.json
    sha256: 415ad45a065c47f6422ef2ba8e68936781d84f4c42620cba3684b78f917c1473
  - path: .planning/milestones/gnd-application-extension/notes/phase-1/reach-start.json
    sha256: ad148dfc64b5c7822e30ea9cf4ca548cca6bec2bf8cb388bb5c5a0b874c98a36
  - path: .planning/milestones/gnd-application-extension/notes/phase-1/red.txt
    sha256: f8066de91ba0cdc0489767b69158ebe27a1ed2174dafe27e87dbbd2845225e5d
  - path: .planning/milestones/gnd-application-extension/notes/phase-1/review-controls.md
    sha256: a5e4830855e615ba81e62a31e66e402cc85ec48db6c73933b79c92547f56abe7
  - path: .planning/milestones/gnd-application-extension/notes/phase-1/verification.md
    sha256: 172af69117df4de30e7af252f89da3333d51845d65b55bb1d4906d648dc87820
  - path: .planning/milestones/gnd-application-extension/notes/phase-1-spec.md
    sha256: 773d09ee9b7b380597bdd4cee9eece94e4fc5b093159f5382d538fd879009f9c
  - path: .planning/milestones/gnd-application-extension/notes/reviews/phase-1-r1/BRIEF.md
    sha256: c1253f8d5a117a1703e736b0c3808b30be14141c232336c07c5cfe3d190ca4be
  - path: .planning/milestones/gnd-application-extension/notes/reviews/phase-1-r1/FINDINGS.md
    sha256: 244a0003bd586146a42ee8985ce59e2eac465beeedce4a00672df83ef27180aa
  - path: .planning/milestones/gnd-application-extension/notes/reviews/phase-1-r1/brief.json
    sha256: 707532f7e237a1e46265106de050974f33a1cd027e92af6c632b97706356af6f
  - path: .planning/milestones/gnd-application-extension/notes/reviews/phase-1-r1/diff.patch
    sha256: 54f6c71d480efaac4600f172a199c92b6a107b54beece1ec7577e5ce289807b1
  - path: .planning/milestones/gnd-application-extension/notes/reviews/phase-1-r1/review.md
    sha256: d28b526d87ce75425bc5faaf4d80828d2e21d8642fbe0f41997f39033cd83a63
  - path: .planning/milestones/gnd-application-extension/notes/reviews/phase-1-r1/run.json
    sha256: 8524211c416441311544c5442ec5e35f5d316e69cff27854b222d8707f474237
  - path: .planning/milestones/gnd-application-extension/notes/reviews/phase-1-r2/BRIEF.md
    sha256: 7bd9175da8fb0258d3294abdb17269cc01c5fdf3ef324f5f080a87ebd98c0ee7
  - path: .planning/milestones/gnd-application-extension/notes/reviews/phase-1-r2/FINDINGS.md
    sha256: a8a5f389b65bb5f77ca2722e46a2efde471a9710e1db98d28e636ca2eecd2d13
  - path: .planning/milestones/gnd-application-extension/notes/reviews/phase-1-r2/brief.json
    sha256: 6a0c3f6ab14a93ff51e981bc61374ab27cf68db2d30761d39e7effdfb4411621
  - path: .planning/milestones/gnd-application-extension/notes/reviews/phase-1-r2/diff.patch
    sha256: 058399f2a6f8be4410b32d5d9e08ad83eb6691802dc71010646ba79e11d03a02
  - path: .planning/milestones/gnd-application-extension/notes/reviews/phase-1-r2/review.md
    sha256: 08a52b74e73c9b15f84b5b025ca3a8fbb0bfccb40361e1a6ea050192cd019334
  - path: .planning/milestones/gnd-application-extension/notes/reviews/phase-1-r2/run.json
    sha256: 7f484e244bbe88ca405896115a81c92e993d3aa67dab676786942148d7de8e8c
  - path: tests/fixtures/gnd-existing-applications/extension/roster.py
    sha256: 8cf94d01192571694a341f387b51a5df88a36824928b607a565946381a5fe8cc
  - path: tests/test_gnd_existing_applications.py
    sha256: 3b1c772a0c4eecb621c81f5b18affc11535abd607e51c7caa56d31bdbb9629eb
---

# Claim

The E1–E3 application gate on beast-3 exited 0 with 102 executed cases, 42 extension cases and 60 original application cases.

## What shipped

The disposable badge experiment binds the historical model, caller, generated manifest and verified pin to B1–B5. Only the authored roster adapter changes. The two R1 controls exited 2 before the change and 0 and 1 after it. R2 rejects malformed envelopes. The membership observation is Boolean for one named person. U1 remains incomplete because membership cannot enumerate people. Array regression and unrelated file drift were detected independently. Ambiguous ownership, link escape, hard links and stale content caused zero writer calls.

The 25-line provider and 498-line test module exceed the original estimate for the combined fixture. The added cases exercise actual CLI calls, provider spies, full snapshots, reports and deliberate regressions. See the recorded executed IDs, observations and README. A remote copy initially lacked neighboring inputs and one import probe was incomplete. Those setup attempts established no case outcome. The retained red controls and final run used the original historical paths. Setup logs remain private.

The first review identified a conflated regression result, a locale dependency and a manifest ambiguity. Twelve regression cases failed before repair. A fresh run checked all three repairs.
Gemini approved the repaired phase in the second round. The first ledger links each of the three findings to its reproduction and repair.

## Gate output (verbatim)

    ruling: delegated (auto=true) approved .planning/milestones/gnd-application-extension/notes/phase-1-spec.md sha256 773d09ee9b7b380597bdd4cee9eece94e4fc5b093159f5382d538fd879009f9c
    Delegated approval under auto=true for D1–D3 and the prose and test cases of phase-1-spec.md at SHA-256 `773d09ee9b7b380597bdd4cee9eece94e4fc5b093159f5382d538fd879009f9c`. The owner approved the plan personally. The licensed scope here is the independent fixture experiment. Both the phase admission and managed hook readiness exited 0. A worktree-specific hook path was unavailable, so each Git command uses the repository's managed hooks via process configuration. No persistent change. A Codex qualification turn verified entry and completion with observed usage before implementation. All CI runs on beast-3.
    exit n/a -- ruling

    usage_capture.py check --milestone gnd-application-extension --phase phase-1 --harness codex --session <private> (extensionEntry)
    Phase entry check exited 0.
    exit 0

    usage_capture.py check --milestone gnd-application-extension --phase phase-1 --harness codex --session <private> --completed <private> (extensionEntry)
    Phase completion check exited 0 with 4 observed usage row(s).
    exit 0

    usage_capture.py check --milestone gnd-application-extension --phase phase-1 --harness codex --session <private> (extensionP1)
    Phase entry check exited 0.
    exit 0

    usage_capture.py check --milestone gnd-application-extension --phase phase-1 --harness codex --session <private> --completed <private> (extensionP1)
    Phase completion check exited 0 with 52 observed usage row(s).
    exit 0

    usage_capture.py check --milestone gnd-application-extension --phase phase-1 --harness codex --session <private> (extensionFix1)
    Phase entry check exited 0.
    exit 0

    usage_capture.py check --milestone gnd-application-extension --phase phase-1 --harness codex --session <private> --completed <private> (extensionFix1)
    Phase completion check exited 0 with 19 observed usage row(s).
    exit 0

    rules_check.py check --base cf581af66ceb6ddebc0a1a236ef104db2f304f43
    rules_check: .devtools/components/rules.json is missing
    exit 2

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_gnd_existing_applications.py tests/test_gnd_application.py -q
    ........................................................................ [ 70%]
    ..............................                                           [100%]
    102 passed in 39.08s
    exit 0

    reach_gate.py phase --target origin/main --state .planning/milestones/gnd-application-extension/notes/phase-1/reach-start.json --output .planning/milestones/gnd-application-extension/notes/phase-1/reach-result.json --summary
    enforced cumulative: 0 obligations, 0 missing
    enforced local: 0 obligations, 0 missing
    exit 0

    uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
    WARN `--no-project` was provided, but no project was found
    exit 0

    uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base cf581af6 --strict
    WARN `--no-project` was provided, but no project was found
    search rules: no new findings
    changed against cf581af6 (cf581af): 21 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
    exit 0

    review_tool.py status .planning/milestones/gnd-application-extension/notes/reviews/phase-1-r2
    reviewed: tests/test_gnd_existing_applications.py (.planning/milestones/gnd-application-extension/notes/reviews/phase-1-r2)
    exit 0

    review_tool.py status .planning/milestones/gnd-application-extension/notes/reviews/phase-1-r1 .planning/milestones/gnd-application-extension/notes/reviews/phase-1-r2
    reviewed: tests/test_gnd_existing_applications.py (.planning/milestones/gnd-application-extension/notes/reviews/phase-1-r2)
    exit 0

    coders_tool.py check --base cf581af66ceb6ddebc0a1a236ef104db2f304f43 --pending <private-message>
    check: 2 commit(s) checked after cf581af66ceb6ddebc0a1a236ef104db2f304f43, 0 refused
    exit 0

## Boundary -- what this result did NOT establish

One reviewer is one reviewer. These are isolated examples at one pinned revision. They give no general guarantee about application equivalence, concurrent writes or live installations. The optional custom project rules check exited 2 because this project has no rules.json and is recorded as not run. Managed component checks remained active. Private usage checks cover the designated driver turns only. No trace gaps were reported. The owner delegated the spec ruling with auto=true on 2026-12-14 and authorized local work only.

## Refactoring review

None needed. The fixture separates observation, comparison and the injected writer. The old replay and pin probe are reused. The public workflow and model trial belong to phase 2.

## Open questions

- Phase 2 must prove the additive operation and the installed provider and refusal cases in both packages. Close must reconcile preservation and unsupported operation changes.
