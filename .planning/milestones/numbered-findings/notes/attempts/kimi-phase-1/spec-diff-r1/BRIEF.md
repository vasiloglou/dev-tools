# Review brief: a phase spec

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Review the attached complete diff against the phase spec for issue 178. Focus on actual correctness defects in parsing, live and retained validation and test coverage. The 12-item AGY report used Markdown numbered bold finding titles across Blocking and Non-blocking headings. Account for ambiguous mixed IDs, nested fixes and empty APPROVE. Give each reproduced issue an explicit F1. style label, no speculative requirements, then a terminal verdict.

## The change under review

The files below, as they stand at `feb17202fdfc`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/numbered-findings/notes/phase-1-spec.md` | `d3dd468ed78bca196ca00f3b277cad4c0a87e5ada5ca89996621ce23c9050293` |
| `.planning/milestones/numbered-findings/notes/reviews/phase-1-r1/diff.patch` | `ccf3527b6fb960fefc08f361e3a715b15ac1e76e6755126a3e364c5a8b43625f` |

You may read anything else in the repository that helps you answer.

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
