# Review brief: the milestone plan

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Can this milestone deliver and demonstrate its stated first result and four phase outcomes on the committed baseline while preserving the three holds? Review feasibility, safety, obligation coverage, dependency order, acceptance criteria, authority and the simplest design that meets the same requirements. Separate defects in the plan from details legitimately left to a phase spec. Verify the plan digest. You may inspect relevant tracked public project sources at the brief's commit with read-only tools. Do not run project code, builds, tests, or checks on this Mac. Do not inspect unrelated files, local-only records, private data, settings outside tracked project files, or other worktrees. Do not use the network, delegate, edit files or create temporary files. Identify evidence gaps without assuming results. Give each material finding exactly one identifier in the form F1: Title at column one, increment consecutively, use no other numbered headings or duplicate IDs, and provide plan line references, evidence, observable consequence and a minimal remedy. End with one verdict.

## The change under review

The files below, as they stand at `64847da17b11`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/reliable-delivery/notes/reliable-delivery-plan.md` | `83ad4702d242623f38b12084877a0710f96d0c33c8387a0b8ea17420fb038eb6` |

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
