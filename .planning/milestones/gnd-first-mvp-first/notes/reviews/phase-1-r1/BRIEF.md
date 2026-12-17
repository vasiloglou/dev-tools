# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Independently try to refute the phase 1 diff for gnd-first-mvp-first against the approved phase 1 spec, C1 and paired delivery. Prioritize the authored diff and tests. Generated copies repeat the same edits. Do not infer completion of any pending broader tests. Examine selected and unselected projects, unusual legal identifiers, approval versus execution, historical inputs, changed evidence, zero edges, path boundaries and unstated assumptions. Give a unique F-number for every concrete finding, a reproducer, path and line, impact, and severity, plus claims verified, limits and one verdict. Restrict findings to the changed behavior and identify missing evidence explicitly.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. The installed GND rule owns the edge verdict. Unnecessary export is rejected and the necessary reader or an applicable constraint is accepted. A selected empty inventory needs positive evidence.
- C2. Both workflows bind evidence through approval and recheck it before additions. Partial results and stale proof hold filtering, and a planning verdict alone conveys no authority.
- C3. The selected interfaces fail closed while unselected projects and historical contracts remain usable. Both providers and harnesses have independent controls.
- C4. The phase is covered by executable tests, documentation, consistent generation and matching reviewed delivery checks.

## The change under review

The work from `b1bc7e9add1a4925f898e4638f09dd92b5dcaaf5` to the working tree at `31f51930d7b1` with uncommitted changes. Its diff is `.planning/milestones/gnd-first-mvp-first/notes/reviews/phase-1-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/gnd-first-mvp-first/notes/reviews/phase-1-r1/diff.patch` | `baeae817227823489de2288300c174b3d52c195bc34d90cf9d9c10654dca92ff` |
| `.devtools/components/COMPONENTS.md` | `3b90b393e1512a2b11b31be2664ebb8ef0dfdc119e481826eb46e0a3caac0327` |
| `.devtools/components/decisions/446a7247d44b47b59d6f157723e378bb.json` | `a48f9e436636006784b8886b4b3d41082757d3962313f3e6325ad0f547bb0ea0` |
| `.devtools/components/decisions/7baf7c6e94f544d2bcca2d049fb057a8.json` | `c40855a0af0bd371f777e34a4bdaf1fa412f6637cfc754609ba27e59384550d8` |
| `.devtools/components/decisions/8dfb0920caee4239b35e0da380044420.json` | `a203ce5e99d690e5fc0b1191bf7811b33543e893ccc5f10ea3ba88f9d22632fd` |
| `.devtools/components/decisions/9f856559ce4845c092e9c1a72f95a72c.json` | `9a462a59d1dcce0e8eca0a902450b69c468d358faa61e2a310214302471b1efc` |
| `.devtools/components/decisions/b30925b8587e4fa18f685ba6c2f9091f.json` | `f2f9b9b7d19d3394324ba9c96cc23eeb7d49294c33adafd59dcb4fb2bcff5395` |
| `.devtools/components/decisions/bc2a7f41f53c483eb16401b1e5be73f2.json` | `aa1e1b8e88ce70a23c1f7f1271454abcd44f9c26f7eac0024c15360ce158a5b1` |
| `.devtools/components/modules/_root.md` | `f3d9d44ce506c6cb1153db8aa16d3add1769ce4d701301e4e9055bdb2639285a` |
| `.devtools/components/modules/skills.md` | `44c7bdc261687978ed37d4095deb0f6f2c5ae0e51a7f734337b3c37151f4b592` |
| `.devtools/components/receipts/1bfacf069abb40368f26b3627cd8e0e2.json` | `b6d3973d67d3ab30b65d2a39b658f7c8afe8d1b82e5d76ff9605ce792ef71de0` |
| `.devtools/components/receipts/7684439929944c95aad5fab543e92f35.json` | `7f516d6c53c2dab20b49d63f4ef121d390535cc49f3fe3022938ad5f1ac5714c` |
| `.devtools/components/receipts/8f002451809647e5af4232544d4ef599.json` | `058a6c98526ee58c0245db02df156dc7b036bc38572f26a283268ebb850d1f5e` |
| `.devtools/components/receipts/c377404922354f3fa10d1f888ae5fac9.json` | `f6ca73a7ec7968858d1f5ab928efdc59f61ae19857538a22ced19f4110c46e0a` |
| `.devtools/components/receipts/d7f53f47f208485fb449362c1b488b8b.json` | `5351779af386f67de2ec4c3c194848986374959fd4a0f3bc10f2487dc2186b99` |
| `.devtools/components/receipts/fe3b96e671d74323a94949b415d00c90.json` | `a6392335cdd224760f99cf5fceeb1f5742b7b1df3c1584fbff64724a3dc29c4c` |
| `.devtools/reach-evidence.json` | `a671f7fdf51a2d8a312386482618863f8fd9fe5aee1738c0a98f4702a96e484c` |
| `.planning/milestones/gnd-first-mvp-first/notes/auto-intake.md` | `07c65f68b1b69d250bda35ef7705f21c6f492000b513425f26cf37fd6f8cee9a` |
| `.planning/milestones/gnd-first-mvp-first/notes/phase-1-corpus/README.md` | `81ace6227c5b3f023adb1aca08f55c01ce0abfef9c5abeebb2bc4f63c9cb5a13` |
| `.planning/milestones/gnd-first-mvp-first/notes/phase-1-corpus/answers.md` | `bf6c32a2e404a9fe3654efb6515687f2f1731316c1d1f3052d79f0b09e69620c` |
| `.planning/milestones/gnd-first-mvp-first/notes/phase-1-gate.md` | `a969d4867e9bbd5af25fcf056520b180757ce8533822193057559830b719a72e` |
| `.planning/milestones/gnd-first-mvp-first/notes/phase-1-spec.md` | `3a822586e3dbeef028c360c327ef89be19f8f48f50573751540e07cdb172aabb` |
| `.planning/milestones/gnd-first-mvp-first/notes/phase-1/admission.json` | `ed68fe3915b8361a03bfd509f6dae02ad37c3d1b0cbfe7e80df5e1e3401179d3` |
| `.planning/milestones/gnd-first-mvp-first/notes/phase-1/baseline.md` | `8494338b07a10599367ad8de8b4ad7e93d5080628d6188a38e8a391254e1e1d4` |
| `.planning/milestones/gnd-first-mvp-first/notes/phase-1/checkpoint.md` | `970f09f272f0da5be5326b1ac3bb13d8823c2fbb294110ffd593aee71253dffd` |
| `.planning/milestones/gnd-first-mvp-first/notes/phase-1/controller.md` | `e410c9a3ccb912d353745526c55d70648e00dbc6010bdeba5aaa2c1f79c2dab5` |
| `.planning/milestones/gnd-first-mvp-first/notes/phase-1/guarded.txt` | `8a9314000fd55055e2bf08296386736e8d77c304962d2f74245e29a254582f94` |
| `.planning/milestones/gnd-first-mvp-first/notes/phase-1/hook.json` | `d9578b733e93050a8e319e66780492602649cb36a9bf438a85f792462b8e14a6` |
| `.planning/milestones/gnd-first-mvp-first/notes/phase-1/reach-result.json` | `3657838761c3f7dc820bfe55a7a79a9907a828ce14e56badab2e615c5a8ccd45` |
| `.planning/milestones/gnd-first-mvp-first/notes/phase-1/reach-start.json` | `69b347e5067ce529145ae26af0ac8f18d9d7a23f6bfc2d6b8cd1311cce940b93` |
| `.planning/milestones/gnd-first-mvp-first/notes/phase-1/readiness.md` | `7e426c9ba2b7dbf707144b843d67d669845b5efbd18173883a838859d4c9a225` |
| `.planning/milestones/gnd-first-mvp-first/notes/phase-1/red.ids` | `0e0691518b669d5928f6fd136c8f5d27a085b41a17c6cc3c3f52d529e99de1ba` |
| `.planning/milestones/gnd-first-mvp-first/notes/phase-1/verification.md` | `b9580f3be8aaa5d7a5e96abeedc3deb520391a883e3060a1839d9db36fa695f1` |
| `devtools/PLUGIN_VERSION` | `4d10f78def1356585ecaae965e823e499cb0fc11ffe03aa5cb54c9ac41c8a0a5` |
| `devtools/ci_local.sh` | `e308ff1e2ae62bf94241b781b8a4f33e73d1f030513ea89bf1b0b38ec8c9fef4` |
| `devtools/plugin_inventory.json` | `370fa5703af742c88049f673d3e4be702b824f8b09d67d2adbc44357c6429d7a` |
| `devtools/plugin_parity.py` | `a31ba9f67ed6674f9e1bfeffee131fddfe5c4946113999bb37187bcf147f76e7` |
| `devtools/release_plugins.py` | `b5232efd5ee2210c932670f5e2724d64b895027aebfa7dcad5821926efeeb52b` |
| `docs/components.html` | `80cd0cfd821c4c296dc2ebe6d3011f429794aeecdc002f964d06488abb4843ce` |
| `docs/milestone.html` | `c551bedd903ae585b998b88fe478edd6b8445483d8e60963dbc7b1edf2423618` |
| `docs/phase.html` | `9bfb5bb381b51441ff1e8cd84684ab458c6f523f4ee885602790fa2ec6c8861e` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `9498065970c42d3283073e783bcc93a2fb67dba4afa5c716dc3019a68e8e86d8` |
| `plugins/dvtm/skills/commit-checks/references/phase_tool.sha256` | `b9870304f47c48a9e95614aaad2057223e64b834697aa20fabea9bfd74e73332` |
| `plugins/dvtm/skills/components/references/phase-prerequisite-rules.json` | `782aaacfb9af09ecd1712c61a4f5059b0397f95f29cb9e38bd31368259cf78c8` |
| `plugins/dvtm/skills/components/references/rules.md` | `63367df4542b9f9531fb289f6b34f28915b51740d94af7f9c1f4b5289b6704d4` |
| `plugins/dvtm/skills/components/scripts/rules_check.py` | `0e89ed6479bdaa29bf72177a85dfec950f976b2a43be32e0d589ebfac1e23bba` |
| `plugins/dvtm/skills/process-milestone-phase/SKILL.md` | `58541336af51ae2b247004e658a2187b2b51ad4debc6145aeaf0664eb79a51f2` |
| `plugins/dvtm/skills/process-milestone/SKILL.md` | `9ab8a9ede93d9272a2fed194004a58feb627fd2412cc4e1c3f993c7de38622fe` |
| `plugins/dvtm/skills/process-phase/references/plan.md` | `104caff63408f9c2458dfcb3e687f2e3222dc365102aaaa6c9faad743b7141c8` |
| `plugins/dvtm/skills/process-phase/scripts/milestone_state.py` | `fa8dd22e255f1efa88a2f702dc1c3fb32fad5dce31a1df79bab2428588d03008` |
| `plugins/dvtm/skills/process-phase/scripts/phase_tool.py` | `3983535334529eb58312db2ee8390eaa7a45ed546e5c58e0a97fdfe70e415e85` |
| `plugins/dvtm/skills/process-roadmap-phase/SKILL.md` | `2514a9565094554eed7d614d343349fd4460a8f0f8660f405bef8de483a69157` |
| `plugins/dvtm/skills/process-roadmap-phase/references/plan.md` | `104caff63408f9c2458dfcb3e687f2e3222dc365102aaaa6c9faad743b7141c8` |
| `plugins/dvtm/skills/process-roadmap-phase/scripts/milestone_state.py` | `fa8dd22e255f1efa88a2f702dc1c3fb32fad5dce31a1df79bab2428588d03008` |
| `plugins/dvtm/skills/process-roadmap-phase/scripts/phase_tool.py` | `3983535334529eb58312db2ee8390eaa7a45ed546e5c58e0a97fdfe70e415e85` |
| `plugins/dvtm/skills/start-milestone/SKILL.md` | `f2bc981325d4e8b02293c8d750a039e9b88d8dfb14e052c550734ca8e4ae6349` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `3344dd54e73fe380ddfc9fc0cdaa0cea3ecf4ae85b989fe697db6f2e13bd3173` |
| `plugins/dvtp/skills/commit-checks/references/phase_tool.sha256` | `b9870304f47c48a9e95614aaad2057223e64b834697aa20fabea9bfd74e73332` |
| `plugins/dvtp/skills/components/references/phase-prerequisite-rules.json` | `782aaacfb9af09ecd1712c61a4f5059b0397f95f29cb9e38bd31368259cf78c8` |
| `plugins/dvtp/skills/components/references/rules.md` | `63367df4542b9f9531fb289f6b34f28915b51740d94af7f9c1f4b5289b6704d4` |
| `plugins/dvtp/skills/components/scripts/rules_check.py` | `0e89ed6479bdaa29bf72177a85dfec950f976b2a43be32e0d589ebfac1e23bba` |
| `plugins/dvtp/skills/process-milestone-phase/SKILL.md` | `3665aa2f9fde50b53705220e4c0cf1fec30776ba906520394cfdc4e6c473b96b` |
| `plugins/dvtp/skills/process-milestone/SKILL.md` | `48dd39051df75a4ea4449c6ff3e021f835f615e16d01cc36482e13af8e49af9d` |
| `plugins/dvtp/skills/process-phase/references/plan.md` | `4b7fbe29e689e543a1a1e7216424d0d7a6fd3120dea87cd24580b5fb959346e7` |
| `plugins/dvtp/skills/process-phase/scripts/milestone_state.py` | `fa8dd22e255f1efa88a2f702dc1c3fb32fad5dce31a1df79bab2428588d03008` |
| `plugins/dvtp/skills/process-phase/scripts/phase_tool.py` | `3983535334529eb58312db2ee8390eaa7a45ed546e5c58e0a97fdfe70e415e85` |
| `plugins/dvtp/skills/process-roadmap-phase/SKILL.md` | `57ceb2840f940b76a335890e360940b7f3c9a5e79abc3b2b2d18252ddc07565c` |
| `plugins/dvtp/skills/process-roadmap-phase/references/plan.md` | `4b7fbe29e689e543a1a1e7216424d0d7a6fd3120dea87cd24580b5fb959346e7` |
| `plugins/dvtp/skills/process-roadmap-phase/scripts/milestone_state.py` | `fa8dd22e255f1efa88a2f702dc1c3fb32fad5dce31a1df79bab2428588d03008` |
| `plugins/dvtp/skills/process-roadmap-phase/scripts/phase_tool.py` | `3983535334529eb58312db2ee8390eaa7a45ed546e5c58e0a97fdfe70e415e85` |
| `plugins/dvtp/skills/start-milestone/SKILL.md` | `7d2de70f77adfda08306b906867fafc22547e014e81e958400794ddb960310fa` |
| `skills/components/references/phase-prerequisite-rules.json` | `782aaacfb9af09ecd1712c61a4f5059b0397f95f29cb9e38bd31368259cf78c8` |
| `skills/components/references/rules.md` | `ca92506e91a1dab315897e3c90ac80a1991567969fe1155e0b0f639ac1a2a41a` |
| `skills/components/scripts/rules_check.py` | `0e89ed6479bdaa29bf72177a85dfec950f976b2a43be32e0d589ebfac1e23bba` |
| `skills/milestone/process-milestone/SKILL.md` | `f3a735e0b621f930a612ccfc1bd21e18a99f40642c13edabd50cc2bced4303a9` |
| `skills/milestone/process-phase/SKILL.md` | `adc0721bdade262885fb8d00a6bfd7c02fd701454d7f96fd3736c4b5c270148d` |
| `skills/milestone/start-milestone/SKILL.md` | `b37e5804e85cb94d7370134b5b57cb88721b608191b3381d662a9e8f480d2615` |
| `skills/phase/process-phase/SKILL.md` | `afd170f98b2d94c776caa5b41130b5bc83064da227558a8362c203d5655c5758` |
| `skills/phase/process-phase/references/plan.md` | `7331cd326e4706ce2ebdc165db244755fde0432729487c753035bb4bed07965e` |
| `skills/phase/process-phase/scripts/milestone_state.py` | `fa8dd22e255f1efa88a2f702dc1c3fb32fad5dce31a1df79bab2428588d03008` |
| `skills/phase/process-phase/scripts/phase_tool.py` | `3983535334529eb58312db2ee8390eaa7a45ed546e5c58e0a97fdfe70e415e85` |
| `tests/fixtures/plugin-parity/cells.json` | `58697f7554a742cc7798ce2cb5b9b0aa433923610e285f360c439e523d4a2638` |
| `tests/test_plugin_parity.py` | `f2ca6979c663eb7e553e78fab7c40821182b393d58fe9b5932ac814523b42a6d` |
| `tests/test_plugins.py` | `9d3183b08e4c845bcfe27f660ab7577ae48e5a374cc7324018c0e46d043c543c` |
| `tests/test_release_plugins.py` | `4f561332e61085122acea46b8a3871132ce52c1bd45e0d252fc1031e95f0b25d` |
| `tests/test_tools.py` | `1a6db3e5f38462d26616a853cbb6d42c8e80111d0d1b52c381ef328e1e46668c` |
| `.planning/milestones/gnd-first-mvp-first/notes/gnd-first-mvp-first-plan.md` | `df4ea39f9d01c3dfe4cb73ab40a8765dc32853fdb838a1f1b69976388cee09b6` |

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
