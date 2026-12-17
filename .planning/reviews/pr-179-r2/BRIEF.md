# Review brief: a phase spec

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Supplemental code review of PR #179, base and candidate commits in inventory.json. The full PR packet was truncated in historical notes. This focused packet contains the authored changes, installed file hashes and one copy of duplicate exports. Historical records and generated module line indexes are omitted. Check the product diff, parser edge cases including plain numbered steps and thematic breaks, retained review and verifier behavior, tests and docs. Identify concrete defects with inputs and file lines. State which supplied files you saw including the last one and whether any text was truncated. Use explicit F1. labels for findings and a terminal verdict.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. Live status and retained plan evidence now assign F1 through Fn per reviewer for sequential, top-level numbered bold titles.
- C2. Missing rows, gaps, restarts and mixed declarations remain errors.
- C3. Explicit finding IDs still work.
- C4. The native verifier also accepts configured Kimi phase and close reviews.
- C5. Compact phase packets carry the full patch, spec and file digests, and the helper checks the complete inventory before delivery.
- C6. Both plugins are rebuilt at 0.2.58.
- C7. The retained close replay returned `closed` on the updated branch using the separate AGY build in the close ruling.

## The change under review

The files below, as they stand at `d04e30f757f2`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/reviews/pr-179-inputs/changes.patch` | `02943fae326f83d2ef6d0a6419b8783c9a2b4fd629db186a8be85881611758b9` |
| `.planning/reviews/pr-179-inputs/inventory.json` | `c4e03e815238bf63f103db329023ac1d9b30e181905f86d5b6dc7306660b5ff9` |
| `.planning/milestones/numbered-findings/notes/close-ruling.md` | `fad1de8bd1a2e561e9145cd5f53fb3f147e1cbc808f86fe6957ff0f36c41abd6` |
| `.planning/milestones/numbered-findings/evidence/close/attestation.json` | `5ba7efc492ad73762fca8e4864fb57e7e252e585e32d53ddc1920ebb6e9ebb97` |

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
