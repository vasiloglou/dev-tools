# Review brief: a pull request

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Bounded verification on PR 135. Assess the two original findings and seven follow-up cases from round 16 against test_pr135_branch_comments, test_pr135_quoted_frontmatter, test_b5_milestone_revision_and_scope, test_pr135_empty_list_preserves_routing_example and test_pr135_markdown_boundaries. Check gate comments, escaped quoted branch, malformed registration comments, empty/malformed/bracketed gate lists, list termination at HTML comments, parenthesized imports and titled links, escaped reference titles, and short HTML comment ends. Compare to Claude Code 2.1.322 native behavior on the exact inputs. The local loopback probe loaded standalone imports, whitespace-only and backslash-newline labels and the import after the short comment, but skipped escaped reference titles, parenthesized tokens, and the four-space example after an unordered item then a 100. line and blank. These observations supersede contrary generic Markdown predictions. Identify any remaining failure of those cases or material regression in the repairs. Distinguish unrelated extensions from the verdict. Review the diff outside .planning and four specs. Give exact lines and reproduction inputs for unresolved issues.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. Developers can use ordinary prompts without invoking a separate routing skill.
- C2. Setup and upgrades install workflow guidance for plugin, sync and mixed delivery.
- C3. Native prompt hooks supply worktree context, and write guards protect pending approvals on supported tools.
- C4. This branch also retains the reviewed ownership mappings from main and disables ownership approvals for dev-tools itself.
- C5. It includes generated plugin version 0.1.105.

## The change under review

Pull request #135, https://github.com/vasiloglou/dev-tools/pull/135, at head `9713033740f2d0f9897a4eb812aa046100abf46d` (base `9abb1f8724794e861e7a9cf00fa1cd10fa52fb08`). Its diff is `.planning/reviews/pr-135-r17/diff.patch`.
Your checkout is at that head, so the files in it are the PR's.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/reviews/pr-135-r17/diff.patch` | `4b3635c72f316ed51994cb0c058c9f45693f12fa9caa05ab633263a046de9ea4` |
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
