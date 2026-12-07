# Review brief: a phase spec

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Short focused Phase 4 repair review. Confirm the exact prior reproductions: a staged candidate wrapper cannot bypass protected phase execution, a late adoption can trial, missing checkpoint is visible, --trust cannot recurse, and the selected test interpreter reaches replay. Use the four focused tests and report any approval blocker.

## The change under review

The files below, as they stand at `850bd4a9e010` with uncommitted changes.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `skills/phase/process-phase/scripts/phase_tool.py` | `e2b158e5aa849a692f0ba10a6b7e8ff545d39eb4b332a6d3f884be00c2e56370` |
| `skills/commit-checks/scripts/python_contracts.py` | `947b634fb3416f1f035d7de212f471fc50c983cc5e10a3d2ec052d3ff517e9c7` |
| `skills/dev-handoff/scripts/handoff.py` | `dd2c12b24854b97e61507616ceb3b22d072e747ae32bb05997c969313a317913` |
| `tests/test_python_safety_workflow_review.py` | `a3b4f4ad73a373d1b5da56f4c48d9168563a5a5448b5ee2fb307fcb1c7683b9e` |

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
