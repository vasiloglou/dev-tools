# Review brief: the milestone plan

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Can the proposed policy, caller behavior and migration meet the acceptance criteria in one phase? Check for contradictory requirements and concrete missing tests. The phase wrapper captures both streams and calls start with --defer-start --admit-grace-at-start before mutation and confirm with an artifact after mutation.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. Required, advisory and disabled give distinct outcomes for an unclassified file while ordinary gates stay intact.
- C2. Both delivery paths can recover pending requests and safely re-enable enforcement.

## The change under review

The files below, as they stand at `HEAD`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/ownership-modes/notes/ownership-modes-plan.md` | `7af9b7ad685f2814519a50a55f10cec1cdc4cf26a0821ec8ffbbe9ede1bd6850` |
| `.planning/milestones/ownership-modes/notes/phase-1-spec.md` | `3f16155031b02cdefef285eaaeb022ea7c8511ab20e647abbde3392d07ffd882` |
| `skills/components/scripts/ontology_admission.py` | `752af301bc57de8b44b561b2182466772a0573fbb939aba798fd3ae99787073c` |
| `tests/test_ontology_admission.py` | `660fece81beb984743243bd63557e9735f24afa0741fc45b63aa6ff6e09aea71` |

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
