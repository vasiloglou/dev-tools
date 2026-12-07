# Review brief: a phase spec

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Check the independently graded corpus before tuning. Does each case's expected finding, clear result, or unresolved outcome follow from public Python semantics and the declared pilot scope? Identify impossible or vacuous controls. Also check the original and repaired Phase 1 examples as positive and negative history.

## The change under review

The files below, as they stand at `ccfb31defb19`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/python-safety-contracts/notes/phase-2-spec.md` | `8141cc547ea16505ac2a7ec1db9dc2d2909937cd271ca1e14e97b1c8471fe47c` |
| `.planning/milestones/python-safety-contracts/notes/phase-2-corpus/tuning.json` | `491a3041173b5dbc15ef898344411291b03dcffe9250025e2514257899e44d81` |
| `.planning/milestones/python-safety-contracts/notes/phase-2-corpus/held-back.json` | `4b4ba392cb95b93b46751b1a800463bae8a64fbdef20a4f2df1b7ec8eaa67fe2` |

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
