# Review brief: a phase spec

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Review the complete authored phase 5 implementation DIFF against the approved spec via explicit files. Confirm receipt with the exact end marker in results.md or report INCOMPLETE. Judge route and input binding, the explicit permission boundary, both installed and offline delivery, the order of recovery and evolution, model ownership, negative controls, rollback and scope. Seek example-specific workarounds and distinguish real defects from the stated limits of this disposable worked example. Give any concrete findings an F-number, severity, path, changed line, reproduction, impact and general remedy. State coverage, limits and verdict. Do not claim to have run commands.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. The route requires explicit first permission for the selected library and consumes delivered instructions.
- C2. The frozen cases precede a narrow reservation change with renewal owned by GND.
- C3. Application and prospective setting rollback are exercised separately with drift and residue controls.

## The change under review

The files below, as they stand at `74c6656da9fe`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/gnd-first-mvp-first/notes/phase-5/authored.patch` | `f4fda84c33a447ca83381d606d4bbef21fe14b8a22c286e9a5308657c9b41941` |
| `.planning/milestones/gnd-first-mvp-first/notes/phase-5-spec.md` | `51ad2855a3953a793d6176aef9a80474e4d101a519c2e360696624df8b20dbae` |
| `.planning/milestones/gnd-first-mvp-first/notes/phase-5/generated.sha256` | `37f5d82f83e4233a9df8de0666f8e7ed0ec4e6409d516ff130566201368cfcf5` |
| `.planning/milestones/gnd-first-mvp-first/notes/phase-5/project-evidence.patch` | `f17f196a4fa7a2a9c14dd1e6a5d4cc8ef689df356cd4c63ef5352669c2c2d355` |
| `.planning/milestones/gnd-first-mvp-first/notes/phase-5/results.md` | `5a5d9853f900f56a2bb56189743c083e29edc36ce7a48172d79e14967c2d4f14` |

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
