# Review brief: the milestone plan

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Can the phase be implemented and verified under the supplied project rules? Identify consequential defects, if any, in the CLI contract, isolation, compatibility or selected gates. Give concise reproductions.

## The change under review

The files below, as they stand at `fa7dc5308443` with uncommitted changes.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.devtools/project.md` | `da2d83f4d862035c3bd69f6a40b85c7e6731b17c00fb0818d542ffc9bc0312f9` |
| `.planning/milestones/agy-review/notes/agy-review-plan.md` | `d7877368387bb247c574782874a022f0f7543b47dba713054c2dc7b614667237` |
| `.planning/milestones/agy-review/notes/phase-1-spec.md` | `08145e79d5788da02fb822292049e25390e24620cae2b0c9298132910723d32b` |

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
