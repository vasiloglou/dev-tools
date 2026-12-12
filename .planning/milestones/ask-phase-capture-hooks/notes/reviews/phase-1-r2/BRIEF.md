# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Review the integrated 0.1.82 candidate against the four reproduced findings from phase-1-r1. Verify the tracked origin/main base locally, generated parity, that all first launches require controller consent, that dvtp coders is self-contained, and the fresh-turn recovery in scenario G. State any remaining blocker to Phase 1 acceptance. This authorization covers local read-only examination only. Do not run git fetch, ls-remote, merge-tree with --write-tree, or any other network or write action. Exclude private settings, journals, raw traces and credentials.

## The change under review

The work from `4227dac34c79c8858802039d99b7bd9315c701c9` to the working tree at `4227dac34c79` with uncommitted changes. Its diff is `.planning/milestones/ask-phase-capture-hooks/notes/reviews/phase-1-r2/diff.patch`.
- new: .devtools/components/receipts/7bf438b878ad42c28b3b3a33c5a9178a.json (not tracked yet, so not in the diff: read it whole)
- new: .devtools/components/receipts/bd53a08fd5d84760aaab4104435dc873.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/ask-phase-capture-hooks/notes/capture-scenario-inputs.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/ask-phase-capture-hooks/notes/capture-workflow-cases.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/ask-phase-capture-hooks/notes/evidence/capture-checks.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/ask-phase-capture-hooks/notes/phase-1-ruling.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/ask-phase-capture-hooks/notes/reach-start.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/ask-phase-capture-hooks/notes/reviews/phase-1-r1/BRIEF.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/ask-phase-capture-hooks/notes/reviews/phase-1-r1/FINDINGS.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/ask-phase-capture-hooks/notes/reviews/phase-1-r1/brief.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/ask-phase-capture-hooks/notes/reviews/phase-1-r1/diff.patch (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/ask-phase-capture-hooks/notes/reviews/phase-1-r1/review.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/ask-phase-capture-hooks/notes/reviews/phase-1-r1/run.json (not tracked yet, so not in the diff: read it whole)

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/ask-phase-capture-hooks/notes/reviews/phase-1-r2/diff.patch` | `4e233c74aed8d19fc6ec2a010109da1e36064118a97da18a43e2c0d2f48fe44a` |
| `.planning/milestones/ask-phase-capture-hooks/README.md` | `5fba04c2eb33163e6d29d200a9ff3572b6e78f589b53fde8eaef8d667c05ec13` |
| `.planning/milestones/ask-phase-capture-hooks/notes/auto-intake.md` | `c005c4ec28dd11cc7d5aaa805d9cd5b40fa8e66f3ba5e6d6a28b36bd9b4677cd` |
| `.planning/milestones/ask-phase-capture-hooks/notes/phase-1-spec.md` | `0c0894e62a578af0399f207c4c1ef27ae4479c38ccbf4a17c8b0a9120e83ade1` |
| `.planning/milestones/ask-phase-capture-hooks/notes/reviews/plan-r2/FINDINGS.md` | `7009ef6116ef44d66d50ce074a0297c12957758d082f7122cc7602f880130104` |
| `devtools/PLUGIN_VERSION` | `137f1344e0522a9a551a992207f6a8d132f6fcefb58c745e6ba4112ab8f373d8` |
| `docs/coders.html` | `bd4aaaa52ea3ce018e00a0615a9b54f93a3135d099883cb54f06f507d6a050be` |
| `docs/milestone.html` | `b923a35630faec477cd427bc569000a22ebb741c2234a63fd1f6dde8fcd63a2e` |
| `docs/token-accounting.html` | `7424a785706f2ccb8f1c4bb663ce320581ac00c23e6c7ca30b121aa20b2fb113` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `df6734abc911ba2200d611b8f7922dc5932e9146dfe9feac8c7e5343a1f9c029` |
| `plugins/dvtm/skills/coders/SKILL.md` | `e0c779c8db11cf1e03dea0ce78ef0e73640bddc31098b7e5d852968a2588fc6f` |
| `plugins/dvtm/skills/process-milestone/SKILL.md` | `3c79a0991948c7f6b192be709ea1661ea94d2f40056336a61144cd9d2445df15` |
| `plugins/dvtm/skills/process-phase/SKILL.md` | `d7844e161cd6747e23dde34c75608c7b9f4381014953b6fa0f20ee52a4d27564` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `59605ad9e0aa40f4afebd6cde34343e2d83f66d296a650edeeff8803fc0e9803` |
| `plugins/dvtp/skills/coders/SKILL.md` | `162322e58a7e18977ed40dcf3219a400344c2a247396d145a5a0c647c6742b46` |
| `skills/coders/SKILL.md` | `a63c91affc3b93a772ff62d68a5e38f9aed2ddbc3667fe3a7e080b093ff10793` |
| `skills/milestone/process-milestone/SKILL.md` | `5e18453fb10f39c6ba06da8b5257f31a103309321dd8e12f9801900cc0a20651` |
| `skills/milestone/process-phase/SKILL.md` | `4736310964c2c3805457b5b8e5b5b2a471d377fd319f87e14feec994f975b164` |
| `.devtools/components/receipts/7bf438b878ad42c28b3b3a33c5a9178a.json` | `632376d8e8db7a61b9b43f502da09f15b714ea86ab23220ef2c8454eaa4d8a69` |
| `.devtools/components/receipts/bd53a08fd5d84760aaab4104435dc873.json` | `8a5fdce61e2864d5d74720cbe07f20441566c2cb195e08ff3376e41a297b2fbf` |
| `.planning/milestones/ask-phase-capture-hooks/notes/capture-scenario-inputs.md` | `50027794b0541f77031c39c9898c00a64d1884b5ced2a0b71413436bf783a57d` |
| `.planning/milestones/ask-phase-capture-hooks/notes/capture-workflow-cases.md` | `e02bf06137cb36075fce4ac1304a49a4e8ee223388808f0cc99e23215f3d04d6` |
| `.planning/milestones/ask-phase-capture-hooks/notes/evidence/capture-checks.json` | `ea552800030e4e7b02e186662a08aa257519a4c4f4b1d658cc2b5c90ec83e23d` |
| `.planning/milestones/ask-phase-capture-hooks/notes/phase-1-ruling.md` | `3d7edd33e35326effed02c0ecc94c9751005568f678516cef459dd1c264d581d` |
| `.planning/milestones/ask-phase-capture-hooks/notes/reach-start.json` | `133d7f161de0d91f2960bdcb3651a8a598f95e004795d9cbdee7a6831608cb4c` |
| `.planning/milestones/ask-phase-capture-hooks/notes/reviews/phase-1-r1/BRIEF.md` | `78f1678a22893f1fb2bab553926f7ac08553ce5fdb30c1839bd9436c93acd62f` |
| `.planning/milestones/ask-phase-capture-hooks/notes/reviews/phase-1-r1/FINDINGS.md` | `d2dcc3b57c887f8496830de40fb75dd699b754ff5669474b0d129cb88d12d702` |
| `.planning/milestones/ask-phase-capture-hooks/notes/reviews/phase-1-r1/brief.json` | `0d7b07c40c52b89f70e0e4e9a533d95cfb738821faa13440fead44012e53bb79` |
| `.planning/milestones/ask-phase-capture-hooks/notes/reviews/phase-1-r1/diff.patch` | `cfd965e8c3dff1e0bf6ccab315299b009603504f4e93f63423c655b64acc9cc3` |
| `.planning/milestones/ask-phase-capture-hooks/notes/reviews/phase-1-r1/review.md` | `ec98b24cc0bf40598e27d6fa5aec8070c5f2ac35919abb042bed6b20a8ed6ae4` |
| `.planning/milestones/ask-phase-capture-hooks/notes/reviews/phase-1-r1/run.json` | `a10736ff135118c9f5e1cf51438489524feaeb6c8ad9ba028060719d9292531d` |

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
