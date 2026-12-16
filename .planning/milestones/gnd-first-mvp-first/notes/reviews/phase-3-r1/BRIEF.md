# Review brief: a phase spec

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Conduct the authorized phase 3 implementation DIFF review for C3 via explicit-file transport. Judge the full authored product diff against the approved spec, not the spec as a proposal. Confirm receipt by quoting the exact end marker from results.md or report INCOMPLETE. Examine section and fence semantics, first refusal, named reader and direct helper coverage, duplicate parsing and plausible false refusals within the supported static scope. Verify independence of the probes and treatment of Prove and flat tokens. Look for example-specific code and give an input outside the fixtures for any such finding. Use unique F-numbers with severity, path and changed line, reproduction, consequence and a general remedy. State supported claims, limits and one verdict. Do not claim you ran commands.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. The new section reader preserves the approved historical outcomes and detects visible duplicate titles while retaining fenced output.
- C2. The read-only audit guards a selected Python reader, its direct local helpers and its consumer against regex substitution and double parsing within the stated limits.
- C3. Both delivered workflows and packages preserve flat identifier behavior, the stricter Prove contract and independent paired controls.

## The change under review

The files below, as they stand at `cb7dfb2ad1a1`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/gnd-first-mvp-first/notes/phase-3/authored.patch` | `7dbcab389b53b3887516e536a1929c879a2f87ffaa33a9da4eba99d75e651ed2` |
| `.planning/milestones/gnd-first-mvp-first/notes/phase-3-spec.md` | `d614ee5dc47e4341cd33ccf6d128bd0fc455ca487e89daa30a07c2d457d1c3d8` |
| `.planning/milestones/gnd-first-mvp-first/notes/phase-3/generated.sha256` | `1f26d343a99c145596720c1ea6b7930593fe01650954851898c8427697d6f66a` |
| `.planning/milestones/gnd-first-mvp-first/notes/phase-3/project-evidence.patch` | `951c17adc702adf40edd78de670c09e45890560f785ec5e2f9375e1f090cb901` |
| `.planning/milestones/gnd-first-mvp-first/notes/phase-3/results.md` | `f0ed22accd81c6c290bc03ce2ce560ba83b2cc56afaa7aba42e5f58854735bc2` |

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
