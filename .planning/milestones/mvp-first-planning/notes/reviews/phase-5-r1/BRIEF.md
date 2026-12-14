# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Adversarial phase 5 C7–C8 implementation review against its approved spec. Prioritize correctness of status planning comparisons, estimate binding and concrete failures across both workflows. Distinguish extensions and note coverage limits. Focus on shared sources. Limit 400 words. Read only. Do not invoke external tools or other reviewers. Report each finding with a distinct F-number and concrete counterexample. Do not access .codex, credentials or personal files.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. Both public planning views preserve initial and previous baselines. Growth and transfers are advisory.
- C2. Added lines are compared with approved estimates at Git endpoints. Missing inputs cannot imply a ratio. Strict thresholds apply.

## The change under review

The work from `5e0fbe76e9b6b40b1eb08baac87f00a074a0c0e8` to the working tree at `9eff7a975ac8`. Its diff is `.planning/milestones/mvp-first-planning/notes/reviews/phase-5-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/mvp-first-planning/notes/reviews/phase-5-r1/diff.patch` | `2414f633d3a7ac29c5f5b1a27e568b11d48ec4659a6e7cefccbaa56fad1cc461` |
| `.planning/milestones/mvp-first-planning/notes/phase-5-spec.md` | `fabed437d3409c7893150e88a79fcbe67a91cea4953b9a849f9f2d3508021239` |
| `skills/milestone/process-milestone/SKILL.md` | `e1fde38552afa434d79236454f05633edd582b2fbe483abc9b4dd8d77055faf3` |
| `skills/milestone/process-phase/SKILL.md` | `9413f9f832a7e0b9f96e71f5c1ac20abc2b6f852d5fbecd3bb24e262eb8f405f` |
| `skills/milestone/process-phase/references/milestone-record-format.md` | `9e6c83d395c81850d153341dc8ffa4008bb6694ec031f5a7a756ec5877216e91` |
| `skills/milestone/process-phase/references/review-and-record.md` | `4cb142d1d13f2bf7861cc5ee61324a5e07cb3a2f970396c88a909abc95e9ecbe` |
| `skills/milestone/process-phase/references/review-convergence.md` | `89cb5d038d4bb293dae3a3c677fa6448f9ea1f70215d87442c2049104b6bff24` |
| `skills/milestone/process-phase/references/spec-note-contract.md` | `35096ba77d7e2483e27f04f45d0809cb3b3bc920b3e247ffd26c353a2db2bffb` |
| `skills/milestone/start-milestone/SKILL.md` | `9d47a4bb9739c9d1c8bac0f5e049c0278514be13c90a14015e0dbce01018af4b` |
| `skills/phase/process-phase/SKILL.md` | `54d81445a7b0a2d26d0e820f5d699472c0c4246a4b37d70468c7f9501ef2af63` |
| `skills/phase/process-phase/references/close.md` | `8f76dcb138b7418a8a99ad7d422a4bc1490229e52bd867ad8496ef8bc324f14c` |
| `skills/phase/process-phase/references/implement.md` | `0d702620bb397bbfd6d478203f843373ff4eda0ea303ba36722c6b8bbe31cf66` |
| `skills/phase/process-phase/references/plan.md` | `ef0ff0d5c26e6f4bb9f597f8ad33e9786dd8d821710b88a62c5063e0e331717d` |
| `skills/phase/process-phase/scripts/milestone_state.py` | `21bd5a85f3979c0721edf0137f18e42be2c177eaf6aee66facd45a30fe572971` |
| `skills/phase/process-phase/scripts/phase_tool.py` | `486c442d10702581b29a2e5098349c177caa63f871235f22239d8dbac58bbbc4` |
| `skills/phase/process-phase/templates/PLAN.md` | `fdb6ee347f3b69bd42d8059a865c1e84a16281b633d7d664391944567b371fd7` |
| `skills/phase/process-phase/templates/SUMMARY.md` | `3009b2309f5b7429afae5ed646f2ccc08efa1db626ec23752cb996a0eef84f8e` |
| `devtools/PLUGIN_VERSION` | `d8f3e6b0f7817c4ad634608dc673833c04c255c7ad2ef87ece9a443579553d25` |
| `devtools/ci_local.sh` | `f64531643dd333c41e8bdf59a1533a3d6f358543ec86981ef104f35dacfa2caa` |
| `devtools/plugin_parity.py` | `6f644fc77c369c8c1eb997ba5cdd311ba55912e8be97fcd0393d06c4b1f90c0a` |
| `devtools/release_plugins.py` | `f8803359979fa2119481edf19450d085a95b0e66a4df0a89b94353b826ee88ad` |
| `tests/fixtures/plugin-parity/cells.json` | `b9735dd4cf11207fad7a5aaec608e1f38ca097d2657b098eef9ceefb4848d3b4` |
| `tests/test_plugin_parity.py` | `95067ca7b85439be841612b25e898fb00a3c7c5349751c566534508a806979af` |
| `tests/test_plugins.py` | `a329ed8b715067edba4e788f886a9825d6356ed4bcd4adb19e6ee510d0e5edb8` |
| `tests/test_tools.py` | `6eda2252b8dfd9dca136ea2519e36b391a6764f083a7e9ae89df9882f951b2cd` |
| `docs/milestone.html` | `0aa0f67bfd855fcac59b7113eec3ba2595599113606e737c49f453301ec03c3f` |
| `docs/phase.html` | `b4aa8f1d24f4883820c1e81c293ff604cb712a8d0d63ff523262a6a916eaa648` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `9ea32c80e4e947fd18a1d0e9328d7d8e378a56414ab89d9f10e38a9c8d40c96c` |
| `plugins/dvtm/skills/commit-checks/references/phase_tool.sha256` | `4cf8628167c86ee9df71b6a67da9ed3096ff4851679ad4c0cb6bb4091d551edd` |
| `plugins/dvtm/skills/process-milestone-phase/SKILL.md` | `773da1e16f2294deb2dfaadb903c41b713e3891ed3143e82e0d73532a983dc7f` |
| `plugins/dvtm/skills/process-milestone-phase/references/milestone-record-format.md` | `4d98d3fadf1c3ad64d9ed2d1bf10207ea8adb34ef24070214347fe279b33e7ea` |
| `plugins/dvtm/skills/process-milestone-phase/references/review-and-record.md` | `10757b4b7517736f621e6f1cc9fe8ddaa270ef35f58d065bac15dfbf0179fada` |
| `plugins/dvtm/skills/process-milestone-phase/references/review-convergence.md` | `89cb5d038d4bb293dae3a3c677fa6448f9ea1f70215d87442c2049104b6bff24` |
| `plugins/dvtm/skills/process-milestone-phase/references/spec-note-contract.md` | `845edbde658cb08b70f19a9a9a9495b386cb22128e6447d578ddb786ecbe5f11` |
| `plugins/dvtm/skills/process-milestone/SKILL.md` | `5d5bcf4bc9c2e31edad0d8b256b3d374d3f19b722c29818e5b7bdf5e4f5bd681` |
| `plugins/dvtm/skills/process-phase/references/close.md` | `0e19f1f13efded2508ad2ac0a02f0486ff5429207c3376e77c4ed47fd66506d5` |
| `plugins/dvtm/skills/process-phase/references/implement.md` | `f1405551ca5fc2d31dc712db4acce8d76d69cdb7ade6a604e76c611d756c8ddf` |
| `plugins/dvtm/skills/process-phase/references/milestone-record-format.md` | `4d98d3fadf1c3ad64d9ed2d1bf10207ea8adb34ef24070214347fe279b33e7ea` |
| `plugins/dvtm/skills/process-phase/references/plan.md` | `fd2fa403e363881678b3d7dc78f841c5476fadfa2acd2ef5e689060c35f5fc02` |
| `plugins/dvtm/skills/process-phase/references/review-and-record.md` | `10757b4b7517736f621e6f1cc9fe8ddaa270ef35f58d065bac15dfbf0179fada` |
| `plugins/dvtm/skills/process-phase/references/review-convergence.md` | `89cb5d038d4bb293dae3a3c677fa6448f9ea1f70215d87442c2049104b6bff24` |
| `plugins/dvtm/skills/process-phase/references/spec-note-contract.md` | `845edbde658cb08b70f19a9a9a9495b386cb22128e6447d578ddb786ecbe5f11` |
| `plugins/dvtm/skills/process-phase/scripts/milestone_state.py` | `21bd5a85f3979c0721edf0137f18e42be2c177eaf6aee66facd45a30fe572971` |
| `plugins/dvtm/skills/process-phase/scripts/phase_tool.py` | `486c442d10702581b29a2e5098349c177caa63f871235f22239d8dbac58bbbc4` |
| `plugins/dvtm/skills/process-phase/templates/PLAN.md` | `1e5e4a37ef2f32094f1e66353be5bb58f5fa2fc82dce288745967bb977eb72b7` |
| `plugins/dvtm/skills/process-phase/templates/SUMMARY.md` | `3009b2309f5b7429afae5ed646f2ccc08efa1db626ec23752cb996a0eef84f8e` |
| `plugins/dvtm/skills/process-roadmap-phase/SKILL.md` | `4d937b7ce811d98ccf01a0a21eee6b6062fed1b30df5b44d83bbd54b5d4100d8` |
| `plugins/dvtm/skills/process-roadmap-phase/references/close.md` | `0e19f1f13efded2508ad2ac0a02f0486ff5429207c3376e77c4ed47fd66506d5` |
| `plugins/dvtm/skills/process-roadmap-phase/references/implement.md` | `f1405551ca5fc2d31dc712db4acce8d76d69cdb7ade6a604e76c611d756c8ddf` |
| `plugins/dvtm/skills/process-roadmap-phase/references/plan.md` | `fd2fa403e363881678b3d7dc78f841c5476fadfa2acd2ef5e689060c35f5fc02` |
| `plugins/dvtm/skills/process-roadmap-phase/scripts/milestone_state.py` | `21bd5a85f3979c0721edf0137f18e42be2c177eaf6aee66facd45a30fe572971` |
| `plugins/dvtm/skills/process-roadmap-phase/scripts/phase_tool.py` | `486c442d10702581b29a2e5098349c177caa63f871235f22239d8dbac58bbbc4` |
| `plugins/dvtm/skills/process-roadmap-phase/templates/PLAN.md` | `1e5e4a37ef2f32094f1e66353be5bb58f5fa2fc82dce288745967bb977eb72b7` |
| `plugins/dvtm/skills/process-roadmap-phase/templates/SUMMARY.md` | `3009b2309f5b7429afae5ed646f2ccc08efa1db626ec23752cb996a0eef84f8e` |
| `plugins/dvtm/skills/start-milestone/SKILL.md` | `c59a2b457035d050396b1f54f8d06ea16cc0851d00366c10a9864a42e0706050` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `8d16aa05e6c92329ad7e27fb8a02938eaa83e338a2e66cba46dacfbae3fd2ccd` |
| `plugins/dvtp/skills/commit-checks/references/phase_tool.sha256` | `4cf8628167c86ee9df71b6a67da9ed3096ff4851679ad4c0cb6bb4091d551edd` |
| `plugins/dvtp/skills/process-milestone-phase/SKILL.md` | `d1478453e2838bd9af8cc37a0d59547feeea94e9b056105b959e06f738708e95` |
| `plugins/dvtp/skills/process-milestone-phase/references/milestone-record-format.md` | `4d98d3fadf1c3ad64d9ed2d1bf10207ea8adb34ef24070214347fe279b33e7ea` |
| `plugins/dvtp/skills/process-milestone-phase/references/review-and-record.md` | `10757b4b7517736f621e6f1cc9fe8ddaa270ef35f58d065bac15dfbf0179fada` |
| `plugins/dvtp/skills/process-milestone-phase/references/review-convergence.md` | `89cb5d038d4bb293dae3a3c677fa6448f9ea1f70215d87442c2049104b6bff24` |
| `plugins/dvtp/skills/process-milestone-phase/references/spec-note-contract.md` | `845edbde658cb08b70f19a9a9a9495b386cb22128e6447d578ddb786ecbe5f11` |
| `plugins/dvtp/skills/process-milestone/SKILL.md` | `148fb9833702822a26b31300bb55234b0f156fc555ab29211155cb7725dc5c0d` |
| `plugins/dvtp/skills/process-phase/references/close.md` | `0e19f1f13efded2508ad2ac0a02f0486ff5429207c3376e77c4ed47fd66506d5` |
| `plugins/dvtp/skills/process-phase/references/implement.md` | `057daebe6d06f86fd625a18d9e1da5170bb4bc3d18e71d870a25830d39160de3` |
| `plugins/dvtp/skills/process-phase/references/milestone-record-format.md` | `4d98d3fadf1c3ad64d9ed2d1bf10207ea8adb34ef24070214347fe279b33e7ea` |
| `plugins/dvtp/skills/process-phase/references/plan.md` | `a0c173371a3aa71f7cb98b738a239ea998a9e72dde3960a811e9082619dbef57` |
| `plugins/dvtp/skills/process-phase/references/review-and-record.md` | `10757b4b7517736f621e6f1cc9fe8ddaa270ef35f58d065bac15dfbf0179fada` |
| `plugins/dvtp/skills/process-phase/references/review-convergence.md` | `89cb5d038d4bb293dae3a3c677fa6448f9ea1f70215d87442c2049104b6bff24` |
| `plugins/dvtp/skills/process-phase/references/spec-note-contract.md` | `845edbde658cb08b70f19a9a9a9495b386cb22128e6447d578ddb786ecbe5f11` |
| `plugins/dvtp/skills/process-phase/scripts/milestone_state.py` | `21bd5a85f3979c0721edf0137f18e42be2c177eaf6aee66facd45a30fe572971` |
| `plugins/dvtp/skills/process-phase/scripts/phase_tool.py` | `486c442d10702581b29a2e5098349c177caa63f871235f22239d8dbac58bbbc4` |
| `plugins/dvtp/skills/process-phase/templates/PLAN.md` | `1e5e4a37ef2f32094f1e66353be5bb58f5fa2fc82dce288745967bb977eb72b7` |
| `plugins/dvtp/skills/process-phase/templates/SUMMARY.md` | `3009b2309f5b7429afae5ed646f2ccc08efa1db626ec23752cb996a0eef84f8e` |
| `plugins/dvtp/skills/process-roadmap-phase/SKILL.md` | `ce39f74a23586f6c12aee554f9b81a1dfde9418671193152cc638dcd5e1f0b8e` |
| `plugins/dvtp/skills/process-roadmap-phase/references/close.md` | `0e19f1f13efded2508ad2ac0a02f0486ff5429207c3376e77c4ed47fd66506d5` |
| `plugins/dvtp/skills/process-roadmap-phase/references/implement.md` | `057daebe6d06f86fd625a18d9e1da5170bb4bc3d18e71d870a25830d39160de3` |
| `plugins/dvtp/skills/process-roadmap-phase/references/plan.md` | `a0c173371a3aa71f7cb98b738a239ea998a9e72dde3960a811e9082619dbef57` |
| `plugins/dvtp/skills/process-roadmap-phase/scripts/milestone_state.py` | `21bd5a85f3979c0721edf0137f18e42be2c177eaf6aee66facd45a30fe572971` |
| `plugins/dvtp/skills/process-roadmap-phase/scripts/phase_tool.py` | `486c442d10702581b29a2e5098349c177caa63f871235f22239d8dbac58bbbc4` |
| `plugins/dvtp/skills/process-roadmap-phase/templates/PLAN.md` | `1e5e4a37ef2f32094f1e66353be5bb58f5fa2fc82dce288745967bb977eb72b7` |
| `plugins/dvtp/skills/process-roadmap-phase/templates/SUMMARY.md` | `3009b2309f5b7429afae5ed646f2ccc08efa1db626ec23752cb996a0eef84f8e` |
| `plugins/dvtp/skills/start-milestone/SKILL.md` | `a5e0270a6a48280d73b4f2aa8cc96b71ae485b756f567b41c166cd1cdaef16a5` |
| `.devtools/components/COMPONENTS.md` | `298d116ace4e1c40e35075f3b7a76893ccfd582750ebc78349a55600da2306f6` |
| `.devtools/components/decisions/128eec6b5a364210b4018a2aed1aa1e8.json` | `8f53c54ed2480dcaec644b77dda652a0af28916fa66b37e1d5778f91c42d6a66` |
| `.devtools/components/decisions/c68e3f963a694c50b99e283fd62e3e7d.json` | `602ff639b2306d461079dbe4beab6ff27c761d38a47e696701d49c2d180cf4d4` |
| `.devtools/components/decisions/dbf6d33fe095468bb1847fbcc52d3e15.json` | `fbb1142731ebbcb9104fc33b994a851581e8e41b0535d10447113c11e773a277` |
| `.devtools/components/modules/_root.md` | `99d56bec475dc47149e5e2f105fa5eb1234b4340f127954f7027f118f7403d8a` |
| `.devtools/components/modules/skills.md` | `63a3ccbf88cf4481aba19ca40b699cfa9b447720a5831db6adc51ba641743419` |
| `.devtools/components/receipts/69608c4b0fc84b8982bd407e277153f7.json` | `a618e10d940e72b854a1294d514c67ad92c178dce913a1bf9c41d16614db8d9d` |
| `.devtools/components/receipts/7a908c56178043f697134c0419b2cd32.json` | `e8bc06a295b9a8a21bc47b6a132dd42e16d4e06fdc2b76d8e19502149cc0528c` |
| `.devtools/components/receipts/8f9826b1de3e48489211b60390962dc7.json` | `48fe1956bf917e1c92eab65cc658b4b22f036b218c41d794e6ec1d2c48f067f0` |
| `.devtools/components/receipts/924c13d3213643639764e92e4a74fd9c.json` | `9067746cde2b05e098452107aba30fd1a187e02046b65e815430eaff2059d767` |
| `.devtools/components/receipts/bdce391763dc43caaa3ce22e3ff77689.json` | `4fed91a6d85a8f5b5981775a84e9c20761b7fb7c2a9783594cb3bdfba7d86bf7` |
| `.devtools/components/receipts/d1a36729d3844cb28a313e3bc397e990.json` | `c04e6c3434eab111b5662a50fa540058b9d840b0e89dd5315d57b5149bc9493b` |
| `.planning/milestones/mvp-first-planning/notes/phase-5-answers.json` | `cb274a155440940b3d3ecde54c1b35293f5085d595c54caad6645c215a27d41e` |
| `.planning/milestones/mvp-first-planning/notes/phase-5-corpus/README.md` | `afcf4c1677ee5342e0fdb16aecd3e111b53a0185b90575d75b3855a91edb2488` |
| `.planning/milestones/mvp-first-planning/notes/phase-5-gate.md` | `ff043e4b16ffeaf2d6bd85fca6ec5e81b7c6a4c845b0d3ba63f3c995fdf7fedc` |
| `.planning/milestones/mvp-first-planning/notes/phase-5/findings.md` | `5171cb0cbdd6688121183e44b2978c7eceb5588fc89d325afa23dd7f5fe7a03d` |
| `.planning/milestones/mvp-first-planning/notes/phase-5/reach-start.json` | `5081e3b4f3d019b619ba5eba352d52b9fbb6beb9d7188e34828400d1a004cfef` |
| `.planning/milestones/mvp-first-planning/notes/phase-5/readiness-initial.json` | `e01f66d1b0f66dca7ffc4a23ac7e65d9c80b3fb040d5b9cf282ecefc3af68b37` |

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
