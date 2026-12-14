# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Does phase 1 meet its approved criteria, including wrong inputs, both installed copies and all selected controls? Review the diff against its base and the spec, including changes to the observations and their callers. Stay read-only, no live launches. Report findings as F1. etc. on separate lines and give a final verdict.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. Only one qualifying sibling open run explains a missing local entry and no foreign data leaks into the result.
- C2. Local success, activation checks, listings, completion and read-only behavior are preserved.
- C3. Both packages and both harnesses detect wrong controls including symmetric changes and retain coherent guidance.

## The change under review

The work from `4ee8bf92d2bc9e1712d6e71b7b56d078f6966c33` to the working tree at `89d30387c357`. Its diff is `.planning/milestones/unattended-phase-progress/notes/reviews/phase-1-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/unattended-phase-progress/notes/reviews/phase-1-r1/diff.patch` | `54d3d30f69df21e23a052749d81b8293490d3e5fda9ef014412d857ac15f01c1` |
| `.devtools/components/COMPONENTS.md` | `da257e06f40ff6c98c3fb01d591a391f9791d34f91fd40206015e8f303ba6980` |
| `.devtools/components/decisions/baea9786ba8943069813b05f65920669.json` | `51cedc3140dad32bf23532d80c52871091b46153ffa1c77abfa9aaa94ea30791` |
| `.devtools/components/decisions/da832855013545369f3cd63b6e89a74c.json` | `55ad8fe29c3e1dd01b6f485d008e2832ebe1b8ff3bfcc3a3ff2d5cf89a0d22d3` |
| `.devtools/components/decisions/ddc257da32c349569ae05fe384a5f15a.json` | `aaf3eca6ae364daa8a718b2d1148da80269af8c3f69635e04a938444e2aa39b8` |
| `.devtools/components/modules/_root.md` | `a15000537b77d475548c82342d9e14d06418173d6d94bf18bd6a6eb26b0a6286` |
| `.devtools/components/modules/skills.md` | `4e1e4f82ccff263c05e8a8a96a29f56af9edc5db6b55f12e1eeb9df95fb204f8` |
| `.devtools/components/receipts/0d87388e30d54e0cb86e13a9aa5b8260.json` | `38c77d133246553c825052ffeb2cc91f1c0a8656db3fc20e7b5aae0bfad5db18` |
| `.devtools/components/receipts/5e8085202d884086a27621da836f1b73.json` | `144c724d9f98804127108b3ddb4cca89198cae2180ef594086d3b658c30407dd` |
| `.devtools/components/receipts/8111ba82e18040f7876f0a5e963366ea.json` | `8bc8a5783fd1c1c8268ddd7417835c683347d993ae9961ff221a3fd967e27c67` |
| `.devtools/components/receipts/953b9bb8ea7d42b1bc4d134552fcb807.json` | `fe832d3129b25ff7ad1adc0bab4b308f8b34d586d5669df214a810ed81e67d5a` |
| `.devtools/components/receipts/a226f6a5204a461f954c25a3ab75983a.json` | `e9b99ac84fe63311a6d09a5750bf4a7709266736abd7f03f5ad43710875ec818` |
| `.devtools/components/receipts/b51b1e9313ec483596e4e2e74f934bfc.json` | `ae9c6c24448dd559d76ea19ee0458410c68273c7b7e02086092c64d10b61e7d6` |
| `.devtools/reach-evidence.json` | `29317e5fcb6bb01495b8dc6edab8b07afc967f6262f2f4f697d5dcb92420d839` |
| `.planning/milestones/unattended-phase-progress/README.md` | `201e47235249ab8db3d4907a84db34340653a3d21bcfaa22ace9083db9e3d447` |
| `.planning/milestones/unattended-phase-progress/evidence/phase-1/admission.json` | `132b5fc70994c88d42205a5e5ab39d87738e75f16026b56192fd024904ff1fee` |
| `.planning/milestones/unattended-phase-progress/evidence/phase-1/readiness.json` | `e01f66d1b0f66dca7ffc4a23ac7e65d9c80b3fb040d5b9cf282ecefc3af68b37` |
| `.planning/milestones/unattended-phase-progress/evidence/phase-1/reuse.json` | `8ab0a68331d0b3bd4702df22d3c58ab4eab0c864b496aa293d05aeafebed4b64` |
| `.planning/milestones/unattended-phase-progress/notes/auto-intake.md` | `796d1582fdad92a4a9b59b81e97a3f488d664ce57a7c9c7804ab23f56840fdba` |
| `.planning/milestones/unattended-phase-progress/notes/phase-1-REACH-START.json` | `24dca5ad66854ebb223e9124eef443254cc8804a93aa3b5830cb38f6568c90ed` |
| `.planning/milestones/unattended-phase-progress/notes/phase-1-ruling.md` | `b3bd389180818bb82b4aff1b2ac839c325a629b5cfed1997dd8692953cd038db` |
| `.planning/milestones/unattended-phase-progress/notes/phase-1-spec.md` | `78e216abae840c278a3f82496de859b1317ebcc7bbeeb2bf08da46aca0107b54` |
| `devtools/PLUGIN_VERSION` | `83d303e6b26d4650921ff1388729c76bb1397419877ffcf30cb403e2a5501421` |
| `devtools/ci_local.sh` | `0149c99b9d161ec48e399c6d4f7889609443fd078281640c41fe1d1602cf4558` |
| `devtools/plugin_parity.py` | `d10bf1e3655c503f8d61083811ec662da48556549cebea60d54b672d8fa2f794` |
| `devtools/release_plugins.py` | `e86bbd91872378c9fd55148d3852f9224af5409b1e23663d8cac6c1b793b063e` |
| `docs/coders.html` | `974e88edfe8a7d7d630f5ceababfabe5e054ece8f22003d9328c0bc012859930` |
| `docs/token-accounting.html` | `edaa2489884692bfeb58b530a6f75d098c08f5fc9b6fe719829aad484560a19b` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `4e8a37bbc2fd85777e8646e8b0ab8aa37268e5650f72f599c1d468ef9187a3d3` |
| `plugins/dvtm/skills/coders/SKILL.md` | `99ec8de7609d94b01ae37cbbc497e7a9b0da20d91bd4be21cd50821de15d4dfa` |
| `plugins/dvtm/skills/coders/scripts/usage_capture.py` | `14c3e73bf893ee4359ff5c7a5bda604331b12d809dd72aa4f8ed4505536487f5` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `668475d9b7a14394c63b087b0095f1b432d536008f47d68e6933704455549c14` |
| `plugins/dvtp/skills/coders/SKILL.md` | `1f6898cfda9ac4b9617697f65272fc6a5bc682423c3b5797be2efe5e9f7ce9f7` |
| `plugins/dvtp/skills/coders/scripts/usage_capture.py` | `14c3e73bf893ee4359ff5c7a5bda604331b12d809dd72aa4f8ed4505536487f5` |
| `skills/coders/SKILL.md` | `2633b5617d6b208f342bba7c083e34b8f762c43ecd84eae7c3aa971b423d3eb4` |
| `skills/coders/scripts/usage_capture.py` | `14c3e73bf893ee4359ff5c7a5bda604331b12d809dd72aa4f8ed4505536487f5` |
| `tests/fixtures/plugin-parity/cells.json` | `85d8c8545958c436d9dd8e304203becc5748b9cfd4f109d554ba0a8efe1039c3` |
| `tests/test_plugin_parity.py` | `96fded7734b6196ac2e1efd55d04952c3e519b13f8991fc3b38ecd6e9fe51ca9` |
| `tests/test_usage_capture.py` | `8b29c4043a1167e03fd91d467c12c47ba119dbc056c27caf93feed87c20fda25` |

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
