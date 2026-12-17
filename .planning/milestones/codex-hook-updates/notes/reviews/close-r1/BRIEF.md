# Review brief: the milestone close

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Independently assess local procedural milestone closure against O1 to O5 with the explicit owner exception. Is there a remaining release-independent blocker or unanswered question? Evaluate scope-specific commit checks, limits of evidence, disposition of findings and the sweep. Be concise, at most 300 words. Read only these documents. Use F1, F2 as explicit finding IDs only for actionable defects. For none write No findings. End with VERDICT: APPROVE or CHANGES_REQUESTED.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. All scoped work is complete locally with per-client qualification and publication left to the owner. Implementation usage is unknown. Aggregate single-digest replay and the plan ledger parser are disclosed limitations, with successful scoped verification and manual reconciliation.

## The change under review

The files below, as they stand at `bff4de1b7042`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/codex-hook-updates/notes/codex-hook-updates-plan.md` | `b5b883cac1e6fe366457fd52cbe9059884ae6055c849cdacc530233277acf5e9` |
| `.planning/milestones/codex-hook-updates/001-plan.md` | `449e0103015b32f0c49427e6b0787e4c94084dcaa45126d0c563417fa86e145a` |
| `.planning/milestones/codex-hook-updates/002-phase-1.md` | `74886af0636f13436b6de12ac543ae3b4f6aa66d85bc5686831c5083c6d17c73` |
| `.planning/milestones/codex-hook-updates/notes/close-evidence.md` | `52c25fdcc9b40557dfb55f80227394db501cde6ea314ec804fb32bdb6f0bc2b5` |
| `.planning/milestones/codex-hook-updates/notes/auto-intake.md` | `93ec08fe13436543b649cb1211fa0d46b167d870766c11ef039fc67374ea2a17` |
| `.planning/milestones/codex-hook-updates/notes/reviews/phase-1-r1/FINDINGS.md` | `434f81c6c28ea2144f19841bdb6ec5468e73cebe97916d3a57a091589a896e07` |
| `.planning/milestones/codex-hook-updates/notes/reviews/phase-1-r2/review.md` | `9580dddb25ca6003c94a0e53fba336f15ffbee2c7fcd9c5a3560851908e49a4e` |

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
