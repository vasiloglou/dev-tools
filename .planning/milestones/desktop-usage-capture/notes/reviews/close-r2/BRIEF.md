# Review brief: the milestone close

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Independently review the integrated milestone close for #172 after repairs. Evaluate obligations, all three phases and case coverage, entry, hand-off, privacy and count limits, question sweep, parity, slow failures and reruns. Does the evidence support delegated local close with an explicitly nonzero original matrix on a29cffd0, each of those 47 IDs rerun on 5953f6ce, both declared gates exited 0, Linux still pending? Source diff excludes generated copies. No claim of native Desktop delivery or merge readiness. Cite concrete defects and show what you checked and could not check. Begin each finding on its own line with F1: then F2: etc once per ID. End with exactly one VERDICT: APPROVE or VERDICT: CHANGES_REQUESTED.

## The change under review

The files below, as they stand at `1f2f0d3b0834`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/desktop-usage-capture/notes/desktop-usage-capture-plan.md` | `941546569572ac8ee6031695579b45843a94e78b5b58f8dc3411c0267fcfb932` |
| `.planning/milestones/desktop-usage-capture/evidence/close/verification.json` | `a72943dac9e8fa608ce1a04072eb66b2c15c787a5fc1e8b1757d21ec33ef4bb8` |
| `.planning/milestones/desktop-usage-capture/evidence/close/matrix.json` | `2a02c5d5c213d18be911ff00c202bfcb6d6bf91a2497345d25d146b8a10b6180` |
| `.planning/milestones/desktop-usage-capture/notes/close-source.diff` | `2458b10e1eceaa9fcb4fff0920b4b234e8e24b22e81b279997e2f7f57d609bcd` |
| `.planning/milestones/desktop-usage-capture/001-plan.md` | `a61d302eb03f4245ac5076a0290079e05781f088b3dffa1580975299e256efd0` |
| `.planning/milestones/desktop-usage-capture/002-phase-1.md` | `3425182679d77c2417555bcdc3f6e0b8ac98bfa49338009d7110dd9e90ad52e2` |
| `.planning/milestones/desktop-usage-capture/003-phase-2.md` | `9cc43f2f46331fedb766e1996ad7cc2642258a0e9f75d01b3c096b9fae9653d9` |
| `.planning/milestones/desktop-usage-capture/004-phase-3.md` | `7634c7307cbcabfdf81564530f8c724969facd9d9e0f06dbe350c1343e8f2036` |
| `.planning/milestones/desktop-usage-capture/005-repair.md` | `f1df69d7a9764aa0ba856a30eb2836f8cd105364f1317b9db46da3559447e2ea` |
| `.planning/milestones/desktop-usage-capture/006-index-repair.md` | `ac4b29770a5a832df4a8f0972a4686643a8485e88af48705cf5fd80a570b1115` |
| `.planning/milestones/desktop-usage-capture/notes/reviews/route-check-r1/review.md` | `5f315ada40ff183edf420359cea50e9e956e1d97203adc05e62ec60ea7829157` |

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
