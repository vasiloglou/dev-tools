# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Do the four focused reproductions close the factory, star import and legacy-root findings, and is there an adjacent counterexample? The driver ran all 243 selected tests and both replay lanes. Focus on the repair and its neighboring cases.

## The change under review

The work from `a6d85a0ae68492be7b5cd7bd0f8dc7ab84d86c70` to the working tree at `e6199c9b3357`. Its diff is `.planning/milestones/python-command-reachability/notes/reviews/phase-3-r2/diff.patch`.
- new: .planning/milestones/python-command-reachability/notes/phase-3-reach-report.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/python-command-reachability/notes/reviews/phase-3-r1/BRIEF.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/python-command-reachability/notes/reviews/phase-3-r1/FINDINGS.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/python-command-reachability/notes/reviews/phase-3-r1/brief.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/python-command-reachability/notes/reviews/phase-3-r1/diff.patch (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/python-command-reachability/notes/reviews/phase-3-r1/review.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/python-command-reachability/notes/reviews/phase-3-r1/run.json (not tracked yet, so not in the diff: read it whole)

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/python-command-reachability/notes/reviews/phase-3-r2/diff.patch` | `38eab3d33881557b36093ce9e753821cfce568129aa1a4cf27eab93e56fe3f98` |
| `.devtools/components/COMPONENTS.md` | `3094ced29943ba74db2a9bce6b49b325e12c79a386012fa2e1ca115f2fcce607` |
| `.devtools/components/decisions/e958c1020d7c411b843b591d139ab236.json` | `7a99925da50ff0b5187a8f3ceff683ac599194f0c4a88b37e8754f5442b802a7` |
| `.devtools/components/modules/skills.md` | `88f4c71e646f449f49a06f3491040cd3e2d99622192441e351bbcde9c0136ec2` |
| `.devtools/components/receipts/25854bebf47b49f88bab8110d626ea73.json` | `9bfbabf67a9015034d7b5856c7fe37a276631339ca7105c2814697b6c6f2dcc1` |
| `.devtools/components/receipts/2f5973e5483b49a0b34f290bae68eb7c.json` | `86e31a59133d1582c9ea5f4fa48b9e836779e88ed40864d4e096c9c3c10ce206` |
| `.devtools/reach-evidence.json` | `42cf7fd6923afa283c29be327a62cc01ad8c6ab29cb544a6fe92b55bc54008d9` |
| `.planning/milestones/python-command-reachability/notes/command-corpus/answers.json` | `0b0f5478fca6ecb956e10e6c58956df574684c607026379369b658df291e985a` |
| `.planning/milestones/python-command-reachability/notes/command-corpus/project/src/paper/cli.py` | `e1e1ec6277ff105009a7a3735cf6b7d0cd26d7bca948e54fbf235f94ff656cb7` |
| `.planning/milestones/python-command-reachability/notes/command-corpus/project/src/paper/wrapping.py` | `d67a28526baa9f8aa889f70f2c83818cf7c1df07c7ec474a420842874389ec98` |
| `.planning/milestones/python-command-reachability/notes/command-corpus/scenarios/wrapped.json` | `4f42abb387da496da44e1b17902f59a64d39fef0a27446f8c51a721c7d60a33b` |
| `.planning/milestones/python-command-reachability/notes/phase-3-owner-ruling.md` | `80c519a0851a81c5a991aed9051c18498d09b491718d9cce3e3826b192c48942` |
| `.planning/milestones/python-command-reachability/notes/phase-3-reach-start.json` | `f59103a9f9fdfa3be670c8a8c94883dda554cd0955b7d6882b904389489decbf` |
| `.planning/milestones/python-command-reachability/notes/phase-3-spec.md` | `44cf865f90b27c37c7eeacc9f5d37dfeae9a81212eed1d64eb49c93c552bf5e3` |
| `devtools/PLUGIN_VERSION` | `e9643ce9c708735f0e5a37d7f777a63164b38eb9110ad107123e9496a23565dd` |
| `docs/adopt.html` | `4142e25708db05b19626ecb86023e6bd51005d4a46a3fcbee4cd53533653f65b` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `10292e183fe493fc4b5fab7bdb7cf7deaead146a4b74580a192cfe23c87dc3f3` |
| `plugins/dvtm/skills/components/references/reach.md` | `2c929280925173e68c3ec8c39b6702d1e547a261a2e23a785710063956f02fa6` |
| `plugins/dvtm/skills/components/scripts/python_reach.py` | `344d46917cd1a3ad3c43c3aeb912efdf9bd5a8121d92336f458662d4e2fccd80` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `836da8a1c87d6e012d5ae64e6d3645f44e042589e1ad2a19abf11e24a435a505` |
| `plugins/dvtp/skills/components/references/reach.md` | `2c929280925173e68c3ec8c39b6702d1e547a261a2e23a785710063956f02fa6` |
| `plugins/dvtp/skills/components/scripts/python_reach.py` | `344d46917cd1a3ad3c43c3aeb912efdf9bd5a8121d92336f458662d4e2fccd80` |
| `skills/components/references/reach.md` | `be518bc30d71327a25481cc7c3563f1dd79cb38c4de6dfdea035aea6bdb6f80d` |
| `skills/components/scripts/python_reach.py` | `344d46917cd1a3ad3c43c3aeb912efdf9bd5a8121d92336f458662d4e2fccd80` |
| `tests/test_reachability.py` | `da85ef9d5a91ae7e24bbe339d85f6e9e444385667d8a667e1e0243444662b6be` |
| `.planning/milestones/python-command-reachability/notes/phase-3-reach-report.json` | `dad373d10b78de3025713ff53638ff0f462b437907bb8661f79da8f1093afb88` |
| `.planning/milestones/python-command-reachability/notes/reviews/phase-3-r1/BRIEF.md` | `b787a28f2f4657edbba90c2ed9dffa8100f89afa1fce4741cee1bf239263f1b9` |
| `.planning/milestones/python-command-reachability/notes/reviews/phase-3-r1/FINDINGS.md` | `f0bdd4761c8fe4bf8d3e50525e91b1c7129c2496960f6fee99d9bc71269ba444` |
| `.planning/milestones/python-command-reachability/notes/reviews/phase-3-r1/brief.json` | `a40289c0bcaaa4249282215206a8b4b781ecd473b8f3bfbd397c024d2ad53c20` |
| `.planning/milestones/python-command-reachability/notes/reviews/phase-3-r1/diff.patch` | `c0d4dd65136889ef84371804e12826e5dbc9bbf41b89f1d1dbd83dea5a25821e` |
| `.planning/milestones/python-command-reachability/notes/reviews/phase-3-r1/review.md` | `5e69f970de2d5e3500dcd91a7191b7009714ffc24fe588d637a546d209273100` |
| `.planning/milestones/python-command-reachability/notes/reviews/phase-3-r1/run.json` | `3b73c1dc7d50529526b65e0a0204c6ddad31497ea93b924257872aa5cfceb6eb` |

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
