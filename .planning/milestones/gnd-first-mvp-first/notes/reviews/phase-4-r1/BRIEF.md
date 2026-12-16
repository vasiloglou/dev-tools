# Review brief: a phase spec

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Conduct the authorized phase 4 implementation DIFF review for C4 via explicit-file transport. Judge the full authored product diff against the approved spec, not the spec as a proposal. Confirm receipt by quoting the exact end marker from results.md or report INCOMPLETE. Examine GND judgments, axes, authorization and result binding, stale evidence, exception handling, test mutations, diff-only selection and existing review stop rules. Separate human responsibilities from machine checks. Look for example-specific code and give an input outside the fixtures for any such finding. Use unique F-numbers with severity, path and changed line, reproduction, consequence and a general remedy. State supported claims, limits and one verdict. Do not claim you ran commands.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. Both workflows carry the six rules through spec, implementation, diff review and verification. The existing ledger and stop rules remain in effect.
- C2. The selected repair checker binds observations, compares outcomes with GND and holds on incomplete evidence or an unsupported exception.
- C3. A changed input and changed model expose two different seeded patches. The general repair and bounded predicate satisfy the selected checks in the installed paths.

## The change under review

The files below, as they stand at `3ec452f40312`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/gnd-first-mvp-first/notes/phase-4/authored.patch` | `73278a02d0d83b38ee2194414775f121073ebc860dd6ee760d50e9eb93bc7f39` |
| `.planning/milestones/gnd-first-mvp-first/notes/phase-4-spec.md` | `c6d4fbf024fdf459caca6abe35186dc39122bc860dae585701db5a2ab9ff616f` |
| `.planning/milestones/gnd-first-mvp-first/notes/phase-4/generated.sha256` | `3a19ce56e8567cea3cdb8e5c0190bf00641d4619eeda487dd38149e7ae64db0e` |
| `.planning/milestones/gnd-first-mvp-first/notes/phase-4/project-evidence.patch` | `82bf573dc09e626ace53438e1dda822d558b6e39291dd3091f4b1f32003a6c93` |
| `.planning/milestones/gnd-first-mvp-first/notes/phase-4/results.md` | `ce454e8694fd396aee90189376303d1a5c70785a7a9948498686616582503d25` |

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
