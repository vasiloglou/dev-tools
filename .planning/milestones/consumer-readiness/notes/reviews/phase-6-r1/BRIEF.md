# Review brief: a phase spec

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Independently review the authored implementation diff against the approved phase spec. Static review only. Try to refute its claims with minimal legal reproducible cases. Separate confirmed defects from uncertainties. Exclude generated copies, component metadata and reach evidence. Confirm visibility by naming the last changed test file. Give a verdict.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. Offline comparison binds matched evidence, distinguishes failure and missing data, reports per-metric denominators and cannot auto-launch a trial or adopt a result. Inspect both workflows, local consent, scope, retry and private-data boundaries. Authenticity of supervisor observations and live trials are outside the claim.

## The change under review

The files below, as they stand at `97719e2f9b78`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/consumer-readiness/notes/phase-6-spec.md` | `648e8ea5909367df5854983ccc75db1e6a1f4bcd3b58b9c21e847fcd21b5ffbb` |
| `.planning/milestones/consumer-readiness/notes/phase-6-r1-source.patch` | `ee19dd18b51eee7a78ea51d7fabbe08bbb9c6ea564782cca6294358a49ad6b38` |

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
