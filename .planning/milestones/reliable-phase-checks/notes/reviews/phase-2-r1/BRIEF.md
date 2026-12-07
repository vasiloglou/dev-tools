# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Does phase 2 accurately report effective commit checks and reachability at the normal dvtp and dvtm phase routes without changing the trusted base or blocking a valid in-flight wave? Examine the exact missing, broken, enabled and declined cases with supported sync and plugin layouts.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. P2.1: new phase entry requires the effective hook or a recorded scoped decision, and ordinary wave checks continue.
- C2. P2.2: absent and declined gate selection is visible and enabled-base verification is preserved.

## The change under review

The work from `a17e799e809b44cdb82a344542806e2c12a48af5` to the working tree at `a17e799e809b` with uncommitted changes. Its diff is `.planning/milestones/reliable-phase-checks/notes/reviews/phase-2-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/reliable-phase-checks/notes/reviews/phase-2-r1/diff.patch` | `c13168c7d84900ba100bae6361803f823cf9b57d103ff2c4adc5f0d09ca2dee4` |
| `.devtools/components/COMPONENTS.md` | `dee0e07b1f0b528393052d8bc6bf641d03d750e4a3046317a6e199b20da56d4e` |
| `.devtools/components/modules/skills.md` | `b0a79871adff832cbc7948ea099af03ba0a1ec9c116dad13d9da8956dc1430be` |
| `.devtools/reach-evidence.json` | `b01f9e944ab2ec39faa710594a046214528edcdeec329530cf80391c213599ae` |
| `devtools/PLUGIN_VERSION` | `d0bb6d812c4e90e51125d492f802f07ef44caa77d04b54c86f6fb6c1e2ade20e` |
| `docs/adopt.html` | `0e37f665c4072fc4b0a2d2d131206f502fd8f6b7bb45b01471395edbadf36839` |
| `docs/milestone.html` | `829069dfc881287f0d2a6b66a525f41cd1d3eb359ab9abb1a47ce63575cd3f83` |
| `docs/phase.html` | `1413bd89b0dd556f7e1602ff94d7f9b6ac744261f6796269377107009ce5374b` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `11775edb9a32affe3b3e8a84da74b3389c69e3155f6e911f97d06cfe0169843b` |
| `plugins/dvtm/skills/commit-checks/references/phase_tool.sha256` | `79eb50402d03025873882bf4b62f2437f4913e3567bf1a78c2e305b1e0e46a74` |
| `plugins/dvtm/skills/commit-checks/references/upgrade-prior.json` | `922f5361070bac54aacc0b25a74810030746a635335823e159f56715fd135a00` |
| `plugins/dvtm/skills/commit-checks/scripts/check.py` | `d09fd06f3fcec344c4024f20ee2b58a3a84a3555b2b56bfcaa482405e7b59713` |
| `plugins/dvtm/skills/commit-checks/scripts/install.py` | `ee9ef900ce50261c77b7b336c5243bd94e5bd0e5846d38201cb8e4ccb55120ab` |
| `plugins/dvtm/skills/process-phase/SKILL.md` | `beb9c882b06d6e717c25232588447b5ac300875fbe11db29631443c341d9a525` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `b09470bb3343eaf6fa100e31ae1cf0f0818ceab33d8039ce8dc03c422f02758a` |
| `plugins/dvtp/skills/commit-checks/references/phase_tool.sha256` | `79eb50402d03025873882bf4b62f2437f4913e3567bf1a78c2e305b1e0e46a74` |
| `plugins/dvtp/skills/commit-checks/references/upgrade-prior.json` | `922f5361070bac54aacc0b25a74810030746a635335823e159f56715fd135a00` |
| `plugins/dvtp/skills/commit-checks/scripts/check.py` | `d09fd06f3fcec344c4024f20ee2b58a3a84a3555b2b56bfcaa482405e7b59713` |
| `plugins/dvtp/skills/commit-checks/scripts/install.py` | `ee9ef900ce50261c77b7b336c5243bd94e5bd0e5846d38201cb8e4ccb55120ab` |
| `plugins/dvtp/skills/process-phase/SKILL.md` | `eff3b46afba019ef14c37d3c34e46fd81910ef85ef9830602a8eabd53b4c2a76` |
| `plugins/dvtp/skills/process-phase/scripts/phase_tool.py` | `aefb55ea12611da9758eb9fc9b6f789a28d5254173e086c4a4f14fa26610bea6` |
| `skills/commit-checks/references/upgrade-prior.json` | `922f5361070bac54aacc0b25a74810030746a635335823e159f56715fd135a00` |
| `skills/commit-checks/scripts/check.py` | `d09fd06f3fcec344c4024f20ee2b58a3a84a3555b2b56bfcaa482405e7b59713` |
| `skills/commit-checks/scripts/install.py` | `ee9ef900ce50261c77b7b336c5243bd94e5bd0e5846d38201cb8e4ccb55120ab` |
| `skills/milestone/process-phase/SKILL.md` | `8d69a1f0cfb3407a8c7e85d300e1b737c55a2bfb5bb1059755a5845ea711f082` |
| `skills/phase/process-phase/SKILL.md` | `b86033996db02018cda6e2c0dfc8c81938d07c626dc36247436f990499368924` |
| `skills/phase/process-phase/scripts/phase_tool.py` | `aefb55ea12611da9758eb9fc9b6f789a28d5254173e086c4a4f14fa26610bea6` |
| `tests/test_commit_install.py` | `8f208930d26af215717b94c15f12d5f2ac480818664f42c68969f99a18b2d71e` |
| `tests/test_phase_branches.py` | `011a1506e2391a3fe5c26101c7eea6f665fce3f705a5cec826a54da8d0bbc61a` |
| `tests/test_tools.py` | `c2a7163c3332efff46b5a5624f1e9fa36595826ac622fa3141ab5c84d2ff6844` |
| `.planning/milestones/reliable-phase-checks/notes/phase-2-spec.md` | `e814ea6793d9b07e199d94a7e96e85c47d7b3cca0f398d2ef0f85a9e4f8cd421` |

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
