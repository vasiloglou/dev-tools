# Review brief: a phase spec

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Independently assess the entire phase diff against the spec. Do the prior findings still reproduce? Are there unresolved user-visible failures? Report actionable findings with concrete reproducers, distinguish advisory limits and avoid any command execution. The attached product.diff.patch includes all 24 changed files outside .planning across 1762dff9e7bc2dc0a018dd855e52decc7e66ac02..HEAD f6dc290e462ccdedb75d22c48c797b658b30ca1c. The only changes outside this patch are the prior review artifacts. The attached reader extract includes unchanged context. Keep the review concise. If there are findings, start each with F1, F2 etc.

## The change under review

The files below, as they stand at `f6dc290e462c`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/verified-directory-aliases/notes/phase-1-spec.md` | `a58015c6e9a10f94e2710f72aecd6cca6c99f49abf6f80a3171405878d197ccd` |
| `.planning/milestones/verified-directory-aliases/notes/reviews/phase-1-r1/FINDINGS.md` | `9afaaf3646a010b5d3c59d82b46f8a8f7faa3cc31abb293b89da579d95dcc97f` |
| `.planning/milestones/verified-directory-aliases/notes/reviews/phase-1-r2/FINDINGS.md` | `5af1e26a1cb2adfdd9446fd8fde2dd51f24c84ed50aea3af0df515376aaa75d2` |
| `.planning/milestones/verified-directory-aliases/notes/reviews/phase-1-r3/reader-extract.txt` | `99568e7cd42cab428e1332aa2e292bc204628e5ff6bade08284c9a8f8774b291` |
| `.planning/milestones/verified-directory-aliases/notes/reviews/phase-1-r3/product.diff.patch` | `9a0a528bcef306f9f641a03edbeb0062052887e4073aec7cb8136b3895a65c9a` |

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
