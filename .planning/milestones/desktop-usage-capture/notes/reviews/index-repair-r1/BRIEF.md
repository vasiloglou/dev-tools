# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Review the actual phase 1 diff for issue #172, starting with diff.patch. Review the catalog correction for the phase.state to commits.check runtime call and the exact graph expectations in tests/test_own_index.py. Verify computed path load detection, reverse edge and any contradictions in this small diff. The full own-index file exited 0 after the pre-change failure at 43 paths. No new runtime changes here. Ignore generated repetition. Judge the installed probes, tests and the actual instructions. State observable defects only, with line and realistic case. Each finding MUST start a new line with F1: then F2: etc exactly once per ID. No numbered list. Keep it under 420 words and finish with exactly one VERDICT: APPROVE or VERDICT: CHANGES_REQUESTED.

## The change under review

The work from `158b5ae6` to the working tree at `5953f6ce905f`. Its diff is `.planning/milestones/desktop-usage-capture/notes/reviews/index-repair-r1/diff.patch`.
- new: .planning/milestones/desktop-usage-capture/evidence/index-repair/capture.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/desktop-usage-capture/notes/index-repair-REACH-START.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/desktop-usage-capture/notes/index-repair-gate.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/desktop-usage-capture/notes/index-repair-readiness.json (not tracked yet, so not in the diff: read it whole)

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/desktop-usage-capture/notes/reviews/index-repair-r1/diff.patch` | `16da740cd77b8dbb24f7f1a4529ede376a88d97f1b4b7340737af741173af702` |
| `.devtools/components/COMPONENTS.md` | `c5601b687f70f1b5a4d64ec4a11d5de7fcbc40b04716167268c233cad63463b6` |
| `.devtools/components/graph.md` | `dfa335e21c33b73b4f3e4dcf7407e718afda5dbc672c17ff7770eb9b32fd75a7` |
| `tests/test_own_index.py` | `b83d5373e47666a037413602f6e9fb292dead89b4c2d74df8886bfc968af3119` |
| `.planning/milestones/desktop-usage-capture/evidence/index-repair/capture.json` | `6fd47f1b4df330f096cd9d16d79a37f234dce4806d6be349f7f2399105bc323c` |
| `.planning/milestones/desktop-usage-capture/notes/index-repair-REACH-START.json` | `0a1d06cb57d549dafc876d9cc95a26e057eb2badb5057617d6ef665d3f957fc1` |
| `.planning/milestones/desktop-usage-capture/notes/index-repair-gate.md` | `07b6ef781356dc34f372a2720394e6af587090e97ed4dd20e11b64ae64353f87` |
| `.planning/milestones/desktop-usage-capture/notes/index-repair-readiness.json` | `d9578b733e93050a8e319e66780492602649cb36a9bf438a85f792462b8e14a6` |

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
