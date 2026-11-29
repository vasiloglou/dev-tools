# Review brief: the milestone plan

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

The plan and the phase 1 spec were amended after review plan-r1 (its review.md is listed). Can each phase be implemented and tested as now written, and what in the amended plan or spec is wrong, missing, unprovable, or contradicts another part of them?

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. K1. Each of the findings F1 to F20 of plan-r1 is answered in the amended plan or spec by a criterion, a test or a decision row that would fail or be ruled if the defect were still there, and no answer introduces a contradiction with another section.
- C2. K2. Under the amended phase 1 spec, the grammar, the wrapper rule and the subprocess rule read exactly the loads section 6.8 expects from dev-tools' own source at these bytes, no others, and every branch has a test in section 8 that fails when the branch is wrong.
- C3. K3. The decisions added or amended after plan-r1 (plan D9, D10, D11, D19, D20, D21; spec D2, D8) are each implementable as proposed in the script the plan names, and each proposed reading is consistent with rules S0.1 to S0.7 as amended.
- C4. K4. Every completion predicate C1 to C9 and C4b agrees with the criteria of section 4, the gates of section 9 and the obligation map of section 10, and none promises a result a criterion or decision row now withdraws.
- C5. K5. The phase order and the dependency table hold after the amendments: no phase needs something a later phase delivers, and every ruling a phase waits for is named in its row.
- C6. K6. Each of the owner's requests about the prove step and trials, as quoted in the plan's status, has a criterion that would fail if it were not delivered, or is named as advice with the reason.

## The change under review

The files below, as they stand at `d8786310f735`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/held-by-checks/notes/held-by-checks-plan.md` | `c5f32479d27cbb0b12bbfb2318072507da357f102981eb18366db114f92b8869` |
| `.planning/milestones/held-by-checks/notes/phase-1-spec.md` | `5c9df826fed22f0336d67150f4518c9b8a5bc542de0aa17199067f2f7b70e85d` |
| `.planning/milestones/held-by-checks/notes/issues-2026-11-28.md` | `93f918bb2f981322b4a7ec39d329468369b028da647e543735170c36d4293536` |
| `.planning/milestones/held-by-checks/README.md` | `aa7a8479bfddd78acd17273595da22d61b9849a0b28c325211309a1f6d3fcca2` |
| `.planning/milestones/held-by-checks/notes/reviews/plan-r1/review.md` | `7635bde9a667772998fe465adf5cdf09d6f43a4bb7d147e0e6763e289d772c45` |
| `skills/components/scripts/components_index.py` | `d002d06876650a2e3a20ae3946361f4f96a91a7e34e9d11dd4a3638082656efb` |
| `skills/components/scripts/rules_check.py` | `406421faffc39d0bc2461011c19e21e8d9fd366002aa679490bd60203d2f1203` |
| `skills/dev-handoff/scripts/handoff.py` | `49836ced0ebfb9526c4c1f457f8e8c150f711ba0e738a64ed113883ce9703fd9` |
| `skills/phase/process-phase/scripts/phase_tool.py` | `25a1d5cc83853f40c42ebb0edfc682384b332e73971de9b8b6673bab28dbe445` |
| `skills/phase/process-phase/scripts/codex_gate.py` | `66f9cfeae96b82e6a4b3a757da94278c95a08dba2d8b2ccadcbc1524bae3e698` |
| `skills/milestone/process-phase/scripts/review_tool.py` | `c95e475d6f4cdaccb10a1a6c7c0681f2079c09c8ed66f90eb23c1486d8ed8422` |
| `skills/phase/process-phase/SKILL.md` | `fb95a934a3298f89911bfbe70483eb8f69bfbd704e21b5a5b7f4efd7c3d482c7` |
| `skills/phase/process-phase/references/discuss.md` | `3d1fccf4725d39ddb2c41b68dd1912601fbd85c27b9903d5c6cdd373d475985e` |
| `skills/phase/process-phase/references/implement.md` | `5b87c07077c8fbc343512f2c5f17fced82b27e712ffbefa5d62afd57bd581066` |
| `skills/phase/process-phase/templates/PROVE.md` | `46c72996b64727ea360f4d7b9e666c191b6d6c1692ebdd77bc88154b276b44ec` |
| `examples/milestone-project.devtools.toml` | `7221089d737f9e94711e1da7eed26a1140d4e5e50d41b139e376f5351945a2e3` |
| `examples/phase-project.devtools.toml` | `71caa4a90c9d365c5a9e77dde8267fa6a74a962ca9c085bc82074b58647b8769` |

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
