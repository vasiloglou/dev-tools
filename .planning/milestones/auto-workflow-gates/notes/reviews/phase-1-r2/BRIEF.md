# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Final re-review of shipped text after repairing round 1. Check the manual guard, external scope, resume recognition, skipped coder maintenance and the installed no-repeat contract for all scenarios. Assess remaining findings by release impact. Return final verdict.

## The change under review

The work from `fb35f01` to the working tree at `53bf350a7d80`. Its diff is `.planning/milestones/auto-workflow-gates/notes/reviews/phase-1-r2/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/auto-workflow-gates/notes/reviews/phase-1-r2/diff.patch` | `4b48a5713c77c03e2ac1c6832cc130e71af35e4b0b80cb6850772f1f9aa34a4c` |
| `.planning/milestones/auto-workflow-gates/notes/phase-1-start.json` | `389c5b6a110cf0943b76d3a4307b5438df8ed7f7d788b836c5d6ec55fda3ae60` |
| `.planning/milestones/auto-workflow-gates/notes/reviews/phase-1-r1/BRIEF.md` | `045130b9b266db6ec1cc3ecc8b054a0e244b3f13b1e9a72600ac980c37a6680c` |
| `.planning/milestones/auto-workflow-gates/notes/reviews/phase-1-r1/FINDINGS.md` | `d5bfba5effb554ef96b904fecc81c937413d27444c4ef187090bc403e481c19a` |
| `.planning/milestones/auto-workflow-gates/notes/reviews/phase-1-r1/brief.json` | `0e865592838530eff37af66ecb1567ca35bee4b9f0e51ac325bafc1c30bd5a1d` |
| `.planning/milestones/auto-workflow-gates/notes/reviews/phase-1-r1/diff.patch` | `6f22ded983a71083c38c9a0b5b08918b5d64414e728594d39bae20ddba093916` |
| `.planning/milestones/auto-workflow-gates/notes/reviews/phase-1-r1/review.md` | `f73232bb41c5987b2cc7839d6224e2b2ea311e9c7124da41a405697fd48ed5d2` |
| `.planning/milestones/auto-workflow-gates/notes/reviews/phase-1-r1/run.json` | `9b9fddddf3e27ccca70865d255166e4bf78957d0d15017b88e9257352cea2831` |
| `devtools/PLUGIN_VERSION` | `89712c02fb85b2fb49e2bba3d4cf97a7099c4d13fc73c95d5d4db914dc98cc54` |
| `docs/milestone.html` | `9bcd875a00a76809f0aa1c08ba821781e89dd873c8bcb1ef403f263567694a58` |
| `plugins/dvt-milestone/.claude-plugin/plugin.json` | `63e0180a5548c527a3c0a9335067bcf992a6bfdb87295fd2bf4cfac24264b60d` |
| `plugins/dvt-milestone/skills/process-milestone/SKILL.md` | `76c31d8f19963e14057d7f0c7ebc422cd187be301c33bfb53fba8b15a981842e` |
| `plugins/dvt-milestone/skills/process-phase/SKILL.md` | `8a7ed66d723ddb6ad56fd79b58517265f93e5c9a6a27ac5572b6a81bcd613b64` |
| `plugins/dvt-phase/.claude-plugin/plugin.json` | `43249141d2039583b1cfeb6879512f082227ef3f0307d286af5e0eeae4642b9e` |
| `skills/milestone/process-milestone/SKILL.md` | `74da15c212b665772583a1d40ae0bbe9b308d05c04fc69abc43e124b48dd5531` |
| `skills/milestone/process-phase/SKILL.md` | `8718e240d0f0f4f20cf375e21fea426f52350518657310c57d18282de8be3b78` |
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
