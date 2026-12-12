# Review brief: a pull request

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Does this change do what it sets out to do for issues #132 and #134 and for the round 1 and round 2 findings, and what does it break or newly admit that the phase tool should still refuse?

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. advance --override DEC-NNN waives 'phase branch moved after reviewed integration' only when every path moved since the last accepted integration is in the planning folder, a test lock or an acceptance-test package; product movement stays hard.
- C2. The waiver is returned as moved_override only when a waiver applies, and is recorded in STATE as dedup_moved_overrides.
- C3. An approved plan whose wave has no admission evidence can be edited and re-approved through dedup-init --gap-plan; the plan-set manifest carries the new digest; plans of admitted or accepted waves stay fixed.
- C4. wave-start refuses a wave already admitted with other plan bytes, wave 1 included.
- C5. Append-only edits to NN-CONTEXT, NN-TESTS, NN-INVENTORY and NN-DISCUSSION-LOG are admitted between waves.
- C6. A lock that is not a JSON object, or has malformed files, fixtures or relocks, is refused as branch movement instead of raising INTERNAL.
- C7. A re-lock keeps every file the prior lock listed that still exists.
- C8. An acceptance-test file counts as a fixture only when an earlier lock or a declared fixture source covers it; a lock cannot admit another phase's acceptance test through its fixtures map.
- C9. plan_reuse_fields normalises line endings and skips fenced code blocks, so CRLF plans keep their searched: receipts and fenced examples name none.
- C10. When the current ## Reuse reading conflicts with a plan's accepted evidence, check_plan_reuse replays the pre-#133 reading and keeps it only if it reproduces the stored record; new plans are read with the current rule.
- C11. The cross-phase re-lock and unbound searched-receipt routes of #132 still work, and both copies of phase_tool.py stay byte-identical.

## The change under review

Pull request #133, https://github.com/vasiloglou/dev-tools/pull/133, at head `f4daa76a9a0f4245c3050987a3aff19aece8b936` (base `365052c6821a9b6ed086c086a924d5e9f07fdc00`). Its diff is `.planning/reviews/pr-133-r3/diff.patch`.
Your checkout is at that head, so the files in it are the PR's.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/reviews/pr-133-r3/diff.patch` | `ca1d608072d3d55284172ac7fab64363cf420ed209f5192f191e2de5817a9363` |
| `.planning/milestones/gap-wave-admission/004-issue-134.md` | `e963b3ae9702de184843df7322aeec4df3f86011bf9b3990910e4ea2cd42857f` |
| `.planning/reviews/pr-133-r2/review.md` | `58f2300a5c27616161ac9fda00a042310db783e68377ca30d11e934acb360823` |
| `.planning/reviews/pr-133-r2/FINDINGS.md` | `4e538f1ce6230190994e6956a1846db64d0eea08d65590489096645c3cfdd35c` |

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
