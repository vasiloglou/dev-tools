# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

This is the one focused repair review for phase 1. Try to refute the repairs and adjacent behavior, including code fitted to its examples. Review the current milestone_state.py and test additions against 93d1d1bf. The r2-context.md excerpt at the start of the diff is historical context for F4. It contains the exact approved spec, original test changes and pre-repair amendment rules. Apply the new source and test deltas to them. Original F1 concerned appending the pin to an unterminated project. F2 concerned prose, prefix and Markdown link collisions. F3 proposed a dropped dependency across an amendment. That case refused on the pre-repair product per Milestone.state. Check this and the earlier tests missed due to packet truncation. Give concrete legal examples and file locations if any fail. Report what you could see, what holds and remaining limits. A clear verdict is allowed. Limit to the repaired behavior, the previously omitted controls and impact within phase 1. Native progress is optional. Read only. Do not invoke external tools or other reviewers. Report each finding with a distinct F-number and concrete counterexample. Do not access .codex, credentials or personal files.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. Only the necessary physical separator can be added when appending an upgrade pin to an unterminated project. Existing pins and other project bytes remain bound.
- C2. The six markers distinguish prose and Markdown links from declaration lines while preserving physical-line, duplicate and decoration controls.
- C3. An amendment cannot discard the prior dependency. The installed tests still cover the listing, filter, manual and delegated approval, repair, resume, upgrade and mutation for both plugins. No permission, migration or release changed in this repair.

## The change under review

The work from `93d1d1bf529e178749e46273af9d57640bcf11e2` to the working tree at `4a4905e8e7d2`. Its diff is `.planning/milestones/mvp-first-planning/notes/reviews/phase-1-r2/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/mvp-first-planning/notes/reviews/phase-1-r2/diff.patch` | `dcaf6e91d6ce5b21fed689d9ed42c2b8a2b4d15a08c1d218220fcbc346eccb61` |
| `.planning/milestones/mvp-first-planning/notes/phase-1/r2-context.md` | `2a2e79fea6b1d05276aa9aa75ff5f8dc77d50cb5052f98d4e2e091b7f06deecb` |
| `skills/phase/process-phase/scripts/milestone_state.py` | `4aca5260da3dc603c47083cba905d2489bcf1afc205a4ee0468348821c024ba4` |
| `tests/test_tools.py` | `ec81bf03d640fc8bead90395817d4c3fc9ecd7585f12bceb1f0286da72329462` |
| `plugins/dvtm/skills/process-phase/scripts/milestone_state.py` | `4aca5260da3dc603c47083cba905d2489bcf1afc205a4ee0468348821c024ba4` |
| `plugins/dvtm/skills/process-roadmap-phase/scripts/milestone_state.py` | `4aca5260da3dc603c47083cba905d2489bcf1afc205a4ee0468348821c024ba4` |
| `plugins/dvtp/skills/process-phase/scripts/milestone_state.py` | `4aca5260da3dc603c47083cba905d2489bcf1afc205a4ee0468348821c024ba4` |
| `plugins/dvtp/skills/process-roadmap-phase/scripts/milestone_state.py` | `4aca5260da3dc603c47083cba905d2489bcf1afc205a4ee0468348821c024ba4` |
| `.devtools/components/COMPONENTS.md` | `3da706fe5f2b187179c33ba85ea7aebb6d6fd78093e3f76bb87e3a7af25a46e2` |
| `.devtools/components/modules/skills.md` | `5bbb7596ac65055dd31b4a153d40d495d0df7b6812cf62672b5d771685d078b6` |
| `.planning/milestones/mvp-first-planning/notes/phase-1/p1r-answers.diff` | `c7e524c3c163103bb5a5c53602206d294e1bf4124b4404504c1b97f41e3a4c03` |
| `.planning/milestones/mvp-first-planning/notes/phase-1/repair-red.md` | `d7dc9cb68d964af9f7a1459dfab39c167093c00c57af45c4e8843e419e97d5e8` |
| `.planning/milestones/mvp-first-planning/notes/phase-1/repair-red.patch` | `df124d9cf07d742a62a30705b31b5d571aeb06367a499b1c3aa309f79be28bd8` |
| `.planning/milestones/mvp-first-planning/notes/phase-1/usage-repair.md` | `0c1b9ed1f16b37463f7655431bde0029708790c03dd3fa40ee7ed040651239ee` |
| `.planning/milestones/mvp-first-planning/notes/phase-1-spec.md` | `5a3d927be35cd661fb888c22f7d73d5c2d5d9d7540998e505d495b7663c36725` |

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
