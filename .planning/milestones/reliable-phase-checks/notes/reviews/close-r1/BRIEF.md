# Review brief: the milestone close

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Do the local milestone records, recorded gate exits and question dispositions substantiate closure, and which concrete claims remain unsupported?

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. Each of the five phase criteria groups has a completed record and the repaired integrated checkout has a complete local suite exit.
- C2. The initial full-suite failures and the historical no-receipt recovery residual are represented accurately.

## The change under review

The files below, as they stand at `d3f4fe6277d3` with uncommitted changes.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/reliable-phase-checks/notes/reliable-phase-checks-plan.md` | `ef19d83baefbe1ff72572a322f6b3037d6e2c7cddf31f087a14f03b603c6cf23` |
| `.planning/milestones/reliable-phase-checks/001-plan.md` | `00d12218c437b1eb7fdb3502cab9e9d9782694c64741cce9a24c67a4a60056d9` |
| `.planning/milestones/reliable-phase-checks/002-phase-1.md` | `a856341f1201b189e2ea0c52b31c706591abd9028ae31244dfc6c615e675a7c4` |
| `.planning/milestones/reliable-phase-checks/003-phase-2.md` | `f7e764a02935600fb459273a0d42f326c3f0e32884e4889b023848e57843e73a` |
| `.planning/milestones/reliable-phase-checks/004-phase-3.md` | `593b4b03faae4dd3b554c37c0674f1b33a8b490a601f4dc7b1e55eef8d50d17e` |
| `.planning/milestones/reliable-phase-checks/005-phase-4.md` | `e5a9a0429cb2ae897b00aef1492188854d72f018cd39cb7800c0e34245644e71` |
| `.planning/milestones/reliable-phase-checks/006-phase-5.md` | `78916113b0a90eb353b2efbf87e0789d2e16ab64970b40813c503eb9db4e537d` |
| `.planning/milestones/reliable-phase-checks/007-close-repair.md` | `510e2d4f9ad12c21d1361a88658530c1228bb06957b9bebfbd98311183dfa390` |
| `.planning/milestones/reliable-phase-checks/notes/close-tests.txt` | `0a062db21d8cb97f45ba1b57a3e0fb4b40ccac543ba9200275be9b483b57ebf3` |
| `.planning/milestones/reliable-phase-checks/notes/close-repair-tests.txt` | `3c2f7e3a33c097d769831bbe14fcabb4e783ca7da1880eb07475510c6c47d2d4` |
| `.planning/milestones/reliable-phase-checks/notes/close-verification.json` | `71ef0ebca0a610bc31eaa8f1daacbbc925fd0d8e274be13b20236a830a94400d` |
| `.planning/milestones/reliable-phase-checks/notes/close-sweep.md` | `7eda2815367e7f2372dc7f8b4173c08b5efe15623f04a9e999cbbf0cd03763fc` |
| `.planning/milestones/reliable-phase-checks/notes/reviews/plan-r1/FINDINGS.md` | `83a1ad58d87a438afd2190bd5384037b957ba0329f10375ade9467778c08881f` |
| `skills/components/scripts/components_index.py` | `83ee827dda1c6fa861ddbd2a433b2505c21b77f9856c304b35756cf661764413` |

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
