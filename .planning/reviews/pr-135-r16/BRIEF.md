# Review brief: a pull request

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

PR 135 verification round. Which of the round 14 and 15 reported inputs still fail? Check comment-only gate values, quoted hashes in gates lists, malformed and escaped quote cases, HTML block tails, list termination, unclosed inline comments before code, and multiline or escaped link definitions. Assess tests and material regressions. Claude Code 2.1.322 was probed with synthetic paths via a loopback endpoint. It loaded the standalone token following a line with two comment openers and a heading, and loaded standalone imports following a closed comment with three backticks on its own line tail. It skipped comment contents, reference definitions, inline link destinations and attached period, comma, colon, question mark and parenthesis. A separate standalone unclosed fence remains a deliberate setup conflict. Review all changed paths outside .planning and the four specs. Separate concrete reproductions within this scope from unsupported extensions and deferred live coverage.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. Developers can use ordinary prompts without invoking a separate routing skill.
- C2. Setup and upgrades install workflow guidance for plugin, sync and mixed delivery.
- C3. Native prompt hooks supply worktree context, and write guards protect pending approvals on supported tools.
- C4. This branch also retains the reviewed ownership mappings from main and disables ownership approvals for dev-tools itself.
- C5. It includes generated plugin version 0.1.104.

## The change under review

Pull request #135, https://github.com/vasiloglou/dev-tools/pull/135, at head `c7a1c5ca4effecd0d17db47d2709dd2ba405b3a1` (base `9abb1f8724794e861e7a9cf00fa1cd10fa52fb08`). Its diff is `.planning/reviews/pr-135-r16/diff.patch`.
Your checkout is at that head, so the files in it are the PR's.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/reviews/pr-135-r16/diff.patch` | `150f494adb9501b252bab63f4e382026f0fb8a0a3151728405743deb378b8021` |
| `.planning/milestones/automatic-workflow-routing/notes/phase-1-spec.md` | `00be6ef27d22cdc05f6ca9e9068d98fa769614bf42d724e687c1bd316cfe7429` |
| `.planning/milestones/automatic-workflow-routing/notes/phase-2-spec.md` | `0352662cc96427fd1dfe4ba6cc8a1cd9578f91ff13acd25ad99284c9f512b568` |
| `.planning/milestones/automatic-workflow-routing/notes/phase-3-spec.md` | `288a51b2b5f7571d4f9cbc16c1d903857a7c24ab7c80bde1e632c709a6ca9855` |
| `.planning/milestones/automatic-workflow-routing/notes/phase-4-spec.md` | `2412f823562be339ee0fb5b0035c3acb657983e91b83f28b2cc59a3a36e30eb6` |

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
