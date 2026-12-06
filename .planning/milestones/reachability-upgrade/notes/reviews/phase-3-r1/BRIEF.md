# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Review the actual sync and enable paths, immutable proposed revision, preservation of project inputs, and the enabled-base PR witness. Identify reproducible defects impacting normal upgrade or evidence.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. The public command performs a real GND trial and the unchanged PR range workflow enforces evidence after adoption.

## The change under review

The work from `24724f6` to the working tree at `24724f64f7e0` with uncommitted changes. Its diff is `.planning/milestones/reachability-upgrade/notes/reviews/phase-3-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/reachability-upgrade/notes/reviews/phase-3-r1/diff.patch` | `cb773730e10d60bf3ca12193d8d47c50d9b49e27fe445d3deab1de2e6ae1b555` |
| `.devtools/components/COMPONENTS.md` | `9510d65e89c86f02d20cb1f9f3c77acb9dfb62411b0affaf72386c458716bfcb` |
| `.devtools/components/graph.md` | `a64b545e83667fd73a362602e8b8c4154890bf332a4f12c4a0ef6833d93c8759` |
| `.devtools/components/modules/_root.md` | `fbd8574303c1d4a9b3bbaa99921f3f3c34c1489234289230c72638b3dc310e3d` |
| `.devtools/components/modules/skills.md` | `4643d15ba0d4df7f51dcecc30dc3490adf281dd5a784d93c96cc9f4247e1a1eb` |
| `devtools/PLUGIN_VERSION` | `b2530d229ed75601505963b7cb9f87d882aa3a255a752ca37d35950595d052c5` |
| `devtools/sync.py` | `1d28d02ca0887b7a29bbaef6b05b2b51fadc54411ded24533d4718d5f0b5ef2d` |
| `docs/adopt.html` | `d12c74624c3ebc48674acbd59d0458653547405943851190f0f65135d683f141` |
| `plugins/dvt-milestone/.claude-plugin/plugin.json` | `e5a37e614a15dd81320f03160501fabf041a329eef43125fb4e35a61c86df7bd` |
| `plugins/dvt-milestone/skills/commit-checks/SKILL.md` | `1f5afcda775dae075d55df3de36bd6a557044034d6b06e7690166200655022e7` |
| `plugins/dvt-milestone/skills/commit-checks/scripts/reach_adopt.py` | `c4eb6fca01a4ba7a93706feb77ee75dda4c7c65c40a2520258e3b7819a3fa751` |
| `plugins/dvt-milestone/skills/commit-checks/scripts/reach_upgrade.py` | `32b28d661db44dfd7abd68f9430c414768a8f5ef35a30c7787e4ad18ec7d1641` |
| `plugins/dvt-phase/.claude-plugin/plugin.json` | `e8379dfff0c061601b9206f2d1995ed2bf7ff9768d38fd320258b693ec8ce139` |
| `plugins/dvt-phase/skills/commit-checks/SKILL.md` | `99038b6ff6b5424184c0d2ebb36661705d8a71a1e1cc4d6387b74034242cd764` |
| `plugins/dvt-phase/skills/commit-checks/scripts/reach_adopt.py` | `c4eb6fca01a4ba7a93706feb77ee75dda4c7c65c40a2520258e3b7819a3fa751` |
| `plugins/dvt-phase/skills/commit-checks/scripts/reach_upgrade.py` | `32b28d661db44dfd7abd68f9430c414768a8f5ef35a30c7787e4ad18ec7d1641` |
| `skills/commit-checks/SKILL.md` | `7b7b2823ac3b7767a385dc39ca70a508e5d72e6044d82d3c552d82eb0dff1b50` |
| `skills/commit-checks/scripts/reach_adopt.py` | `c4eb6fca01a4ba7a93706feb77ee75dda4c7c65c40a2520258e3b7819a3fa751` |
| `skills/commit-checks/scripts/reach_upgrade.py` | `32b28d661db44dfd7abd68f9430c414768a8f5ef35a30c7787e4ad18ec7d1641` |
| `tests/test_reach_upgrade.py` | `f18cde83457a310f0143b803fef60bf277a2fe20235998ef566e6b80c4d9cbb6` |
| `.planning/milestones/reachability-upgrade/notes/phase-3-spec.md` | `ac5016cf46c2b00a577e96f1e40bee57273b58db74e18ef7e36edaab8afb745a` |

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
