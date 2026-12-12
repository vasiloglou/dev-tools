# Review brief: the milestone close

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Independent close review. Were the one-phase obligations discharged? Check the supplemental panel, parser and history excerpts for gaps reported by phase review. Report consequential unresolved findings and concrete reproductions only. The release status of 1 means a tag is pending by design. Max 300 words.

## The change under review

The files below, as they stand at `cefa01cf7c43`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/agy-review/notes/agy-review-plan.md` | `600071c7a772c94970b92c5f4d1cff187d8ee2dd71ac3b876683898a1bf53d5c` |
| `.planning/milestones/agy-review/001-plan.md` | `a49c2a4cefc8e3629f6e84d4d79fad7dce79e51d1a089771595d2f4966f0904c` |
| `.planning/milestones/agy-review/002-phase-1.md` | `81e8089eab214b4329337bc41187b0a226ffa0748fff9dc3f011f9b093f3e071` |
| `.planning/milestones/agy-review/notes/phase-1/close-excerpts.md` | `0a0c93c689dce782a89c356bffb402506abf6209620ecc98e67c6c1365028af3` |
| `.planning/milestones/agy-review/notes/phase-1/stream-amendment.md` | `2133abd8feb756b10768876584533eb9a6e338659525562e2d186b8b42dd801b` |
| `.planning/milestones/agy-review/notes/phase-1-spec.md` | `f2e266bfa4eb32d07cc14ec8b124ffe4f820c4fce3fd124a06e97d271955e224` |
| `.devtools/review_tool.settings.json` | `e966594dcac7c0c25489eb185ee16db4b001078eaa40e4e4abb4a0ab8602ce7a` |
| `skills/review-panel/SKILL.md` | `633dd17779eb92084b1ce379e5e6146100b7152827c68a4fb3c58688be8395c1` |
| `.planning/milestones/agy-review/notes/reviews/phase-1-r1/review.md` | `0007c1b3d08690807d9a45203e890d19ca701dcf2f5c63900d88ed3df1ff0488` |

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
