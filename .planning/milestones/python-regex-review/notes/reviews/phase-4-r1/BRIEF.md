# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Review the existing provider inventory and exact historical release digest repair against O8. Is anything blocking these delivery repairs? Use F1, F2 etc only for actionable findings. Keep regex edge cases out of scope.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. The upgrade catalog adds only exact released 0.2.45 content from the governed.py script and its companion paths. The original single-file repair also needed 16 other paths distributed by the same installer. The provider tests retain equality of the complete exported file set. Integration checks run on beast-3.

## The change under review

The work from `7e6301c5709982d52a78398e83daecd189d909b7` to the working tree at `cd8da21027df`. Its diff is `.planning/milestones/python-regex-review/notes/reviews/phase-4-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/python-regex-review/notes/reviews/phase-4-r1/diff.patch` | `bdc445b6f94e8940bb91894250f7b42311b079a84649319faeff006f1a1e15f2` |
| `.devtools/components/COMPONENTS.md` | `2b0a857b29c63eecd4e3147bdb61d1f901a95efc4e79b6d98b741f5fead28cec` |
| `.devtools/reach-evidence.json` | `9b498114db1effd6239fdf4d7ee174ee561b88bffeb9c3e322955887f801e223` |
| `.planning/milestones/python-regex-review/notes/phase-4-REACH-START.json` | `3b2a8b22607aa1ddc5bed827873eb00590ecfd81e98e32cf3332e2b2e93eda7a` |
| `.planning/milestones/python-regex-review/notes/phase-4-progress.json` | `50021e138cfb8a03104170223e410eaeef177bbcea1541e6e1db10e17e5c9043` |
| `devtools/PLUGIN_VERSION` | `3a4f0606bb7b5ace7e8514766169e2973a7583da3db19daf02edfb251a2179ff` |
| `devtools/ci_local.sh` | `86e5e747820a20385a4791f37578db5d2c837dda380180964478424486da9cb1` |
| `devtools/plugin_parity.py` | `05acc093d79b2085910bff56f4d417ceb40ed534fef6affde62a5dce05ef0e9c` |
| `devtools/release_plugins.py` | `594377c3c82aa0c462b392f97ae147d49fb928b67738edf978cc475101007b92` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `26556cddd7871c3c05b541d7d6c3a84fa6013680dfa0499a44d93f802fb0919d` |
| `plugins/dvtm/skills/commit-checks/references/upgrade-prior.json` | `3d99f133c862a1ceac00d9976846abda4c3e32d4a095dcba642a26be68958b2f` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `7e4e87b10a316afd35a52c512089e2e9abeed60f69d5bbdcc023e84a1c18dd36` |
| `plugins/dvtp/skills/commit-checks/references/upgrade-prior.json` | `3d99f133c862a1ceac00d9976846abda4c3e32d4a095dcba642a26be68958b2f` |
| `skills/commit-checks/references/upgrade-prior.json` | `3d99f133c862a1ceac00d9976846abda4c3e32d4a095dcba642a26be68958b2f` |
| `tests/fixtures/plugin-parity/cells.json` | `1180811e80f4e9c1c29f686be1fab8c34c91f507f7152e78fa04b877dc0de9c1` |
| `tests/test_plugins.py` | `4fc3240f9bef4b8dcb70c184cdf0c6109a8cb57f2160698a92595662a7214e55` |
| `tests/test_reach_upgrade.py` | `3041f9e94239cae748377ae9def367617d6dc23dcac3a3db6c9ba82b0eb9cea1` |
| `.planning/milestones/python-regex-review/notes/phase-4-spec.md` | `c5634ec9323f8a5962a852432248957f7737ba1975a1706ffd16abad1d5dbfbb` |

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
