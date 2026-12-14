# Review brief: a phase spec

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Independently review the complete authored implementation diff in the attached patch against the approved specification. Static review only. Try to refute the claims. Seek code fitted to examples, show legal missing inputs and a minimal reproducible case per finding, separate potential gaps from defects. Exclude generated copies, component pages and reach evidence. Confirm visibility by naming the last changed test file. Provide a verdict.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. Review the repair diff from 0c52a9fb including the current complete feature_choices.py and regression cases. Try to refute the dispositions in the first ledger, especially protected policy handling, acknowledgement scope and silent sync drift. Identify newly introduced defects independently of surviving ones.

## The change under review

The files below, as they stand at `ec53df1deefd`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/consumer-readiness/notes/phase-3-spec.md` | `53942c82bcd504470512f23b1b5abc4a5e97a5ea3c46abe373d31436aee9f902` |
| `.planning/milestones/consumer-readiness/notes/phase-3-r2-source.patch` | `f6c8b8f56d0c6719f69b2cade39b6fbee9fdd4f742b566467519940481c08238` |
| `.planning/milestones/consumer-readiness/notes/reviews/phase-3-r1/FINDINGS.md` | `0000700c42e20133444200614821cbddf50a4b98ad7ff1ae7d8ede65c302e48f` |
| `skills/commit-checks/scripts/feature_choices.py` | `d08e03c67db897ccb214747e7bd5436b1462cadb76b41e8cb545fcf9db7ba8fe` |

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
