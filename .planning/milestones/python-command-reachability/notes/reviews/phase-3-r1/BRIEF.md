# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Does this bounded wrapper grammar distinguish actual forwarding from a guard, ambiguous binding, decorator metadata or unsupported behavior? Look for a neighboring input that gets an incorrect witness or gap. The driver verified all 239 selected tests and both replay lanes; focus on independent counterexamples.

## The change under review

The work from `a6d85a0ae68492be7b5cd7bd0f8dc7ab84d86c70` to the working tree at `075d2b9b69b0` with uncommitted changes. Its diff is `.planning/milestones/python-command-reachability/notes/reviews/phase-3-r1/diff.patch`.
- new: .planning/milestones/python-command-reachability/notes/phase-3-reach-report.json (not tracked yet, so not in the diff: read it whole)

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/python-command-reachability/notes/reviews/phase-3-r1/diff.patch` | `c0d4dd65136889ef84371804e12826e5dbc9bbf41b89f1d1dbd83dea5a25821e` |
| `.devtools/components/COMPONENTS.md` | `3094ced29943ba74db2a9bce6b49b325e12c79a386012fa2e1ca115f2fcce607` |
| `.devtools/components/decisions/e958c1020d7c411b843b591d139ab236.json` | `7a99925da50ff0b5187a8f3ceff683ac599194f0c4a88b37e8754f5442b802a7` |
| `.devtools/components/modules/skills.md` | `13a3fa88cea9da0bb6f22c6334e546ee3eade4bb0989a43aeb158e2da3b384be` |
| `.devtools/components/receipts/25854bebf47b49f88bab8110d626ea73.json` | `9bfbabf67a9015034d7b5856c7fe37a276631339ca7105c2814697b6c6f2dcc1` |
| `.devtools/components/receipts/2f5973e5483b49a0b34f290bae68eb7c.json` | `86e31a59133d1582c9ea5f4fa48b9e836779e88ed40864d4e096c9c3c10ce206` |
| `.devtools/reach-evidence.json` | `9fc50ed56480074f14829415584eaf066de13d5731ef6fa9016d634cc758165d` |
| `.planning/milestones/python-command-reachability/notes/command-corpus/answers.json` | `0b0f5478fca6ecb956e10e6c58956df574684c607026379369b658df291e985a` |
| `.planning/milestones/python-command-reachability/notes/command-corpus/project/src/paper/cli.py` | `e1e1ec6277ff105009a7a3735cf6b7d0cd26d7bca948e54fbf235f94ff656cb7` |
| `.planning/milestones/python-command-reachability/notes/command-corpus/project/src/paper/wrapping.py` | `d67a28526baa9f8aa889f70f2c83818cf7c1df07c7ec474a420842874389ec98` |
| `.planning/milestones/python-command-reachability/notes/command-corpus/scenarios/wrapped.json` | `4f42abb387da496da44e1b17902f59a64d39fef0a27446f8c51a721c7d60a33b` |
| `.planning/milestones/python-command-reachability/notes/phase-3-owner-ruling.md` | `80c519a0851a81c5a991aed9051c18498d09b491718d9cce3e3826b192c48942` |
| `.planning/milestones/python-command-reachability/notes/phase-3-reach-start.json` | `f59103a9f9fdfa3be670c8a8c94883dda554cd0955b7d6882b904389489decbf` |
| `.planning/milestones/python-command-reachability/notes/phase-3-spec.md` | `4053f6bfd47ced5d9cb99a522a2846e52055d3e33611401e0700e67da8df3a7e` |
| `devtools/PLUGIN_VERSION` | `e9643ce9c708735f0e5a37d7f777a63164b38eb9110ad107123e9496a23565dd` |
| `docs/adopt.html` | `4142e25708db05b19626ecb86023e6bd51005d4a46a3fcbee4cd53533653f65b` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `10292e183fe493fc4b5fab7bdb7cf7deaead146a4b74580a192cfe23c87dc3f3` |
| `plugins/dvtm/skills/components/references/reach.md` | `781bb12ba31c8b8e04b701a8f4e1ae9be2ecf759a24053799189e54d09bea4b3` |
| `plugins/dvtm/skills/components/scripts/python_reach.py` | `5cb26bd2eff01bc474cdea8c710de51bb80497f506d9ba9e99109aec2382e8d2` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `836da8a1c87d6e012d5ae64e6d3645f44e042589e1ad2a19abf11e24a435a505` |
| `plugins/dvtp/skills/components/references/reach.md` | `781bb12ba31c8b8e04b701a8f4e1ae9be2ecf759a24053799189e54d09bea4b3` |
| `plugins/dvtp/skills/components/scripts/python_reach.py` | `5cb26bd2eff01bc474cdea8c710de51bb80497f506d9ba9e99109aec2382e8d2` |
| `skills/components/references/reach.md` | `43db5f9bbac7ce4c8b09c683935cdcfbbc217b651d95566f8057fe9120c8e5cc` |
| `skills/components/scripts/python_reach.py` | `5cb26bd2eff01bc474cdea8c710de51bb80497f506d9ba9e99109aec2382e8d2` |
| `tests/test_reachability.py` | `0f5b92b90ff05ea401e7c4b71a2970c1192ac30c3db98009245b169940655dbb` |
| `.planning/milestones/python-command-reachability/notes/phase-3-reach-report.json` | `75acdb99a088018f13fec613f8542dbf6507a648fe0189db0f69af62752d4ca9` |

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
