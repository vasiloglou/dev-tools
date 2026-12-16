# Review brief: a phase spec

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Conduct the authorized phase 2 implementation DIFF review for C2 via explicit-file transport. Judge the full authored product diff against the approved spec, not the spec as a proposal. Confirm receipt by quoting the exact end marker from results.md or report INCOMPLETE. Examine initial approval versus resume and amendments, both workflows, valid legacy plans, project settings, missing evidence, permission boundaries, installed and copied delivery, and whether the tests would expose a broken decision. Look for example-specific code and give an input outside the fixtures for any such finding. Use unique F-numbers with severity, path and changed line, reproduction, consequence and a general remedy. State supported claims, limits and one verdict. Do not claim you ran commands.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. An unselected upgrade leaves Legacy effective. Previewing an adoption and inspecting a matching permitted route do not write to the project or launch a skill.
- C2. Ordinary planning for both workflows checks the initial mode, binds affected scope and input through amendment and resume, and requires the existing GND evidence. Future defaults apply to new units.
- C3. Both packages deliver the advice and independent executable controls. Existing invocation, listing, filtering and estimate behavior remains available.

## The change under review

The files below, as they stand at `742566d4d663`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/gnd-first-mvp-first/notes/phase-2/authored.patch` | `35f613e6a5997e44a957ca42a454f05cc1e2a55f8e0dc42bc0c0c0d243e5a104` |
| `.planning/milestones/gnd-first-mvp-first/notes/phase-2-spec.md` | `45fe846fd7e68780207d43208d66fa68a8b0e39549029048db010a7805aadb7d` |
| `.planning/milestones/gnd-first-mvp-first/notes/phase-2/generated.sha256` | `1e5c47625cd8f31847214ff2bc5030d090ff3777f5a8a25f69f30818c7ed3dd4` |
| `.planning/milestones/gnd-first-mvp-first/notes/phase-2/project-evidence.patch` | `b6397dde8ba7c645e1cb507f72c12db1343c0cc88ace2244b54f80214d3dbcb3` |
| `.planning/milestones/gnd-first-mvp-first/notes/phase-2/results.md` | `ea23124214373785537b4b579d650cfc1d6c01c69a86feead77b67349435d313` |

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
