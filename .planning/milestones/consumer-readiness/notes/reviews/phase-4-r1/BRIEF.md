# Review brief: a phase spec

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Independently review the complete authored implementation diff in the attached patch against the approved specification. Static review only. Try to refute the claims. Seek code fitted to examples, show legal missing inputs and a minimal reproducible case per finding, separate potential gaps from defects. Exclude generated copies, component pages and reach evidence. Confirm visibility by naming the last changed test file. Provide a verdict.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. Check fresh-turn capture, native milestone and roadmap integration, staged and per-commit judgment, public replay, protected policy, scoped decisions and PR delivery. Distinguish actual defects from the inherent inability of public consistency replay to authenticate private observations. No governance was enabled in this checkout.

## The change under review

The files below, as they stand at `916c1ae86eec`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/consumer-readiness/notes/phase-4-spec.md` | `3b1c3db3b450544f5406e6c2df201aa6b0c56a51e9887a830273be717ad05026` |
| `.planning/milestones/consumer-readiness/notes/phase-4-r1-source.patch` | `1c27f08113ea40c7ab01d2392e1ad6710f5556c42c9da6ada0c141941f1995a8` |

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
