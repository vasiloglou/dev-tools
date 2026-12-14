# Review brief: a phase spec

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Independently review the complete authored implementation diff in the attached patch against the approved specification. Static review only. Try to refute the claims. Seek code fitted to examples, show legal missing inputs and a minimal reproducible case per finding, separate potential gaps from defects. Exclude generated copies, component pages and reach evidence. Confirm visibility by naming the last changed test file. Provide a verdict.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. G3 holds. Optional decisions are dated and scoped, protected requirements survive contradictions and expired exemptions, release comparisons reveal omission, downgrade and per-client drift even on no-op sync. Writes are explicit, atomic and idempotent. A safe internal planning alias is distinguished from an escape.

## The change under review

The files below, as they stand at `0c52a9fb5a60`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/consumer-readiness/notes/phase-3-spec.md` | `53942c82bcd504470512f23b1b5abc4a5e97a5ea3c46abe373d31436aee9f902` |
| `.planning/milestones/consumer-readiness/notes/phase-3-r1-source.patch` | `611749d14c35660ecfec17431dec9e3a127ce0bd19033b7cc181fa6f0a9ad691` |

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
