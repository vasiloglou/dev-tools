# Review brief: the milestone close

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Independently assess local milestone closure against the approved plan and recorded evidence. Check A1–A4, D1–D6, scope and residuals. The evidence digest register and excerpts are from the original committed records, checked by the coordinator. The host, synthetic fixtures, real local-only qualification and independent Gemini reviewer are distinct. This is an offline product acceptance review. Live client firing, real enrollment, cloud billing and publication are out of scope. Use only this packet, no tools or external actions. Report numbered findings with precise expected versus observed impact, limitations and a terminal verdict.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. All mandatory phases have measured implementation, local commits and reviewed evidence within the stated limits.
- C2. The installed journey and qualified offline route meet the acceptance criteria without permitting automatic unverified launches.
- C3. The sweep accounts for the inherited questions and limitations.

## The change under review

The files below, as they stand at `9206455eeb95`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/milestone-permissions/notes/milestone-permissions-plan.md` | `e8e910ee0b36137e3ddc96b8ee866629fec6a1173a8f22ffce4c2efac5fd4513` |
| `.planning/milestones/milestone-permissions/notes/close-question-sweep.md` | `8db140da6d3acf68ebbe018177a8a6bb6fdc5ea9c241e6c7ad310fe5c02bce13` |
| `.planning/milestones/milestone-permissions/notes/close-evidence.md` | `2cdf0c66d536901d3954139cf077eaf582024a7861f237cef5973f74a2d14d0c` |
| `.planning/milestones/milestone-permissions/notes/phase-4-local-result.md` | `e2e6ea15be581283758c186861efa62f70d99441c9037cc5c4f1375141b69b56` |
| `.planning/milestones/milestone-permissions/notes/phase-4-launch-ceiling.md` | `571277a753d9d906f5828f2c28c7d569a59061bfa4a1ee2c1c4fe0ff6d4f1406` |
| `tests/test_milestone_permissions_journey.py` | `43628ab3cf7e88e1e96ff7dc5d4fe6e3e359b711391b23ef58bf00aa54d6c339` |
| `skills/milestone/process-phase/scripts/milestone_intake.py` | `e29d0210b262bfe1bb5413e2fe763f1c553b4c582f473c5225bbcfc0392f073c` |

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
