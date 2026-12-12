# Review brief: a pull request

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Does this change do what it sets out to do, and what does it break or newly admit that the supervisor should still refuse?

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. wave_supervisor_paths checks every changed phase test lock, not only the phase's own; a cross-phase re-lock is admitted in the track or the supervisor commit after accepted waves.
- C2. The own-lock rules still hold: relocks history append-only, every new row names a DEC row present in DECISIONS.md, created unchanged, only phase MM's acceptance package and declared fixtures admitted with bytes matching the lock.
- C3. Another phase's lock must hash every file and fixture it lists to the bytes at the current commit.
- C4. A re-lock inside the track is still refused as a supervisor-owned planning input.
- C5. wave_gap_receipts admits an unbound searched receipt only when it is absent before the boundary, an ordinary non-executable file holding its own id and version 1, and has the same bytes as in the commit that added the plan's approval.
- C6. Approval evidence is unchanged; plans approved without require_search still replay.
- C7. plan_reuse_fields is extracted unchanged from check_plan_reuse.
- C8. Both copies of phase_tool.py stay byte-identical.

## The change under review

Pull request #133, https://github.com/vasiloglou/dev-tools/pull/133, at head `1566dc1e73a00dbdbc5a1f58ef7e8579df724467` (base `fa7dc5308443bc88264c4c340465f0d3b8dc01c7`). Its diff is `.planning/reviews/pr-133-r1/diff.patch`.
Your checkout is at that head, so the files in it are the PR's.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/reviews/pr-133-r1/diff.patch` | `38b1bba8419f062c1bb4f333ef66c94bae15e73708a4088e729303028f5f4861` |
| `.planning/milestones/gap-wave-admission/003-issue-132.md` | `48b7cffc94f95a1433bf660f4684ce8989b16a2273b623e9e4ce6a20f2498fb9` |

You may read anything else in the repository that helps you answer.

## A standing check: code fitted to its examples

Whatever the question above, also look in the code this change adds or changes for a
solution that handles the examples in its tests and fixtures, and not the whole class of
input it is given:

- a regular expression, string split, slice or index over structured text (JSON, YAML,
  TOML, source code, paths, command lines) that a parser or an existing reader in this
  repository already reads;
- a pattern over output this project renders itself (a report, a table, a log line), where
  the code could have been handed the data instead;
- a pattern fitted to the fixtures: it matches every committed example and fails on a
  legal input with other whitespace, quoting, casing, nesting, Unicode or a line break;
- a branch on one literal name, file or message, added to make one case pass;
- a second matcher for something an existing helper already does.

A regular expression is not a finding in itself: one that states the whole grammar of a
flat token (an identifier, a version number, a hex digest) is the right tool. For each
suspect, build a legal input that the tests and fixtures lack and run the code on it.
Report a finding only with that input: what the code returned and what it should have
returned. A suspicion with no breaking input is style: label it so. In your list of what
you checked, name each matcher you tried and the input you tried it with.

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
