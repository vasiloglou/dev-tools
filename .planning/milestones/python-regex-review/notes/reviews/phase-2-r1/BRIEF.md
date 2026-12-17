# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Independently check the phase 2 changes against the spec. Inspect actual hook coverage, opt-in compatibility and trusted versus local evidence. The phase 1 reader is best effort as agreed by the owner. Report concrete regressions with IDs.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. Inspection distinguishes the active hook and checker from the inspecting installation without executing consumer hooks.

## The change under review

The work from `cb1128f2f354722e3a609399c6fee490f21a2ecf` to the working tree at `1448a5334048`. Its diff is `.planning/milestones/python-regex-review/notes/reviews/phase-2-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/python-regex-review/notes/reviews/phase-2-r1/diff.patch` | `4e5ec9b38a0ae9fc23700b9da7a166865e157204722d2c546e336a985d25bbb4` |
| `.devtools/components/COMPONENTS.md` | `dd36e359ba8dbb5a740fffc33775b66235f0d50f888d9fe5736834de07d250c0` |
| `.devtools/components/modules/_root.md` | `223559efd45a538d86a54fba1e5d565589302e95a9da35a40ec5e7081d837c55` |
| `.devtools/components/modules/skills.md` | `616a25f652e2ef2b2589913adb4fce506f47ff227f454336d33ddf2138ec3186` |
| `.devtools/reach-evidence.json` | `69529d0f2888f394352b2e5054d3a56d5399a0baf7b9c2f168f0075ab700245b` |
| `.planning/milestones/python-regex-review/notes/phase-2-REACH-START.json` | `053a0ad0a9af6cb316cc0fd0231a31b98252184f729aef44dc1d9ee7c4570a5f` |
| `.planning/milestones/python-regex-review/notes/phase-2-progress.json` | `c2147db38af68901a119a7ecdd8b50c502fe9320472b56f93cb692e31968a0cd` |
| `devtools/ci_local.sh` | `ebb15147cf474423ecfa6755194d18d3a17d2f53df90e1037013cc799503b75a` |
| `devtools/plugin_parity.py` | `7d04cf968bd32dce9f320055f92bc8722086f03e91d45e7c6401fbf16080df8b` |
| `devtools/release_plugins.py` | `8e5910bc96ba287e82a0f10c9cae22d7fec64240c469bf17ffbe06f6f640558e` |
| `docs/adopt.html` | `93e364f94aeb6e82829a3b64d1ec61e1d68ccd082c70a291002bfaed8d28af5d` |
| `docs/rules.html` | `b6e1d5efbda1b8a6295b4b974aace21b53e249ef15cb8993e63340fb0158c686` |
| `plugins/dvtm/skills/commit-checks/SKILL.md` | `cf0b6f2afa3a98c4dc1d3d8d1153fe09273ccec3c626d89ea1a656cecbde8a81` |
| `plugins/dvtm/skills/commit-checks/scripts/install.py` | `9d2dda4df5d03e02564c64f88a0ec97ad64a55af6c0f828b854ad85f64ed25a2` |
| `plugins/dvtp/skills/commit-checks/SKILL.md` | `65acff9f371d24d536f33467c877f82b557e5af1d46514109efa14369e87be73` |
| `plugins/dvtp/skills/commit-checks/scripts/install.py` | `9d2dda4df5d03e02564c64f88a0ec97ad64a55af6c0f828b854ad85f64ed25a2` |
| `skills/commit-checks/SKILL.md` | `72122c7e5dfec1680b36c145104c72c8bb6455b88e03aef4e4b5499086d74a58` |
| `skills/commit-checks/scripts/install.py` | `9d2dda4df5d03e02564c64f88a0ec97ad64a55af6c0f828b854ad85f64ed25a2` |
| `tests/fixtures/plugin-parity/cells.json` | `ab6996c05c9eac0e9b662e998e5373c46b03786a4e0161ea7afd6b2397276e06` |
| `tests/test_commit_checks.py` | `9f9a912fd753d8f66daa38e4e519e9663dad998512e823fea8d2da93f2b196f2` |
| `tests/test_commit_install.py` | `ad4f1a7b4dc331029898541bdd2d4ced05d44ad07fd25ecbe0d182478d52ec9b` |
| `tests/test_plugin_parity.py` | `59feaf8b6b7116e0fcf404711343b35df489fe8859318c2cb9f271bdc3e6e1eb` |
| `.planning/milestones/python-regex-review/notes/phase-2-spec.md` | `a381c8e0e64179046c7a8e2d31bbe3f85426d69fe43634cd874febddd48ffe47` |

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
