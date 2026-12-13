# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Refute wave and recovery invariants using the native workflows. Inspect authorization, concurrent reservation limits, trial isolation, diff scope, audit and adoption history. No live coder or paid trials.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. 6A Both installations support serial and bounded parallel work under explicit account, scope and rehearsal checks.
- C2. 6B Unauthorized trial and spend, foreign or duplicate admission, missing audit, wrong adoption and scope drift are refused before acceptance.
- C3. 6C Interrupted work can resume without repeating an accepted wave, also on amendment and completion.

## The change under review

The work from `0c2bbf7e` to the working tree at `aed65b3cea9c`. Its diff is `.planning/milestones/plugin-feature-parity/notes/reviews/phase-6-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/plugin-feature-parity/notes/reviews/phase-6-r1/diff.patch` | `64a66239b3ef5dfc8b02e6723f8645b528d89488a00fa7430594fe241f680743` |
| `.devtools/components/COMPONENTS.md` | `0e2688c5c21e37009c4de0cc795ef4dd05695f00cedf2ed22178d40eceef0eb6` |
| `.devtools/components/decisions/7a1e9c7342864d81a01128a32ff0d022.json` | `97d8d64324615ff523b917aa6ed525bafc012ef1071c73d5c9050031325c1517` |
| `.devtools/components/decisions/b43ceeee08674b28b504f8e15f1d9be6.json` | `c9266f4c1f85f64367faba55e7b503da4baac212e5cc0e88a515e9d5094ab225` |
| `.devtools/components/decisions/e62efc845e1f4a03a93ef71ec6431aaa.json` | `f8979f923dfb606f166adb5921537c5569ec18bd781e2a6c2df2f27ca9228d00` |
| `.devtools/components/graph.md` | `566d0dcdaea44fe87d0eac14a8f09cb69be0425a90e46a644c8bc71e8a419dd3` |
| `.devtools/components/modules/skills.md` | `8bc9f9e169b6601d6ced787011665f785e20c5c98c71103c702e93d49983d48c` |
| `.devtools/components/receipts/65b9a5fd2b2c4853b54e66fe6043900e.json` | `241e0316977f5b4b1810246cf0087d03304b6413fff0b36a3cd461a32d04d439` |
| `.devtools/components/receipts/87ed6cf0ab544cc0bd81f60474853522.json` | `0487067ceaa9309ce172d33dbd24ddfad3f9dc3508da6fed152951762c8332bc` |
| `.devtools/components/receipts/8e5936411dbc4d3c8e679a3ccf932b52.json` | `e5e104e534df958dbc05862fcdc856e381a35d36cc40113dfa811355cc71c802` |
| `.devtools/components/receipts/bd34bbdd8aa44a7cacfc5471624194ab.json` | `fb5c3aedb2e3d365455863046d4488c9e7c68b7915fec41f37449302a179e2b4` |
| `.devtools/components/receipts/c85f9347ec824fd0b831f5a90024731a.json` | `ff4ccf128be150c3eda387521aa0116fc0134bbba2f21ff569e52636b9f1ecf4` |
| `.devtools/components/receipts/dc1d807d3e25494e84c90ce1af6770af.json` | `cc42116f56b5653fe370eb822059285a5b1b0bf94acda0c4aec5e708311b6f32` |
| `.devtools/reach-evidence.json` | `f534ba4a6e62e7f776612ae56a2b3028732b5d3a66386e511a8bd3d5a7646ba8` |
| `.planning/milestones/plugin-feature-parity/README.md` | `eb995b9f5c3425ad8b5b31f8565b8b1a547ce1c284adca269b58620d5426df6c` |
| `.planning/milestones/plugin-feature-parity/notes/phase-6-ruling.md` | `9fd6c8c55a0f53e220f9edc14744ca0736d23bb9c459908d819a7bdcd97a728f` |
| `.planning/milestones/plugin-feature-parity/notes/phase-6-spec.md` | `09a2d60e0184440a744ccc0be15e3e62da860aa0db3de8b1c46a615dbf9ed845` |
| `.planning/milestones/plugin-feature-parity/notes/phase-6/component-review.md` | `51f30282edba92ee8b990b687553452d44b2cc6aa52f27ef6b2aa2f71b5ce111` |
| `.planning/milestones/plugin-feature-parity/notes/phase-6/initial-tests.md` | `81bf8b99625d099aa8d6c0dd41ee1cf12cc0af3f15b3419ac807a589206692e9` |
| `.planning/milestones/plugin-feature-parity/notes/phase-6/reach-start.json` | `cf15f7889fc5a6ef1abe683991c97440fef31c2fe05175afcfbf9b49afde45d6` |
| `.planning/milestones/plugin-feature-parity/notes/phase-6/readiness-initial.json` | `dde302ebaa9776d6a2ac8426d2111b17f7ae2701c524ae15e5085496d4a0768b` |
| `agents/phase-code-reviewer.md` | `0aabd6b10e76990e79dfc8fc62d3250f5c0d6dca971ac414023471526eab937e` |
| `agents/phase-implementer.md` | `4a91eee462b319c2e0209483eb3fd6b785ad325bc9fcdd270fca4e9fae910066` |
| `agents/phase-researcher.md` | `9ec3c66de0a4185411ace8805db25e2102dc847b929e341d9ea3216eed16d128` |
| `agents/phase-test-writer.md` | `62386f3a8686f6b372bc53011e0c1719842781ff6dc5b2b2375200bb7e9c761c` |
| `agents/phase-verifier.md` | `ab962da29d1cd13b8b0994d32da457a1f32ca849f147c9405a35bf7231159b72` |
| `devtools/PLUGIN_VERSION` | `2f2b333be8858cb384114251b668bb1c9e45a0bb8393600b7ad4093d0e8e72f6` |
| `devtools/plugin_inventory.json` | `3fc062c14d26073e6ee12efe6474e25734e63ce58eea3c953c3265e2efeb5ca1` |
| `docs/coders.html` | `fdb4038f332c6a3ebccdb6c3bc94f67c051e870ed8c6d688e86e7f310017e32f` |
| `docs/milestone.html` | `7f75f7a8dd0df16d224f9fd343b8f23e0ebd650a30601189b2df79ae45e77544` |
| `docs/phase.html` | `1e3c345636fd09c325792b9812c09b189bfb970651ea84152a21310fd628bf28` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `bb6aecf65b73b8cfcfbf5bb6fba6fd5320e6db3ed2e71a86e1cb8b275af58b80` |
| `plugins/dvtm/agents/phase-code-reviewer.md` | `48f864309cf760099a8ab22b508a113e45a10c125a7afd47a54c4f72ac127a7a` |
| `plugins/dvtm/agents/phase-implementer.md` | `3cbc21b618ae777799addc93fc8198b4f3e1ba3315894b71861e36c241fd9072` |
| `plugins/dvtm/agents/phase-researcher.md` | `76ad3d71adaaa089a70bbc2e74c51d683c4f60768b837a9d0fe246a6abcb5a96` |
| `plugins/dvtm/agents/phase-test-writer.md` | `3ff4e556f45943f3a9161ee7603c42368f02dbfe84f840906d3bd8c9c4018412` |
| `plugins/dvtm/agents/phase-verifier.md` | `4a0a941866d659a45499d36020f473050e49f8490b083178607384e9c6168d53` |
| `plugins/dvtm/skills/coders/SKILL.md` | `4e353d4df6e30337a0f321cb890c422def3905b0d9f14f1fee8231246b750bd1` |
| `plugins/dvtm/skills/commit-checks/references/phase_tool.sha256` | `8ef1387a2eb12fcaf56ac0c528c5417611d3b633c42c51125639c80eee8a6fb8` |
| `plugins/dvtm/skills/process-milestone-phase/SKILL.md` | `51f03c7458bb3ea47874c8c1a3cf49a4ee4a9bd353ae78c3651f9622fa60f3aa` |
| `plugins/dvtm/skills/process-phase/references/implement.md` | `ded0bce7620f385439a2ce9b6fcffc83581a6dd40488e3a666cf90634020c247` |
| `plugins/dvtm/skills/process-phase/references/trials.md` | `39788ede9ae182fab17891644d264284cb7f013ebdedd56d6469e7854b94f639` |
| `plugins/dvtm/skills/process-phase/scripts/codex_gate.py` | `c8ce9143b320c8530bd3cd192ab40db5492eca016d9757e6de7d6b8747e27446` |
| `plugins/dvtm/skills/process-phase/scripts/milestone_execution.py` | `d1b011c2eb749dccb32a25c9cbd100cbc4e898ccada2c1425b4c4010d6865cd0` |
| `plugins/dvtm/skills/process-phase/scripts/milestone_state.py` | `14a26f383c836d1c621096e5536ec047cc5049a3f79dc54fd32ebd80263096d7` |
| `plugins/dvtm/skills/process-phase/scripts/phase_tool.py` | `7618f93cf4879a8bd0441f8a36843489c2991722a979059e925a4c3ab7cfa05a` |
| `plugins/dvtm/skills/process-roadmap-phase/SKILL.md` | `bad72e40cfb691052834b2388cb8bcdf86f15877b1d0e374775e62364765249b` |
| `plugins/dvtm/skills/process-roadmap-phase/references/implement.md` | `ded0bce7620f385439a2ce9b6fcffc83581a6dd40488e3a666cf90634020c247` |
| `plugins/dvtm/skills/process-roadmap-phase/references/trials.md` | `39788ede9ae182fab17891644d264284cb7f013ebdedd56d6469e7854b94f639` |
| `plugins/dvtm/skills/process-roadmap-phase/scripts/codex_gate.py` | `c8ce9143b320c8530bd3cd192ab40db5492eca016d9757e6de7d6b8747e27446` |
| `plugins/dvtm/skills/process-roadmap-phase/scripts/milestone_execution.py` | `d1b011c2eb749dccb32a25c9cbd100cbc4e898ccada2c1425b4c4010d6865cd0` |
| `plugins/dvtm/skills/process-roadmap-phase/scripts/milestone_state.py` | `14a26f383c836d1c621096e5536ec047cc5049a3f79dc54fd32ebd80263096d7` |
| `plugins/dvtm/skills/process-roadmap-phase/scripts/phase_tool.py` | `7618f93cf4879a8bd0441f8a36843489c2991722a979059e925a4c3ab7cfa05a` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `611e1cb9c0cd39bc806c3b1226603aba11419a009612668e32d836b32c091ba0` |
| `plugins/dvtp/agents/phase-code-reviewer.md` | `48f864309cf760099a8ab22b508a113e45a10c125a7afd47a54c4f72ac127a7a` |
| `plugins/dvtp/agents/phase-implementer.md` | `1158b333bd59173b807f8909ce1ab1caac629e8f30c45e41af99b6b74cf2449c` |
| `plugins/dvtp/agents/phase-researcher.md` | `76ad3d71adaaa089a70bbc2e74c51d683c4f60768b837a9d0fe246a6abcb5a96` |
| `plugins/dvtp/agents/phase-test-writer.md` | `3ff4e556f45943f3a9161ee7603c42368f02dbfe84f840906d3bd8c9c4018412` |
| `plugins/dvtp/agents/phase-verifier.md` | `4a0a941866d659a45499d36020f473050e49f8490b083178607384e9c6168d53` |
| `plugins/dvtp/skills/coders/SKILL.md` | `a41d22afb5d214caa12f976a5225901d4abbc1ffabcf6421035997804043007e` |
| `plugins/dvtp/skills/commit-checks/references/phase_tool.sha256` | `8ef1387a2eb12fcaf56ac0c528c5417611d3b633c42c51125639c80eee8a6fb8` |
| `plugins/dvtp/skills/process-milestone-phase/SKILL.md` | `182116065c6e9530f4ffdb1133d1400369109ca39da3934aa6799e1aa0f7d23e` |
| `plugins/dvtp/skills/process-phase/references/implement.md` | `46a3c5948ca40eeeb521a96bf312ccf75bc32f0042bfbcfce808115db37e2b67` |
| `plugins/dvtp/skills/process-phase/references/trials.md` | `39788ede9ae182fab17891644d264284cb7f013ebdedd56d6469e7854b94f639` |
| `plugins/dvtp/skills/process-phase/scripts/codex_gate.py` | `c8ce9143b320c8530bd3cd192ab40db5492eca016d9757e6de7d6b8747e27446` |
| `plugins/dvtp/skills/process-phase/scripts/milestone_execution.py` | `d1b011c2eb749dccb32a25c9cbd100cbc4e898ccada2c1425b4c4010d6865cd0` |
| `plugins/dvtp/skills/process-phase/scripts/milestone_state.py` | `14a26f383c836d1c621096e5536ec047cc5049a3f79dc54fd32ebd80263096d7` |
| `plugins/dvtp/skills/process-phase/scripts/phase_tool.py` | `7618f93cf4879a8bd0441f8a36843489c2991722a979059e925a4c3ab7cfa05a` |
| `plugins/dvtp/skills/process-roadmap-phase/SKILL.md` | `db8f0d3b3810b81627544845de6aa2a094f2454a926e0ec4d3435c1ce564dbdb` |
| `plugins/dvtp/skills/process-roadmap-phase/references/implement.md` | `46a3c5948ca40eeeb521a96bf312ccf75bc32f0042bfbcfce808115db37e2b67` |
| `plugins/dvtp/skills/process-roadmap-phase/references/trials.md` | `39788ede9ae182fab17891644d264284cb7f013ebdedd56d6469e7854b94f639` |
| `plugins/dvtp/skills/process-roadmap-phase/scripts/codex_gate.py` | `c8ce9143b320c8530bd3cd192ab40db5492eca016d9757e6de7d6b8747e27446` |
| `plugins/dvtp/skills/process-roadmap-phase/scripts/milestone_execution.py` | `d1b011c2eb749dccb32a25c9cbd100cbc4e898ccada2c1425b4c4010d6865cd0` |
| `plugins/dvtp/skills/process-roadmap-phase/scripts/milestone_state.py` | `14a26f383c836d1c621096e5536ec047cc5049a3f79dc54fd32ebd80263096d7` |
| `plugins/dvtp/skills/process-roadmap-phase/scripts/phase_tool.py` | `7618f93cf4879a8bd0441f8a36843489c2991722a979059e925a4c3ab7cfa05a` |
| `skills/coders/SKILL.md` | `239f3b141541f86188293e7532cc6832f55955f03782fc6f78be6ef811b93f96` |
| `skills/milestone/process-phase/SKILL.md` | `4c7c1dbc25405be6f077625f0db004e5ad3a2363ba369b032e6968bc05f6b5f4` |
| `skills/phase/process-phase/SKILL.md` | `616960660338c0ae96cc4d6dba198fa03011c8595eff7a4c5175954417e78dd1` |
| `skills/phase/process-phase/references/implement.md` | `6e0aa85b218a58828ff27f45e37d5c9c0c20efbff49b73f2a60328bb33b4b863` |
| `skills/phase/process-phase/references/trials.md` | `0646e551e092c1b3998339c8c0f19848203e08776af2c16118189e1ce71a528d` |
| `skills/phase/process-phase/scripts/codex_gate.py` | `c8ce9143b320c8530bd3cd192ab40db5492eca016d9757e6de7d6b8747e27446` |
| `skills/phase/process-phase/scripts/milestone_execution.py` | `d1b011c2eb749dccb32a25c9cbd100cbc4e898ccada2c1425b4c4010d6865cd0` |
| `skills/phase/process-phase/scripts/milestone_state.py` | `14a26f383c836d1c621096e5536ec047cc5049a3f79dc54fd32ebd80263096d7` |
| `skills/phase/process-phase/scripts/phase_tool.py` | `7618f93cf4879a8bd0441f8a36843489c2991722a979059e925a4c3ab7cfa05a` |
| `tests/test_own_index.py` | `822efd8da93ff06c9f8b02fe9e079b7dfd7cb5e3017cb1648ad127531a946fe9` |
| `tests/test_plugins.py` | `4cba9629cb47e082e4eb0074856ab8fb2c685a1c34e8cf917619b0aa34798877` |
| `tests/test_toolchain.py` | `cdb0b9a1e7b8ebd278276e3db6b9817f6b4d697b59e6769ca4357f568a597d60` |
| `tests/test_tools.py` | `408b3bbf6d5700a5fae05e6c0985648066a7070ebf245fea750c5af089f365c7` |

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
