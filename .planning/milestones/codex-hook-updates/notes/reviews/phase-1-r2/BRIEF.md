# Review brief: a phase spec

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Review only the repair diff for phase 1 against the spec. Check for residual blocking defects in the repaired passive detector, journal boundary, NUL Git worktree records, concurrent fallback measurements, settings recheck and safe writes. The complete installer and fixture are supplied. Treat the client trust and complete inventory as separate owner duties. Read-only, no tools. Keep your answer within 350 words. Use explicit F1, F2 IDs only for actual findings and finish with VERDICT: APPROVE or CHANGES_REQUESTED.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. These changes address phase 1 initial review findings on the approved new-project path without weakening the source or owner checks.

## The change under review

The files below, as they stand at `736e6e141b3b` with uncommitted changes.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/codex-hook-updates/notes/phase-1-spec.md` | `4b71bcb422f6430fca07fd082ccc25809fd3f163b117d77fe98117e01ce3f426` |
| `.planning/milestones/codex-hook-updates/notes/phase-1-repairs.diff` | `fc0dd60c400858da888027cfb2fe49fbd39ea75700d71ccd6d7cde47c1c009ee` |
| `skills/coders/scripts/codex_hooks.py` | `ed0a10596f08e32bcdf8c29761e95d01349281988a26488f712e0453e1d98164` |
| `tests/test_codex_hooks.py` | `ed775bce1f8d21a81b953e1b1a6d7f7f93ec3b39c651e3a3a2dfdc6ed60cf674` |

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
