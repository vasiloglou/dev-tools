# Review brief: the milestone close

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Independently review gnd-application-adoption close against the approved plan, in particular Challenge each exit criterion, planned case and open question. Check the phase records and SHA-256 coverage, review outcomes, trial and close gate results, unanswered questions and claimed boundaries. Distinguish a limit of your verification from a missing acceptance gate. Source and runtime review were prior gates. This is the milestone close review of evidence and scope. The owner selected auto=true and Gemini through close. Inspect the scoped artifacts read-only. Do not edit or run tests. Seek counterexamples and distinguish genuine defects from preferences. Give concrete reproductions and line references for material findings, each starting F1. or F2. etc. If none say No findings. End with a single verdict APPROVE or REQUEST CHANGES.

## The change under review

The files below, as they stand at `57b62698f23b`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/gnd-application-adoption/notes/gnd-application-adoption-plan.md` | `e1c9253947aabd1cd0a7a2fbc74cb701cedb7d6c037580876d36594e0fa85cc7` |
| `.planning/milestones/gnd-application-adoption/001-plan.md` | `6e7d33155e03aba681d786c5474f4d0f5044dfb355ab48bdb3a1e0a3a16a13ed` |
| `.planning/milestones/gnd-application-adoption/002-phase-1.md` | `e0decdf874b42b4c97e2170cfe0b5efb6575e7712650334f0d9498fef921ea98` |
| `.planning/milestones/gnd-application-adoption/003-phase-2.md` | `f10e2d5d08ab89ea8197ac3c325f80218b34d9cc1a008aa8ac9475524735b8b0` |
| `.planning/milestones/gnd-application-adoption/notes/close/verification.md` | `87d179e0689e21a45a0211383c2c5df77ab736c243192a73ce4c0b15e3c3262b` |
| `skills/gnd-existing-applications/SKILL.md` | `c878f77c92c28c14b1f2af0e5c72a036d860f5138b2f147b868d0cac2b6f6e47` |
| `.planning/milestones/gnd-application-adoption/notes/phase-2/trials.md` | `beff5d4fc51ae6776e3eb9b944ac4ec5370a4be15cbcf8447daada18e154af17` |
| `.planning/milestones/gnd-application-adoption/notes/phase-2-spec.md` | `d40d689d7829ed8a9c4c0c5d2db771be051c96582c1a4100e4269d86e99e62b7` |
| `.planning/milestones/gnd-application-adoption/notes/auto-intake.md` | `dd6bc38c6e314400f5e8fd61c3633ca38df3858d0e9ac9b6be5524e06f6d409a` |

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
