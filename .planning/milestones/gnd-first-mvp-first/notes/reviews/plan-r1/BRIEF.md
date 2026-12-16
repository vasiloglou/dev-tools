# Review brief: the milestone plan

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Can each phase be implemented and its outcomes falsified in the proposed order? Identify any decisions that must be resolved before the plan gate, distinguishing them from decisions assigned to later spec gates. Review only the supplied plan. The owner selected Gemini for this review in place of Claude after a quota refusal, with no other change of scope. Use one unique F-number at the start of each finding, for example F1. Cite plan line numbers, consequences and reproduction. Give exactly one final verdict.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. The first example tests the prerequisite and the proof for filtering independently in both workflows and installations, with a bounded checkpoint.
- C2. The selection contract preserves existing work through upgrade, amendment and resume.
- C3. The reader migration can show historical compatibility and ambiguity refusal.
- C4. The review controls distinguish general repairs from the seeded patches.
- C5. The library example can establish equivalence, isolate the policy change and demonstrate rollback.
- C6. The declarations, obligations, phase dependencies, paired delivery and close checks cover the proposed outcomes.

## The change under review

The files below, as they stand at `a964825965f0`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/gnd-first-mvp-first/notes/gnd-first-mvp-first-plan.md` | `df4ea39f9d01c3dfe4cb73ab40a8765dc32853fdb838a1f1b69976388cee09b6` |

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
