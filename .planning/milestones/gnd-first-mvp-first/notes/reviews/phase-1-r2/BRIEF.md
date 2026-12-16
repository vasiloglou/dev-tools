# Review brief: a phase spec

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

This is the authorized replacement phase 1 implementation DIFF REVIEW via explicit-file transport, not a spec review. Try to refute the claims against the complete authored product diff b1bc7e9a to a6a26792, approved spec and C1. Confirm receipt by quoting the exact coverage marker at the end of results.md in your answer, or say INCOMPLETE if unavailable. Examine selected and historical projects, evidence changes, runtime behavior, omission and constraint semantics, empty inventories, permission boundaries and both workflows. Look for code fitted to its examples. Give a legal input outside the fixtures for any such finding. For each concrete finding name a unique F-number, severity, changed path and line, reproduction and impact. List supported claims, review limits and one verdict. Do not attribute execution to yourself. The prior round saw no product code.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. GND judges prerequisite support and complete inventory. Export is refused, the necessary reader accepted, and selected work requires a determinate verdict.
- C2. Both workflows retain approved input bindings, reject changed evidence on entry and preserve separate proof and execution authority.
- C3. Unselected and historical projects preserve compatibility, and both packages deliver the same verified behavior with executable controls.

## The change under review

The files below, as they stand at `a6a267922092`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/gnd-first-mvp-first/notes/phase-1/authored.patch` | `215354ba8085db1a9183ebce99a2a27a448a3ba10047330b95612fb31149587b` |
| `.planning/milestones/gnd-first-mvp-first/notes/phase-1-spec.md` | `3a822586e3dbeef028c360c327ef89be19f8f48f50573751540e07cdb172aabb` |
| `.planning/milestones/gnd-first-mvp-first/notes/phase-1/verification.md` | `b9580f3be8aaa5d7a5e96abeedc3deb520391a883e3060a1839d9db36fa695f1` |
| `.planning/milestones/gnd-first-mvp-first/notes/phase-1/generated.sha256` | `8e519fbc2a6fb6a23c1a556800d18155af16f9934416b6d5e2b588c2e06a726d` |
| `.planning/milestones/gnd-first-mvp-first/notes/phase-1/project-evidence.patch` | `5b2aab77a4312fddc65b912f3a71f80dee9a3696100d29b39ca9ec3a3de5ee1a` |
| `.planning/milestones/gnd-first-mvp-first/notes/phase-1/results.md` | `aeeea9af686560a7e90bb62a991175d4aca69e19194031bedf9cf1dac81c0e41` |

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
