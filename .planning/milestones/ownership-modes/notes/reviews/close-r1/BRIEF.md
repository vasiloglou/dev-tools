# Review brief: the milestone close

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Can this single-phase milestone for #126 close locally on the supplied evidence? Check the plan against the gates, final admission source, last review repairs and carryovers. Use numbered rulings for the current gate state. The proposed plan header is historical. Focus on material blockers with concrete reproducers. Static review only. Give coverage and a verdict in under 350 words.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. Required, advisory and disabled ownership differ only where the owner authorized, with control errors still blocking.
- C2. The local milestone meets A-D. Live activation and publication remain separate owner actions.

## The change under review

The files below, as they stand at `574399d29cce`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/ownership-modes/notes/close-evidence.md` | `f3389cc5a777db8a8cb32cfcfcec0fd02b4dcd457fe7020b2891f7b56c622221` |
| `.planning/milestones/ownership-modes/notes/ownership-modes-plan.md` | `91cd6c6591726b3aaf2d2d1c058568e4e224605f3683ff6c1cf41341514f6829` |
| `.planning/milestones/ownership-modes/notes/phase-1-spec.md` | `1cea35a24f8e9fe892baab657b437b21e1659420691783d407281d28c2a878b6` |
| `.planning/milestones/ownership-modes/001-plan.md` | `22894015e864a238e22d835b6f8527fa455423fb150b13edb59e64ae1bc2c5f5` |
| `.planning/milestones/ownership-modes/002-phase-1.md` | `e0947681ab2c6b9682c274923794a1bc59a15df4943f44686d8055eb594953b9` |
| `.planning/milestones/ownership-modes/notes/phase-1-gate.md` | `4509ef6c6233d676660a65c7ca7b3a68b6a32ad0a9917e0d163e22351588f64c` |
| `.planning/milestones/ownership-modes/notes/reviews/phase-1-r1/FINDINGS.md` | `57abf1c9ce40678a8e29785f0ca71713bab4c9d76ff7ced126a0d5306fba5047` |
| `.planning/milestones/ownership-modes/notes/reviews/phase-1-r2/review.md` | `3cbeeb90aad2b0311c622637ed885e6fb2750b9849c4e272919f9e6bf1a38008` |
| `.planning/milestones/ownership-modes/notes/reviews/phase-1-r2/FINDINGS.md` | `5b4682f34eda0d18b916edec538f4130d7afdb486197cb65a09cf8006ce34608` |
| `skills/components/scripts/ontology_admission.py` | `fa1139ecff9f9e1cbc6ef11bff5631e8eaf667006e9f7787e6b6a6a0c2fcec15` |
| `tests/test_ontology_admission.py` | `ad271e7e51421bd0ccde10223b9b31fa464c88ed6d36f8d73a4d7f5d95ad32b3` |
| `.devtools/ontology/mappings.json` | `537c6658aa1fe7c392930f0d63e47141e66c357c0560ce952e842345af63d0e5` |
| `.devtools/ontology/reviews/components.ontology.json` | `9656411df5748de4a7f402829e646588348d754ce4fb3ee3e0162149509c9f6f` |
| `.devtools/components/COMPONENTS.md` | `6a35fcc4fabf1aea1f709ff924b358c704833ced1a2a902dcad3574e2a1da2b0` |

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
