# Review brief: the milestone close

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Check whether the amended milestone meets its exit predicates under the negative disposition, all records, observations and question sweep. Identify material blockers with evidence or APPROVE when warranted. No claim to issue closure, integration or release. Include inspection limits. Be concise.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. All twelve correct, median paired token savings 1.34% below 15%, reject and retire. Local close only.

## The change under review

The files below, as they stand at `a3ec75bca8bb`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/agent-context-selection/001-plan.md` | `4e19b53adfc4c6cc787ff384f72ae0e71323b916a957c35fe2f48efb790376f2` |
| `.planning/milestones/agent-context-selection/002-phase-1.md` | `de9557e6b4e2ee21d74472c6a06e9bcc9c37789d3e43d5cdc6e7e68c8cb4dcbb` |
| `.planning/milestones/agent-context-selection/003-phase-2.md` | `15011618a9106bae8e479c6ea855e6d0f8bce05d93237683d173311fd5a6131e` |
| `.planning/milestones/agent-context-selection/004-plan.md` | `280893388a2603157a23c67a2e2f20a8c2291983cd60fb6919417024b0a00c15` |
| `.planning/milestones/agent-context-selection/005-phase-3.md` | `5871169ee019111ca5a3a837b30a01db9b9d349a9c02424bbad8ed6e529b2c07` |
| `.planning/milestones/agent-context-selection/notes/agent-context-selection-plan.md` | `7377e1ab3a6ee347915c73d85979549f1b378edc5914571532226e40acb8ce4b` |
| `.planning/milestones/agent-context-selection/notes/close-sweep.md` | `1b02b316d6d3375b234c09943137712ac509e560396ad47ca69d74d140be5b89` |
| `.planning/milestones/agent-context-selection/notes/phase-3-spec.md` | `37a92e606d5cf8ba953d2aba8000f94fee4046ab27995022fe014f1156b74d0a` |
| `.planning/milestones/agent-context-selection/notes/phase-3/amendment.md` | `304fecda63febbc3018d067c900818e04215a10d80f9f23e5dfbb94935bb52c5` |
| `.planning/milestones/agent-context-selection/notes/trial/decision.md` | `d365b060eb75c8b93df735bb220c4ea414f77eac5d42fb118a5bdc470177bb6e` |
| `.planning/milestones/agent-context-selection/notes/trial/freeze.md` | `d125a6b8afb7e485cc49c27a0e82921f24023b4d012497e3fb63d5ede06a819c` |
| `.planning/milestones/agent-context-selection/notes/trial/results.json` | `4bbf9bb44d0624b8b990a785f75b6643dc092f4bbbc70ad9bbaf02e92a6769ba` |
| `.planning/milestones/agent-context-selection/notes/reviews/phase-3-r1/review.md` | `88a0d391a3aed8586f95c6070f7aafd6b4618ecd7a8d90ab084d9d9a5fbcecba` |
| `.planning/milestones/agent-context-selection/notes/reviews/phase-3-r2/review.md` | `b2c3ca288028f14857f4469dacc21aa5118cbf6c3d2b0a080ea5613df1495d4e` |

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
