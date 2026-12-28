---
milestone: automatic-token-attribution
station: phase-1
skill: "n/a -- repository development, not a run of a project workflow skill"
scope: phase-1
date: 2026-12-28
gates:
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_capture.py::test_automatic_turn_routing"
    exit: 1
    output: "2 failed, 2 passed in 1.56s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_capture.py::test_automatic_turn_routing"
    exit: 0
    output: "4 passed in 1.54s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_capture.py::test_automatic_attribution_branch"
    exit: 0
    output: "4 passed in 5.70s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_capture.py::test_automatic_attribution_planning"
    exit: 0
    output: "26 passed in 21.03s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_capture.py::test_automatic_attribution_model"
    exit: 0
    output: "8 passed in 5.20s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugins.py::test_automatic_attribution_guidance"
    exit: 0
    output: "1 passed in 0.04s"
slow_cadence:
  command: "bash devtools/ci_local.sh parity"
  trigger: "after installed behavior changes and at close on beast-3"
  reason: "Focused offline parity for the two installed packages"
evidence:
  - path: .planning/milestones/automatic-token-attribution/evidence/phase-1/attestation.json
    sha256: ed799e610916b1e764e5db0f4805289f22fe2e2dbaf1ca65e07bad26dfeb17da
  - path: .planning/milestones/automatic-token-attribution/evidence/phase-1/verification.json
    sha256: b0206eb9448bc104c420bbd9931c50b4a1b34b77e1510717dc2c3de943c48437
  - path: .planning/milestones/automatic-token-attribution/notes/automatic-token-attribution-plan.md
    sha256: 841d32942bf4fb89826e1a955cd577f7b180309fbbf78e86ddbe578239adcdba
  - path: .planning/milestones/automatic-token-attribution/notes/phase-1-REACH-START.json
    sha256: 0cdb3287f60c90c8cfedbc10bfdafe93b8510416a66424bcdd3dc10325d426bf
  - path: .planning/milestones/automatic-token-attribution/notes/phase-1-approval.json
    sha256: 24c7eb06ffe39af18cd91399bff027ee7524ac5810f83055fbd3529527c21b9b
  - path: .planning/milestones/automatic-token-attribution/notes/phase-1-first-replay.md
    sha256: 6fee8a3e6762710ba859a4f40583c2400da18047313f4b72be39273c0fa1e745
  - path: .planning/milestones/automatic-token-attribution/notes/phase-1-progress.json
    sha256: 3a61144f7458847264013da1c924ea8e4c2262303cd25637c6a2dc2384c04634
  - path: .planning/milestones/automatic-token-attribution/notes/phase-1-ruling.md
    sha256: 67154341c737cff00ac3840a8d12bbc98f78fc756b96f4afe4ed83cc346954f8
  - path: .planning/milestones/automatic-token-attribution/notes/phase-1-spec.md
    sha256: fd71a5d9ebda18e13549e4341bfb06c792e43ef9358c8fd4a8effceb949e03ea
  - path: .planning/milestones/automatic-token-attribution/notes/reviews/phase-1-r1/BRIEF.md
    sha256: 5b202a6dd9c32a8a05696e23b62474aca5abbfcbe212c66a5a5abc5c6811ae72
  - path: .planning/milestones/automatic-token-attribution/notes/reviews/phase-1-r1/FINDINGS.md
    sha256: 4d9bc0dea997228fdc0d8ee37e3855dc5be6ed5e483ce323091a622b1d9560d6
  - path: .planning/milestones/automatic-token-attribution/notes/reviews/phase-1-r1/brief.json
    sha256: dbe145a00be6013f844ec1e83c687b0a7144c958aac02d0f20ebe7ef48162bcf
  - path: .planning/milestones/automatic-token-attribution/notes/reviews/phase-1-r1/diff.patch
    sha256: 327513f204ba1f3b199b69ad20f42fdd51b29f3b9daefee4f7f4a8acfb246fd6
  - path: .planning/milestones/automatic-token-attribution/notes/reviews/phase-1-r1/review.md
    sha256: b21236c887d4cb4aaac1acdec583cbb1facb8e68189b3e40fb0c934d8d773a54
  - path: .planning/milestones/automatic-token-attribution/notes/reviews/phase-1-r1/run.json
    sha256: 1cec468b51f6a5c0f0837fb7ec2c69955bef9a3be8bcd622784bfa937ec8c1b6
  - path: .planning/milestones/automatic-token-attribution/notes/reviews/phase-1-r2/BRIEF.md
    sha256: c5a833d84f7449b5b876f3e073533528a9e448f91a28075c211d642de1885a7a
  - path: .planning/milestones/automatic-token-attribution/notes/reviews/phase-1-r2/FINDINGS.md
    sha256: e2c45874453275a988201c97023ef67b55f4a0c3c49d5acc5eea1c1022f8f5da
  - path: .planning/milestones/automatic-token-attribution/notes/reviews/phase-1-r2/brief.json
    sha256: 9865316e0fd5b3fe1cee0a5083c10120f923528bc24518e1ac889f19447e9da5
  - path: .planning/milestones/automatic-token-attribution/notes/reviews/phase-1-r2/diff.patch
    sha256: 75f66fd163beac09e44eaa890ae4e98c2c7e45c4d90bb16b705578440d685bd6
  - path: .planning/milestones/automatic-token-attribution/notes/reviews/phase-1-r2/review.md
    sha256: 0d869c9ee5d11aab7c82cdee0032fc46b47e0e2b8e9f337d257a5785fcdeb9f0
  - path: .planning/milestones/automatic-token-attribution/notes/reviews/phase-1-r2/run.json
    sha256: ce835e9a170e46a62f9eba0536b6338d7902fee7ef62c4128b526e1bea88cd24
  - path: .planning/milestones/automatic-token-attribution/notes/reviews/phase-1-r3/BRIEF.md
    sha256: f0ea3a93422d9abb52d1c4259825aa09d98b4e5d8693fa89d0e77fc27e3fbb28
  - path: .planning/milestones/automatic-token-attribution/notes/reviews/phase-1-r3/FINDINGS.md
    sha256: 3a8f19ffed25f308104e6815a7ea45fa2661e70b41e08070e2572f9a80402769
  - path: .planning/milestones/automatic-token-attribution/notes/reviews/phase-1-r3/brief.json
    sha256: 7687b3145cef59a43d173293079d0956af8486e22d5ca68672c4d0ba08026229
  - path: .planning/milestones/automatic-token-attribution/notes/reviews/phase-1-r3/diff.patch
    sha256: befc180e99acb4c7f5d67a2aabd37b7565518d0308c559c1cb261b851818b5d3
  - path: .planning/milestones/automatic-token-attribution/notes/reviews/phase-1-r3/review.md
    sha256: 62bd08774e69ac1e0bcbb3d63e29c7f00f0d801eceb69ecf9efc01e24b3525a0
  - path: .planning/milestones/automatic-token-attribution/notes/reviews/phase-1-r3/run.json
    sha256: b3739940b61fb0f412a0fb046ee7e085e347731da0c34857a40ef32aa51ec12e
  - path: .planning/milestones/automatic-token-attribution/notes/reviews/phase-1-r4/BRIEF.md
    sha256: 30404ca4a3a5ac7ba0d9ff956df388a570388472428e35396936cfb0ff8e13f7
  - path: .planning/milestones/automatic-token-attribution/notes/reviews/phase-1-r4/FINDINGS.md
    sha256: 7a34f00324b5e187d71194a8940d87d6975abdd5c844eedc8b8ad0d395791626
  - path: .planning/milestones/automatic-token-attribution/notes/reviews/phase-1-r4/brief.json
    sha256: 702a70043e00c68e0e78c6eed4a823329df98109e577c95dac5e648d02d08a6c
  - path: .planning/milestones/automatic-token-attribution/notes/reviews/phase-1-r4/diff.patch
    sha256: 94f39137ea45b19d8c49278276107e09f841c56b7e4ea998d31a91ae54cb251e
  - path: .planning/milestones/automatic-token-attribution/notes/reviews/phase-1-r4/review.md
    sha256: 7472b9ee41f97e35138e70e7c28116069101071282b51adcb092b4afc2f831ec
  - path: .planning/milestones/automatic-token-attribution/notes/reviews/phase-1-r4/run.json
    sha256: 51ffd0a9612546a86b64de9d63315f9aed0e66e5ee961d597641326e0d8dd322
  - path: .planning/milestones/automatic-token-attribution/notes/reviews/phase-1-r5/BRIEF.md
    sha256: 28423cf0693905c1bf86e1937cf3e03266d540f0bc4abd45bd10c0b720fa1bdd
  - path: .planning/milestones/automatic-token-attribution/notes/reviews/phase-1-r5/FINDINGS.md
    sha256: 68d72621b375fb5b8d8889768b949fad14daf8ceff1b659c0681d39f8f1b9f70
  - path: .planning/milestones/automatic-token-attribution/notes/reviews/phase-1-r5/brief.json
    sha256: babccd08ef8d92d0181856b2ce95b00d472c7fd2c2b26b463c7ddf6e7c1432db
  - path: .planning/milestones/automatic-token-attribution/notes/reviews/phase-1-r5/diff.patch
    sha256: dfa6ee7af3935f4e1d5be27eed4a6df676e8fb1a9dd5218b5a96714ae7fd3494
  - path: .planning/milestones/automatic-token-attribution/notes/reviews/phase-1-r5/review.md
    sha256: f00b6dd202939ed58fefccd3dbad12ada758bd4a4d1c986e2eac744b7cb3f8d4
  - path: .planning/milestones/automatic-token-attribution/notes/reviews/phase-1-r5/run.json
    sha256: d340e71529548ffa919a1c6b54fbb7278951fdf171e2d1e14fceb0cead6ad4ce
  - path: .planning/milestones/automatic-token-attribution/notes/reviews/phase-1-r6/BRIEF.md
    sha256: 790bceef99d5aec17da5108de57162d6e18baafaa051263cea1034ef67447cb8
  - path: .planning/milestones/automatic-token-attribution/notes/reviews/phase-1-r6/FINDINGS.md
    sha256: cbda01078636d9fdbe07ea02bcdd7d2aa2c6d46e9b4b36d9bfa90e4b5293a47c
  - path: .planning/milestones/automatic-token-attribution/notes/reviews/phase-1-r6/brief.json
    sha256: a0d48847e03c4cf2293d4d3c208afb165ad32d449edb8ed652355edf82e1a2cb
  - path: .planning/milestones/automatic-token-attribution/notes/reviews/phase-1-r6/diff.patch
    sha256: 50d0994e286cf3668aa99bbb570bc980938575d7848053ad40c135060f84cf5e
  - path: .planning/milestones/automatic-token-attribution/notes/reviews/phase-1-r6/review.md
    sha256: 8a974dc67275bdeacb3887c06030d7cf2d50c65532c61dc4c506aa10a09379dc
  - path: .planning/milestones/automatic-token-attribution/notes/reviews/phase-1-r6/run.json
    sha256: a08c57461c95bf6be9135003d6fd902e45e356faa92299a3a570c3a76d3353ce
---

# Claim

The submit hook in both packages selected other/phase-2 over reader/phase-1 for the immutable example. Each replay credited one observation, zero driver observations, 30 fresh input and 10 cached input. Codex reported five known output tokens. Claude Code reported one unknown output row under the owner amendment. The first replay began 3 minutes 48 seconds into implementation. See notes/phase-1-first-replay.md for the original failure and the accounting control.

## What shipped

Tested revision bc307d3d343841e1547aa026cd5977e473f2eb5b. The GND model owns five decisions. usage_capture.py resolves safe planning settings, named requests and eligible branch approvals before counting distinct targets. A missing spec leaves the open named milestone. In conflicting or unsafe cases the observation stays in the project total. The packaged guidance and both site pages describe the limits. No provider settings changed.

## Gate output (verbatim)

```text
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_capture.py::test_automatic_turn_routing
2 failed, 2 passed in 1.56s
exit 1

uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_capture.py::test_automatic_turn_routing
4 passed in 1.54s
exit 0

uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_capture.py::test_automatic_attribution_branch
4 passed in 5.70s
exit 0

uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_capture.py::test_automatic_attribution_planning
26 passed in 21.03s
exit 0

uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_capture.py::test_automatic_attribution_model
8 passed in 5.20s
exit 0

uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugins.py::test_automatic_attribution_guidance
1 passed in 0.04s
exit 0
```

The driver ran all project gates on beast-3. GND 0.8.0 validation, code generation and conformance exited 0 for the final model. Every named phase command above was repeated on the committed revision. In both installed copies, the controls changed attribution by reversing then restoring requirements, including pre-spec, prose, closure and phase completion. Direct calls alone are insufficient.

```text
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_capture.py tests/test_plugins.py -k automatic --tb=short
47 passed, 604 deselected in 53.93s
exit 0

bash devtools/ci_local.sh parity
plugin parity: 8 solo, 12 dual, 208 paths, 61 executable pairs, 0 skipped, sha256=93ba832b02b2becfc734a1300fe003f9096308533da0e08e2fad0d59bc743d7a
exit 0
```

Each reproduction wrapper ran against the reviewed implementation before repair. The final selectors retain the underlying cases and remove the duplicate wrappers.

```text
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_capture.py::test_automatic_review_findings --tb=short
14 failed in 2.53s
exit 1
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_capture.py::test_automatic_round_two --tb=short
6 failed in 2.09s
exit 1
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_capture.py::test_automatic_round_three --tb=short
6 failed in 1.47s
exit 1
```

Build, export comparison, strict index, milestone workflow verification with the staged scope, staged checks and final reach replay each exited 0. Reach checks required refreshed dispositions after source changes. There were 17 local and two cumulative obligations. Each build replay establishes packaging only. The interim comparison e8b34ba4..17d6d501 exited 1 because reach treated the earlier review as the PR target. Use main as the cumulative target and the retained phase anchor for local replay.

```sh
uv run --no-project --python 3.11 python devtools/build_plugins.py --check
uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base "$(git merge-base main HEAD)"
python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
python plugins/dvtm/skills/components/scripts/components_index.py workflow-check --workflow milestone --target automatic-token-attribution/phase-01 --verify-stdin --scope-from-index < ../queries.json
python skills/commit-checks/scripts/check.py --staged
python "$S/commit-checks/scripts/reach_gate.py" phase --target main --state .planning/milestones/automatic-token-attribution/notes/phase-1-REACH-START.json
python skills/commit-checks/scripts/check.py --range main..HEAD
```

The private controller verified live entry and completed observed usage for each editing turn. Two launches were refused before session entry or any edit. A later launch completed. No failure was treated as an observation. The operator assembled measured fragments, refreshed model projections, package exports, index and reach evidence, and ran verification. The outer Desktop coordination was outside the measured implementation journal.

## Refuted premises

The first spec incorrectly assumed a Claude assistant transcript counter could establish output for a replay. The reader deliberately leaves output unknown. The owner amended §8 after the first failing proof. A second mistaken assumption was that the initial Boolean helper would be recognized as a multifact rule. Staged checking refused it. The installed rule projection now returns a set of supported operations for the supplied facts. A clean static check alone cannot establish that the rules affect behavior.

## Independent review

Fable 5.2 at high effort requested changes at 402d718b, e8b34ba4 and 17d6d501. Review 1 reported seven findings. Review 2 reported three residuals, zero of three caused by the prior repairs. Review 3 reported four findings. Two of four came from the last repair, a separator regression and direct lookup of required keys. The checked-item failure and initial skill-word boundary existed at e8b34ba4. The maximum impact remained blocking. The same-seat series 7, 3, 4 had no two consecutive flat or rising rounds. See the ledgers for reproductions, repairs and retained controls. Review 1 used local in-memory Python probes despite a read-only brief. All driver tests and reproductions ran on beast-3. Later briefs explicitly disallowed executing project code.

Review 4 at 6bb48834 returned four findings. Three included a regression since the preceding repair and triggered the stop. The owner authorized a single fresh verification of the tested commit after code repairs. See notes/phase-1-final-verification.md. The driver compared both versions on beast-3 and checked all 46 review file digests.

```text
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_capture.py::test_automatic_attribution_planning tests/test_plugins.py::test_automatic_attribution_guidance -k 'r4 or guidance' --tb=short
7 failed, 20 deselected in 1.46s
exit 1
7 passed, 20 deselected in 2.18s
exit 0
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_capture.py -k automatic --tb=short
4 failed, 42 passed, 330 deselected in 35.41s
exit 1
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_capture.py::test_automatic_attribution_planning -k 'r4-F3' --tb=short
2 failed, 24 deselected in 0.97s
exit 1
```

The first home-path guard broke four prior tilde cases. A bounded argument check now distinguishes these wrappers from multiple paths. All retained cases ran in the final selection above. No additional usage was attributed for formatting alone.

Review 5 at a4dd9f6f confirmed the four repairs. Its single blocking finding also reproduced on 6bb48834. Both packages credited a marked command ending in a colon to reader. All 53 hashes matched. The owner authorized an additional verification with a nine-review limit. See notes/phase-1-extra-verification.md. The repair at d50c4e9a normalizes each part of the workflow name separately. The tests cover both packages and combine prefixes, wrappers, separators and controls for ordinary files.

```text
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_capture.py::test_automatic_attribution_planning -k r4-F1 --tb=short
2 failed, 24 deselected in 1.01s
exit 1
```

The repaired cases ran in the planning gate above. Review 6 at bc307d3d covered all 60 files with matching hashes. Fable 5.2 high returned APPROVE with no findings. In the reviewer’s examples ~/review-pr~:4 reads as a path with a line number and /_components reads as a workflow token. Those two lexical ambiguities have no specified contrary outcome. The range main..bc307d3d exited 0. Live delivery remains outside this review.

Index triage rejected sync.copies entry_paths as a runtime dependency because the standalone hook has only its paired accounting reader. The hook adapts its layout checks. Reject phase.codex_gate scope_violations, which checks edits rather than file spelling. Adapt coders.capture automatic_scope by extracting branch_scopes and reuse the canonical approval facts from phase.state without invoking its enforcement path.

The driver checked coders.capture and subsystem.measured_turn, refreshed the module map and retained the single hook implementation for both packages. The strict changed index and coder checks exited 0 at the tested commit. Pending after the record commit, run both again on the resulting HEAD.

```sh
python plugins/dvtm/skills/components/scripts/components_index.py changed --base 901b424b435684d9e2c6f0f1aa478eb061439419 --strict
python "$S/coders/scripts/coders_tool.py" check --base 901b424b435684d9e2c6f0f1aa478eb061439419
```

## Refactoring review

The original lookup mixed parsing, evidence reads and rule selection. Shared bounded readers and a single rule projection now separate those concerns. Both installed copies use the same source. Reversal controls show the projected facts change the frozen assignment.

## Size

Measured by phase_tool.py status --planning from 301a0487bc0d8d5400c3dec2e227a15c190e8443 to bc307d3d343841e1547aa026cd5977e473f2eb5b in data.estimate_actual.

|Category|Estimated additions|Observed|
|---|---|---|
|source|160–460|1034|
|tests|240–640|722|
|fixtures|2–80|2|
|generated|300–1000|716|


## Boundary

The evidence covers disposable repositories and synthetic events. Native delivery remains unverified. Version compatibility, restoration and review binding belong to phases 2 and 3. No live activation, external publication or release.

## Open questions

cost-source — next planning decision or close. Source grew by 1034 lines against 460. Reach dispositions contributed 323 lines, GND data 266, the hook 356 and the remaining metadata, pages and guidance 89. Limit later additions to the existing binding and review consumers, reuse the same installed replay fixture and retain the required version matrix.

At close reconcile the first example's output expectations with the owner amendment for Claude transcripts.
