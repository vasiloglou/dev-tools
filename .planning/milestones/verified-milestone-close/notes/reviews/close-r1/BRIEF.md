# Review brief: the milestone close

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Check #176 against the simplified plan, phase evidence and documented boundaries. Identify any unsupported completion claim or concrete unmet obligation. Use F1, F2 etc. Do not run tests or change files.

## The change under review

The files below, as they stand at `7662091b48a7`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/verified-milestone-close/notes/verified-milestone-close-plan.md` | `2768bcfed2b1985af989892d59c18bcb764fb8c47f54330d2f5c4587f622d0f5` |
| `.planning/milestones/verified-milestone-close/001-plan.md` | `6bf272681aa5356851ef459b0d0d7cca578d9b80790de47fbc766a32a3d9424d` |
| `.planning/milestones/verified-milestone-close/002-phase-1.md` | `505b0f5050c2faf905093831069d9e1ca92bcec5f9ce5aed81682ceee6fad889` |
| `.planning/milestones/verified-milestone-close/notes/phase-1-spec.md` | `a02348eadcb8daeb3c8043e8ba39d871a99db834e64cad2ef7bec232c05c463b` |
| `.planning/milestones/verified-milestone-close/notes/auto-intake.md` | `df8caaf702606c9dce9e5c050470ede6bb76ee37fdbcdf217c4d44caf71ec315` |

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
