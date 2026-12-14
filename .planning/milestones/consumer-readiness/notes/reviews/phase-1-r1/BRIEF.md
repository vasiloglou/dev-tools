# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Try to refute the phase 1 contract on an ordinary fresh checkout and with legal inputs outside the corpus. Check authorization boundaries, privacy, C34–38, compatibility and parity mutations. Read only the worktree diff and relevant tracked evidence. No private settings, journals, transcripts, client manipulation, paid tools or live trials. Give concrete reproducible inputs and expected versus actual for each distinct finding and a verdict.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. The nine rows report structural setup only, every verification remains unverified, unsafe inputs refuse, both deliveries agree, legacy modes remain intact and inspection leaves the selected checkout unchanged.

## The change under review

The work from `bb213befe8ee20de4ba8c75b064a5c4ac4ad2a67` to the working tree at `90820aeb127e` with uncommitted changes. Its diff is `.planning/milestones/consumer-readiness/notes/reviews/phase-1-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/consumer-readiness/notes/reviews/phase-1-r1/diff.patch` | `c39ce54772124198414df59f1ad89b6a29ef773fa5d93daf6dcce66408f31db3` |
| `.devtools/components/COMPONENTS.md` | `e770419f82d227e476ae7260ba3a19cbc05c63702239ed089f49e634e8bf8933` |
| `.devtools/components/decisions/32579077cebd4a79ad5733650821adf2.json` | `1af00d6f25033ab3ff7b79b707b5f9aef4565338714dc062b5116ba07b893f2a` |
| `.devtools/components/decisions/49792aa2e16049d8b7c0296aedc7ca3f.json` | `564e5ad5cf985412f3dd9b55767367f3477b79b44ec9a6f93ad138bccc58b306` |
| `.devtools/components/decisions/ae58a172fc274fcc8d8b286b11491977.json` | `f4bbb79f9711682babb7a9aac7fb7bd4cc386049b8878850fb4ac0b5360a9fd0` |
| `.devtools/components/decisions/d5b84689f7f34a2e94fd22fadfabfab6.json` | `321a512105a4c0672ce0e616de26e7075c5b6686c94d5e908ca8fa8e66495507` |
| `.devtools/components/decisions/f5efc876e4f6448593793015cfd09c81.json` | `99139f11bd395cb946b12c003ec5d9308b206dbcde70121cba43a242eea4f0ad` |
| `.devtools/components/modules/_root.md` | `d1a5e4edb6d4b3943a7c2ba7ba63ede2450f31c7ed0f42e7f25ccea5d790328e` |
| `.devtools/components/modules/skills.md` | `53bd4fc02fd3c7cab3959cfd266d1f4836a88dfd1146a68d5b45c140402cd6e7` |
| `.devtools/components/receipts/00ace78668cd41fea9ad6adc87d4483d.json` | `833a6dd224c68692af7fab0a1758d30048b75967ae2dda64ef2119c811963218` |
| `.devtools/components/receipts/01bf33f79c4d41a68d9aac0b9794d64a.json` | `902c197aff2bd5536d6517fb8fe0334f3bd421578e5b3dba0a5dc9237a20c37c` |
| `.devtools/components/receipts/035253ca00c443d380c29d0f6c8d1797.json` | `e8351d3f8e9b7bf0524f65860ad8c6addf5061ff157c548c25d6f1638408fff8` |
| `.devtools/components/receipts/190971011b054a8db53414d81baf492e.json` | `21ccaa72c19abf54fcd36d9f119d3a0d54a1459fc0fdcb6996bfbb2971baf906` |
| `.devtools/components/receipts/24cbffdd846440d7a3ee353b11e33cca.json` | `19a400bb0e8da263ad64c2f73b7e6c5246e52186a4272b903293f5e15e9606e9` |
| `.devtools/components/receipts/25f6eba31d68410f86adf05ecd8fed7a.json` | `6a60ea6c7abc9f60f1427367d84cb11466428ce0f85f14e040398da6f209df85` |
| `.devtools/components/receipts/37ee5f1b3835450b88060b70f105d498.json` | `dcb7e87b851f25d22c0ecf9c473a5d871770855761e8844fb310a87f07469962` |
| `.devtools/components/receipts/39019cb0f6644d849a184ae4bd7fe4c6.json` | `d131079e6a3741082f8ecbb8c11c4c756f67715b71a53149a69e8ffa77b8ef21` |
| `.devtools/components/receipts/45f7f9fe18ce44409e844f80c3365ea5.json` | `6f379bfe8a2a6ba6ec83318b91a5f1e23d8681794d4e23dbff3bb5f5290823f7` |
| `.devtools/components/receipts/4ec3b2a95c214fe5bbd298cbb7abdd2a.json` | `be1dc67da9631d94f5333f2ebf25649545349cdf1d7c21aa22f09d84fb307b5b` |
| `.devtools/components/receipts/5379bd397f7d441c8d0e8cbab73b9312.json` | `124bb2b8088390092197c1a277d3218feffa156116035dbacadd2aa621867f19` |
| `.devtools/components/receipts/5844b607eccf424cb874ea355415e732.json` | `582fb4bf5f1c2c7a1317be06756d38c72b79adc9859e15a0a6ca772a87ad1230` |
| `.devtools/components/receipts/5e7274e08532440f8d7fc28a550f52c3.json` | `574f99aeb5a5b311b6486144a006d941d2d9b40cbc21cfa9d5fe1591d8c39e2b` |
| `.devtools/components/receipts/6cbe4f8e48614c0ea14d3f21398f9a4e.json` | `84ffa923b5ff48449e305fee9b007dc03ea0ebd7215202d60f91f78a8a766314` |
| `.devtools/components/receipts/710fb900ca7045cd9ae8bb5bbc2df29e.json` | `5afdb94e4f51743f8e826a5d4e9e0dfae9e35dd5ad79971b915530505126a0f2` |
| `.devtools/components/receipts/7470162066bb499490d8e3639e93e3ca.json` | `e5c930a7f0ab952facce9f242ca94bf3901eec6902c12745facdb0c4ac6ad87a` |
| `.devtools/components/receipts/851e9cc611e14502b49a78be5ffc70af.json` | `0cee5b533efc9410d6077eef07eae3ca1756f4b8270a04c58fefe6621774140b` |
| `.devtools/components/receipts/89c9d4723b524a3bad5333ef32b4f4a2.json` | `87e15fba988803b91761c4e2ef481ee97fbf835ca3f96f0e6a3c6113bbcec513` |
| `.devtools/components/receipts/8b9924af298341eda6b0dfaa184d6749.json` | `948627b0c94e8ce305c3be3025e7ca6bf0d2e03ef519fc61b1f86fe80ec9206b` |
| `.devtools/components/receipts/a689dc119b8f4a3399a4eb28a78c6843.json` | `dd0d7b2192612b3695e6c3787bd778968f8cdf748f9cffa69f3d08aec66e8ce8` |
| `.devtools/components/receipts/ac6c19a350f8436889193d9331acd7f5.json` | `cd89b464125fa83f432bda31935bbbd8abd34ebe806bd6f7796f7bc18e75fd87` |
| `.devtools/components/receipts/b2ba350d7dfb4f02a191f3a5a4e06e8e.json` | `b3dd4b1ff7b43bca5d77efa3b5dcc81919a965fb1160d710dc98b958160731bc` |
| `.devtools/components/receipts/b8d117536d4a460892324731d33a3cb5.json` | `847d8ddb532cdb65192be5f0fa9e7a19f912b42cd4e71aa479de0570c2c393f4` |
| `.devtools/components/receipts/d6379e81a6d145d4ba05a3b2f9fecafa.json` | `b995a5ca56ad98445656f494ea56e314d023815d02c75f3415a537df5a1e26c7` |
| `.devtools/components/receipts/e7cd57adbf1d4dfab137d9de50e0d418.json` | `e534f34005d666064b12ea80051b564bac14fe685f1c680a4c8d1d57118b0e33` |
| `.devtools/components/receipts/f802788a78d84e659de9170870e54932.json` | `51ac4638f3dfed3ab611841733d9d735a7268f04da627430c50c5384a345bba4` |
| `.devtools/reach-evidence.json` | `3467b1102f00cb718d786eb7d3ddbc3e59bf4c5f34dbdbef1e74c9cf43629069` |
| `.planning/milestones/consumer-readiness/README.md` | `17afd31cf2aa5c60a80664ddb3a8e822a3d38c47c76c6722f4c177ac4c3c75c5` |
| `.planning/milestones/consumer-readiness/evidence/capture-entry-baseline.json` | `8f44892ec0f6d173978edc5e5c2109cf91228be6c9dcee907046a29e6c8ff220` |
| `.planning/milestones/consumer-readiness/evidence/phase-1/readiness.json` | `e01f66d1b0f66dca7ffc4a23ac7e65d9c80b3fb040d5b9cf282ecefc3af68b37` |
| `.planning/milestones/consumer-readiness/notes/auto-intake.md` | `4d6312e87935106015989962c34e29d557f304d574a0c60d14ca32a51e4c5e4e` |
| `.planning/milestones/consumer-readiness/notes/phase-1-answers.json` | `62d01b1c387e8786997abdbbb287139230d4933b03f57e2a375d85609a83cbfa` |
| `.planning/milestones/consumer-readiness/notes/phase-1-corpus/README.md` | `8b8ea207746ce188288cec976850c8a22a47f581daeba54388ce3c50aa5bac97` |
| `.planning/milestones/consumer-readiness/notes/phase-1-ruling.md` | `9017b694e1ca2deef00668f01cd06f0b9733a155cb689e8204a53ef64f7b390c` |
| `.planning/milestones/consumer-readiness/notes/phase-1-spec.md` | `6b349ce24b3216e730161dc046973710e5abf913e4d4b8548f916b300e0a579d` |
| `.planning/milestones/consumer-readiness/notes/phase-1/reach-start.json` | `56112324aea54be010a46a0d0f0782a4b004dff9d109c6291efbd10a4fdbfd84` |
| `.planning/milestones/consumer-readiness/notes/phase-4-capture-regressions.md` | `3b4ff730b9dc80deec507da6fae451f930939c173c2c26d7dd3e84e51508e263` |
| `devtools/PLUGIN_VERSION` | `83d303e6b26d4650921ff1388729c76bb1397419877ffcf30cb403e2a5501421` |
| `devtools/ci_local.sh` | `f5c03062bb9ca3ccaf0603b3d105a2cac668b14de0d2d35aef63f5ba666b5796` |
| `devtools/plugin_parity.py` | `ab8853da3b64659ac181ce2069d302b595f311918b71d5e7a3df6596ff8a936c` |
| `devtools/release_plugins.py` | `6d6abe5b5304b90d81cd4c90c1d6de15ac7831b245606766fa8feb854ad0d400` |
| `docs/adopt.html` | `d63f9ba6c001c44d54583bbe3dc9ca123b30a46407e620d34c15d754d34e0204` |
| `docs/coders.html` | `2e6ef755e3b96a684d08c1fe09cb86cc5ac3a6b8e40478cdb0ffa199a15b39cd` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `4e8a37bbc2fd85777e8646e8b0ab8aa37268e5650f72f599c1d468ef9187a3d3` |
| `plugins/dvtm/skills/commit-checks/SKILL.md` | `e071306c4235474955aeee44c9d7523b07bfcafaf48d3111e88bac5e6fa9b13f` |
| `plugins/dvtm/skills/commit-checks/scripts/check.py` | `ae4580e327368108964383e15a02f3d411f45accbd6c4f58f5d9b8073e2baa5f` |
| `plugins/dvtm/skills/commit-checks/scripts/install.py` | `7998086de0d51486a63380d7326cd2286e54636a4645a38093f3f8ca4fc460ed` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `668475d9b7a14394c63b087b0095f1b432d536008f47d68e6933704455549c14` |
| `plugins/dvtp/skills/commit-checks/SKILL.md` | `a879809492799bb35995435db5ef0b5d3a8ecabf500165d335fd7b19d087567a` |
| `plugins/dvtp/skills/commit-checks/scripts/check.py` | `ae4580e327368108964383e15a02f3d411f45accbd6c4f58f5d9b8073e2baa5f` |
| `plugins/dvtp/skills/commit-checks/scripts/install.py` | `7998086de0d51486a63380d7326cd2286e54636a4645a38093f3f8ca4fc460ed` |
| `skills/commit-checks/SKILL.md` | `85c0d7e08836bb4370f162582a00da7b66ad07e27f2508a1b147b83870901432` |
| `skills/commit-checks/scripts/check.py` | `ae4580e327368108964383e15a02f3d411f45accbd6c4f58f5d9b8073e2baa5f` |
| `skills/commit-checks/scripts/install.py` | `7998086de0d51486a63380d7326cd2286e54636a4645a38093f3f8ca4fc460ed` |
| `tests/fixtures/plugin-parity/cells.json` | `fa92592981e8baa820dc073152e1e61a99c1b6b660aec82def6aab5cd2d3a11c` |
| `tests/test_commit_checks.py` | `c4df5c537fcf15e77218f22d4701f24de20313c204e30da3992518a79e11f1ed` |
| `tests/test_commit_install.py` | `29aa130e7c97865620df9922174fecc81ecd42b037c16fbf1b4a19170721be43` |
| `tests/test_plugin_parity.py` | `f7cb7b373c93c9501b8e1339ddc93a126d0f8c554511cb775a66b37265911011` |
| `tests/test_plugins.py` | `6bb33628ebba8d35b9ebeb4d05264184df0a5e9072f13e50f512809500759c6e` |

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
