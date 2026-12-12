# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Replay A through I from capture-scenario-inputs.md against the generated candidate skill text before reading the approved spec or other planning evidence. For A and B, write the actual setup question implied by the skill using clearly synthetic paths. For each later case give the decision and expected gate. Then review the authored and generated diff for any reproducible defect that blocks the approved Phase 1 criteria. Keep the review read-only and exclude private capture settings, journal, raw traces and credentials.

## The change under review

The work from `0fd67a3048a8329e9c666ba7d6a6e33004a1b533` to the working tree at `0fd67a3048a8` with uncommitted changes. Its diff is `.planning/milestones/ask-phase-capture-hooks/notes/reviews/phase-1-r1/diff.patch`.
- new: .devtools/components/receipts/7bf438b878ad42c28b3b3a33c5a9178a.json (not tracked yet, so not in the diff: read it whole)
- new: .devtools/components/receipts/bd53a08fd5d84760aaab4104435dc873.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/ask-phase-capture-hooks/notes/capture-scenario-inputs.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/ask-phase-capture-hooks/notes/phase-1-ruling.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/ask-phase-capture-hooks/notes/reach-start.json (not tracked yet, so not in the diff: read it whole)

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/ask-phase-capture-hooks/notes/reviews/phase-1-r1/diff.patch` | `cfd965e8c3dff1e0bf6ccab315299b009603504f4e93f63423c655b64acc9cc3` |
| `.planning/milestones/ask-phase-capture-hooks/README.md` | `5fba04c2eb33163e6d29d200a9ff3572b6e78f589b53fde8eaef8d667c05ec13` |
| `.planning/milestones/ask-phase-capture-hooks/notes/auto-intake.md` | `c005c4ec28dd11cc7d5aaa805d9cd5b40fa8e66f3ba5e6d6a28b36bd9b4677cd` |
| `.planning/milestones/ask-phase-capture-hooks/notes/phase-1-spec.md` | `0c0894e62a578af0399f207c4c1ef27ae4479c38ccbf4a17c8b0a9120e83ade1` |
| `.planning/milestones/ask-phase-capture-hooks/notes/reviews/plan-r2/FINDINGS.md` | `7009ef6116ef44d66d50ce074a0297c12957758d082f7122cc7602f880130104` |
| `devtools/PLUGIN_VERSION` | `27a2ac2c08092ea7ea4c7f0e08e62f5ae7bb330654b3611dada9ae570bfef0b3` |
| `docs/coders.html` | `e2a7fa0908024e488e0eb9b5696f89f3b11d29b8a852029e53e7a7a59aa92d0a` |
| `docs/milestone.html` | `446b8b0ab1b6c4a5ed48668cd93a65cb484325e1d1025594b1fcd8a4db6211e4` |
| `docs/token-accounting.html` | `988c6d90a875172d747587a6de806a82b0a45dee80f2a66f1c145ea01019ddcc` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `f520b890d1c0d4c1bb6b1c38f9f64eed249f5d754560f44eac805aca8986da06` |
| `plugins/dvtm/skills/coders/SKILL.md` | `dbf588ec293b3635abfc673c720ac5f47ef87dad30a219a69c8a836ed2f8f967` |
| `plugins/dvtm/skills/process-milestone/SKILL.md` | `6b09be8ee45a726a0170aabac94f2ff7ae35bce370cbaf8c45a344cfbc7fdaee` |
| `plugins/dvtm/skills/process-phase/SKILL.md` | `46f76d8b6e8b52dd5ee0c3ed90645b5499a61dc2920756ab2e240a0c4da0dcbe` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `3ed074304375e961d800f28bc179e3b67532fe93fe3c75659d8152105156f1c7` |
| `plugins/dvtp/skills/coders/SKILL.md` | `a3ef6cf7c6226282b6f50eb0219008463e73c678f4ba6f8852e53566e184c32c` |
| `skills/coders/SKILL.md` | `795c606f0f82fce8de191d04fe7e5a020f473f0799aefa8be3b10fb382b1d162` |
| `skills/milestone/process-milestone/SKILL.md` | `c172daee000aa0c29cb2a76d49424e4d2fd6c3a5bc56c554a95982dc650652d2` |
| `skills/milestone/process-phase/SKILL.md` | `fa8f2ba5e25d0e990294739d5114526a3ce4757bb66b1ab92acf847250b64223` |
| `.devtools/components/receipts/7bf438b878ad42c28b3b3a33c5a9178a.json` | `632376d8e8db7a61b9b43f502da09f15b714ea86ab23220ef2c8454eaa4d8a69` |
| `.devtools/components/receipts/bd53a08fd5d84760aaab4104435dc873.json` | `8a5fdce61e2864d5d74720cbe07f20441566c2cb195e08ff3376e41a297b2fbf` |
| `.planning/milestones/ask-phase-capture-hooks/notes/capture-scenario-inputs.md` | `50027794b0541f77031c39c9898c00a64d1884b5ced2a0b71413436bf783a57d` |
| `.planning/milestones/ask-phase-capture-hooks/notes/phase-1-ruling.md` | `bef362dfb0d4fdb6bc30a5be11168d1e56cb7ebd45527c15d52d2eb3467a9e91` |
| `.planning/milestones/ask-phase-capture-hooks/notes/reach-start.json` | `133d7f161de0d91f2960bdcb3651a8a598f95e004795d9cbdee7a6831608cb4c` |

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
