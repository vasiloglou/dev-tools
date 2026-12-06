# Review brief: the milestone close

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Verify close-r1 repairs at d1eb89c, especially byte-for-byte witness regeneration, execution environment and the action-required exit contract. Name any remaining blocking acceptance issue. The full local suite is being rerun and will be separately gated by its exit.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. A fresh deterministic project recreates close-witness.json and the project interpreter handles scenario dependencies. Required choices and invalid inputs are distinguishable.

## The change under review

The files below, as they stand at `d1eb89c91f7a`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/reachability-upgrade/notes/close-sweep.md` | `a5a2fe9c557f12241a8ab37705b23d0bc352ea252da674943366056f78c20d4e` |
| `.planning/milestones/reachability-upgrade/notes/reviews/close-r1/FINDINGS.md` | `380ae6b9b32ab70f395c9116623a7219dbccbfc073f40775436a1b85be39be6b` |
| `.planning/milestones/reachability-upgrade/notes/close-witness.json` | `b401ab89734731e63711f3c98cadd1de58b7bbfcc1ce33e5ced004903da0c46a` |
| `.planning/milestones/reachability-upgrade/notes/replay-witness.py` | `430ee97b6b31d35824ffbc76e75850727dd8aea16ff26d2d27adedcb7e79ea16` |
| `.planning/milestones/reachability-upgrade/005-phase-gates.md` | `0c9a4c1fecf4ac867d0912e963483eb039536e699fb843438564cf41da859f6a` |
| `skills/commit-checks/scripts/reach_adopt.py` | `ffd034718efd41ebab0639c135135189da2e6311b6994a2fff07879b3d7dd611` |
| `skills/commit-checks/scripts/reach_upgrade.py` | `7bcdb4bce0bcc6dff6118e5704a6f6b00f34e0a76318e052849721406667efb0` |
| `tests/test_reach_upgrade.py` | `16d202ecc850d3d344c4263f0b188238903807c6951668873c68e35f0166afe7` |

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
