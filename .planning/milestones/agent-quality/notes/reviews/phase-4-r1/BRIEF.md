# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Does phase 4 fulfil P4.1 through P4.9, including the scope gate, task join, report, and phase workflow?

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. The primary and trial round keys are independent, and a phase checks retained work against reachable task commits.

## The change under review

The work from `46a6835` to the working tree at `a1e70e513f20`. Its diff is `.planning/milestones/agent-quality/notes/reviews/phase-4-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/agent-quality/notes/reviews/phase-4-r1/diff.patch` | `349ee8a450b9783eb3c0fef44ae516eaccf78ad3c515eabb64e189a3df1cfdba` |
| `.devtools/components/COMPONENTS.md` | `746beb57b47b0a831547e027feea7ab9a521dd9a54f2efa2086ab10444ee1bca` |
| `.devtools/components/modules/skills.md` | `cfe3441c375b6c29635e7e26c2e0ea337363ba8c83c85901f38179aef8f3f64c` |
| `.planning/milestones/agent-quality/notes/phase-4-gate.md` | `624170faab6995ed56f4dc4de5e7a68db054f772ac9ba135393e2332427b0e3e` |
| `.planning/milestones/agent-quality/notes/phase-4-spec.md` | `639303c43a58bdc7e540f82990387e73e238f0e0a91816af780e9bcf88a7de20` |
| `devtools/PLUGIN_VERSION` | `976e7492a0ab4e0e742f1c8af5c345fde0d450bfb22c01b0e40c4cf80a42cd10` |
| `docs/coders.html` | `96244f63225f9bbe467884b96dc5a1bdb26c4802e7529880e336a37544ff434e` |
| `docs/phase.html` | `5d5488f1d081b1a7d76f162d716e1104c3051829e634a1ad36711e1aaa3149be` |
| `plugins/dvt-milestone/.claude-plugin/plugin.json` | `5d5da980e2acce9d9e43a4612afe91dcb9dbdcd28e2a914298348fb133165bb5` |
| `plugins/dvt-milestone/skills/coders/SKILL.md` | `5bf70b35ec901f933fb781db9af89ee39ebd4b219d81fd5e29436530c1f9c605` |
| `plugins/dvt-milestone/skills/coders/scripts/coders_tool.py` | `ed3074b80a942f868eee6f82d27c62b600e7ef9d4a885830d32062835d589a19` |
| `plugins/dvt-phase/.claude-plugin/plugin.json` | `3bd73433f78632c10e466d6522f05b7c7248d128ebae22b80a03c267886a7657` |
| `plugins/dvt-phase/skills/coders/SKILL.md` | `e346da0a34745a38f8d26255d0db7d527bd3f718f3922d0bb335558eea9a2229` |
| `plugins/dvt-phase/skills/coders/scripts/coders_tool.py` | `ed3074b80a942f868eee6f82d27c62b600e7ef9d4a885830d32062835d589a19` |
| `plugins/dvt-phase/skills/process-phase/references/close.md` | `790615afc22b3c7b2ecb41503d6cef9f9a79a65fee8391826fb1dffadc4f1bb3` |
| `plugins/dvt-phase/skills/process-phase/references/implement.md` | `1e37c6ffa2e638becb31e65ce28896b77876345b99300239555675013529001b` |
| `plugins/dvt-phase/skills/process-phase/scripts/codex_gate.py` | `f66c5502612a195b449603952b08625325702cdf50f2c840b094629fe2dce861` |
| `skills/coders/SKILL.md` | `fae261df02d1219581e6fccb74c8c2c8642300c72836708d5201056de2228376` |
| `skills/coders/scripts/coders_tool.py` | `ed3074b80a942f868eee6f82d27c62b600e7ef9d4a885830d32062835d589a19` |
| `skills/phase/process-phase/references/close.md` | `198eca139efe1a05b1d17ab6d785262266516afc5705020d00928e33b1bbb7ff` |
| `skills/phase/process-phase/references/implement.md` | `bbb3ba9bc352bbcfa4fb835666608739836fe3e513e8f9676945fd40a3a008c3` |
| `skills/phase/process-phase/scripts/codex_gate.py` | `f66c5502612a195b449603952b08625325702cdf50f2c840b094629fe2dce861` |
| `tests/test_coders.py` | `539d4e3ea09984053be7ec8aa491d4ff5874d045dbda9e8b76114187cb164f17` |
| `tests/test_tools.py` | `014cdddc8ab936914b898941373632afae43694609297217f2d26f5c832dcef2` |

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
