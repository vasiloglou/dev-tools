# Review brief: the milestone close

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Do the six recorded phases satisfy C1–C9 and support delegated local close under C10, with Q1–Q8, review coverage and outstanding owner actions accurately dispositioned?

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. All six local phase records have measured gates, the one authorized paid trial is distinct from its offline replay, and external delivery remains owner-controlled.

## The change under review

The files below, as they stand at `2e02cdff4d08` with uncommitted changes.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/agent-quality/notes/agent-quality-plan.md` | `0c635cb1de79fb422c62df0ee203698445c9c28ba6f4bbf7ab735ea05f49f8d6` |
| `.planning/milestones/agent-quality/notes/close-sweep.md` | `74090bb0ea8f906098cec5e5f25065f2002631ea6b789c14087b8fb70f24a3cf` |
| `.planning/milestones/agent-quality/001-plan.md` | `ee87ab310aa83619c1336aaef46da7b3e684943fddce876372317dd99a51c77e` |
| `.planning/milestones/agent-quality/002-phase-1.md` | `fc672318c39e77878212fe282c78bd98ca990ce31ce5e18043996d696a169b6e` |
| `.planning/milestones/agent-quality/003-phase-2.md` | `210cb38f003e05fbfa238b4e889fc6955b385081ad257acbc31a0d92fb3bd8b1` |
| `.planning/milestones/agent-quality/004-phase-3.md` | `277a64a8c9ceadc52e839c0ffb31646f10510783d15b8e2f7427c3feef94e263` |
| `.planning/milestones/agent-quality/005-phase-4.md` | `19b87878c1463ecf6d490ebc3ec72a5cb806d65b21ca61eb04d9d5c75e6d8fa0` |
| `.planning/milestones/agent-quality/006-phase-5.md` | `92fff4914c05a3f14ed09a735918724184d31fb698c8b5413f02346be5fc0204` |
| `.planning/milestones/agent-quality/007-phase-6.md` | `c983ff5d9e60e5a572b4114107a570db7621a6daab9da20186194cae7cc51a77` |
| `.planning/milestones/agent-quality/notes/phase-6-trial.md` | `fd0e399127ef3f1858dd22b6c58775ce1543353c22546d7f0ca1a4be5158607f` |
| `.planning/milestones/agent-quality/notes/phase-5-prove.md` | `00d042752e60ba444c8c972fe18c391c635092028d57329d8712a5cd7372409c` |
| `.planning/milestones/agent-quality/notes/close-review-status.md` | `29643b2581fbddb792c562862c538ec7a8974c2806e67cdda5a896926616bf9b` |
| `skills/coders/scripts/coders_tool.py` | `4374b65aa11c6dcc64eeca2a678625843a6e709a844ab2e540080696281618a1` |
| `skills/phase/process-phase/scripts/coder_pool.py` | `7d22c78fb0d6c9ff4d876efb07ba8d8752d8ebcf50b505610e13ec393a6f678d` |
| `skills/phase/process-phase/references/implement.md` | `f5028550b2eae33cd0dee4984065490dfc0ccc1c7e5150fbbd8ecd9ef7c5076f` |
| `tests/test_coders.py` | `8601211477bd7860ba63835fedab4e97ca7f051438c18277f2f39c91aa42a700` |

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
