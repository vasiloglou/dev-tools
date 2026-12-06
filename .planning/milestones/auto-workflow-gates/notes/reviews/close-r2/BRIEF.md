# Review brief: the milestone close

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Final close review: the previous close found the shipped behavior met its contract and requested fixing review evidence. Verify the supplied normalized finding tables against the helper format and evidence, local commit mapping, 3-of-3 coder attribution, and clean full suite result. The active close-r2 is by definition running during review and its own findings ledger is filled after delivery. All existing ledgers are now parsable, and this packet deliberately binds the changed ledgers and sweep. Do the measured gates and disclosed residuals permit local close? Final read-only verdict.

## The change under review

The files below, as they stand at `ea9b21a0658c`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/auto-workflow-gates/notes/reviews/plan-r1/FINDINGS.md` | `6ca4cde0951a54ff620fb30b9768478d3e5940d27643e61b855909296414a3b5` |
| `.planning/milestones/auto-workflow-gates/notes/reviews/plan-r2/FINDINGS.md` | `daee06c85dc3cc827da587e52b9e6c063a4d62a1b044526ecee44742f4423f9b` |
| `.planning/milestones/auto-workflow-gates/notes/reviews/phase-1-r1/FINDINGS.md` | `091b67d042b3a2189c233fbbb7fabe70b17d504d0176c036e17ab6765ad765f5` |
| `.planning/milestones/auto-workflow-gates/notes/reviews/phase-1-r2/FINDINGS.md` | `9e201fe6ec8e7857aaffddb5a1fab4ed86c6164b85b89383ee069f0d2a6145d1` |
| `.planning/milestones/auto-workflow-gates/notes/reviews/phase-1-r3/FINDINGS.md` | `71974d36fdcc25847d1519078bcf4dafc17ae4037b577ab4934a98b9c7738624` |
| `.planning/milestones/auto-workflow-gates/notes/reviews/close-r1/FINDINGS.md` | `8815dbac4a8f9afdc88328c01c5669b7de56017ce4560ba5ffeb6597db31c3e4` |
| `.planning/milestones/auto-workflow-gates/notes/attribution.md` | `804cf90ef2249144366a5f5d0921d57849f70102eede0ea11dbb97e293077fb6` |
| `.planning/milestones/auto-workflow-gates/notes/close-sweep.md` | `da645afef14270a482bd426f71cb4398e8794843920fc53d423d18c566d72916` |
| `.planning/milestones/auto-workflow-gates/notes/close-gates.md` | `9bd88c4b4ebd9ad51bfe9c42f05a6c996df1ce93d27d3f9a243643f49c6d4d0a` |
| `.planning/milestones/auto-workflow-gates/002-phase-1.md` | `75d715c42a2f44c4b0833bcbabc88cd33f5e53e6568c10ea6470dbd0d86ec407` |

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
