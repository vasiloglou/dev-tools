# Review brief: the milestone plan

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Can each phase be implemented and tested with the existing pinned GND capabilities only? Check evidence independence, compatibility, enforceability and phase ordering.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. The offline lending example distinguishes product defects from inadequate controls.

## The change under review

The files below, as they stand at `836fdcf8350e`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/prove-experiments/notes/prove-experiments-plan.md` | `bb91ab08fef0f24ffbfe172172b23598519d9ba5c0c9f72954ea4c19b65ee269` |
| `.planning/milestones/prove-experiments/notes/phase-1-spec.md` | `c02d7dd6641e24efcfc716a6f1c8d5732b5d2d025c5ca7cb7eea9addfe1d43c7` |
| `skills/phase/process-phase/references/trials.md` | `f587d397663771318bcab5de3c838020646e424b319058dbfc5edbe88b28c86f` |
| `skills/phase/process-phase/templates/PROVE.md` | `707f337bfea44800c0ddc68fbfafc924618db402d7687b1201992f9071d8cbd7` |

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
