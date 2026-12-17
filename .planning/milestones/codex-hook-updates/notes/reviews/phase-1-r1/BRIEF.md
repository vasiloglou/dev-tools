# Review brief: a phase spec

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Perform an independent phase 1 implementation DIFF review against the approved spec. The explicit file packet contains the full source diff including tests, packaging and instructions, omitting generated mirrors and repository bookkeeping. Review correctness, trust boundaries, interruption and upgrade, data and consent, passive diagnosis, tests and code fitted to fixtures. Give concrete reproducible inputs and precise file locations. Classify blocking, hardening and completeness, with an explicit verdict. This is a read-only packet, do not use tools.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. The pair follows the verified installed dvt revision without changing project settings, preserves a previous snapshot during a broken install, and requires an explicit initial opt-in. New projects on either supported provider can use it. No live client qualification claim.

## The change under review

The files below, as they stand at `78d597836703` with uncommitted changes.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/codex-hook-updates/notes/phase-1-spec.md` | `4b71bcb422f6430fca07fd082ccc25809fd3f163b117d77fe98117e01ce3f426` |
| `.planning/milestones/codex-hook-updates/notes/phase-1-source.diff` | `522b8a8bde1e7899f39f531cb43e328f562a6fd9c95136eabe10eecfa7bc00f4` |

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
