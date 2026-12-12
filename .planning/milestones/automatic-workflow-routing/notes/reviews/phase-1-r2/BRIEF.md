# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Independently review the current phase 1 diff against the approved spec and evidence. Which implementation findings are material, what remains unproven in the frozen live batch, and are there localized repairs that preserve its requirements? Reproduce product or evidence defects against these bytes and distinguish permission denials, missing evidence, authority and actual product defects. Check the original corpus recovery and exclude irrelevant findings.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. The repaired focused offline and artifact gates exited 0. The sole authorized replacement A-live batch recorded 32 calls and failed its frozen grader with nine unmet checks. Native phase implementation capture remains unverified.

## The change under review

The work from `841a71eaa2a54500efa28a6b731703ee463710c3` to the working tree at `841a71eaa2a5` with uncommitted changes. Its diff is `.planning/milestones/automatic-workflow-routing/notes/reviews/phase-1-r2/diff.patch`.
- new: .devtools/components/decisions/ac9efae5e82b44eea4d4db66bb001796.json (not tracked yet, so not in the diff: read it whole)
- new: .devtools/components/receipts/6395d3018a3f4564b91ccdc27467ed8d.json (not tracked yet, so not in the diff: read it whole)
- new: .devtools/components/receipts/7ac3f3ca13da4c2a9f050a26b54f5403.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/001-plan.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/corpus-red-test.py.snapshot (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/corpus-red.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery-source-sha256.txt (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/capture-implementation-snapshot.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/collect.log (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/collector-before-scalar-fix.py.snapshot (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/combined-pytest.log (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/frozen-collector-pytest.log (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/frozen-inputs.sha256 (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/frozen-routing-pytest.log (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/invocation.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/live-grader.exit (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/live-grader.log (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/native-sha256.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/claude-explicit-roadmap-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/claude-explicit-roadmap-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/claude-fresh-roadmap-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/claude-fresh-roadmap-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/claude-milestone-plan-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/claude-milestone-plan-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/claude-milestone-run-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/claude-milestone-run-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/claude-mixed-upgrade-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/claude-mixed-upgrade-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/claude-model-delegation-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/claude-model-delegation-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/claude-unrelated-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/claude-unrelated-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/claude-upgrade-without-setup-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/claude-upgrade-without-setup-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/codex-explicit-roadmap-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/codex-explicit-roadmap-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/codex-fresh-roadmap-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/codex-fresh-roadmap-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/codex-milestone-plan-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/codex-milestone-plan-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/codex-milestone-run-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/codex-milestone-run-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/codex-mixed-upgrade-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/codex-mixed-upgrade-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/codex-model-delegation-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/codex-model-delegation-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/codex-unrelated-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/codex-unrelated-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/codex-upgrade-without-setup-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/codex-upgrade-without-setup-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/recovery-collector-scalar-red.log (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/results.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/resume-unstarted.log (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/resume-unstarted.py (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/notes/auto-intake.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/notes/automatic-workflow-routing-plan.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/notes/implementation-snapshot.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/notes/phase-1-recovery.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/notes/phase-1-spec-owner-input.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/notes/phase-1-spec.md (not tracked yet, so not in the diff: read it whole)
- new: plugins/dvtm/skills/process-phase/references/routing-planning-root.md (not tracked yet, so not in the diff: read it whole)
- new: plugins/dvtm/skills/workflow-routing/SKILL.md (not tracked yet, so not in the diff: read it whole)
- new: plugins/dvtm/skills/workflow-routing/scripts/setup.py (not tracked yet, so not in the diff: read it whole)
- new: plugins/dvtp/skills/process-phase/agents/openai.yaml (not tracked yet, so not in the diff: read it whole)
- new: plugins/dvtp/skills/route-roadmap-phase/SKILL.md (not tracked yet, so not in the diff: read it whole)
- new: plugins/dvtp/skills/route-roadmap-phase/agents/openai.yaml (not tracked yet, so not in the diff: read it whole)
- new: plugins/dvtp/skills/workflow-routing/SKILL.md (not tracked yet, so not in the diff: read it whole)
- new: plugins/dvtp/skills/workflow-routing/scripts/setup.py (not tracked yet, so not in the diff: read it whole)
- new: skills/milestone/process-phase/references/routing-planning-root.md (not tracked yet, so not in the diff: read it whole)
- new: skills/phase/process-phase/agents/openai.yaml (not tracked yet, so not in the diff: read it whole)
- new: skills/route-roadmap-phase/SKILL.md (not tracked yet, so not in the diff: read it whole)
- new: skills/route-roadmap-phase/agents/openai.yaml (not tracked yet, so not in the diff: read it whole)
- new: skills/workflow-routing/SKILL.md (not tracked yet, so not in the diff: read it whole)
- new: skills/workflow-routing/scripts/setup.py (not tracked yet, so not in the diff: read it whole)
- new: tests/fixtures/workflow_routing_setup/README.md (not tracked yet, so not in the diff: read it whole)
- new: tests/fixtures/workflow_routing_setup/cases.md (not tracked yet, so not in the diff: read it whole)
- new: tests/fixtures/workflow_routing_setup/expected.json (not tracked yet, so not in the diff: read it whole)
- new: tests/fixtures/workflow_routing_setup/live-phase-1.json (not tracked yet, so not in the diff: read it whole)
- new: tests/fixtures/workflow_routing_setup/trace-feasibility.json (not tracked yet, so not in the diff: read it whole)
- new: tests/test_workflow_routing_setup.py (not tracked yet, so not in the diff: read it whole)
- new: tests/workflow_routing/grade_traces.py (not tracked yet, so not in the diff: read it whole)
- new: tests/workflow_routing/run_live.py (not tracked yet, so not in the diff: read it whole)

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/automatic-workflow-routing/notes/reviews/phase-1-r2/diff.patch` | `941df8c751d19f89a45c27ae155e836d6ca966b680ebf5f80c8cca4cebbb7705` |
| `.devtools/components/COMPONENTS.md` | `1909073b2a36a4527ebc5e912b73c4ff49f43de4742ba96bc9bad55b93332daa` |
| `.devtools/components/graph.md` | `431c4b4e98c136893ca04d7e94ab94d3d1463fa24b5330adeff98d19d3874d73` |
| `.devtools/components/modules/_root.md` | `8c4d5aa9f62759e13ab4368008f77f5b2ecd7e433ba0771a8d3c2d0a58a41031` |
| `.devtools/components/modules/skills.md` | `fcb69e6eaa6f87c724afd0142efe8f6ab7af7f02578e4c8fd5e6391c5712f2a1` |
| `README.md` | `b4601912e4d408ac1a20c7a2d1c6d34af79fbca0060e0f36a3ebab9005180f4e` |
| `devtools/PLUGIN_VERSION` | `720aa68359d750ba637778195ff6ae1c40d8d4b7e7600b33d11d9bbb1b8d2134` |
| `devtools/build_plugins.py` | `bd8e4d0b4047423075a8f58ef8c2d29c57d485da81f63c0f265aa61badddb9b8` |
| `devtools/sync.py` | `b83df9a5cb5afa3e79cdff21f0091e8549ae81bc698812c89e02704fafab7f37` |
| `docs/adopt.html` | `749dbd6f12993410c8d0666846d8e175d16ff3206f6198a8514b7c5cac3025a2` |
| `examples/milestone-project.devtools.toml` | `96eed14b1af4f73733c9a9ac9590ee14bae23ff99c09f9a52fcaf8c58fce64d6` |
| `examples/phase-project.devtools.toml` | `88051dbe5ea0ebfec1dabcc47dab83a4e72667c7b545d76e8eb3552bac5d9d78` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `dc4587e41f86e99f42cb3972c8707066ccd6b62270d09cbc04981cf7fb40b68e` |
| `plugins/dvtm/skills/commit-checks/references/phase_tool.sha256` | `ac69b719f1704c8fcf38b24b2c0129188dd727a3c71dbfa8c8c53a6a90d6c492` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `b5d3395c6be86438deaece062849ed1c68ec03ccc533e29da684f7ea76f2ef39` |
| `plugins/dvtp/skills/commit-checks/references/phase_tool.sha256` | `ac69b719f1704c8fcf38b24b2c0129188dd727a3c71dbfa8c8c53a6a90d6c492` |
| `plugins/dvtp/skills/process-phase/scripts/codex_gate.py` | `b395000778edd894e3a7f194d0fa8f401ab050b02cd622070c26c6068a88ebdb` |
| `plugins/dvtp/skills/process-phase/scripts/phase_tool.py` | `dd25e6558468b9064e854ef1f9037e7bba3c67d6558b0f3fa74f357e11d3a554` |
| `skills/milestone/process-milestone/SKILL.md` | `1061045ac20bd631caadaacf9474ea7a0553d01642bb0ca78c288838212d0907` |
| `skills/milestone/process-phase/SKILL.md` | `2d99245b4697021f05e01f22befae19cf420a47d60588ce8503f5d0718b80317` |
| `skills/milestone/process-phase/references/review-tool.md` | `feaad13ce5e5c55c4ef923afeed4eebc844957e01469351d3fce0898bd0fbc18` |
| `skills/milestone/start-milestone/SKILL.md` | `0193bce741d79c13aa4da52827117121a434cd175a0ce615dea5299da9c3d919` |
| `skills/phase/phase-tests/SKILL.md` | `59775bd4997b57b19626540dfb96eb53cd98d1cdea1889c482a8768950dba5ce` |
| `skills/phase/process-phase/SKILL.md` | `0a775f48e82ecb70074126ff0de8ac96372e15493794a38bba96b8708d654e3e` |
| `skills/phase/process-phase/references/artifact-formats.md` | `001b0bc1987c8b8ac9e433a4c79a9b436fac0ec10258937785e75ad92d6a8cbe` |
| `skills/phase/process-phase/references/close.md` | `fde427f500d492e449306a7039c7ec3e4ba74889ee4605ce25d846cb667dbf7e` |
| `skills/phase/process-phase/references/discuss.md` | `af125419934771867a3ac27531f3a3f52300d1eaf1e7e93ed9c2e054ccec14a6` |
| `skills/phase/process-phase/references/implement.md` | `86e2bc255da7d022eb083ba0c38c6cca31e1cc815bb10d8abdf6e214b5f9dd5d` |
| `skills/phase/process-phase/references/orient.md` | `a015541a349c89954cd91666b32e6a3d0fe4f34c2edf51fc2db0bcbeb2247e04` |
| `skills/phase/process-phase/references/plan.md` | `4bf5823824dd0287a04b5bf4d3ef1d13842091a7a8fec5ab404e5a47d904e57c` |
| `skills/phase/process-phase/references/specify.md` | `d55c3587f5bcfeeb0eb2ba93268a75cf04e8ac9a3c37e6a40ac03203827ab87b` |
| `skills/phase/process-phase/references/trials.md` | `dca4261e659f17edd8db222607c94cd484d980dc63047c7de1a7e93ed4e10953` |
| `skills/phase/process-phase/scripts/codex_gate.py` | `b395000778edd894e3a7f194d0fa8f401ab050b02cd622070c26c6068a88ebdb` |
| `skills/phase/process-phase/scripts/phase_tool.py` | `dd25e6558468b9064e854ef1f9037e7bba3c67d6558b0f3fa74f357e11d3a554` |
| `skills/phase/process-phase/templates/continue-here.md` | `5530277191d7fa57b06362463b45ee220067044154b92212d6d9a6b510a6aed3` |
| `.devtools/components/decisions/ac9efae5e82b44eea4d4db66bb001796.json` | `cae194b90ad180e79fd9aeda00b8e05998df2c07cdf5bb0407b234cc27f5c15b` |
| `.devtools/components/receipts/6395d3018a3f4564b91ccdc27467ed8d.json` | `1af12c6e1ae09a14dd278320f0fe6ae0843f95741302630e4d703a1d8e0d2d95` |
| `.devtools/components/receipts/7ac3f3ca13da4c2a9f050a26b54f5403.json` | `03a216d99d0afc787774797963cca3d3a000f3359408caddd35d92aed34823cd` |
| `.planning/milestones/automatic-workflow-routing/001-plan.md` | `08e1c6f3bd52c0525eadc607658796afcb8d7d5125ea82c05b436f9ed42d4b4a` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/corpus-red-test.py.snapshot` | `bfcf561b1ae9ed1bfff007bfd7cfb9b525ea89cdad96aa5e329ebc9206edc229` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/corpus-red.md` | `f7e98d472c15a4541a99a923fef152113fae870290c63757fe59f196eb27e7d5` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery-source-sha256.txt` | `1ca1ce0f38304c6200db6f50b0a73a071cec7ed7c141f7a81e0bd1ca3fb62969` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/capture-implementation-snapshot.json` | `81bf0b3055da7ce4de45272c821b8680da160df8e5fd9d4a8d283a64afe928ee` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/collect.log` | `ff5c32b47e404d88bc0baf78fa1a2a3c1834717da8c65373d69c5e552ebc8315` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/collector-before-scalar-fix.py.snapshot` | `e43620bd42b07cce44d1056c4c36cdee300680a25154dba2a6f5f9580d106957` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/combined-pytest.log` | `26b36cf67128bc55a2ae81742201ad31c40b066c02248bee6b2d8b1b0177df7c` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/frozen-collector-pytest.log` | `dffc5c19bb255bb815ef060fd472255225b12af70f4b64df07a22684990a958b` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/frozen-inputs.sha256` | `e162c7cfcd8f62b511abe25623202bf4f4551104a8b076ac907416340e814bfa` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/frozen-routing-pytest.log` | `575d3836d404dabc8f36a3a4f3e0a17ba6d5cc80595fcd014f7f5a6638209af9` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/invocation.md` | `31681be50ed184c186c85e4d2a9f41a24a06ac38a62cd8d2c01afb4f354f3eb4` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/live-grader.exit` | `4355a46b19d348dc2f57c046f8ef63d4538ebb936000f3c9ee954a27460dd865` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/live-grader.log` | `11814693ce794e274d76ed0b22701c074b457e6b875ce81652638d5b1167746f` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/native-sha256.json` | `58a626dbd2f6c9c55448f4c0616a7d2f8663d09aa26e371e7f63863f9055aea8` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/claude-explicit-roadmap-1.json` | `f9a9904476168d6ca0a939d3d1c287f7b1b8edcf211cc2a0bcdf845791054e0f` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/claude-explicit-roadmap-2.json` | `5efc6a22d22d0357520bc3f34537193022a2f732519dcaeb191460d274ab1dc7` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/claude-fresh-roadmap-1.json` | `33bfb4ef06058c0bce7cb2dea2a8c47da7731cb0c773cf49e0ccb8ee498e79e2` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/claude-fresh-roadmap-2.json` | `7f6ca87fe265e97142ab5e4e4a4c6da8a362877e6615cc614c1a53522ef6e9a0` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/claude-milestone-plan-1.json` | `11d824b4a52cbff51b06bc8b5f11d623f51d856b45d65a360b162de2ab967443` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/claude-milestone-plan-2.json` | `e37d3b29e9cf7eed2b6b65c9b0023d19598fa25e0bec29d2ed2161e6ea589573` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/claude-milestone-run-1.json` | `469a1ead3e2fa488490859f56cfda3ca8bc42d1c6fe37dcc309f40dfc6f2a7bb` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/claude-milestone-run-2.json` | `9c4da76b50b041ad74ec6f32034478502df1be846c4f139f550aea5f09ead0ba` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/claude-mixed-upgrade-1.json` | `7893733077c80e445bbbe4213d32b98a1bfa44efa8529665a91b7a398d6c9e40` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/claude-mixed-upgrade-2.json` | `01230c5086ab8cf83c21e251fab697eb1b069381e4cc9f78852913d19166a0c4` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/claude-model-delegation-1.json` | `fcbc399cd7183823d9ca7043fc85023f4dbfd723aa8d52336ba81f4828966686` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/claude-model-delegation-2.json` | `1c60ac58dc612ac667db65c084bcb8185ca10d28fd633329ca086d51636b796a` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/claude-unrelated-1.json` | `a024536e58d2ef76113a0de0c3bdd12ee88964ab13c0b827cba94c1eb8c2c1e1` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/claude-unrelated-2.json` | `7df154f097028e7ba53e588a509f0e1b9bb39005ac85fc27b897ab61f795eca7` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/claude-upgrade-without-setup-1.json` | `617f3de2fb12262e75174227defb61212b10ea171ee0d775d50b6f7d8ab6b469` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/claude-upgrade-without-setup-2.json` | `a1750f5a86ccbbacf777e8ab4cb514b41ab86d0b990cbc1298f1a3fcb63b7729` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/codex-explicit-roadmap-1.json` | `53c498db6adb8d52f90e84242e2f53b163ba348eabe95d0b4617400d98e1546c` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/codex-explicit-roadmap-2.json` | `91173345127e93fe2e12f95a87fb1c7564bd4f08022a1ab6107d1afd2e88661c` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/codex-fresh-roadmap-1.json` | `41345328fcf9b1ec2a19a81e219029cc61f153ba039b03b6f28264a62b977a79` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/codex-fresh-roadmap-2.json` | `10b7c08d00dc956c7662921e88095c8b91f620f0fd90ff2c1b33aa77bbb83df1` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/codex-milestone-plan-1.json` | `9ca14cde1c2892c3194c9c862014a267a6b28d4d251747c08eef6c8280ffca81` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/codex-milestone-plan-2.json` | `e86d65c0918fe2e6cebbb125eb2094d4613ce3471547f119bd6359fb12ca6904` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/codex-milestone-run-1.json` | `7bbc97cd393e66302bcb5133a6a81d8b08788ba0daacb231ffe4271f16947174` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/codex-milestone-run-2.json` | `b8e4149ec269e83dafd4750fa6ced414e2819edd742f1356d7c397639fe79181` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/codex-mixed-upgrade-1.json` | `3d07d7c671a26f7a670aac56c300a16d0222916b2694c43421747c6874bd937b` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/codex-mixed-upgrade-2.json` | `97a3d60dd7b7d778e70d09b53a880d106d03b50058b947811c876a5b52b039a0` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/codex-model-delegation-1.json` | `1800e3cba3354551760d9de772ceae993d66f6c4f4e2d8b21d36b9d14b149164` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/codex-model-delegation-2.json` | `5ee30334d8f0155d3fa94d6af995a1db7f1664323e8f508965d2e581a1dc9eae` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/codex-unrelated-1.json` | `715709548fcc5dce9fb77d3667e78f81269e42abc0e95abfdbe270ff34c32104` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/codex-unrelated-2.json` | `b61bc00df4075f9d43082b131325ab5fc8353c1650dc9a8de7cc4ad83aa5205e` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/codex-upgrade-without-setup-1.json` | `3528b0d46211e854a3cc6f47075080b597b99b8567486a84f80531907b7bde00` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/codex-upgrade-without-setup-2.json` | `f68de19029519eb43ac2a858288954ba2396a9a2a2f774e3ddf7882f7a675e27` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/recovery-collector-scalar-red.log` | `400238dc67146744c2d5f68e28a0e443eaf0cf3c71809a14e047d48e1b709d73` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/results.md` | `3b3ffb2d1f1a64ae6f1e6b05d91b7fad3b5dbde4109c96001a189841f5fe2c02` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/resume-unstarted.log` | `fbe222d72de2765d4988478f1f9441a9b8005c560335f432def96614eeddb760` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/resume-unstarted.py` | `c69e9f0ddf96140690155f8ceaefa3c6abde039bd3dc1a3f3e219947eeec8362` |
| `.planning/milestones/automatic-workflow-routing/notes/auto-intake.md` | `03cf2bec9b64be26b450041670f856ea9c550db62840dc230d6f245f37d482f9` |
| `.planning/milestones/automatic-workflow-routing/notes/automatic-workflow-routing-plan.md` | `9b5964795781cb9f9189144e5b366026ede76e5f34a39bf44ea1853f33989488` |
| `.planning/milestones/automatic-workflow-routing/notes/implementation-snapshot.json` | `ea9898388058c62b977f1268d22be0a31a2431fddd210841b58b051a72e78a17` |
| `.planning/milestones/automatic-workflow-routing/notes/phase-1-recovery.md` | `aeb619bbe8c5b21a69d514f812741d558dde5456fc6ac78941229236a76a03a4` |
| `.planning/milestones/automatic-workflow-routing/notes/phase-1-spec-owner-input.md` | `139adb47f15661e3c146a3b0a839f27036c8c082ed5f350e6f80e85f24a8d25f` |
| `.planning/milestones/automatic-workflow-routing/notes/phase-1-spec.md` | `00be6ef27d22cdc05f6ca9e9068d98fa769614bf42d724e687c1bd316cfe7429` |
| `plugins/dvtm/skills/process-phase/references/routing-planning-root.md` | `375ae9aa7332311a94cec997f3602832c1ba355167b856f840d773e1c0897194` |
| `plugins/dvtm/skills/workflow-routing/SKILL.md` | `ace470c211970fb1558c2ef59d8e60b77e638957a82d81463aaffdc26eb5de48` |
| `plugins/dvtm/skills/workflow-routing/scripts/setup.py` | `8d8d9df9f5689a9bfef8d8371cc3258d2bf7b1d032eff169dcd243d393df2a26` |
| `plugins/dvtp/skills/process-phase/agents/openai.yaml` | `a1499d95abd8447558c535fe5554adcc3c9b988a0a39264a6283d430effe1e94` |
| `plugins/dvtp/skills/route-roadmap-phase/SKILL.md` | `5feec655270de67e8e9a80c2f4a68e3b41f6a6ae55d94efce09a60e63691e79d` |
| `plugins/dvtp/skills/route-roadmap-phase/agents/openai.yaml` | `8619a54e8c098122a7f3881394f84ca89b684366e848233a29ad18b6ec363935` |
| `plugins/dvtp/skills/workflow-routing/SKILL.md` | `8bb8ee36cb7de05c4f7269243ba2da547c8ce85527fb52c84da6f4f58578b38e` |
| `plugins/dvtp/skills/workflow-routing/scripts/setup.py` | `8d8d9df9f5689a9bfef8d8371cc3258d2bf7b1d032eff169dcd243d393df2a26` |
| `skills/milestone/process-phase/references/routing-planning-root.md` | `5d0ca53e0408c61d1cceaaa34cfe704acca77d8e1481ab965d26f6b32e251234` |
| `skills/phase/process-phase/agents/openai.yaml` | `a1499d95abd8447558c535fe5554adcc3c9b988a0a39264a6283d430effe1e94` |
| `skills/route-roadmap-phase/SKILL.md` | `2599da668143afc354d956f510d145a679d689eda8baa792f006eb9dec91eabe` |
| `skills/route-roadmap-phase/agents/openai.yaml` | `8619a54e8c098122a7f3881394f84ca89b684366e848233a29ad18b6ec363935` |
| `skills/workflow-routing/SKILL.md` | `ebdb2326676e698f46f011ff331ffdfd9aeadc0000726b251e9d8db5ed0dfee8` |
| `skills/workflow-routing/scripts/setup.py` | `8d8d9df9f5689a9bfef8d8371cc3258d2bf7b1d032eff169dcd243d393df2a26` |
| `tests/fixtures/workflow_routing_setup/README.md` | `ed3ac127b549416e1034894f2f39770f92ed2849868b13b74b1b465b039281f9` |
| `tests/fixtures/workflow_routing_setup/cases.md` | `fe95edf33c808df09f551ee6d14f565451d49af04af653af1badcf0452f67967` |
| `tests/fixtures/workflow_routing_setup/expected.json` | `e9caaa82f9bdb2d0d09842a0db3070b286de65082cf9e850a328aacc665f61c3` |
| `tests/fixtures/workflow_routing_setup/live-phase-1.json` | `089a9197ff3c9d6a7ea65ca71519a4e0bf0840bc10085416ea335af4c5fb4215` |
| `tests/fixtures/workflow_routing_setup/trace-feasibility.json` | `616c3819500f4c69bd61fafd77bb60ad4ba1db6573985ad22058595ade049634` |
| `tests/test_workflow_routing_setup.py` | `83015b42ecb8194c0d34e770be602e7abfb3024731bbc23601fed4cb7cac2f00` |
| `tests/workflow_routing/grade_traces.py` | `31e46c4a375017586173fdca20f3051d88b1158e383c15bb944e37639d97afc4` |
| `tests/workflow_routing/run_live.py` | `d46cf82ddd34962b10796c3d0823ac77f60a89b51baf7fcc9acd96988b24b7d3` |

You may read anything else in the repository that helps you answer.

## A standing check: code fitted to its examples

Whatever the question above, also look in the code this change adds or changes for a
solution that handles the examples in its tests and fixtures, and not the whole class of
input it is given:

- a regular expression, string split, slice or index over structured text (JSON, YAML,
  TOML, source code, paths, command lines) that a parser or an existing reader in this
  repository already reads;
- a pattern over output this project renders itself (a report, a table, a log line), where
  the code could have been handed the data instead;
- a pattern fitted to the fixtures: it matches every committed example and fails on a
  legal input with other whitespace, quoting, casing, nesting, Unicode or a line break;
- a branch on one literal name, file or message, added to make one case pass;
- a second matcher for something an existing helper already does.

A regular expression is not a finding in itself: one that states the whole grammar of a
flat token (an identifier, a version number, a hex digest) is the right tool. For each
suspect, build a legal input that the tests and fixtures lack and run the code on it.
Report a finding only with that input: what the code returned and what it should have
returned. A suspicion with no breaking input is style: label it so. In your list of what
you checked, name each matcher you tried and the input you tried it with.

## Rules

- Read only. Do not edit, create, stage, commit, push or post anything.
- Do not open `.env` files, keys, tokens, `auth.json` or any other credential file, and do
  not print environment variables. If you need one, name it and go on without it.
- A finding names its file and line and the consequence someone would observe. Run what
  you can to show it; where you only read, say so.

## What to return

1. Findings, each with an id (F1, F2, ...), file and line, what is wrong, the observable
   consequence, and how to reproduce it. A finding with no observable consequence is
   style: label it so.
2. What you checked and found true.
3. What you could not check, and why.
4. A last line: `VERDICT: APPROVE` or `VERDICT: CHANGES_REQUESTED`.
