# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

The supplemental reach-evidence.patch is the complete subsequent evidence-only change through 938f28d1. Does this phase implement the approved native delegated usage contract? Check trace and scope binding, closure, deduplication, partial counters, summaries, scope of claims, privacy, legacy behavior and paired tests. Treat generated copies as mirrors. Give reproducible file and line evidence. Use a unique literal F1:, F2:, F3: and so on at the start of each finding line. End with exactly VERDICT: APPROVE or VERDICT: CHANGES_REQUESTED.

## The change under review

The work from `18a19f12` to the working tree at `b4e3233a8a3f`. Its diff is `.planning/milestones/delegated-token-accounting/notes/reviews/phase-1-r1/diff.patch`.
- new: .planning/milestones/delegated-token-accounting/notes/phase-1/reach-evidence.patch (not tracked yet, so not in the diff: read it whole)

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/delegated-token-accounting/notes/reviews/phase-1-r1/diff.patch` | `093c2265d6c4ec5202b3475b5e09ed670a4645dfe52c72d1d49322628cdabb43` |
| `.devtools/components/COMPONENTS.md` | `d6bdf4963296a27ccb5767a6c19ec1e5be500b7901414d4b338d75bd7d5859d0` |
| `.devtools/components/modules/_root.md` | `22cf20b7ff0da2a79f7c87324bf15153b24dd9a5093ed10d41cda8b1418283ec` |
| `.devtools/components/modules/skills.md` | `d2bfad7a15cbf7a20715877a4908b27042aba439c0c6b4534e56b82a30189f27` |
| `.planning/milestones/delegated-token-accounting/notes/phase-1-gate.md` | `dce8290c9e517330a4617a8840c74eede4e24d4b9aaf6d970df0441d54bac17a` |
| `.planning/milestones/delegated-token-accounting/notes/phase-1-spec.md` | `0e58083a8d57320d1b5d2ba3be54f598c4c83ea23008fea900b685abcb44d293` |
| `.planning/milestones/delegated-token-accounting/notes/phase-1/README.md` | `1513abcf71d9f6c3a41fbad1e47089334c6bededdf6d0292b480bddcd714dc32` |
| `.planning/milestones/delegated-token-accounting/notes/phase-1/answers.md` | `b9c7ed1b8d40807d560eb392b5c6afd17e40a4f5a9248060a14b9a6f9c003970` |
| `.planning/milestones/delegated-token-accounting/notes/phase-1/baseline.txt` | `ea1f5c44be8e8070781bfbaddeac830caecef4ae17c3e19b586e5b2f9328631e` |
| `.planning/milestones/delegated-token-accounting/notes/phase-1/cases.json` | `2c45ea03c7b8122ddd2f689b2ba4ce1c9ad72a19e07352161989a812eeaf96c1` |
| `.planning/milestones/delegated-token-accounting/notes/phase-1/reach-start.json` | `8754cc11b9033a8ad4dc4fdf071953258f3c75cf7385d4a211c7a1dc3e9ebb44` |
| `.planning/milestones/delegated-token-accounting/notes/phase-1/readiness.json` | `00c1a9758debc9296ccc639923313b4c69537bcd0b2b587f7b008e10914d3b0f` |
| `devtools/PLUGIN_VERSION` | `55d8e46400836c0d7f6fe082cf9d9429520f459bb9b6488fce79744a61afee33` |
| `devtools/ci_local.sh` | `b99e3d5cd597c93e98433e6dcb8f0141c6220fa829b844236858b1790e5c1195` |
| `devtools/plugin_parity.py` | `5af1c5ddd0f20f6550bfd0d2c1408da0fbb6e32c6b6ddded8dccf24186ff62a5` |
| `devtools/release_plugins.py` | `3e3322bf76f989c2ae3a1c20fc7424e462f6e5ddaa7798345054f280c223bbf2` |
| `docs/coders.html` | `a569a243a02b1ea5a3ea20332a05b40ba5735581171c37b6471d0f996c41ac3e` |
| `docs/milestone.html` | `82ea34901c36687b00c01468c9c2daf405491c369e338a9a1244e622fe78a489` |
| `docs/token-accounting.html` | `841c754581e06f049fae049ad809d01070a312bf8f827960de599868283a469d` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `a5b9f8f5e407d6ba014f259f90de03d08c7fac46531063adb9566d3f55d03fb4` |
| `plugins/dvtm/skills/coders/SKILL.md` | `5ccbeb1453aeae2dc34c565349d1e6b866f0830f150f366699d62b296ae26706` |
| `plugins/dvtm/skills/coders/scripts/usage_accounting.py` | `2b8a4925b2db66bfc0b5e156f97227f001162c99191e501a6d33208aaa8a0cfc` |
| `plugins/dvtm/skills/coders/scripts/usage_capture.py` | `60010d5744db56e215a09c51ce3138b66dfdb1fee19a12f130b565cd0ee68289` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `77b5c90e9492550ed67ed11429dd67bc447ac49688b5abfc706fefddb33245ad` |
| `plugins/dvtp/skills/coders/SKILL.md` | `b705686c0f09f5ba4706e5081ac4090d10bcb40c88340b0bb7c1969775b8b855` |
| `plugins/dvtp/skills/coders/scripts/usage_accounting.py` | `2b8a4925b2db66bfc0b5e156f97227f001162c99191e501a6d33208aaa8a0cfc` |
| `plugins/dvtp/skills/coders/scripts/usage_capture.py` | `60010d5744db56e215a09c51ce3138b66dfdb1fee19a12f130b565cd0ee68289` |
| `skills/coders/SKILL.md` | `e0ba548e7ce81b5da9328fbb3f52c82fe10096bd37114baa335d94d2f84bff05` |
| `skills/coders/scripts/usage_accounting.py` | `2b8a4925b2db66bfc0b5e156f97227f001162c99191e501a6d33208aaa8a0cfc` |
| `skills/coders/scripts/usage_capture.py` | `60010d5744db56e215a09c51ce3138b66dfdb1fee19a12f130b565cd0ee68289` |
| `tests/fixtures/plugin-parity/cells.json` | `a6dc3654796b15408e30662efb5a69c6fe186621ae9af4d2b4142d0ccd8204b0` |
| `tests/test_plugin_parity.py` | `f79cf4693bb4def71d1079dc530f8e8379d457b6574ddd186d1ca214efd1d157` |
| `tests/test_usage_accounting.py` | `7323f4f4c4da3b3c16e1941f9cecd67abfe182477ca3ccc6a184bbc8c1a8b253` |
| `tests/test_usage_capture.py` | `6388a9ed424753556119dec1b376c76510fba3cf31bff7772d6415a5db5e3b9a` |
| `tests/test_usage_reporting.py` | `b21e978216069d04beb6b708a20307d2fa114ee9ac5844195eb0189d9258fc12` |
| `.planning/milestones/delegated-token-accounting/notes/phase-1/reach-evidence.patch` | `2f53660bc6b40a55d51fbb7d98061ac9180a5ca65ec7b70fb237d59f06e3b6d8` |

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
