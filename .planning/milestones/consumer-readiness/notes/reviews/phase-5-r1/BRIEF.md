# Review brief: a phase spec

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Independently review the complete authored implementation diff in the attached patch against the approved specification. Static review only. Try to refute the claims. Seek code fitted to examples, show legal missing inputs and a minimal reproducible case per finding, separate potential gaps from defects. Exclude generated copies, component pages and reach evidence. Confirm visibility by naming the last changed test file. Provide a verdict.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. Review T1–T7 using isolated synthetic events only. T8 and native activation are explicitly pending due to disabled clients, no live claim. Check approval scope and safe repeat, unrelated custom handlers, inherited definitions and session, separate local consent, quiet refusals, drift and upgrade coverage, delivery and timing methodology. Prioritize concrete regressions and concise repros.

## The change under review

The files below, as they stand at `c5e964a72913`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/consumer-readiness/notes/phase-5-spec.md` | `34cdb6090b3ff2ae30fc96c8ac70ea3d99e164a65434e747cb0822b55a6e611d` |
| `.planning/milestones/consumer-readiness/notes/phase-5-r1-source.patch` | `c1d73435e07eee8f20ae049f4897f1ec1a41d888dd45afb87f49565a3af06b77` |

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
