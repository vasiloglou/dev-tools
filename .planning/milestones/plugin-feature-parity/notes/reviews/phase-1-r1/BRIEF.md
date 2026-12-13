# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Try to refute phase 1 on real Git histories, including an entire nine-phase topic branch before a single merge, its final merge commit and a prior release without a checker. Look for lost exports, untrusted comparator selection, mutation before refusal, missed registrations, and policies fitted to fixtures. Separate current defects from phase 2 and phase 9 obligations. Read-only. No external actions or test writes.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. 1A Both workflows and the independently measured 117 paths are protected during the migration.
- C2. 1B The normal builder refuses new exceptions, unpaired and unregistered features. The trusted comparison blocks coordinated loss and unsafe protocol migration before permitting later paired edits.
- C3. 1C A PR compares with its merge base. Bump and tag validate proposed output without side effects on refusal. The original reachability snapshot exercises the missing-inventory refusal separately.

## The change under review

The work from `10decd40` to the working tree at `1eab082899ce`. Its diff is `.planning/milestones/plugin-feature-parity/notes/reviews/phase-1-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/plugin-feature-parity/notes/reviews/phase-1-r1/diff.patch` | `41a0d909b7e39106cdc89ca5e12fc4e3e3cab99c4f3815da8afbd2d1f642461e` |
| `.devtools/components/COMPONENTS.md` | `e9d077388619a9a8ca620aac86ca456591950b69403d03a9f96155f636e02e0b` |
| `.devtools/components/decisions/0142ec1265d1407aab5b111b22ad9491.json` | `5aeb4ca300e70541aa0a2936d44e80bda561e6729fa1914df58d4815b2001ade` |
| `.devtools/components/decisions/21118ab2bb264244b6d3ac19c4a0f8f9.json` | `64273d7febc77098bf75012b0597ebd63ed51bd209d72962d212111d35f305af` |
| `.devtools/components/decisions/5f0fa552e0d3423a9e59e4886c35dbf1.json` | `272b226ab453dd72a53b85e229362bdb9058c306c35089f1198c7c9e6839a616` |
| `.devtools/components/decisions/ca9dc73596fb4f9998256641c3310e81.json` | `804d3bb7a2a1b0ba6871d2cf3f98979cfdbf155e67e9e1a93b84b60c51ed20f4` |
| `.devtools/components/modules/_root.md` | `cda5ce7d792088f562e7c88a3afff6e7162fdf90a6fc19d86c161a41ef004713` |
| `.devtools/components/receipts/148e00046b25440a8f6d54e3fa667481.json` | `a1f6c8e47b36b217973d27f7cd9b9bd343fcfa987b86298718d84648e4e0edc9` |
| `.devtools/components/receipts/4849e921c79441cbb2b95604425ec925.json` | `52156f0224631c6e0794d8e4e554bf7174b4a5124797f6d5d23abfd9b722b14a` |
| `.devtools/components/receipts/5f9f1f3268994d5d8faa36ad2dd1e8b8.json` | `79bdc68e80574b88c85413e6ab3bee33c48b7dde784d14eba0c485a8b592ea11` |
| `.devtools/components/receipts/7d7bbb5942dd4a48be1e52abd5c50bb3.json` | `88c67dfecbb1b2024abed89ce0d207e767b0466f41f44050ad4523239a7dc0c2` |
| `.devtools/components/receipts/92d77e6fefa14de1880df62b0a89f03e.json` | `0a7a52956db3223983a6ac2485ebc16d53547dd8214adace1c504a37f2725725` |
| `.devtools/components/receipts/95f619fc8b434c96ac2ec27fe6502cac.json` | `616d4da58a00eba98ad1423cd2f52f68594fc9f65496a0a607a19cec3eb7141f` |
| `.devtools/components/receipts/a9e196e6c5194920848f9726153547e4.json` | `91f477551990feb7d1000604e1bc3df3c156495a3bf152ca00546f01990a6bdf` |
| `.devtools/components/receipts/c3ab02b6d293498aa6829b85c70e90ec.json` | `a5e99ea8817ab7e450b3a22ed20f836dada1677469e1631da42c899ff568888a` |
| `.devtools/components/receipts/e23c2a690bad41e1ab993435bac27ac5.json` | `a06eaf0872e5a3761e9ab4e6c3eb0ca1f78d492d1e128826a920bdb9d9986c85` |
| `.devtools/project.md` | `9f09dbe913ab87cb58133d5b2377f06b031f1783d5111382c83976a246a38fa1` |
| `.devtools/reach-evidence.json` | `955e0a93a8a5ac1df11b215b732d92a7101e4521bd9c3cb095b60b7f477ee35b` |
| `.devtools/reachability.json` | `e0813f7df3521421ac1f0da881b8d4ab86ba1969439e5088fadae602bbdf3247` |
| `.github/workflows/gates.yml` | `da4f7218ceec847b36fe7c88bec97a24f33088cd70bc7f3b5a794626a145eb9d` |
| `.planning/milestones/plugin-feature-parity/README.md` | `a771761608c024e9cdb0a1e420ffcb37fa21380582e75af1ac7ff220d0a2901f` |
| `.planning/milestones/plugin-feature-parity/notes/phase-1-ruling.md` | `0f6efcbb7a58841d5a9ce34ff4778eadc72276dce1817849e9f6593861780071` |
| `.planning/milestones/plugin-feature-parity/notes/phase-1-spec.md` | `f0f7de175a5fdb34b6a47ae529ca4d62e965cbd78a4ce7306df85364d547aa8c` |
| `.planning/milestones/plugin-feature-parity/notes/phase-1/component-review.md` | `92b2aade96645741d311ee39189be95da13db6e40cb5c2fac1f007b4e9aa838f` |
| `.planning/milestones/plugin-feature-parity/notes/phase-1/migration-replay.md` | `469d44b60b16ecbfbfe81e2ed03838e2cedb07c97427349be8b50674558685f5` |
| `.planning/milestones/plugin-feature-parity/notes/reviews/plan-r1/FINDINGS.md` | `ae8d92aee05f116f2d7c0ad67975cb51c2f58ff0cb1ca1c734d53a07b8f57e02` |
| `CONTRIBUTING.md` | `fd91765843fd58131036d6f6820803c4caa79a8c57a7c874a12b2c37c408b46d` |
| `README.md` | `e37af38119a37a51d3de620cc09574cfd8b818efc99280e35493df34df170ee8` |
| `devtools/build_plugins.py` | `933da7cf0e64b3b1c01dccaad82a694f9999c1cf454963767f0dfc4748a2c4a5` |
| `devtools/plugin_inventory.json` | `11ec645c3a0fec87c2d5308703758eb05a4b6024d425a0d32c8e48038f31e82b` |
| `devtools/release_plugins.py` | `065df31c4e794b88cc23276a5a0da761bb0d11a091ed2d6bac35a296836cd096` |
| `tests/test_ci_local.py` | `3a93b640a3a361b1cf2e0a5b39361ddb3d6072b7fc7d77a0dd3af78168812116` |
| `tests/test_plugins.py` | `ee1dba008cb74cfda716e9ecbf06b9d41e1da6036f22d7aa1bfa5ce30bf856c9` |
| `tests/test_release_plugins.py` | `a3347ceb7e26b8ed5835fd2422c1908e64ee63ccfaa719c5f8cc9720594462d2` |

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
