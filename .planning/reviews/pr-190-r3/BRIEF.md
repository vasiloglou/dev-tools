# Review brief: a phase spec

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Independent supplemental code review of PR #190 from 6b7b68af8865c8a3867b4c734e5c99053680ffcf to 566337c1fe09eaedd4849746e81e062c5ed654b7. Acceptance and recovery evidence. What does the six-milestone demonstration actually establish about early entry, failure and restart? Distinguish simulations from live behavior. This is one of three scoped patches after a truncated full diff. The others cover the remaining authored files. Generated copies and historical records omitted. Review only this scope. Give file and line, a concrete input and observable consequence for each finding with F1, F2 IDs. State what you could not verify, whether truncated and quote the final supplied line. End with the verdict.

## The change under review

The files below, as they stand at `566337c1fe09`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/reviews/pr-190-inputs/issue-171.md` | `e2c98748cc675fd09e2dc5c7e03284a09bf6f232d00f683511c62c49ce801063` |
| `.planning/reviews/pr-190-inputs/journey.patch` | `f5ec73ed41157c9ffba1894f7d20d87b171bfa43c6bd8af2d95228217652f5a5` |
| `.planning/milestones/parallel-milestones/evidence/close/delivery.md` | `adb18cb9277a4c0c187976a60e098b8806caa7d18e75476bdca16a2197f089e9` |
| `.planning/milestones/parallel-milestones/evidence/close/journey.txt` | `37bc67a182e418fb2de4b9785a4a1588854e2c7a1b087e00c0e1ca495f67766b` |
| `.planning/milestones/parallel-milestones/evidence/close/example-status.txt` | `fa98ec45790b69fc907009f161c9e0bef8ec900729242e88d6aaa953855d9e49` |
| `skills/milestone/process-roadmap/references/dispatch.md` | `20f2b8b7b582aabf1fecc1ad19f07d6d7bf23f3d87116cc357659835d7bc7f00` |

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
