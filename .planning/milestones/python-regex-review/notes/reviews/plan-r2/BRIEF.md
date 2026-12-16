# Review brief: the milestone plan

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

After the two earlier answers the owner explicitly authorized one additional independent agy review of the final repairs only. This supersedes the earlier stop for this dispatch only. Stop after this answer. Judge the repaired contract in sections 2 and 9 at commit 3907c351. Do the specified cases resolve the four prior findings about merge attribution, trusted ref identity, unselected readiness and exit aggregation? Look for concrete counterexamples in those repairs. Limit findings to observable consequences in these changes. Use one unique literal ID per finding at the beginning of its own line (F1: then F2: and so on). Give line, reproduction, outcome and required result. Use no numeric list for findings and do not repeat the labels. If none, write No findings. State checks and limits, then exactly one terminal verdict.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. The inventory rule distinguishes target-only edits from candidate changes, including ordinary history, merge reconciliation in either order, retained older entries, staged and committed views.
- C2. A feature ref sharing the integration ref's commit cannot become the source of its own approvals.
- C3. Broken local enrollment and unbound proposals remain visible to readiness even on unselected targets while healthy unselected projects retain their results.
- C4. Project exits 1, 2, 5 and 127 combine predictably with regex results 0, 1 and 2. Diagnostics preserve individual results.

## The change under review

The files below, as they stand at `3907c351ebc0`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/python-regex-review/notes/python-regex-review-plan.md` | `ee54375fdb09d7fe99afb093cea065cd3c8242badf36a346ecd07aeca020c87b` |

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
