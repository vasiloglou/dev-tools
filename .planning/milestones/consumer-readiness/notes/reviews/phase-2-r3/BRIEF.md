# Review brief: a phase spec

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Review the complete Phase 2 implementation diff from 49d7b0c8 to e4bb9dd0 against the approved specification and independently review the sanitized issue attachment against public.json. This file-based packet carries the actual phase diff as phase-2-source.patch (all authored changes in skills, devtools, docs and tests excluding generated copies and planning metadata), including added code and tests. Try to refute G2. Seek legal inputs outside the examples, implementation fitted to fixtures, false claims, privacy leaks, authority gaps and replay errors. Give minimal reproducible cases, cite paths and lines and distinguish untested possibilities. Static review only. Confirm visibility by identifying the last changed test file. Give one terminal verdict.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. The explicit roster reconciles, public output uses finite choices, supplemental observations stay scoped even if the pinned doctor refuses, recovery never claims full history, and no consumer scripts or private client state are used.

## The change under review

The files below, as they stand at `e4bb9dd012bf` with uncommitted changes.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/consumer-readiness/notes/phase-2-spec.md` | `dd10d6963ac604a84861e57b5a914aaa5489b2fc13ddecc40277640deae34759` |
| `.planning/milestones/consumer-readiness/evidence/phase-2/issue-attachment.md` | `deff535d2887bac74a52a3f15f2fcc15850fe9abed212a2cb4fdfa06092b1214` |
| `.planning/milestones/consumer-readiness/evidence/phase-2/public.json` | `dd275d35870a6ab5314a02249ee01291bc6985914a53133f936be8f3ad989984` |
| `.planning/milestones/consumer-readiness/notes/phase-2-source.patch` | `d3e7398c2882cae94f96139247c38b5ed541d69d948e428f75d6be0556810849` |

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
