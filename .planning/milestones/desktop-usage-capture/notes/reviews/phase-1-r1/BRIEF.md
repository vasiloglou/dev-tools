# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Review the actual phase 1 diff for issue #172, starting with diff.patch. Check passive state, privacy, policy validation, two solo installs, preserved completion and compatibility. Entry requires committed scope. No native capture claim. Ignore generated repetition. Judge the installed probes, tests and the actual instructions. State observable defects only, with line and realistic case. Each finding MUST start a new line with F1: then F2: etc exactly once per ID. No numbered list. Keep it under 420 words and finish with exactly one VERDICT: APPROVE or VERDICT: CHANGES_REQUESTED.

## The change under review

The work from `811c6d48` to the working tree at `23f5ca36d9d7` with uncommitted changes. Its diff is `.planning/milestones/desktop-usage-capture/notes/reviews/phase-1-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/desktop-usage-capture/notes/reviews/phase-1-r1/diff.patch` | `ff8492b3e11547a4f1a73522b4890946a2f77a5eee7b6d21f06355a4a0686c06` |
| `.devtools/components/modules/_root.md` | `cfe610128c147ada6eecae7dc89c666bf0d82e79198429e63f3c3faf71db0c43` |
| `.devtools/components/modules/skills.md` | `0462cbc971cd7927a73d45e4271671a32a826b4deab8c1c884baa59db4484911` |
| `devtools/PLUGIN_VERSION` | `4d10f78def1356585ecaae965e823e499cb0fc11ffe03aa5cb54c9ac41c8a0a5` |
| `devtools/ci_local.sh` | `de47a633c5f30f26ba12ab024cf505d05913d802380f3848dfb659d1246392cd` |
| `devtools/plugin_parity.py` | `dc28b9b4a28523d89f072d4564240d8713a95c986f8604dae773e30c8ac93a3d` |
| `devtools/release_plugins.py` | `399c27018fc8556cd3c495bec1d62951b38a678da902d493b6d60e881303adf5` |
| `docs/phase.html` | `ccb8dbbd040c4103587ff4c16dde1edefc43131606e3eb0859ca24c35ce8bece` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `9498065970c42d3283073e783bcc93a2fb67dba4afa5c716dc3019a68e8e86d8` |
| `plugins/dvtm/skills/commit-checks/references/phase_tool.sha256` | `0271921af3b8d20260103e3b5ca7b9dea6d7dedb5c3e617ca021dc07ec2e4985` |
| `plugins/dvtm/skills/commit-checks/scripts/governed.py` | `7ac9337c00d22768b882e144f875008fbc2a599616a8e9f6bb237c25b53bbe03` |
| `plugins/dvtm/skills/process-phase/references/verify.md` | `c6a65c241707f471ba63d6017727614ea13af78ee91fc5a393737aa522378d13` |
| `plugins/dvtm/skills/process-phase/scripts/phase_tool.py` | `fa5a559009ff7071f72601b99cc1f84deb5ca4842da1b401d46cfcd707aa7eae` |
| `plugins/dvtm/skills/process-phase/scripts/phase_verification.py` | `d952cebf25b969105c3cac8ad48906254a03bdb02c9ff2ed1986d8a60d04b417` |
| `plugins/dvtm/skills/process-roadmap-phase/SKILL.md` | `e111f23bded87ef425bdcf2a774f7a6d848a16fd5e37ef50034cd80787665204` |
| `plugins/dvtm/skills/process-roadmap-phase/references/verify.md` | `c6a65c241707f471ba63d6017727614ea13af78ee91fc5a393737aa522378d13` |
| `plugins/dvtm/skills/process-roadmap-phase/scripts/phase_tool.py` | `fa5a559009ff7071f72601b99cc1f84deb5ca4842da1b401d46cfcd707aa7eae` |
| `plugins/dvtm/skills/process-roadmap-phase/scripts/phase_verification.py` | `d952cebf25b969105c3cac8ad48906254a03bdb02c9ff2ed1986d8a60d04b417` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `3344dd54e73fe380ddfc9fc0cdaa0cea3ecf4ae85b989fe697db6f2e13bd3173` |
| `plugins/dvtp/skills/commit-checks/references/phase_tool.sha256` | `0271921af3b8d20260103e3b5ca7b9dea6d7dedb5c3e617ca021dc07ec2e4985` |
| `plugins/dvtp/skills/commit-checks/scripts/governed.py` | `7ac9337c00d22768b882e144f875008fbc2a599616a8e9f6bb237c25b53bbe03` |
| `plugins/dvtp/skills/process-phase/references/verify.md` | `ffd36f0d691bbe9774a18417c4fba75ada333eaab38dd833e633f21faa487d46` |
| `plugins/dvtp/skills/process-phase/scripts/phase_tool.py` | `fa5a559009ff7071f72601b99cc1f84deb5ca4842da1b401d46cfcd707aa7eae` |
| `plugins/dvtp/skills/process-phase/scripts/phase_verification.py` | `d952cebf25b969105c3cac8ad48906254a03bdb02c9ff2ed1986d8a60d04b417` |
| `plugins/dvtp/skills/process-roadmap-phase/SKILL.md` | `996b1b81d0a82dd446d23b6cd550dee8ef853a00c352e7d029cc0db2b84ddeee` |
| `plugins/dvtp/skills/process-roadmap-phase/references/verify.md` | `ffd36f0d691bbe9774a18417c4fba75ada333eaab38dd833e633f21faa487d46` |
| `plugins/dvtp/skills/process-roadmap-phase/scripts/phase_tool.py` | `fa5a559009ff7071f72601b99cc1f84deb5ca4842da1b401d46cfcd707aa7eae` |
| `plugins/dvtp/skills/process-roadmap-phase/scripts/phase_verification.py` | `d952cebf25b969105c3cac8ad48906254a03bdb02c9ff2ed1986d8a60d04b417` |
| `skills/commit-checks/scripts/governed.py` | `7ac9337c00d22768b882e144f875008fbc2a599616a8e9f6bb237c25b53bbe03` |
| `skills/phase/process-phase/SKILL.md` | `3dd47303a0bc428c06f14439f1aef2f057e2ec244cbc6cbd461202e91266c1e1` |
| `skills/phase/process-phase/references/verify.md` | `24aa7513fcc25e021cef3640afff217d456fe1f639fd01ab79f917543f4d86d0` |
| `skills/phase/process-phase/scripts/phase_tool.py` | `fa5a559009ff7071f72601b99cc1f84deb5ca4842da1b401d46cfcd707aa7eae` |
| `skills/phase/process-phase/scripts/phase_verification.py` | `d952cebf25b969105c3cac8ad48906254a03bdb02c9ff2ed1986d8a60d04b417` |
| `tests/fixtures/plugin-parity/cells.json` | `66db506579268fa5451ac1cd40e66d02936294d8c77d8697d22111202dcd2bec` |
| `tests/test_plugin_parity.py` | `7df89a5179cafd2ebf8a118e8e863d13c9b731f613878daccc22a0c5873eeffd` |
| `tests/test_tools.py` | `df407b58eb9474629481f03add276d8f1c1cb88dd66e8ff4e70715d2bd3c9be8` |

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
