# Review brief: the milestone close

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Review local milestone closure against A1–A6 and the question sweep, given the owner amendment to minimal focused CI on beast-3. Assess only the supplied evidence, not unprovided product code. Separate material gaps from accepted coverage limits. At most four numbered findings in under 500 words. Quote the final six words of the last attachment as receipt and end with a clear verdict.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. The four recorded phases establish the offline milestone journey. Live qualification, wider CI and publication remain outside this local close.

## The change under review

The files below, as they stand at `bad0ae28c872`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/parallel-milestones/notes/parallel-milestones-plan.md` | `90c7db935b365558ba15f147d73f696660a46c49bd14641bbb7234432bbd5973` |
| `.planning/milestones/parallel-milestones/001-plan.md` | `ac2bf8f7dec334fe38dcc0b0e9e04dc2db48c466d9e7112b727c9b135cd061a8` |
| `.planning/milestones/parallel-milestones/002-phase-1.md` | `126dbe98a3094519ad67493098c6a6104f424f83ef97e99da973667c10f09c0a` |
| `.planning/milestones/parallel-milestones/003-phase-2.md` | `972c329430c9fca3922bdfbac1891c5f3d1dc66a6282e837057844d29a59fa03` |
| `.planning/milestones/parallel-milestones/004-phase-3.md` | `4b868c97da6c95ab3c5be4fdc9cf62bc6a8c890bcb7238785984af07cae0ae37` |
| `.planning/milestones/parallel-milestones/005-phase-4.md` | `886fb6132f0de292c2c5a65a2680ad7d050c58ba54d78ac179aa00d65c729e1e` |
| `.planning/milestones/parallel-milestones/notes/auto-intake.md` | `4322394d425b9ec7bcb185c39c7c212b6371e61f8f2b81098d203fefb54180d3` |
| `.planning/milestones/parallel-milestones/evidence/phase-2/verification.md` | `93af4c17ce48e738e47e23a7e274a86633a107a1a1031d7ad097b010fe507340` |
| `.planning/milestones/parallel-milestones/evidence/phase-2/r1-verification.md` | `1d06530f84820cacf330356112b63719fcc34deca818a03fe721409166564252` |
| `.planning/milestones/parallel-milestones/evidence/phase-4/journey.txt` | `c3abe343e5194a3aafa2fe1db3ed35defecc268360f43ea2fcb07550413ca40b` |
| `.planning/milestones/parallel-milestones/evidence/close/verification.json` | `2dc0da25a33d7d3a6dcffd64b5267c3637f0871f3459089028218a1297bdeae7` |
| `.planning/milestones/parallel-milestones/evidence/close/journey.txt` | `37bc67a182e418fb2de4b9785a4a1588854e2c7a1b087e00c0e1ca495f67766b` |
| `.planning/milestones/parallel-milestones/notes/close-question-sweep.md` | `d612b070e080afa9f1a0e6c721a7ec7e7f55c827675129948661470b54ad5d12` |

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
