# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Can the Phase 1 preview in bee7427f..e0d49acf satisfy the approved phase-1-spec.md and milestone obligations O1, O2 and O8 for #171? Try to refute each claim with inputs beyond the six examples. Trace roadmap.py, native reader integration, test assertions and both installed delivery paths. Keep later dispatch, authority and recovery features outside this review. Use numbered findings F1, F2 and so on, with repository path and line, concrete reproduction, expected and actual behavior, and consequence. Separate inspection from execution. State which claims held up and what the read-only packet could not establish. This is the delivery retry for the identical Phase 1 head. diff.patch contains the complete product, documentation and test changes including both rendered SKILL.md files and plugin manifests. For each plugin the other four new copies (agent policy, example, reference, reader) match the included source bytes and mode. Generated project index and evidence changes remain in the full phase-1-r1 patch. The spec and approved answers follow. Unchanged companion implementations are outside the supplied context. End the coverage section with the exact final line of early.txt to confirm receipt before the verdict.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. The committed manifest and the effective plan determine phase order and a complete dependency graph even with selection. Invalid requests fail before any partial result or effect.
- C2. Only verified prefixes, current bindings, ancestry, producer records and committed input histories advance a phase, including native and ordinary cases observed from a third checkout.
- C3. Current gates, capacity, activity and conflicting writes determine eligibility. Missing, stale or moving observations cannot silently enable a later phase or authorize work.
- C4. The preview is read-only, handles arbitrary supported names and planning roots, and preserves existing workflows across both installed plugins and sync. The tests and parity probes detect regressions in these claims.

## The change under review

The work from `bee7427f5b2700cb680f87cb5271f88748b99b5f` to the working tree at `e0d49acf85a5`. Its diff is `.planning/milestones/parallel-milestones/notes/reviews/phase-1-r2/diff.patch`.
- This is the delivery retry for the identical Phase 1 head. diff.patch contains the complete product, documentation and test changes including both rendered SKILL.md files and plugin manifests. For each plugin the other four new copies (agent policy, example, reference, reader) match the included source bytes and mode. Generated project index and evidence changes remain in the full phase-1-r1 patch. The spec and approved answers follow. Unchanged companion implementations are outside the supplied context.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/parallel-milestones/notes/reviews/phase-1-r2/diff.patch` | `9a040e07246569ce2aaac5f3dd19adcd236ab1bef60c82112c38546da2a4113a` |
| `.planning/milestones/parallel-milestones/notes/phase-1-spec.md` | `a1ef41cf03d2a5e2efe722cf9601878861301ebcaf43a8e4e8643398535cc70e` |
| `.planning/milestones/parallel-milestones/notes/phase-1-answers/README.md` | `cdcadd0c5480a15e47d311a9d05f11e3c47bb71a06be1e17981659228bd62bab` |
| `.planning/milestones/parallel-milestones/notes/phase-1-answers/drafts.txt` | `cf2adb611a92ab6f99e28592ef11278866ebdc81d3f2b8048aeed6b0928ad9ae` |
| `.planning/milestones/parallel-milestones/notes/phase-1-answers/early.txt` | `e7551801d0f65b684c212d567a0d9080bddacbc0ab3d914371472b750b886418` |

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
