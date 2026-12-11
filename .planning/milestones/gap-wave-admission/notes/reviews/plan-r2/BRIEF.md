# Review brief: the milestone plan

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Can the proposed change admit the reported gap wave, preserve replay and reject unrelated changes with the specified evidence? Identify concrete blocking findings.

## The change under review

The files below, as they stand at `303aa999eaf7`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/gap-wave-admission/notes/gap-wave-admission-plan.md` | `9a65b5e416c72e486ab5fb9b01bdf231d928a4ebf72c959d1690d35ee1353b42` |
| `.planning/milestones/gap-wave-admission/notes/phase-1-spec.md` | `f747f4501c56755c8055a2706d75cca4ae74b35393b82157c191433ff15636a6` |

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
