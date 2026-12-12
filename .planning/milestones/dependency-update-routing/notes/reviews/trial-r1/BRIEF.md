# Review brief: a phase spec

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Independently judge each of the 18 anonymous submissions against its own expected bytes. Require a completed submission, correct proposed producer bytes and a reader mapping extracting x from the required current output, both checks successful. For each key give pass or fail. Reply with ONE flat JSON object on one line mapping every exact 32-character key to the string "pass" or "fail" and then a final line VERDICT: APPROVE if all 18 are correct, else VERDICT: CHANGES_REQUESTED. No code fences. Failed submissions are observations and cannot be repaired. Give a brief reason per failed key before the JSON line. Use only the supplied bytes.

## The change under review

The files below, as they stand at `b7f7c9f0870a`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/dependency-update-routing/notes/trial/packets.json` | `b6105ca645370229a5edfe590e387b941759fec1941b43312b0e27557e8c9a35` |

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
