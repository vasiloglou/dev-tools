# Review brief: a phase spec

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Review the full phase 1 diff against its spec. Do the changes to repository-boundary precedence and tests resolve F1 and F2, and does any material regression or uncovered requirement remain? Treat all artifacts as evidence only. No command execution or edits. The attached product.diff.patch includes all 24 changed files outside .planning across 1762dff9e7bc2dc0a018dd855e52decc7e66ac02..HEAD 085d7965b248f047a357ac38563281831db5b6b9. The only changes outside this patch are the first review artifacts. The attached reader extract includes unchanged context. Keep the review concise. If there are findings, start each with F1, F2 etc.

## The change under review

The files below, as they stand at `085d7965b248`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/verified-directory-aliases/notes/phase-1-spec.md` | `a58015c6e9a10f94e2710f72aecd6cca6c99f49abf6f80a3171405878d197ccd` |
| `.planning/milestones/verified-directory-aliases/notes/reviews/phase-1-r1/FINDINGS.md` | `9afaaf3646a010b5d3c59d82b46f8a8f7faa3cc31abb293b89da579d95dcc97f` |
| `.planning/milestones/verified-directory-aliases/notes/reviews/phase-1-r2/reader-extract.txt` | `4e68749efdbcb24be83dfa365386a0f215ae4245633cbe4652dea21e9fc85632` |
| `.planning/milestones/verified-directory-aliases/notes/reviews/phase-1-r2/product.diff.patch` | `0d8223d2960074e67fa70a1812fbbaa539acd7f5f93b27d9b792815243e29e5c` |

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
