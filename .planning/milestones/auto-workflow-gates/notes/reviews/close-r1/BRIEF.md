# Review brief: the milestone close

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Independent milestone close review. Does the installed text and evidence meet the selected workflow-only auto contract within the recorded limits? Phase review is complete. The full clean local suite is actively running on identical product bytes and its observed exit is a separate required final close condition; judge the product and reviewed evidence now, do not claim that pending exit. Verify recoverable issues and distinguish blockers from accepted mixed-mode and cross-session residuals. Return a final review verdict.

## The change under review

The files below, as they stand at `e81482ed8570`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/auto-workflow-gates/001-plan.md` | `61b0dd71e53d93772094e7a00824dff9aafd270f2782115056533fd992196940` |
| `.planning/milestones/auto-workflow-gates/002-phase-1.md` | `75d715c42a2f44c4b0833bcbabc88cd33f5e53e6568c10ea6470dbd0d86ec407` |
| `.planning/milestones/auto-workflow-gates/notes/close-sweep.md` | `8969c1dc13d675ebedb8621106fd1cc3b63d3b343a5def1b88403bd5cb709939` |
| `plugins/dvt-milestone/skills/process-phase/SKILL.md` | `ce81f2c7da4e538e0563c6678162962a1d5810ede157f6a674a34bfaaf865197` |
| `plugins/dvt-milestone/skills/process-milestone/SKILL.md` | `76c31d8f19963e14057d7f0c7ebc422cd187be301c33bfb53fba8b15a981842e` |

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
