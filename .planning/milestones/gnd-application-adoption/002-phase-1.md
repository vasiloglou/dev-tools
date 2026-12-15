---
milestone: gnd-application-adoption
station: phase-1
skill: "n/a -- repository development, not a run of a project workflow skill"
scope: phase-1
date: 2026-12-14
gates:
  - command: "ruling: delegated (auto=true) approved .planning/milestones/gnd-application-adoption/notes/phase-1-spec.md sha256 1d8e84b14deae11193a5bfe9a9164a265d0725ec5f93add0b286ac81b4acdef5"
    exit: "n/a -- ruling"
    output: "Delegated approval under auto=true for D1–D3 and the prose and test cases of phase-1-spec.md at SHA-256 `1d8e84b14deae11193a5bfe9a9164a265d0725ec5f93add0b286ac81b4acdef5`. The owner approved the plan personally. The licensed scope here is the independent fixture experiment. Both the phase admission and managed hook readiness exited 0. A worktree-specific hook path was unavailable, so each Git command uses the repository's managed hooks via process configuration. No persistent change. A Codex qualification turn verified entry and completion with observed usage before implementation. All CI runs on beast-3."
  - command: "usage_capture.py check --milestone gnd-application-adoption --phase phase-1 --harness codex --session <private> (adoptionEntry)"
    exit: 0
    output: "Phase entry check exited 0."
  - command: "usage_capture.py check --milestone gnd-application-adoption --phase phase-1 --harness codex --session <private> --completed <private> (adoptionEntry)"
    exit: 0
    output: "Phase completion check exited 0 with 4 observed usage row(s)."
  - command: "usage_capture.py check --milestone gnd-application-adoption --phase phase-1 --harness codex --session <private> (adoptionP1)"
    exit: 0
    output: "Phase entry check exited 0."
  - command: "usage_capture.py check --milestone gnd-application-adoption --phase phase-1 --harness codex --session <private> --completed <private> (adoptionP1)"
    exit: 0
    output: "Phase completion check exited 0 with 59 observed usage row(s)."
  - command: "usage_capture.py check --milestone gnd-application-adoption --phase phase-1 --harness codex --session <private> (adoptionFix1)"
    exit: 0
    output: "Phase entry check exited 0."
  - command: "usage_capture.py check --milestone gnd-application-adoption --phase phase-1 --harness codex --session <private> --completed <private> (adoptionFix1)"
    exit: 0
    output: "Phase completion check exited 0 with 29 observed usage row(s)."
  - command: "rules_check.py check --base cf581af66ceb6ddebc0a1a236ef104db2f304f43"
    exit: 2
    output: "rules_check: .devtools/components/rules.json is missing"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_gnd_application_adoption.py -q"
    exit: 0
    output: "........................................................................ [ 98%]\n.                                                                        [100%]\n73 passed in 13.14s"
  - command: "reach_gate.py phase --target origin/main --state .planning/milestones/gnd-application-adoption/notes/phase-1/reach-start.json --output .planning/milestones/gnd-application-adoption/notes/phase-1/reach-result.json --summary"
    exit: 0
    output: "enforced cumulative: 0 obligations, 0 missing\nenforced local: 0 obligations, 0 missing"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: "WARN `--no-project` was provided, but no project was found"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base cf581af6 --strict"
    exit: 0
    output: "WARN `--no-project` was provided, but no project was found\nsearch rules: no new findings\nchanged against cf581af6 (cf581af): 30 file(s) differ; 0 to fix, 0 warning(s), 0 to reread"
  - command: "review_tool.py status .planning/milestones/gnd-application-adoption/notes/reviews/phase-1-r3"
    exit: 0
    output: "reviewed: tests/test_gnd_application_adoption.py (.planning/milestones/gnd-application-adoption/notes/reviews/phase-1-r3)"
  - command: "review_tool.py status .planning/milestones/gnd-application-adoption/notes/reviews/phase-1-r1 .planning/milestones/gnd-application-adoption/notes/reviews/phase-1-r2 .planning/milestones/gnd-application-adoption/notes/reviews/phase-1-r3"
    exit: 0
    output: "reviewed: tests/test_gnd_application_adoption.py (.planning/milestones/gnd-application-adoption/notes/reviews/phase-1-r3)"
  - command: "coders_tool.py check --base cf581af66ceb6ddebc0a1a236ef104db2f304f43 --pending <private-message>"
    exit: 0
    output: "check: 2 commit(s) checked after cf581af66ceb6ddebc0a1a236ef104db2f304f43, 0 refused"
slow_cadence:
  command: uv run --no-project --python 3.11 --with pytest python -m pytest tests -q
  trigger: milestone close
  reason: Focused application and delivery gates cover each phase.
evidence:
  - path: .planning/milestones/gnd-application-adoption/notes/auto-intake.md
    sha256: 7268a4d14babfe557e46ae20e64509c69d5026eaf09c0f1688261a6ccc8928d2
  - path: .planning/milestones/gnd-application-adoption/notes/gnd-application-adoption-plan.md
    sha256: e1c9253947aabd1cd0a7a2fbc74cb701cedb7d6c037580876d36594e0fa85cc7
  - path: .planning/milestones/gnd-application-adoption/notes/phase-1/README.md
    sha256: 622faef4d0a6b32024e2ef56d166f3de8bd2befec60e04558a25e2c87ccbc8fa
  - path: .planning/milestones/gnd-application-adoption/notes/phase-1/admission.json
    sha256: a4573ecdb95e8fc7d09c84e0effcb1eb2e1cdad2ab5b9add881dff3537590258
  - path: .planning/milestones/gnd-application-adoption/notes/phase-1/baseline.json
    sha256: 8f5ef88b34c2eddeac80125b60669591ed082d759b62a45e1083bf571eab942a
  - path: .planning/milestones/gnd-application-adoption/notes/phase-1/case-results.json
    sha256: 363181c2fa470369b2950472c4d4bd209c7209681d0a68bd797a2bef82d424ba
  - path: .planning/milestones/gnd-application-adoption/notes/phase-1/executed.txt
    sha256: 5dadf87f66b5a950c9d966109bea74d24a984c2dba4679ff279cba64dd433dc2
  - path: .planning/milestones/gnd-application-adoption/notes/phase-1/hook.json
    sha256: 0f93c58f7997347aa38b3e5cc782127edbd3a5ae31bbd7fd156c349fc6fd4b0f
  - path: .planning/milestones/gnd-application-adoption/notes/phase-1/pytest.txt
    sha256: 8be9d9916931a2fc17eb6725f244e819887759f2d0fe2787d7ba9e07c55ef8c9
  - path: .planning/milestones/gnd-application-adoption/notes/phase-1/reach-result.json
    sha256: fd75ceae2acff5d95faa2625cfc2f703495ed7125201de00e1ca4cc0c3239537
  - path: .planning/milestones/gnd-application-adoption/notes/phase-1/reach-start.json
    sha256: ad148dfc64b5c7822e30ea9cf4ca548cca6bec2bf8cb388bb5c5a0b874c98a36
  - path: .planning/milestones/gnd-application-adoption/notes/phase-1/recovery/model.orm.yaml
    sha256: f46d26121e04fa3429bfdd2ea22bacf79074fe0c4b197c643e297012f27d0c9b
  - path: .planning/milestones/gnd-application-adoption/notes/phase-1/recovery/model.recovery.json
    sha256: 3e01d268ae0ee38ddcdc0b879de0133f76bff8eefb5e3667af0d29539093a920
  - path: .planning/milestones/gnd-application-adoption/notes/phase-1/recovery/model.verbalization.txt
    sha256: 4ecb0f89830ca96aa1f99bae9b9a982c4f15c799beac94cd3e6b3810ecb2d6f1
  - path: .planning/milestones/gnd-application-adoption/notes/phase-1/repair.patch
    sha256: 6474bc8d3cf4a9e0504d5bad5c6a9487d0be5642b6ce8b9200fe2eef9c141254
  - path: .planning/milestones/gnd-application-adoption/notes/phase-1/review-controls.md
    sha256: 4d6b5597f3d7aa909240c55780b71618a53f3905d74e829d975c4dd92a9ffda9
  - path: .planning/milestones/gnd-application-adoption/notes/phase-1/verification.md
    sha256: 192fabaf53e671bc53440e020dea1ee57fa79ab812232971e870e9316d9b406a
  - path: .planning/milestones/gnd-application-adoption/notes/phase-1-spec.md
    sha256: 1d8e84b14deae11193a5bfe9a9164a265d0725ec5f93add0b286ac81b4acdef5
  - path: .planning/milestones/gnd-application-adoption/notes/reviews/phase-1-r1/BRIEF.md
    sha256: 454f7d9945e593e9b527ab2518af652fdb0deb55b64cc999dc47c42cdea545d2
  - path: .planning/milestones/gnd-application-adoption/notes/reviews/phase-1-r1/FINDINGS.md
    sha256: e215adc453ab8d63b0338a071fb3d07a282e37954876a95e38cb41be6852fb25
  - path: .planning/milestones/gnd-application-adoption/notes/reviews/phase-1-r1/brief.json
    sha256: 7cd2ee0ae82271752c65d93e5da0c1c60afe5b8ea824c871054c7b6af9b0fc8e
  - path: .planning/milestones/gnd-application-adoption/notes/reviews/phase-1-r1/diff.patch
    sha256: e039b2df1f610f14a054a5b2ff4146b7cc9536f0ddfbbe158ef00c9694d5b169
  - path: .planning/milestones/gnd-application-adoption/notes/reviews/phase-1-r1/review.md
    sha256: 1cb34d6fdd40ae223aef3ef0b42fea5073bb73cd0b92e8d4755748f0eb6f74a3
  - path: .planning/milestones/gnd-application-adoption/notes/reviews/phase-1-r1/run.json
    sha256: a13aae31e3593dd6f99becc10f9ce911a2063355fb4a809f4b9ae2988f411d1c
  - path: .planning/milestones/gnd-application-adoption/notes/reviews/phase-1-r2/BRIEF.md
    sha256: f331e836279381f2d2b19d43c3fd69f90f3fbead4de984a144a34b9d1892fbda
  - path: .planning/milestones/gnd-application-adoption/notes/reviews/phase-1-r2/FINDINGS.md
    sha256: 75db986798daa15918cf805dbefbb8b04567427bb29057b2d995ea6a69733a6b
  - path: .planning/milestones/gnd-application-adoption/notes/reviews/phase-1-r2/brief.json
    sha256: 6cd9656343f9f502943d834adaedf06486f645cb2d1cbd4572bb573861fa57e0
  - path: .planning/milestones/gnd-application-adoption/notes/reviews/phase-1-r2/diff.patch
    sha256: 97e727246d30e90ec694ae4570f68a128e553de388f3ea2fe174a65b2760b63f
  - path: .planning/milestones/gnd-application-adoption/notes/reviews/phase-1-r2/review.md
    sha256: 892892e4f24c2190a0c435a1dbae7f10ae1434e9cc467a7117e837badbd47a28
  - path: .planning/milestones/gnd-application-adoption/notes/reviews/phase-1-r2/run.json
    sha256: a9280b3a9f6b7d8d50576440bf67908074704d85f851d7db569531e3349d638a
  - path: .planning/milestones/gnd-application-adoption/notes/reviews/phase-1-r3/BRIEF.md
    sha256: a8295a2c58696e03b31d64b1909f1426c6ed255c31754a903b4a67e5b5346e47
  - path: .planning/milestones/gnd-application-adoption/notes/reviews/phase-1-r3/FINDINGS.md
    sha256: ab6d2c52cab97f993434aa932c602e357265846eb5531c14ade576e11eb4f22e
  - path: .planning/milestones/gnd-application-adoption/notes/reviews/phase-1-r3/brief.json
    sha256: 5e3b1ab5480dcec07358ffdbe3fa4861cc5503d32abee16e887705a70a082f26
  - path: .planning/milestones/gnd-application-adoption/notes/reviews/phase-1-r3/diff.patch
    sha256: 0e5afd45ec5d6b6185b5a1cdf0a8210800decc3aa7c12ba252c81bb0d5211a19
  - path: .planning/milestones/gnd-application-adoption/notes/reviews/phase-1-r3/review.md
    sha256: 3efd3a22446282e435be96849d42569546ab3d45aadf2002bdb4442da76c197c
  - path: .planning/milestones/gnd-application-adoption/notes/reviews/phase-1-r3/run.json
    sha256: b4701adb35200f87e2917f937787b6003c4bbfe717b1d737ed18b825bd0e2ed3
  - path: tests/fixtures/gnd-existing-applications/library/adoption/renewal_gnd/model.orm.yaml
    sha256: f46d26121e04fa3429bfdd2ea22bacf79074fe0c4b197c643e297012f27d0c9b
  - path: tests/fixtures/gnd-existing-applications/library/adoption/src/renewal.py
    sha256: 492662fa6d9f56a2de2747204f6e39ae2a0d5326aea650758e14555bdac85816
  - path: tests/fixtures/gnd-existing-applications/library/original/docs/behavior.md
    sha256: 6facc349d3b54b94c9295e2a57c973b933a32d3c9263596081dcd26c51b1b299
  - path: tests/fixtures/gnd-existing-applications/library/original/src/library.py
    sha256: 81d0c4c6a9e4b030b34d226466cc5dbed20f8d7ede8386416adb8d3d92da4cea
  - path: tests/fixtures/gnd-existing-applications/library/original/src/renewal.py
    sha256: 14df20bb542480ce1e8fa392a962b878029aeac844941a4745726befd673261d
  - path: tests/fixtures/gnd-existing-applications/library/original/src/summary.py
    sha256: 441d532f714a544ff573c7095ff7ccdd67c2f638ecf347266d3d87ce87b13bad
  - path: tests/fixtures/gnd-existing-applications/library/original/tests/test_library.py
    sha256: 7c0e4b8e5aaaa6971e44bc1dbc11f057b3f3dfac4247ef9c57d9086487327333
  - path: tests/test_gnd_application_adoption.py
    sha256: 534a33d33f91788ead2dc5a369562aff8c509dadc6b66a137405e1c1bb47d308
---

# Claim

The A1–A2 application gate on beast-3 exited 0 with 73 executed cases.

## What shipped

The frozen Python host exercised renewal, summary and invalid input without GND. The recovery bundle verifies the renewal evidence and records the dynamic CLI validation boundary. A stale source exited 3 and a missing report exited 66. The integrated adapter supplies native facts. GND owns renewal. Removing the model or invalidating the checker binding prevented renewal and left summary available. A contrary model changed the answer. A computed hypothetical renewal never established publication.

The four loan combinations, summary and invalid input matched the frozen results. A second loan ID exercised the Boolean pairs. The adapter and fresh subtree are the only permitted changes. The original host, verified bundle and separate integration fixture remain replayable. The 644-line comparison module exceeded its estimate to check real reports, refusal writes and both inventories. Diagnostic export probes used intentional nonzero exits to retrieve output from the remote clone. They were removed before the clean run.

The repaired guard rechecks evidence, original and candidate inventories and all observed outcomes. Of 73 cases, 47 failed before repair. An intermediate check wrongly required a nonempty verdict list for acceptance. The pin permits zero verdicts on success. The corrected run verifies denial obligations and the actual effect separately.
Gemini approved the repaired phase in the second substantive round (r3). Delivery r2 was truncated and had to be reissued with an isolated product repair diff. The first ledger links each of the three findings to its reproduction and repair.

## Gate output (verbatim)

    ruling: delegated (auto=true) approved .planning/milestones/gnd-application-adoption/notes/phase-1-spec.md sha256 1d8e84b14deae11193a5bfe9a9164a265d0725ec5f93add0b286ac81b4acdef5
    Delegated approval under auto=true for D1–D3 and the prose and test cases of phase-1-spec.md at SHA-256 `1d8e84b14deae11193a5bfe9a9164a265d0725ec5f93add0b286ac81b4acdef5`. The owner approved the plan personally. The licensed scope here is the independent fixture experiment. Both the phase admission and managed hook readiness exited 0. A worktree-specific hook path was unavailable, so each Git command uses the repository's managed hooks via process configuration. No persistent change. A Codex qualification turn verified entry and completion with observed usage before implementation. All CI runs on beast-3.
    exit n/a -- ruling

    usage_capture.py check --milestone gnd-application-adoption --phase phase-1 --harness codex --session <private> (adoptionEntry)
    Phase entry check exited 0.
    exit 0

    usage_capture.py check --milestone gnd-application-adoption --phase phase-1 --harness codex --session <private> --completed <private> (adoptionEntry)
    Phase completion check exited 0 with 4 observed usage row(s).
    exit 0

    usage_capture.py check --milestone gnd-application-adoption --phase phase-1 --harness codex --session <private> (adoptionP1)
    Phase entry check exited 0.
    exit 0

    usage_capture.py check --milestone gnd-application-adoption --phase phase-1 --harness codex --session <private> --completed <private> (adoptionP1)
    Phase completion check exited 0 with 59 observed usage row(s).
    exit 0

    usage_capture.py check --milestone gnd-application-adoption --phase phase-1 --harness codex --session <private> (adoptionFix1)
    Phase entry check exited 0.
    exit 0

    usage_capture.py check --milestone gnd-application-adoption --phase phase-1 --harness codex --session <private> --completed <private> (adoptionFix1)
    Phase completion check exited 0 with 29 observed usage row(s).
    exit 0

    rules_check.py check --base cf581af66ceb6ddebc0a1a236ef104db2f304f43
    rules_check: .devtools/components/rules.json is missing
    exit 2

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_gnd_application_adoption.py -q
    ........................................................................ [ 98%]
    .                                                                        [100%]
    73 passed in 13.14s
    exit 0

    reach_gate.py phase --target origin/main --state .planning/milestones/gnd-application-adoption/notes/phase-1/reach-start.json --output .planning/milestones/gnd-application-adoption/notes/phase-1/reach-result.json --summary
    enforced cumulative: 0 obligations, 0 missing
    enforced local: 0 obligations, 0 missing
    exit 0

    uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
    WARN `--no-project` was provided, but no project was found
    exit 0

    uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base cf581af6 --strict
    WARN `--no-project` was provided, but no project was found
    search rules: no new findings
    changed against cf581af6 (cf581af): 30 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
    exit 0

    review_tool.py status .planning/milestones/gnd-application-adoption/notes/reviews/phase-1-r3
    reviewed: tests/test_gnd_application_adoption.py (.planning/milestones/gnd-application-adoption/notes/reviews/phase-1-r3)
    exit 0

    review_tool.py status .planning/milestones/gnd-application-adoption/notes/reviews/phase-1-r1 .planning/milestones/gnd-application-adoption/notes/reviews/phase-1-r2 .planning/milestones/gnd-application-adoption/notes/reviews/phase-1-r3
    reviewed: tests/test_gnd_application_adoption.py (.planning/milestones/gnd-application-adoption/notes/reviews/phase-1-r3)
    exit 0

    coders_tool.py check --base cf581af66ceb6ddebc0a1a236ef104db2f304f43 --pending <private-message>
    check: 2 commit(s) checked after cf581af66ceb6ddebc0a1a236ef104db2f304f43, 0 refused
    exit 0

## Boundary -- what this result did NOT establish

One reviewer is one reviewer. These are isolated examples at one pinned revision. They give no general guarantee about application equivalence, concurrent writes or live installations. The optional custom project rules check exited 2 because this project has no rules.json and is recorded as not run. Managed component checks remained active. Private usage checks cover the designated driver turns only. No trace gaps were reported. The owner delegated the spec ruling with auto=true on 2026-12-14 and authorized local work only.

## Refactoring review

None needed. The original fixture, recovery and candidate are separate. The caller still owns presentation and the test observes transitions outside the host. Sharing the extension fixture here would violate the independent phase boundary.

## Open questions

- Phase 2 must verify both predecessor revisions, the reservation change and installed adoption behavior, including a second request without an overwrite.
