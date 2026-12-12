---
milestone: agent-context-selection
station: phase-2
skill: "n/a -- repository development under dvtm:process-phase"
scope: phase-2
date: 2026-12-11
gates:
  - command: "ontology_admission.py --root . start --kind phase --target agent-context-selection/phase-02"
    exit: 0
  - command: "install.py --phase-readiness --root . --target origin/main"
    exit: 0
  - command: "reach_gate.py begin --target origin/main --state .planning/milestones/agent-context-selection/notes/phase-2/reach-start.json"
    exit: 0
  - command: "usage_capture.py arm --repo . --journal <private> --milestone agent-context-selection --phase phase-2"
    exit: 0
  - command: "usage_capture.py check --repo . --journal <private> --milestone agent-context-selection --phase phase-2 --harness codex --session <private>"
    exit: 0
  - command: "usage_capture.py check --repo . --journal <private> --milestone agent-context-selection --phase phase-2 --harness codex --session <private> --completed <private>"
    exit: 0
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_agent_context.py tests/test_handoff.py tests/test_sync.py::test_both_examples_deliver_the_handoff_skills_with_the_script_they_share tests/test_plugins.py::test_the_plugins_are_what_a_build_writes tests/test_plugins.py::test_no_text_points_into_a_synced_copy -q"
    exit: 0
    output: "319 passed in 339.26s (0:05:39)"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base origin/main"
    exit: 0
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged"
    exit: 0
  - command: "reach_gate.py phase --target origin/main --state .planning/milestones/agent-context-selection/notes/phase-2/reach-start.json --output .planning/milestones/agent-context-selection/notes/phase-2/reach-report.json --summary"
    exit: 0
  - command: "review_tool.py status .planning/milestones/agent-context-selection/notes/reviews/phase-2-r2"
    exit: 0
  - command: "coders_tool.py check --base 88f97e9f7585c7c1470ea7254ff2fc61b1f3853c --pending <message>"
    exit: 0
  - command: "bin/dvt-python skills/components/scripts/components_index.py changed --base 88f97e9f7585c7c1470ea7254ff2fc61b1f3853c --strict"
    exit: 0
  - command: "bin/dvt-python skills/components/scripts/components_index.py changed --base e8a4932409eeb6e0971d8014c8cceaa118018bbf --strict"
    exit: 0
  - command: "reach_gate.py phase --target origin/main --state .planning/milestones/agent-context-selection/notes/phase-2/reach-start.json --output <private> --summary"
    exit: 2
  - command: "reach_gate.py phase --target origin/main --state .planning/milestones/agent-context-selection/notes/phase-2/reach-start.json --output <private> --summary"
    exit: 1
  - command: "git diff --cached --check"
    exit: 0
  - command: "cmp skills/dev-handoff/scripts/handoff.py plugins/dvtm/skills/dev-handoff/scripts/handoff.py"
    exit: 0
  - command: "cmp skills/dev-handoff/scripts/handoff.py plugins/dvtp/skills/dev-handoff/scripts/handoff.py"
    exit: 0
  - command: "usage_capture.py arm --repo . --journal <private> --milestone agent-context-selection --phase phase-2"
    exit: 0
  - command: "usage_capture.py check --repo . --journal <private> --milestone agent-context-selection --phase phase-2 --harness codex --session <private>"
    exit: 0
  - command: "usage_capture.py check --repo . --journal <private> --milestone agent-context-selection --phase phase-2 --harness codex --session <private> --completed <private>"
    exit: 0
  - command: "git diff --cached --check"
    exit: 2
  - command: "git diff --cached --check -- . ':(exclude)*.patch'"
    exit: 0
slow_cadence:
  command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests -q"
  trigger: "Main CI at milestone close or explicit owner request"
  reason: "Direct and impacted controls selected for this phase. No historical replay."
evidence:
  - path: .devtools/components/COMPONENTS.md
    sha256: f26a6581df73c27fbd8e3f87ea6a88375ffe06a97f5f0e3b3637b5c1b7b21cf5
  - path: .devtools/components/decisions/9d52d692b5ac4887814533e1a1ea49c6.json
    sha256: ee87de9aa4f8075baaf523030f947e226a630e89f0b91d29cb2e3e8f5d345245
  - path: .devtools/components/modules/skills.md
    sha256: 6a639266e329f5a207f2cdbdd77d9478a5bb83d9630aeb0b5bf401d1f12cdbc5
  - path: .devtools/components/receipts/1d750023a2c4494c8432926e00dc0358.json
    sha256: aea0e6b5b06b6a05bc3a378c24488a552dcd94ce4c00eb0e79ceb1186b8e8b0d
  - path: .devtools/components/receipts/5cd2e349060c414986dfab8baee0f7b9.json
    sha256: a0ab6ecd64a0b57b460340687c920f1f86d06816ac0415e58258ca5e07e32d85
  - path: .devtools/components/receipts/9439002806424d29b39d662c457d4635.json
    sha256: 24b2a54c6327a6e442b603ab4869d8f948cc390aae9111f87a1594a3e5658fe5
  - path: .devtools/components/receipts/c19dd26953ba489dbb6ad8ad8d364e73.json
    sha256: 16f16cbb0cdc424b19c97b6b8bbaf7927a902ee73d6f28220304424ee1f721c3
  - path: .devtools/components/receipts/cb280e68ccde47dc867eb067cfae58b3.json
    sha256: 526a82b83f570d4a172397a34f9f1592e27f4c8c114f08704f57f4b78d22df9b
  - path: .devtools/components/receipts/d9c1c83ca19c499d80036c1cff5419a4.json
    sha256: 704712668943e3c7bb32a32ba81608a9b202a3043740e3e1305525ff61db2ce2
  - path: .devtools/reach-evidence.json
    sha256: ca1be414b0707b99191ca42645aa100f4fc6ae0e7c8fe06e4a15ca88fc84460d
  - path: .planning/milestones/agent-context-selection/notes/auto-intake.md
    sha256: b46e4a5807745ca741bffd56bb9fc2ee2c2f4a8dc3e8f113e0dab9b081a1cea7
  - path: .planning/milestones/agent-context-selection/notes/phase-2-gate.md
    sha256: d9b85ad16cdea6dcacd25945db62a736bf9e21b24fcfcb8f3b69aaa32a221cbe
  - path: .planning/milestones/agent-context-selection/notes/phase-2-spec.md
    sha256: 14c04bfd8c7af942baacd60fc4f31d4e12bf92caf517429c9f1b7a644b79600c
  - path: .planning/milestones/agent-context-selection/notes/phase-2/admission.json
    sha256: c9498af13185f960cf4701c1f6d8372b607351f4102b127b34783116d8d5d09b
  - path: .planning/milestones/agent-context-selection/notes/phase-2/capture.md
    sha256: daf535d88cbf2265b7bbb5747c6685ef2aac38b783ee93db4deb6b1840001100
  - path: .planning/milestones/agent-context-selection/notes/phase-2/reach-report.json
    sha256: 1fd7c88f3ed0907f147f9a5d3754945f7adf1ad8d4099901912d096fe2e5491f
  - path: .planning/milestones/agent-context-selection/notes/phase-2/reach-start.json
    sha256: 2d9f50bac466a38bb77cd371981bda3d290ecebe44fc86fd07c739d03c7f0d1c
  - path: .planning/milestones/agent-context-selection/notes/phase-2/readiness.json
    sha256: 69b2bbcb1a14c62d629a96fff4120c839d9a434d56f784bedfd47a9f3eecc7e2
  - path: .planning/milestones/agent-context-selection/notes/reviews/phase-2-r1/BRIEF.md
    sha256: cd4fbdc9adb212f1f0ea91b4d9d07c79eda25b5236b08a61b0e645900b53a23f
  - path: .planning/milestones/agent-context-selection/notes/reviews/phase-2-r1/FINDINGS.md
    sha256: 613bac0afdf023a45a839d5b8182fda4429720308c1551acfa09adfdc6d1bacb
  - path: .planning/milestones/agent-context-selection/notes/reviews/phase-2-r1/brief.json
    sha256: 99c2ba6639a8446fb38fb190f21416e8728dba8eccff3683f742fb1a8d537d01
  - path: .planning/milestones/agent-context-selection/notes/reviews/phase-2-r1/diff.patch
    sha256: 529fa71f1acc20890f1082bdf73f156fe86d3288cacf13a4348e39fa0e68dc77
  - path: .planning/milestones/agent-context-selection/notes/reviews/phase-2-r1/review.md
    sha256: 780fb61f7ead6e2bb1c58f4a29782afee5c921357604bec7842c332af410119b
  - path: .planning/milestones/agent-context-selection/notes/reviews/phase-2-r1/run.json
    sha256: ba5dcbf58bc0cc0ca0f94b2e095d43eace16748c0b1a1656015762f71469369b
  - path: .planning/milestones/agent-context-selection/notes/reviews/phase-2-r2/BRIEF.md
    sha256: 9ccc36df957bf9f134080d867c32c880e22953aadabe22889d8e59d856b7383f
  - path: .planning/milestones/agent-context-selection/notes/reviews/phase-2-r2/FINDINGS.md
    sha256: cbda01078636d9fdbe07ea02bcdd7d2aa2c6d46e9b4b36d9bfa90e4b5293a47c
  - path: .planning/milestones/agent-context-selection/notes/reviews/phase-2-r2/brief.json
    sha256: 14a935180f787bcfc9e80818c952a43b41cea71e0dbe1f3d261a924b6ec5c74e
  - path: .planning/milestones/agent-context-selection/notes/reviews/phase-2-r2/diff.patch
    sha256: ef39d3fd7d00e6b6847e3f6e60bf775fd5270da73e62e36a73665765ff3dc03c
  - path: .planning/milestones/agent-context-selection/notes/reviews/phase-2-r2/review.md
    sha256: 9014a81f854dddfeda881f66c46900a446393cbf4e537bd09b7c14e701e69ac8
  - path: .planning/milestones/agent-context-selection/notes/reviews/phase-2-r2/run.json
    sha256: 2f257f62afef838b4d311afef2e3b971d2fbd6d619ec9add5c347d5b262afdf6
  - path: .planning/milestones/agent-context-selection/notes/trial/trial-inputs.json
    sha256: 608351bbf10012e4b31678cbd1b36a81f9a06e75a7d5f1035b060535baa46431
  - path: devtools/PLUGIN_VERSION
    sha256: 462383ac1c1174e713ad78130cb5538502299bda38a07f05089a4e3a08b4f0e5
  - path: docs/handoff.html
    sha256: 7ae99eb9d71a3ce48746cf4f221b839e3c29a775ca7b144da452ef618f885a82
  - path: plugins/dvtm/.claude-plugin/plugin.json
    sha256: 19ad20de1b2b3c3b4c186de25fdfad0bb209a7aacd98ef2bee01c96fb8acc6c4
  - path: plugins/dvtm/skills/dev-handoff/SKILL.md
    sha256: b3049d5a80a8a69cb8ec910e80df43c245da849b03a37d19223411b702742f97
  - path: plugins/dvtm/skills/dev-handoff/references/handoff.md
    sha256: fc588ca0bd873cc1fcac440b710b4c6b1b1b1a664a479c888156995c67033136
  - path: plugins/dvtm/skills/dev-handoff/scripts/handoff.py
    sha256: 06924281b0c117007757c73ccefec2d8c847947e7ea2403ccf1e10c42610ceaa
  - path: plugins/dvtm/skills/dev-takeover/SKILL.md
    sha256: d25c2d2a36a378dcebd019b074cb171934820a728b6c0df378322f922d96f6fd
  - path: plugins/dvtp/.claude-plugin/plugin.json
    sha256: b7b3170d5b15202952fea277252b384640d57bac6219935671d74453ea83c593
  - path: plugins/dvtp/skills/dev-handoff/SKILL.md
    sha256: 56a8f1f82dd03feb607b86736f5bff1b7d2fdd5deba85979455f713b64520ee2
  - path: plugins/dvtp/skills/dev-handoff/references/handoff.md
    sha256: fc588ca0bd873cc1fcac440b710b4c6b1b1b1a664a479c888156995c67033136
  - path: plugins/dvtp/skills/dev-handoff/scripts/handoff.py
    sha256: 06924281b0c117007757c73ccefec2d8c847947e7ea2403ccf1e10c42610ceaa
  - path: plugins/dvtp/skills/dev-takeover/SKILL.md
    sha256: 4d79dab37506af0b87cdd6299831d0cb3c9ff0f53aa6829e3caa9aa674a5f035
  - path: skills/dev-handoff/SKILL.md
    sha256: 5124355c70013612261e5735089c932096e25c9920399174bb1e40f7767d1bd9
  - path: skills/dev-handoff/references/handoff.md
    sha256: 286b7e00d0e08ce304c522dfc41b9447e9199bc468ec686f90c0fff0bb6ebbff
  - path: skills/dev-handoff/scripts/handoff.py
    sha256: 06924281b0c117007757c73ccefec2d8c847947e7ea2403ccf1e10c42610ceaa
  - path: skills/dev-takeover/SKILL.md
    sha256: ba601b4c9cdbb6e472f8ea45f6c83e1c3dbed8f9c2897215ba0ef0aff59263f6
  - path: tests/test_agent_context.py
    sha256: 5b5bfb3f5aaee9c048489a91db3e18af0957a312ca6c1a24938d792e2395e80c
  - path: tests/test_handoff.py
    sha256: d6e11e467188a311899bd6792fcbed3e31a2d1ca437e90b3180c0048a7be9530
---

# C2 · Verified context at takeover

## What shipped

The pilot reads a transient companion against an independently supplied digest after the ordinary hand-off. Every invocation checks the note, inventory, checkout, evidence bytes and revision bindings. Lookups use inline evidence. The logical evidence labels never become file operations. The selected form hides only explicitly superseded informational status in an unambiguous chain within one scope and stream. Full context returns with an overflow reason if mandatory content cannot fit. Ordinary takeover ignores the companion.

The handoff.notes component now describes verification, selection and lookup. The original takeover evidence at lines 1332–1339 is unchanged. Both plugin copies match the source at local version 0.1.93. The source script adds 307 lines and removes 23, with 422 test additions and 104 prose additions. Descriptor checks, explicit refusal handling and redaction account for the extra product lines over the 170–280 estimate. Regression cases for the first review attempt pushed the tests over 360 lines. Pinning and refusal instructions added four lines beyond the prose estimate.

## Criteria and review

Before implementation 72 pilot CLI cases failed on missing options (pytest exited 1). The initial driver saw 295 tests succeed before the review repairs. The independent replay is below. Both C1 histories matched the original keys, including every reference and the earlier revision. Tests exercise deterministic JSON and text, UTF-8 boundary, one byte under, zero, lookup, ambiguous successors, both informational flags, mixed paths, redaction, wrong pins, stale inputs during readiness, legacy behavior, delivery and generated files. The trial input manifest pins the cases, source and controls. Evidence text alone changed from 2,404 to 1,996 bytes and from 2,342 to 2,166 bytes. Those counts omit all framing, note, inventory, references and model work.

Reach discovery found an unstaged change (exit 2) and missing replay evidence (exit 1). Redaction edits invalidated the earlier blobs. After regeneration the final report shows 23 cumulative obligations and 10 local obligations, zero missing in both. Evidence separates plugin assembly replay and CLI rejection from behavioral tests. Strict checks found no component warnings or entries to reread. The second phase-base index command below the primary gates is a retrospective check on a clean checkout of C1 at 88f97e9f. C1's original record lists the origin/main comparison only.

The first Gemini 4 Neon high response disclosed that the client had truncated the packet before the end marker. It reported CHANGES_REQUESTED but could not verify the packet. We retained the response and excluded this attempt from completed rounds. Local reproduction confirmed malformed JSON for an empty report, a mismatch between the portable path grammar and the reference, and a percent-encoded key visible in inline text. The repair serializes the merged object once, specifies all colons as invalid, and refuses a pilot if encoded keys would survive in required prose. This preserves unrelated instructions by requiring a clean source. The initial repair test run reproduced all three issues with 21 failures.

Gemini 4 Neon high via Antigravity CLI completed phase-2-r2 with APPROVE and no findings. The release status command exited 0. The packet was reduced to 155,606 bytes with the full authored skill, site and version changes, complete context tests, changes to the legacy tests, the phase spec and the relevant script including lines 1–245 and 1060 to the end. The adapter verified the end marker, served model, no tool actions, frozen brief and packet, and all source hashes. The reviewer checked retention, revision chains, status forks, byte budgeting, bindings, secret protection, defaults and documented flags by inspection. It did not execute gates, see the unchanged middle of the script or read the fixture files. Generated copies and administrative evidence were represented by digests. The coordinator checked delivery and exercised the original fixtures locally. The repair driver observed 40 targeted successes. Both measured turns completed with no unknown rows.

The product whitespace check exited 0. After adding the two frozen unified diffs, the same check exited 2 on context lines in those patches only. Preserving those bytes keeps both brief digests valid. The check excluding patches and the staged commit checks exited 0.

## Refactoring review

Refactors EXECUTED. The legacy and pilot paths share _takeover_report for readiness and _render_safety for safety output. read_inventory accepts checked bytes so the pilot can reuse verification without reopening an unchecked path. The ordinary path retains its file checks. The JSON output repair reuses _context_json. Legacy tests and direct comparisons with ordinary reports protect the existing behavior. The two source checks straddle readiness intentionally. Labels and file paths serve different purposes, so broadening the label rejection rule would require a contract decision. Moving the local stat import adds no behavioral coverage.

## Boundary

One reviewer is one reviewer. This is an opt-in pilot on a ready checkout with a trusted independent digest. Hosts without directory-relative no-follow opens cannot use it. The checks cannot decide whether a sender classified prose honestly. Verified source digests cover original bytes even when displayed keys are redacted. No recovery time, token savings, routing policy, adoption, release or publication is established. The topic branch still requires integration with the target before any trial.

## Open questions

- agent-context-selection C3 needs the dependency-update-routing R3 baseline, explicit owner trial authorization and a spend cap. All twelve slots remain unattempted. Use notes/trial/trial-inputs.json for the post-R3 binding.
- agent-context-selection C3 should revisit shared snapshot extraction, CLI parsing and the size of _context_events if the pilot survives the comparison. A negative outcome removes the path. Include a forced ASCII filesystem encoding with non-ASCII percent-containing text when assessing portability. The review raised this as an untested environment.

## Refuted premises

Successful CLI completion alone did not establish packet delivery. The phase-2-r1 response explicitly reported a missing end marker. The smaller phase-2-r2 packet had a matching marker. Ordinary key redaction also left encoded synthetic material visible in the initial pilot. The red controls and the repaired refusal document that failure.

## Gate output (verbatim)

    WARN `--no-project` was provided, but no project was found
    ........................................................................ [ 22%]
    ........................................................................ [ 45%]
    ........................................................................ [ 67%]
    ........................................................................ [ 90%]
    ...............................                                          [100%]
    319 passed in 339.26s (0:05:39)

    check: 1 commit(s) checked after 88f97e9f7585c7c1470ea7254ff2fc61b1f3853c, 0 refused

    {"hook": {"state": "managed", "detail": "active", "fix": ""}, "checks": {"index": {"configured": true, "installed": true}, "project_rules": {"configured": false, "installed": true}}, "reachability": {"state": "enabled", "source": "fa7dc5308443bc88264c4c340465f0d3b8dc01c7", "detail": "reachability: enabled in fa7dc5308443bc88264c4c340465f0d3b8dc01c7"}}

    {"action": "start", "id": "6fbc9a9ded643ca6c8f30009d79469b9e6741d96d94f70cf55614c5e3cb3e3df", "kind": "phase", "receipt_sha256": "6b3417ab803a24f060acc9f6394093d623246c1caea847916a7710216af804c3", "status": "admitted", "target": "agent-context-selection/phase-02"}

The released dvtm 0.1.91 scripts use bin/dvt-python. See the cited reach report for local and cumulative results. Private identifiers are redacted. Capture gaps are separate from the completed driver observation.
