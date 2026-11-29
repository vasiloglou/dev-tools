# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Which legal histories give an incorrect repair, rewrite, or standing-line count under the phase 2 spec? Check the CLI and the changed workflow sites.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. Repairs and rewrites partition removed lines and charge their original coders.
- C2. Dates, commit bounds, merges, renamed files, inferred and joint identities preserve their specified meaning.
- C3. The new trailer is produced and validated and existing phase 1 outputs are compatible.

## The change under review

The work from `c2f6fc2` to the working tree at `64d4ace32020`. Its diff is `.planning/milestones/agent-quality/notes/reviews/phase-2-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/agent-quality/notes/reviews/phase-2-r1/diff.patch` | `9728924e1392fd897aba015762e157af8de967d6846b798de414b58d1b0e1b7d` |
| `.devtools/components/COMPONENTS.md` | `f651fa5e9e1722bad4ba20b7e6dff4cc716e4dac6aa50b1809db5a27e4aa55fd` |
| `.devtools/components/modules/skills.md` | `a23ce64b39f628906045c8cd0bd0d8630bbb75b87f83a4e062a7948e189daeb1` |
| `.planning/milestones/agent-quality/notes/phase-2-gate.md` | `d1797e0b4d53b952fba22e95fd8a4dcf5615aaad050c66a04225abb4ffaad08c` |
| `.planning/milestones/agent-quality/notes/phase-2-spec.md` | `84117c46857b489fd14b50585ffc1c33bb729435a1ad56ed6f04a1da8e2e9efe` |
| `README.md` | `8ef7ee86d83786cf282636201f25aaefc1dd333bc398479e1494fbb4ecfdd2fd` |
| `devtools/PLUGIN_VERSION` | `66d60356172ccafdd334fca9bf33243c8409216a733dcde0d66a24fd70ee8132` |
| `docs/coders.html` | `8d0edd4a7aac0c9d332b9a58619856dd2f5dd7a871108462bf98eb1060e2bdbf` |
| `plugins/dvt-milestone/.claude-plugin/plugin.json` | `bb46b3eb14abae7d59a8d5b2d56254ce1724c987f22227105cfab69ae3ea14cd` |
| `plugins/dvt-milestone/skills/coders/SKILL.md` | `67005fd6bf7ee951a6184da5849849bca5dce8818e874549be6d385a83a61300` |
| `plugins/dvt-milestone/skills/coders/scripts/coders_tool.py` | `6e8f7b98e320c34f46b163eaa6736fbeb239adf42716770dc49cf6ec42feca83` |
| `plugins/dvt-milestone/skills/process-phase/references/review-and-record.md` | `034ad8ce0d410a47eb3398fa8c18a60cf052416b3caa625120e17bf6e819e14d` |
| `plugins/dvt-phase/.claude-plugin/plugin.json` | `87d434c80bdf6157dceead3bcb8d40340ab7e05854e6471491889d90dce4ea10` |
| `plugins/dvt-phase/skills/coders/SKILL.md` | `632ccd805ce350751e8f53ca7d96527c092d1def87713803c707636e180a0d6c` |
| `plugins/dvt-phase/skills/coders/scripts/coders_tool.py` | `6e8f7b98e320c34f46b163eaa6736fbeb239adf42716770dc49cf6ec42feca83` |
| `plugins/dvt-phase/skills/process-phase/references/implement.md` | `59d2fc331f8d1c941baad826f2331ee48fca25d5cd751cf37946225901769384` |
| `skills/coders/SKILL.md` | `dadab8a79553f81907bea5956540034c323f7d7a2435766c35ba1070e1fd5a8d` |
| `skills/coders/scripts/coders_tool.py` | `6e8f7b98e320c34f46b163eaa6736fbeb239adf42716770dc49cf6ec42feca83` |
| `skills/milestone/process-phase/references/review-and-record.md` | `b927b292fed0b1e010ef4cbabaa5192189a2fe876965c93761476d7af447b632` |
| `skills/phase/process-phase/references/implement.md` | `d286e0bd314b8ba63918ee03b4dedcd0a132c083d3da04d5d43f95b03d839456` |
| `tests/coders_corpus/report-expected.json` | `94b46af25a1e92c41359667d55d2349e328d7f5bb66ab2225c41e6f66624e717` |
| `tests/coders_corpus/report.md` | `1a51283458dc399e8c0e02f9215e08b007fc9d954c871499d2a4665e668726a2` |
| `tests/test_coders.py` | `bdbd143d3de56b8b705b14ce4a469e4437e4850fe253e5929e5c9554d7a0de19` |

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
