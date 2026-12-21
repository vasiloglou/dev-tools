# Review brief: the milestone close

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Final independent check of the corrected packet. The owner explicitly accepted four named limits for local close on 2026-12-21 including G3 partial-commit hold and the missing unmodified G2 positive governed merge. Inspect evidence/close/probes under this milestone in the repository, including README.md with the owner ruling, scripts, trace and original failures. The installed close helper permits only the five canonical files and previous ledger as --file. F1 and F2 were repaired in 3ed8d402 and the corrected sweep binds four residuals with owners and targets. F3 to F5 were reproduced and explicitly scoped. The only changes since the measured checks are local milestone records and evidence. Independently evaluate milestone close for #248 against the approved plan and measured evidence. Check G1-G3 and compatibility, the four Phase 2 hardening dispositions, and the limits of the synthetic host and baseline merge control. Assess concrete outstanding impacts on the selected exit criteria. Inspect the retained artifacts and source as needed. This is one read-only close review. Do not run project code, tests, SSH, agents or writes. Keep concise. Give any finding its own line F1., F2., etc. State the affected criterion and a reproducer or verification path. If no findings, say No findings. End VERDICT: APPROVE or VERDICT: CHANGES_REQUESTED.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. The selected gate results, example revisions, event order and recovery observations support the local controlled-host scope.
- C2. The question sweep distinguishes known limitations and inherited failures from supported behavior.

## The change under review

The files below, as they stand at `b62980604fc9`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/parallel-roadmap-phases/notes/parallel-roadmap-phases-plan.md` | `bde1c3bd43e3687da647b87128bdf0b5a1491a0879a1561a1746aaa67c617862` |
| `.planning/milestones/parallel-roadmap-phases/001-plan.md` | `7b664b68825e9d1134bad5784b5154ba0c438c39d4103d3aef0c884f5356ba32` |
| `.planning/milestones/parallel-roadmap-phases/002-phase-1.md` | `d00e508a372ecf38c7ed8b6a812389ae9ffe706fb8e3025e2edce9018528bf04` |
| `.planning/milestones/parallel-roadmap-phases/003-phase-2.md` | `a5ac37bdb074c1de484dc7b3d5101b0c89e3c2989ee03679aaf4aabfe1bd65cc` |
| `.planning/milestones/parallel-roadmap-phases/evidence/close/verification.json` | `c8055c815303006fd61ee01d27446f1b2e63a2aa1a227cd1d03df36deffc10e9` |
| `.planning/milestones/parallel-roadmap-phases/notes/reviews/close-r1/FINDINGS.md` | `6ac76b31f49580ea5db271d8c461f3225d3d4dca5fe201fa75ffb0d43c49ad53` |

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
