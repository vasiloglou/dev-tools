# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Does phase 6 fulfil C7 and P6.1–P6.6, including local consent, concurrent cap, private worktree cleanup, honest exits and stable result import?

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. One live Qwen round left all measured primary state unchanged through publication of its result; the separate import populated only trial metrics.

## The change under review

The work from `0a818f2` to the working tree at `8eb4b6ee64fa`. Its diff is `.planning/milestones/agent-quality/notes/reviews/phase-6-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/agent-quality/notes/reviews/phase-6-r1/diff.patch` | `d0bb62703b835a1bbd3880529059b842e2229676e483be00bf39cb90d960ccba` |
| `.devtools/components/COMPONENTS.md` | `ecfcb68596600d02433663ac4beede4a7bc91e41694ce800cbce603d209e88db` |
| `.devtools/components/modules/skills.md` | `bf955c7a1fb86eff6fa4137eba7cfc278ba47eea4cdf9ece9594df0f91c9828e` |
| `.planning/milestones/agent-quality/notes/phase-6-gate.md` | `6f1f24920624f482926270deb074c9cbd9fa21c3c2fa94f5de529246441a397c` |
| `.planning/milestones/agent-quality/notes/phase-6-spec.md` | `a047fecd6b894f846b0541997ad75bd73a6bceebbad130c9cf534caff4709b61` |
| `.planning/milestones/agent-quality/notes/phase-6-trial.md` | `ee5657695dbae493151233b0c74c45a88cc9dcccb0ee2b140180b21ce5fcec7d` |
| `README.md` | `96a15decf089a1af3f4acb80cd25d1ab76eff5dea75768f34e22dc8723d6bcbc` |
| `devtools/PLUGIN_VERSION` | `e0a25b3b7adde370a854cb1b4866bdc4b565236f0ee65dcdb1b7cd1bc3b6f071` |
| `docs/coders.html` | `9de91b0a6302e5fbab9faae8b0fa3b49bd0716e6704ec6fae4f1854360ac3c5d` |
| `docs/milestone.html` | `aabaebad1946d250db20dc33a8a47dd718849f08774142a70be81f707780978b` |
| `docs/phase.html` | `a49d43d1faa96cceb4a0e7748c9bab834f485dde2ae9f4c566d0239f5b750437` |
| `plugins/dvt-milestone/.claude-plugin/plugin.json` | `ab2569ac1730d07328be29ad4b083e334063585adbe15b0cc459a7d66faca205` |
| `plugins/dvt-milestone/skills/coders/SKILL.md` | `6a17877cfc6acbbd12f07b1a6c6883af84621f8809218f76d82fc0e337d1a375` |
| `plugins/dvt-milestone/skills/coders/scripts/coders_tool.py` | `468d6c775d7c4f4817a910b10fc776ae18f91eb9d40b1ba884e9bff8ef2f5817` |
| `plugins/dvt-phase/.claude-plugin/plugin.json` | `f9e57163cba9768fe7e7e807d32a3d79e6e53461241aa2c9a010a718ff2af0d5` |
| `plugins/dvt-phase/skills/coders/SKILL.md` | `739f37e1a2f8c5ef849ddcbd44b0a7db15013c3e178c479c4ac9a8b4908bc7c7` |
| `plugins/dvt-phase/skills/coders/scripts/coders_tool.py` | `468d6c775d7c4f4817a910b10fc776ae18f91eb9d40b1ba884e9bff8ef2f5817` |
| `plugins/dvt-phase/skills/process-phase/references/implement.md` | `f6d3c10d46d8ce00092a72cde2d4f046ef5cd2ec2e74f1139ae85f06ede962a0` |
| `plugins/dvt-phase/skills/process-phase/scripts/coder_pool.py` | `7d22c78fb0d6c9ff4d876efb07ba8d8752d8ebcf50b505610e13ec393a6f678d` |
| `skills/coders/SKILL.md` | `93f725fc19df9598923c91c120384a79092f73b36fc03a690fdb1d0758bc4810` |
| `skills/coders/scripts/coders_tool.py` | `468d6c775d7c4f4817a910b10fc776ae18f91eb9d40b1ba884e9bff8ef2f5817` |
| `skills/phase/process-phase/references/implement.md` | `f5028550b2eae33cd0dee4984065490dfc0ccc1c7e5150fbbd8ecd9ef7c5076f` |
| `skills/phase/process-phase/scripts/coder_pool.py` | `7d22c78fb0d6c9ff4d876efb07ba8d8752d8ebcf50b505610e13ec393a6f678d` |
| `tests/test_coders.py` | `79e7d3f50e7ba30ad2a8a6e907725dd8b2b820be551556116f6f485a03e49b76` |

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
