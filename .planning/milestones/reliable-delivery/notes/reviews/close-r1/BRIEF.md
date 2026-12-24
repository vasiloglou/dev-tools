# Review brief: the milestone close

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Can this milestone close? First, repairs.patch holds the four repairs made after each phase's review. No reviewer has read them. Is any repair wrong, incomplete or untested? Give a reproducer. Second, does each of the four phase obligations and each exit requirement in the plan have evidence in the records and verification.json, with nothing claimed beyond it? Third, does the sweep answer every plan question and every open question in the records, each with an owner, and does each study have its issue, evidence or explicit gap, owner, disposition and next authorization condition? Name any required evidence that is missing, any contradiction between records, and any overclaim.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. No study started and no live seat or client was qualified.
- C2. The failing tests listed also fail on unchanged main.

## The change under review

The files below, as they stand at `4856e6d75ed2`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/reliable-delivery/evidence/close/repairs.patch` | `ad67e2232d90e199fb4f0503d72ae445bdb45c4fbc577881ef52e705011e2914` |
| `.planning/milestones/reliable-delivery/evidence/close/verification.json` | `b5173ec0f481564430710f7df29b758b339d76d4b25822be7b1eac82960dbc78` |
| `.planning/milestones/reliable-delivery/notes/reliable-delivery-plan.md` | `710c892bf22f550965336520837eb0289d60bc562e706227aed44569cc4e4448` |
| `.planning/milestones/reliable-delivery/001-plan.md` | `937b7e2b6f7f845fa8edac2afb4ebc5dd1159b87761ef75aebfbe83be9e59721` |
| `.planning/milestones/reliable-delivery/002-phase-1.md` | `5fb1cae871f8a69cf2fd71ef213768c90cbd3e096368ea400062ca23bad90b96` |
| `.planning/milestones/reliable-delivery/003-phase-2.md` | `d1f372313f86ef1f782864a046eefe467ea353c4be28c8ddd91122ce683364f5` |
| `.planning/milestones/reliable-delivery/004-phase-3.md` | `1242825f45333216ddf8b638b11ca1b807d0c0f8fd4a174b2697139e4c5c5fa4` |
| `.planning/milestones/reliable-delivery/005-phase-4.md` | `38f75162cb237a8826329477cfb62383ca3005b1a1f586d91369e75571494933` |
| `.planning/milestones/reliable-delivery/notes/study-decisions.md` | `e6d1a3419f7ae6bab6eab031620cf81bfff656d0fccd126b2a67a7eb398a3986` |
| `devtools/build_plugins.py` | `7ad1ed35fe2dad8b7406bda1dba1923949b3ba436ddbbab939940e2a3cd89f0f` |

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
