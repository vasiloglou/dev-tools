# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Try to refute the scoped evidence contract on new and upgraded units in either provider. Examine live gates, history replay and close for bypasses, stale evidence, privacy and failures that prevent legitimate recovery. No live services, private journals or changes.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. 7A Both plugins can verify review, selected checks, refactoring and closure with public replay.
- C2. 7B Trusted policy and measured completion enforce consent and scope while retaining native defaults.
- C3. 7C Missing, held, stale or wrong evidence and unresolved questions prevent advancement without corrupting approved files.

## The change under review

The work from `d421fc3a` to the working tree at `0c56f40b6eee`. Its diff is `.planning/milestones/plugin-feature-parity/notes/reviews/phase-7-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/plugin-feature-parity/notes/reviews/phase-7-r1/diff.patch` | `cb6b88b0b552b52d4a462920c12b05a55f83c191837422ae86f488a87b1215dd` |
| `.devtools/components/COMPONENTS.md` | `889f4f30fdf7e6eebaa481c8129d224a826302667316fbeff01c3e569be35d24` |
| `.devtools/components/decisions/11de6feb63c1424b87f89ca4a2b18d80.json` | `6de3d36c7113168d74268deede63a8550b9a62cb284ff4be89041b8671529c64` |
| `.devtools/components/decisions/59a7b6e587eb4ca4a92f84f3023245ce.json` | `c0a8b8f4d0a5bd2522ec3f3ce2a355bea9aa68a72739f4f6976d7bfa9b4040ab` |
| `.devtools/components/decisions/9f5ace618f3d415b89a050eda49e7e06.json` | `3273734eae70c7a9566b9e9561715ec97c17ec6a230a4d5e80f8cb7e064d03d8` |
| `.devtools/components/decisions/bc4c9a4e0d224905aa0f5aa0e9fecf57.json` | `77bfe2be5644642bf20b76bc5db43d8f4590c5497ed2ad5be43b1868cf27350f` |
| `.devtools/components/graph.md` | `4d59e27ec3da2a8974758e68735fc83be4283441c72e657fa6b38c82a5f20e5c` |
| `.devtools/components/modules/skills.md` | `68fc7dc8d784bddcf5e6b4dfc37f35fe2cf3c713071127452a11d0d82b413a7a` |
| `.devtools/components/receipts/21b79425ed0b4360929828f5bc249dba.json` | `5836b7556175332eb46845b99e20a796f2626b2b35fbae475e2de83c6a97fb91` |
| `.devtools/components/receipts/638fbcb84a1849f4902b7de348384d5a.json` | `80b09721388ce13957a897215a2a91387a3a0de8ab3944573eb1306e555a8504` |
| `.devtools/components/receipts/90019a5ae304433caf894e48a9b5a66c.json` | `04a25f94ca21f4be67cdc4d98d466c3a7972587f5274f276cc3c4476f427aeb9` |
| `.devtools/components/receipts/a4a8fac2801d44b183682378a2629c42.json` | `2f4a02ebbe4ab2f0cbcc9454e34313382b6d9e938889cd597c9bfa5f924625b5` |
| `.devtools/components/receipts/a56876109b6d4fe4b8a2501f2d663fc7.json` | `82380ee658901eeb6a69265b1f4b06f9fd9ab699c8dac1af3e66f48f847236dd` |
| `.devtools/components/receipts/aadc26c2393e47bf8486677c7f7f6b59.json` | `a6b7fc155cec9f29abf3aa3850afa88187f1a06591802dfa189eec32da567d59` |
| `.devtools/components/receipts/b019c6ead2bb4c4185c3c232955ad3c6.json` | `b39dc945c55931d6014b3ee8d2b18f91e5c7b0c93de0199bdd2ca803708d5a44` |
| `.devtools/components/receipts/b446ce95e66943c0b7ce5769df83f4ba.json` | `5c7e5bfd0ba29a7a762a08187a8d7f2abc82e3b5601467a82e58e47ca83078d0` |
| `.devtools/reach-evidence.json` | `4d4975a0916a20e9924032756894294d46cbefc8212ff36bc50e08176a8bdd10` |
| `.planning/milestones/plugin-feature-parity/README.md` | `97de09324f8e7e00e7670d37239d56d56845942c854990f0d811c53ee85dc364` |
| `.planning/milestones/plugin-feature-parity/notes/phase-7-ruling.md` | `f20cef5d2ca04d2ac5190d597b2bb9f934d2f7b22b3e261a09bdc3b13a738a1a` |
| `.planning/milestones/plugin-feature-parity/notes/phase-7-spec.md` | `4523be260d95a9d0d43795c71a2d330b7ac2c7a76cbbb8a3439ba85623883f33` |
| `.planning/milestones/plugin-feature-parity/notes/phase-7/component-review.md` | `42abbdd856483e0e1c9378bafd241ca5336d0dbaee84fc497527e52d7da91fc3` |
| `.planning/milestones/plugin-feature-parity/notes/phase-7/initial-tests.md` | `21670d1b84ccb8aadeda7cfa789b96928c749b3afef63c99116b06621dfd1fc8` |
| `.planning/milestones/plugin-feature-parity/notes/phase-7/reach-start.json` | `7d0eb74c180af08213548e9abd52a492c975aa5615c5ae668ff95f3847996b90` |
| `.planning/milestones/plugin-feature-parity/notes/phase-7/readiness-initial.json` | `dde302ebaa9776d6a2ac8426d2111b17f7ae2701c524ae15e5085496d4a0768b` |
| `devtools/PLUGIN_VERSION` | `bbab81dca58f2b892db293acbba7fe5731667b67876f6812e3e7b9e2253a5c51` |
| `devtools/plugin_inventory.json` | `20a1ba206b01df496c7a1cf157b9b8e524f7b7e46e6d585d90c02e90e8955bbd` |
| `docs/coders.html` | `ae7c191b0bed372a5d6a538782ec6193fc6d6d4d03cd612312749b4cb2155cc0` |
| `docs/milestone.html` | `ddbc95a5dca4b62519821b9c7d9063cc36230b41ec44107516f27a4b94559f6a` |
| `docs/phase.html` | `8c58542368c6e6235981ebbc0ff92b06a4b783bfcccae47b4154960e3fc39977` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `ac5fdcd45732ace927d617d785248c5d747c8600a736b7cccc38da4cd701eb63` |
| `plugins/dvtm/skills/commit-checks/references/phase_tool.sha256` | `3ae10f718bb798f91e4ca28106afd7c7863425e0e8bd7ecfd54fdfc8119bda80` |
| `plugins/dvtm/skills/handle-issue/SKILL.md` | `0377c2748b39a5e39496475dc21d3ab0f838ec565dc59db71aa315524c59dbe0` |
| `plugins/dvtm/skills/process-milestone-phase/SKILL.md` | `ab40f8b824fa62161eaf26a1b22ba9143ac70f8a9dae009dbefb91e7f0e487e1` |
| `plugins/dvtm/skills/process-milestone-phase/references/verification-selection.md` | `ba93c0671ec3b437c62432d26c74926918013a29a6cd2b44a5b7f4cd2b8e1511` |
| `plugins/dvtm/skills/process-milestone/SKILL.md` | `cbc6446e383076dd6104ed41290df52f5868bc5bb913855d31ad2ee869043e2e` |
| `plugins/dvtm/skills/process-phase/references/verification-selection.md` | `ba93c0671ec3b437c62432d26c74926918013a29a6cd2b44a5b7f4cd2b8e1511` |
| `plugins/dvtm/skills/process-phase/references/verify.md` | `3d4ade504b58d2b91a3acc63f2192a095b83efd7f8d4231641eb00438fe6b2ed` |
| `plugins/dvtm/skills/process-phase/scripts/milestone_state.py` | `141d6bcefc88b97433104e49c2c05f43b7b9da5c36e51c5f05cc27e0754b7842` |
| `plugins/dvtm/skills/process-phase/scripts/phase_tool.py` | `cb130a84aa1fdee1ffed3cc67b78615e05761353a8afd879ae40af9f8440a79c` |
| `plugins/dvtm/skills/process-phase/scripts/phase_verification.py` | `fed99dc1aa0bc46f59d9700eaf33ce0f8b9e96dfed2c6f108e4f816e5eb32dd2` |
| `plugins/dvtm/skills/process-roadmap-phase/SKILL.md` | `96bb6df46f607f55d7940b4336ac1395c435d773615b9b0bccf6982d32d8e7dc` |
| `plugins/dvtm/skills/process-roadmap-phase/references/verify.md` | `3d4ade504b58d2b91a3acc63f2192a095b83efd7f8d4231641eb00438fe6b2ed` |
| `plugins/dvtm/skills/process-roadmap-phase/scripts/milestone_state.py` | `141d6bcefc88b97433104e49c2c05f43b7b9da5c36e51c5f05cc27e0754b7842` |
| `plugins/dvtm/skills/process-roadmap-phase/scripts/phase_tool.py` | `cb130a84aa1fdee1ffed3cc67b78615e05761353a8afd879ae40af9f8440a79c` |
| `plugins/dvtm/skills/process-roadmap-phase/scripts/phase_verification.py` | `fed99dc1aa0bc46f59d9700eaf33ce0f8b9e96dfed2c6f108e4f816e5eb32dd2` |
| `plugins/dvtm/skills/start-milestone/SKILL.md` | `c5b34e422150944660a6635b8ba6752d0a65a2bcfe525771e2d38e96d1d0b162` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `eed8ee1123b8ec7658a2567b62f356dcf4cb0952719482930b5be2c581ceb909` |
| `plugins/dvtp/skills/commit-checks/references/phase_tool.sha256` | `3ae10f718bb798f91e4ca28106afd7c7863425e0e8bd7ecfd54fdfc8119bda80` |
| `plugins/dvtp/skills/handle-issue/SKILL.md` | `f5751a5b82fcdabc456f27f619ca9fda637f8cb81c27366f4b4c18797e457592` |
| `plugins/dvtp/skills/process-milestone-phase/SKILL.md` | `e28aa8d486410de80fde6c570ff3eca17d702e296ce2abb5085017708825cb82` |
| `plugins/dvtp/skills/process-milestone-phase/references/verification-selection.md` | `ba93c0671ec3b437c62432d26c74926918013a29a6cd2b44a5b7f4cd2b8e1511` |
| `plugins/dvtp/skills/process-milestone/SKILL.md` | `50eeec2c248fcd295eee9360cb4d7be4a7d7d7a9080c778c1407d6df4a99530e` |
| `plugins/dvtp/skills/process-phase/references/verification-selection.md` | `ba93c0671ec3b437c62432d26c74926918013a29a6cd2b44a5b7f4cd2b8e1511` |
| `plugins/dvtp/skills/process-phase/references/verify.md` | `9321192d4f6f262f3d5862fa3a2d456dbe749d6cafb4d204d072d8c49c25fd20` |
| `plugins/dvtp/skills/process-phase/scripts/milestone_state.py` | `141d6bcefc88b97433104e49c2c05f43b7b9da5c36e51c5f05cc27e0754b7842` |
| `plugins/dvtp/skills/process-phase/scripts/phase_tool.py` | `cb130a84aa1fdee1ffed3cc67b78615e05761353a8afd879ae40af9f8440a79c` |
| `plugins/dvtp/skills/process-phase/scripts/phase_verification.py` | `fed99dc1aa0bc46f59d9700eaf33ce0f8b9e96dfed2c6f108e4f816e5eb32dd2` |
| `plugins/dvtp/skills/process-roadmap-phase/SKILL.md` | `0c6f7c7b9ba3537e6aa4b46f12d83733d7cf6bd82db4697909d539ca762819a5` |
| `plugins/dvtp/skills/process-roadmap-phase/references/verify.md` | `9321192d4f6f262f3d5862fa3a2d456dbe749d6cafb4d204d072d8c49c25fd20` |
| `plugins/dvtp/skills/process-roadmap-phase/scripts/milestone_state.py` | `141d6bcefc88b97433104e49c2c05f43b7b9da5c36e51c5f05cc27e0754b7842` |
| `plugins/dvtp/skills/process-roadmap-phase/scripts/phase_tool.py` | `cb130a84aa1fdee1ffed3cc67b78615e05761353a8afd879ae40af9f8440a79c` |
| `plugins/dvtp/skills/process-roadmap-phase/scripts/phase_verification.py` | `fed99dc1aa0bc46f59d9700eaf33ce0f8b9e96dfed2c6f108e4f816e5eb32dd2` |
| `plugins/dvtp/skills/start-milestone/SKILL.md` | `2b8d92ee2d40cbc1abdb46da50198ff9719a9bcc88fea0ba932d402e48924f2f` |
| `skills/handle-issue/SKILL.md` | `b3dd6a632c69ceb2e2a9a4bd562ba470d2692a60a5c6f574a3b29503a7fa13bc` |
| `skills/milestone/process-milestone/SKILL.md` | `e3292028038be680d73cec99a4a7b613e683eb048c28bfa204dc80fecaaeb5a8` |
| `skills/milestone/process-phase/SKILL.md` | `fac36179e939f5dbb7eef35dd99fd7b9a2f2b4b6c1da13c03c63473769498150` |
| `skills/milestone/process-phase/references/verification-selection.md` | `e9f0847d57b6bcb4ae200c952bdbd8978f9d057bd33cb6d76fb2f41a387bc581` |
| `skills/milestone/start-milestone/SKILL.md` | `f39e523aafe9f857f2821ab509057eddf4fd16b78f4aad29516103795e3f117f` |
| `skills/phase/process-phase/SKILL.md` | `928ceb63b5bd31bce12d2351e5e1664ef358c641cd6bc6a9f0ace67a4727d026` |
| `skills/phase/process-phase/references/verify.md` | `271f2269101611dddeb042dc29bede4fd2490a915660edabb8ccc3fabb7aef01` |
| `skills/phase/process-phase/scripts/milestone_state.py` | `141d6bcefc88b97433104e49c2c05f43b7b9da5c36e51c5f05cc27e0754b7842` |
| `skills/phase/process-phase/scripts/phase_tool.py` | `cb130a84aa1fdee1ffed3cc67b78615e05761353a8afd879ae40af9f8440a79c` |
| `skills/phase/process-phase/scripts/phase_verification.py` | `fed99dc1aa0bc46f59d9700eaf33ce0f8b9e96dfed2c6f108e4f816e5eb32dd2` |
| `tests/test_own_index.py` | `f30e0bfd0330bc6d58cd37992a23f005d24aeb1d1275be6e3c8a7dca41be7e3a` |
| `tests/test_plugins.py` | `1026d1c7b85c55311573fb40dcda1df39a1a9798e07bc9a37cf52500baa06552` |
| `tests/test_python_safety_workflow.py` | `f4ee56031f1048c767473f63dbb1452f345564683e9a4840b9c2afb0bd6efe5e` |
| `tests/test_review_tool.py` | `b5c7cad59bc27107cc2e09e427bac5b3375015c0ca85031d09ce77a3f41f23bc` |
| `tests/test_toolchain.py` | `3eefd704a2168b53f44325f41362eed814aabf05bcf550e9defaea9f8590274b` |
| `tests/test_tools.py` | `123c43f0ea250e77ac054ab2e7c2b204fb4eace132d69544337d1410b3ee5e2d` |
| `tests/test_usage_capture.py` | `e527c8e41b80e5ca73f47d9b89bc6d342556baa3e6508508a9a156fc89832916` |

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
