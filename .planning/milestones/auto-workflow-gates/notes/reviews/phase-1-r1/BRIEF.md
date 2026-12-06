# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Check the shipped milestone instructions against each expected scenario, including new/direct/nested/resumed auto, missing reviewer, coder maintenance, manual stops and failure. Inspect for contradiction in both replaced and retained text. Identify actionable blockers. Include a refactoring assessment: can anything be removed or reused without loss? Return a final verdict.

## The change under review

The work from `fb35f01` to the working tree at `cc6394863e58`. Its diff is `.planning/milestones/auto-workflow-gates/notes/reviews/phase-1-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/auto-workflow-gates/notes/reviews/phase-1-r1/diff.patch` | `6f22ded983a71083c38c9a0b5b08918b5d64414e728594d39bae20ddba093916` |
| `.planning/milestones/auto-workflow-gates/notes/phase-1-start.json` | `389c5b6a110cf0943b76d3a4307b5438df8ed7f7d788b836c5d6ec55fda3ae60` |
| `devtools/PLUGIN_VERSION` | `89712c02fb85b2fb49e2bba3d4cf97a7099c4d13fc73c95d5d4db914dc98cc54` |
| `docs/milestone.html` | `fa0b4ce8aa655559b3fa0cf2b0c45438a47b470d25903050657287d3eca25d64` |
| `plugins/dvt-milestone/.claude-plugin/plugin.json` | `63e0180a5548c527a3c0a9335067bcf992a6bfdb87295fd2bf4cfac24264b60d` |
| `plugins/dvt-milestone/skills/process-milestone/SKILL.md` | `d04748684f964471188fa580854045446cbdf0d4825143b51c81129165464955` |
| `plugins/dvt-milestone/skills/process-phase/SKILL.md` | `8947a8ea67fe4d07144a1e28b91ecfcad0ac3e53b065e0b60732485e74f2c6b2` |
| `plugins/dvt-phase/.claude-plugin/plugin.json` | `43249141d2039583b1cfeb6879512f082227ef3f0307d286af5e0eeae4642b9e` |
| `skills/milestone/process-milestone/SKILL.md` | `c492dfda9ab868475663258c897fc6b9500261dc663c3d84aa3c5c79f2a27f0e` |
| `skills/milestone/process-phase/SKILL.md` | `d06d58a8100dbc78a59edfca2b8c3e579ace9e8b6a5cc3d08f2db29da7eaa53d` |
| `.planning/milestones/auto-workflow-gates/notes/phase-1-spec.md` | `ec1ff79917461bd625a3229917f36f37401f22d229026a82a5326ad5e8c516a0` |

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
