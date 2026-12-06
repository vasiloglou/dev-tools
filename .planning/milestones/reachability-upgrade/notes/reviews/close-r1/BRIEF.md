# Review brief: the milestone close

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Assess closure against the owner-approved plan at 4a75cf1. Verify material acceptance gaps, distinguish residuals and check the end-to-end witness. The full-suite command is separately running; the driver will record its exit before close.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. The shipped workflow detects missing checks, retains explicit project choice, refreshes the index and runs a real revision-bound trial while preserving advisory dead-code semantics.

## The change under review

The files below, as they stand at `4a75cf18b983`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/reachability-upgrade/notes/reachability-upgrade-plan.md` | `bd7c9785a44aab7bce018cde9caf9aac7bb7579bfb7260a8ad4f6b29fb1c13dc` |
| `.planning/milestones/reachability-upgrade/001-plan.md` | `4084b8a294897281cc4602ee17808498361eb6315c6b8d4cccd3a58af432e861` |
| `.planning/milestones/reachability-upgrade/002-phase-1.md` | `1746be210dee961a5838197159bbe7eee0e49f8022f4ea68379e3d9b81c7c1b6` |
| `.planning/milestones/reachability-upgrade/003-phase-2.md` | `e26889506a2d4ff2a488f358ae5a2568edcfb73374b32fd8df7182f68a00f7d0` |
| `.planning/milestones/reachability-upgrade/004-phase-3.md` | `9c9603b473f74cd45d9dcd18d897cc9a71d8288141171a8ecb616e5fdee79cc4` |
| `.planning/milestones/reachability-upgrade/notes/close-sweep.md` | `203475ae142b964d4f42c25d3b9ca8f915a5f6389d4031a415eef87538c06bfe` |
| `.planning/milestones/reachability-upgrade/notes/upgrade-witness.json` | `fdb7c2bb428eabd297e60153bd00c811105e47f50d64daabc99716408bd32714` |
| `skills/commit-checks/scripts/reach_upgrade.py` | `edb248343e9c6ef4aa32c439d77426030f011d3224b81280b8fa8f4186ecaef7` |
| `skills/commit-checks/scripts/reach_adopt.py` | `c86146f4642738ee30fb977720fbeb77adcc0ffab33ac2e9d379712794edf0d6` |
| `tests/test_reach_upgrade.py` | `1803bc652acca920886b7376fbb373f08c761f0e2ac9c12a98de3284732dc3f0` |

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
