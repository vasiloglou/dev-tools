# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Does this diff satisfy phase 2? Check call identity, ambiguous overlap, partial streams, recovery, review single-writer behavior, privacy and legacy compatibility. Each distinct proven call must count once. Helpers cannot qualify a driver. Registration must precede dispatch. Preserve child results if collection fails. The diff puts product source first. The supplemental reach-evidence.patch covers the subsequent evidence-only change to f4fb0816. State any truncation. Reproduce each defect with path, scenario, expected and observed consequences. Begin each finding with a unique literal F1:, F2:, F3: and so on. End on exactly VERDICT: APPROVE or VERDICT: CHANGES_REQUESTED.

## The change under review

The work from `d3b539d9` to the working tree at `2167cfd7c125`. Its diff is `.planning/milestones/delegated-token-accounting/notes/reviews/phase-2-r1/diff.patch`.
- new: .planning/milestones/delegated-token-accounting/notes/phase-2/reach-evidence.patch (not tracked yet, so not in the diff: read it whole)

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/delegated-token-accounting/notes/reviews/phase-2-r1/diff.patch` | `7c39f263a9399447560000e2e0db5be6bba9b7b6c7e80769e29e687d33e7cd3f` |
| `skills/coders/scripts/usage_accounting.py` | `93b1db7f837556e9680a6713af4791a52ffa85a95f869255ed205204eccfa8a4` |
| `skills/coders/scripts/usage_capture.py` | `25487df772f08a32a5887b6402c5f94564f99ecc4e1e58865a5a9423b7199350` |
| `skills/milestone/process-phase/scripts/review_tool.py` | `43206d14d4995f9627a1c2b2020e676cc861f245a0ce27cfd7a8a0302a0b80c8` |
| `.planning/milestones/delegated-token-accounting/notes/phase-2-spec.md` | `19146acdd37691b2045c8bfe857d509dc4cb9c8112c9d9efb878c758853be334` |
| `tests/test_usage_capture.py` | `d948eb182448c0e514924636fd33fd8bd9ce175e19ace8b105a46941f787bf7f` |
| `tests/test_review_tool.py` | `28c49585e42cac5ba4acd7ad96cc5537d31e1f069ba2d1f24e9d6be26702657d` |
| `.devtools/components/COMPONENTS.md` | `5b5a701f96f2a1b97a807139ec81ba6f16424888bdd5c1a1d758ec99d9d4d86e` |
| `.devtools/components/modules/_root.md` | `ffbe62f768c195052c2c1d2701ff8f95417c85b9216e6388e3d6ba868d2c7fa1` |
| `.devtools/components/modules/skills.md` | `b427abcef2027f5e025530306fe8cd6b32d03c95e57fe6b67d65f134d1df89f7` |
| `.planning/milestones/delegated-token-accounting/notes/phase-2-gate.md` | `9860dc794fd6e1ac5d6bc81c5ef3f44e38103b42b8a8dfb48bbe626dce634302` |
| `.planning/milestones/delegated-token-accounting/notes/phase-2/README.md` | `139d5be9e24b81aa0e32221352b9f4e51b37bbbcfb66edc1ad062d4fcfc4b5e6` |
| `.planning/milestones/delegated-token-accounting/notes/phase-2/answers.md` | `310816df9d34727ee814c5737bc9d73070828dc2a04e4d263dacea696404992b` |
| `.planning/milestones/delegated-token-accounting/notes/phase-2/baseline.txt` | `06161479dccbb8f10006a6178c6262d8eb1ae90ab628f8ca649d1dfdbd010d7e` |
| `.planning/milestones/delegated-token-accounting/notes/phase-2/cases.json` | `3756c306646edd7d6424a9b87b7aabd7f4c1729abbfcac7a2a9eb8d2952d9b96` |
| `.planning/milestones/delegated-token-accounting/notes/phase-2/reach-start.json` | `641deb6b2151411483c186231055e9240394a03b5b75827acf44ee474728f166` |
| `.planning/milestones/delegated-token-accounting/notes/phase-2/readiness.json` | `00c1a9758debc9296ccc639923313b4c69537bcd0b2b587f7b008e10914d3b0f` |
| `devtools/PLUGIN_VERSION` | `90425c7dcc6b4dbf2497828cf9990b0843428c6114a5b72c23eaabd324abfb0e` |
| `devtools/ci_local.sh` | `2066f8a8c7130454bcfd168ce9e5f1c1545f6c0bcf65241705e0b1ff1d7f420f` |
| `devtools/plugin_parity.py` | `b15c3eda21c7cb7b0dc6286669a524fb9e0947702713022653d546a317ea903d` |
| `devtools/release_plugins.py` | `0b9753c0062428254639737e25c6a0d8140b445a6601cf4800464d68bef90b1c` |
| `docs/coders.html` | `674bd17d5a6ec3f80ecfadf3684e02dea30348c2cdfe832cfde07877eb5284e3` |
| `docs/phase.html` | `78994a3f4a9cb6faf979ea019f91d2ff1829f5deb840c77656bc9d8ee8515d72` |
| `docs/token-accounting.html` | `0079314a82f95ffb94c121487228efeccaa7c7657c2149a7d634a42a9d775303` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `76834d792f1cccbaaf06a6f04839f85f6728b6a9f41894590ac95d586afc702a` |
| `plugins/dvtm/skills/coders/SKILL.md` | `97113b41c5cf02eb70f14fd7daf642da2d5637a7b21740f13854d94ed43f0f1b` |
| `plugins/dvtm/skills/coders/scripts/usage_accounting.py` | `93b1db7f837556e9680a6713af4791a52ffa85a95f869255ed205204eccfa8a4` |
| `plugins/dvtm/skills/coders/scripts/usage_capture.py` | `25487df772f08a32a5887b6402c5f94564f99ecc4e1e58865a5a9423b7199350` |
| `plugins/dvtm/skills/process-milestone-phase/references/review-tool.md` | `17f23c929aa6122df903097f81218d2dd412b4e4629ba9840a90f6b0c4cdd642` |
| `plugins/dvtm/skills/process-milestone-phase/scripts/review_tool.py` | `43206d14d4995f9627a1c2b2020e676cc861f245a0ce27cfd7a8a0302a0b80c8` |
| `plugins/dvtm/skills/process-phase/references/review-tool.md` | `17f23c929aa6122df903097f81218d2dd412b4e4629ba9840a90f6b0c4cdd642` |
| `plugins/dvtm/skills/process-phase/scripts/review_tool.py` | `43206d14d4995f9627a1c2b2020e676cc861f245a0ce27cfd7a8a0302a0b80c8` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `ddfd17060c8ad18d79dd25a2ccafc2c24f23e74665428c130acdfcbbc2ec0eee` |
| `plugins/dvtp/skills/coders/SKILL.md` | `b950b53fa423670891156ccbc39b033e59bc0bf766402ba3078ee931ccee8b9f` |
| `plugins/dvtp/skills/coders/scripts/usage_accounting.py` | `93b1db7f837556e9680a6713af4791a52ffa85a95f869255ed205204eccfa8a4` |
| `plugins/dvtp/skills/coders/scripts/usage_capture.py` | `25487df772f08a32a5887b6402c5f94564f99ecc4e1e58865a5a9423b7199350` |
| `plugins/dvtp/skills/process-milestone-phase/references/review-tool.md` | `17f23c929aa6122df903097f81218d2dd412b4e4629ba9840a90f6b0c4cdd642` |
| `plugins/dvtp/skills/process-milestone-phase/scripts/review_tool.py` | `43206d14d4995f9627a1c2b2020e676cc861f245a0ce27cfd7a8a0302a0b80c8` |
| `plugins/dvtp/skills/process-phase/references/review-tool.md` | `17f23c929aa6122df903097f81218d2dd412b4e4629ba9840a90f6b0c4cdd642` |
| `plugins/dvtp/skills/process-phase/scripts/review_tool.py` | `43206d14d4995f9627a1c2b2020e676cc861f245a0ce27cfd7a8a0302a0b80c8` |
| `skills/coders/SKILL.md` | `b1b48e47a55e7ff092e7a5ed7ac8564cdeb21f370487c6bff606d1ff3879e9b8` |
| `skills/milestone/process-phase/references/review-tool.md` | `4f3f21c821c3f2623759ccc00c01f8437b5a3432e81a1f24b83418a1cb829981` |
| `tests/fixtures/plugin-parity/cells.json` | `66a91e2f72a27767f72e38913745e878a51c9e819bfb689b59375ceae3b0375d` |
| `tests/test_plugin_parity.py` | `f3b0ae9c547a05575d90d3d420ae53bba47f9b624786886dc3f530fc98b5999a` |
| `tests/test_usage_accounting.py` | `327aefe268a2d8c306f3568ab050be7ee19b74b058d785a3fe77e8990cdca026` |
| `tests/test_usage_reporting.py` | `a6080fc78316fadd004a632d8ee299416a1299b1f856712093ed1ad99162d711` |
| `.planning/milestones/delegated-token-accounting/notes/phase-2/reach-evidence.patch` | `77d8d997183470374c9ce2a220244ab858a20f0241a66b239bbac68a6bd639af` |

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
