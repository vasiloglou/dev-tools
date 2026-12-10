# Review brief: the milestone plan

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Does this plan and contract address issue 120 and the owner-directed removal of ontology signature verification, with measurable cases and precisely bounded approval?

## The change under review

The files below, as they stand at `93ccbe136c98` with uncommitted changes.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/wave-adoption/notes/wave-adoption-plan.md` | `54fc795810c952d583d4af9afcbbe7c7826c3e402345d6e8ba7e6259d31a05b5` |
| `.planning/milestones/wave-adoption/notes/phase-1-spec.md` | `4ad332be190af42cab2adefda02b1e6ee73f885f4d50536307d18c385b4e5fe5` |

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
