# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Try to refute the F1–F8 repairs at 43ccc302 against the approved phase 1 contract. Look for legal counterexamples in the changed behavior, including shared errors missed by parity. Give a minimal reproducible input and expected versus actual per finding, distinguish newly introduced failures from surviving ones. Only worktree diff and tracked sources or disposable synthetic fixtures. No private settings, transcripts, journals, client changes, paid tools, network or live trials. Give a verdict.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. Passive inspection keeps privacy boundaries, treats unsupported capture as unknown and does not mistake disabled or stale wiring for configured. Both plugin deliveries agree, legacy modes are preserved and the four mirrored regressions fail parity.

## The change under review

The work from `bb213befe8ee20de4ba8c75b064a5c4ac4ad2a67` to the working tree at `43ccc302cc8e` with uncommitted changes. Its diff is `.planning/milestones/consumer-readiness/notes/reviews/phase-1-r2/diff.patch`.
- new: .planning/milestones/consumer-readiness/notes/reviews/phase-1-r1/BRIEF.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/consumer-readiness/notes/reviews/phase-1-r1/FINDINGS.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/consumer-readiness/notes/reviews/phase-1-r1/brief.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/consumer-readiness/notes/reviews/phase-1-r1/diff.patch (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/consumer-readiness/notes/reviews/phase-1-r1/review.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/consumer-readiness/notes/reviews/phase-1-r1/run.json (not tracked yet, so not in the diff: read it whole)

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/consumer-readiness/notes/reviews/phase-1-r2/diff.patch` | `a3d2be52fd880f62ee6c5f21a3e865ad596b28b2401ccad96a0256f9f688f644` |
| `.devtools/components/COMPONENTS.md` | `76eceabef39e2364c35b4590d74fd0fd4e2f1085cb8afcbd9c9c4408d49ad988` |
| `.devtools/components/decisions/32579077cebd4a79ad5733650821adf2.json` | `1af00d6f25033ab3ff7b79b707b5f9aef4565338714dc062b5116ba07b893f2a` |
| `.devtools/components/decisions/49792aa2e16049d8b7c0296aedc7ca3f.json` | `564e5ad5cf985412f3dd9b55767367f3477b79b44ec9a6f93ad138bccc58b306` |
| `.devtools/components/decisions/76514e0aae564926aa940a886c3f4e2b.json` | `8599f7d25193f59d4c1b82f63ce887dfd3d9d3382796d02164c64a792d57f419` |
| `.devtools/components/decisions/ae58a172fc274fcc8d8b286b11491977.json` | `f4bbb79f9711682babb7a9aac7fb7bd4cc386049b8878850fb4ac0b5360a9fd0` |
| `.devtools/components/decisions/d1bf6b46f9d348a3820095ec81152ed9.json` | `60ace982d012a877ef2fdbf079fff94c5273542ce0038760586f5ea29c9edf4a` |
| `.devtools/components/decisions/d5b84689f7f34a2e94fd22fadfabfab6.json` | `321a512105a4c0672ce0e616de26e7075c5b6686c94d5e908ca8fa8e66495507` |
| `.devtools/components/decisions/d8e8135bfbcc4525ad0bd6da179b69ea.json` | `329dbea3878b1f829da33cedd9744a260e6be9362f523d9db67e053569518521` |
| `.devtools/components/decisions/f5efc876e4f6448593793015cfd09c81.json` | `99139f11bd395cb946b12c003ec5d9308b206dbcde70121cba43a242eea4f0ad` |
| `.devtools/components/modules/_root.md` | `57ee09004df4bb31166b56a79ef65871f356a7598ec10da1c783c0b1bf000d8d` |
| `.devtools/components/modules/skills.md` | `f2934e3ef467dce9af4023b0c1ecc1774dfd6620c422dda2ad7de4e441a63a57` |
| `.devtools/components/receipts/00ace78668cd41fea9ad6adc87d4483d.json` | `833a6dd224c68692af7fab0a1758d30048b75967ae2dda64ef2119c811963218` |
| `.devtools/components/receipts/01bf33f79c4d41a68d9aac0b9794d64a.json` | `902c197aff2bd5536d6517fb8fe0334f3bd421578e5b3dba0a5dc9237a20c37c` |
| `.devtools/components/receipts/035253ca00c443d380c29d0f6c8d1797.json` | `e8351d3f8e9b7bf0524f65860ad8c6addf5061ff157c548c25d6f1638408fff8` |
| `.devtools/components/receipts/190971011b054a8db53414d81baf492e.json` | `21ccaa72c19abf54fcd36d9f119d3a0d54a1459fc0fdcb6996bfbb2971baf906` |
| `.devtools/components/receipts/220ab73e4117477cad47e094a5f2a37e.json` | `ec34239db33f3626131e97feb7af250c7bd471ad081849f0ca0e1b09ba6c66a9` |
| `.devtools/components/receipts/23adc228dcad4369b33965ed9a2ad430.json` | `2575990b6e8bb94163c42959a85e05fa42160d6c045dab4b46bc5ffa0bc7dfb1` |
| `.devtools/components/receipts/24cbffdd846440d7a3ee353b11e33cca.json` | `19a400bb0e8da263ad64c2f73b7e6c5246e52186a4272b903293f5e15e9606e9` |
| `.devtools/components/receipts/25f6eba31d68410f86adf05ecd8fed7a.json` | `6a60ea6c7abc9f60f1427367d84cb11466428ce0f85f14e040398da6f209df85` |
| `.devtools/components/receipts/266af98ef94840d6921f598f405c63a2.json` | `af277b8f3c2014554bcb1ea23a98a982ece60ed4c4eb737cb1c046cf849fb7d3` |
| `.devtools/components/receipts/37ee5f1b3835450b88060b70f105d498.json` | `dcb7e87b851f25d22c0ecf9c473a5d871770855761e8844fb310a87f07469962` |
| `.devtools/components/receipts/39019cb0f6644d849a184ae4bd7fe4c6.json` | `d131079e6a3741082f8ecbb8c11c4c756f67715b71a53149a69e8ffa77b8ef21` |
| `.devtools/components/receipts/45f7f9fe18ce44409e844f80c3365ea5.json` | `6f379bfe8a2a6ba6ec83318b91a5f1e23d8681794d4e23dbff3bb5f5290823f7` |
| `.devtools/components/receipts/46fc3e35eb724187a490356a99b4f333.json` | `bf37cece730580e8572cc4a4f18e66f761e946a7ae8434d2233691feb32ee8bf` |
| `.devtools/components/receipts/4ec3b2a95c214fe5bbd298cbb7abdd2a.json` | `be1dc67da9631d94f5333f2ebf25649545349cdf1d7c21aa22f09d84fb307b5b` |
| `.devtools/components/receipts/5379bd397f7d441c8d0e8cbab73b9312.json` | `124bb2b8088390092197c1a277d3218feffa156116035dbacadd2aa621867f19` |
| `.devtools/components/receipts/5844b607eccf424cb874ea355415e732.json` | `582fb4bf5f1c2c7a1317be06756d38c72b79adc9859e15a0a6ca772a87ad1230` |
| `.devtools/components/receipts/5e7274e08532440f8d7fc28a550f52c3.json` | `574f99aeb5a5b311b6486144a006d941d2d9b40cbc21cfa9d5fe1591d8c39e2b` |
| `.devtools/components/receipts/69060382b0c841b0b90e16cb7962c6e9.json` | `f1726349b2aeac3b410923d37ff30cfffe3079ddbb9780069e2b029449512092` |
| `.devtools/components/receipts/6cbe4f8e48614c0ea14d3f21398f9a4e.json` | `84ffa923b5ff48449e305fee9b007dc03ea0ebd7215202d60f91f78a8a766314` |
| `.devtools/components/receipts/710fb900ca7045cd9ae8bb5bbc2df29e.json` | `5afdb94e4f51743f8e826a5d4e9e0dfae9e35dd5ad79971b915530505126a0f2` |
| `.devtools/components/receipts/7470162066bb499490d8e3639e93e3ca.json` | `e5c930a7f0ab952facce9f242ca94bf3901eec6902c12745facdb0c4ac6ad87a` |
| `.devtools/components/receipts/798df0a6f9bf466383094ac372a0c101.json` | `ac17b203856362284d58ed0cb8f3af057337add4d347181160deb3f818a955fe` |
| `.devtools/components/receipts/851e9cc611e14502b49a78be5ffc70af.json` | `0cee5b533efc9410d6077eef07eae3ca1756f4b8270a04c58fefe6621774140b` |
| `.devtools/components/receipts/89c9d4723b524a3bad5333ef32b4f4a2.json` | `87e15fba988803b91761c4e2ef481ee97fbf835ca3f96f0e6a3c6113bbcec513` |
| `.devtools/components/receipts/8b9924af298341eda6b0dfaa184d6749.json` | `948627b0c94e8ce305c3be3025e7ca6bf0d2e03ef519fc61b1f86fe80ec9206b` |
| `.devtools/components/receipts/a689dc119b8f4a3399a4eb28a78c6843.json` | `dd0d7b2192612b3695e6c3787bd778968f8cdf748f9cffa69f3d08aec66e8ce8` |
| `.devtools/components/receipts/ac6c19a350f8436889193d9331acd7f5.json` | `cd89b464125fa83f432bda31935bbbd8abd34ebe806bd6f7796f7bc18e75fd87` |
| `.devtools/components/receipts/b2ba350d7dfb4f02a191f3a5a4e06e8e.json` | `b3dd4b1ff7b43bca5d77efa3b5dcc81919a965fb1160d710dc98b958160731bc` |
| `.devtools/components/receipts/b8d117536d4a460892324731d33a3cb5.json` | `847d8ddb532cdb65192be5f0fa9e7a19f912b42cd4e71aa479de0570c2c393f4` |
| `.devtools/components/receipts/c4ec1bcfd1854fd281b6eb2d426b732e.json` | `22f555d1e1cc5e3a99d143dfae7d49a2393c3d5cc44481e98ed08ad229bf2641` |
| `.devtools/components/receipts/ca5a4fd12e934a38b77aa0648ee37205.json` | `62285be45309b76f230e9ac9577ae1714b3fcc01d1748f6e38001b9d90fc028c` |
| `.devtools/components/receipts/d6379e81a6d145d4ba05a3b2f9fecafa.json` | `b995a5ca56ad98445656f494ea56e314d023815d02c75f3415a537df5a1e26c7` |
| `.devtools/components/receipts/e6b7e1f2ca954fed9c6eaf1d54a4e7a8.json` | `16b3812ab20f63f3f5d9a3744d58952dcf3d38d811ee863752eef686f3823e1e` |
| `.devtools/components/receipts/e7cd57adbf1d4dfab137d9de50e0d418.json` | `e534f34005d666064b12ea80051b564bac14fe685f1c680a4c8d1d57118b0e33` |
| `.devtools/components/receipts/eb2fd51f059246e5bf7056b25e051706.json` | `354301ef1faf9607a0fa63592c89cb86cd58574316699661d08d4eb4261a3549` |
| `.devtools/components/receipts/ec0f09a02d794f6e97dea20bebdd29f9.json` | `1f24c085727d13ba9c2b57ec2786fa3cf4884fa899fb0e7c5305e85a892196cf` |
| `.devtools/components/receipts/f802788a78d84e659de9170870e54932.json` | `51ac4638f3dfed3ab611841733d9d735a7268f04da627430c50c5384a345bba4` |
| `.devtools/components/receipts/fe004e9b0edd4143b2c887ea871c1e42.json` | `f53d34a58345939f9a5619ffad84d44914d5d5ec7fc6860cd8db47ffd7544dae` |
| `.devtools/reach-evidence.json` | `a765a8cd3df785ccdfed50a53aaece2504c3c36d860a9e96cbb42fc8a8f34e78` |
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
| `devtools/PLUGIN_VERSION` | `40c43ab8e7ce30cc40918279add8264f655245245092136cf31362f990100836` |
| `devtools/ci_local.sh` | `d5797584a62febb5f184983fa85a3bb90e28fdd9b6cca5204398af06532676bc` |
| `devtools/plugin_parity.py` | `5f9e9aaba38c281b496d10c72ce51f03947ada0fe96a134ddbcd3d389dd3d8c2` |
| `devtools/release_plugins.py` | `5fa6b40119c0e8a28e8958333413bf1cf5453264fa7d8bcaff740d45950e6f03` |
| `docs/adopt.html` | `9764c6750ea89723a4e99ea3295784790d0f32cf86c171688605f3856cdd6e9d` |
| `docs/coders.html` | `2e6ef755e3b96a684d08c1fe09cb86cc5ac3a6b8e40478cdb0ffa199a15b39cd` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `19e59db9954b5111cbb02818a971412446a97e6b5434a3d9c38ee66eed846a79` |
| `plugins/dvtm/skills/commit-checks/SKILL.md` | `4a9e945073523719bfdd4b5ad33b5d49d06c5398d58a970bf45f939058c1a9dc` |
| `plugins/dvtm/skills/commit-checks/scripts/check.py` | `a600e71df00a7c3b4448af940596ce99ec44d478f1e8525311d4b7547ac51b9c` |
| `plugins/dvtm/skills/commit-checks/scripts/install.py` | `d1b0adacc1b7a1d74e421be92c545eea4a90671d734e396fd571365600be8d92` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `9ce17f085a30cdfc8580a4d963b424d751907cf7c2a83703956a22e396452f94` |
| `plugins/dvtp/skills/commit-checks/SKILL.md` | `c60c442bdd4987140eabc5fd6e0020e3832c499f9939d3af14503161ef320daa` |
| `plugins/dvtp/skills/commit-checks/scripts/check.py` | `a600e71df00a7c3b4448af940596ce99ec44d478f1e8525311d4b7547ac51b9c` |
| `plugins/dvtp/skills/commit-checks/scripts/install.py` | `d1b0adacc1b7a1d74e421be92c545eea4a90671d734e396fd571365600be8d92` |
| `skills/commit-checks/SKILL.md` | `c09931123d274ed7621a25b6dc87ee3fe3997f1f2da96378b799db58da27b609` |
| `skills/commit-checks/scripts/check.py` | `a600e71df00a7c3b4448af940596ce99ec44d478f1e8525311d4b7547ac51b9c` |
| `skills/commit-checks/scripts/install.py` | `d1b0adacc1b7a1d74e421be92c545eea4a90671d734e396fd571365600be8d92` |
| `tests/fixtures/plugin-parity/cells.json` | `313562e37cbde93d2ae2869134e0f87f2cc1a2c41fb8cffa3b18b613f4ace0e5` |
| `tests/test_commit_checks.py` | `2bc81f35a2506a60180846935e0a22ea3cf9a2d271eeeba27af68c356df14bea` |
| `tests/test_commit_install.py` | `ec44acc778dc901976e82f761d601616e90cacb98e27a53c64d8025ccc9141e5` |
| `tests/test_plugin_parity.py` | `c6a80fea7c6419cf69cb4f981aa1bc400cd9a569124a20851c5bc11e3c283a5f` |
| `tests/test_plugins.py` | `6bb33628ebba8d35b9ebeb4d05264184df0a5e9072f13e50f512809500759c6e` |
| `.planning/milestones/consumer-readiness/notes/reviews/phase-1-r1/BRIEF.md` | `156f20ad4ad9e187c34b5895a9850ec2bf57f2c4144d4eabe2753f993ba77a16` |
| `.planning/milestones/consumer-readiness/notes/reviews/phase-1-r1/FINDINGS.md` | `1e149ad811f1fb5e481abf76259660b35211e32934cfdda46413fb99f44a5c5d` |
| `.planning/milestones/consumer-readiness/notes/reviews/phase-1-r1/brief.json` | `0834ffde94f17bf6c732a4d4082886f6534047f708b3c56755c37191bc520cec` |
| `.planning/milestones/consumer-readiness/notes/reviews/phase-1-r1/diff.patch` | `c39ce54772124198414df59f1ad89b6a29ef773fa5d93daf6dcce66408f31db3` |
| `.planning/milestones/consumer-readiness/notes/reviews/phase-1-r1/review.md` | `b93bd8c079767853404a36d8cb0ec677bcac2237cf776cc36e297976c6b32a37` |
| `.planning/milestones/consumer-readiness/notes/reviews/phase-1-r1/run.json` | `99047f795a84da3f66888b84878c2da3debf644082bdb335128d01826093e69a` |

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
