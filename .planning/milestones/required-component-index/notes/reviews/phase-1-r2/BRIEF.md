# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Follow-up independent review of #177 phase 1. Read revised-input.patch, the complete maintained zero-context implementation and tests diff from original review base 899d574d to 7404bc85. The ordinary diff from the current head is intentionally empty to avoid the prior transport truncation. Omitted are generated mirrors, the byte-identical generated reviewer copy, project records and catalog. State last file read. Refute the claims. Revisit previous findings on delivery identity, immutable probe collision, installed path aliases, roadmap isolation and malformed replies, legitimate todo prose, dependency diagnostics, embedded repositories, multiline approval and argv, wrong file types and line breaks. Identify concrete legal counterexamples. Distinguish absent context from a defect. Report findings as F1. etc, or No findings. End with the required verdict. T6 live observations remain incomplete.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. Both workflows require admission and complete coverage. Reuse and retry respect ownership and tracked holds. A single isolated admission path replaces the in-process roadmap import.
- C2. Only verified delivery files and exact approved exclusions are exempt. Current probes replay uncached. D2 allows changing an unchanged component's failing probe only if a new or source-changed component wins that positive or hits that negative. Every still-valid probe stays fixed.
- C3. The prior nine findings received scoped repairs. Check these repairs, diagnostics and unnecessary complexity against normal installed and synced use.

## The change under review

The work from `7404bc8536cc1c222b1f213fb88104d3a323763f` to the working tree at `7404bc8536cc`. Its diff is `.planning/milestones/required-component-index/notes/reviews/phase-1-r2/diff.patch`.
- new: .planning/milestones/required-component-index/evidence/phase-1/revised-input.patch (not tracked yet, so not in the diff: read it whole)

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/required-component-index/notes/reviews/phase-1-r2/diff.patch` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `.planning/milestones/required-component-index/evidence/phase-1/revised-input.patch` | `d5c546c0e13773f21ca2b647a660774869620f80fdcaba4914134c0a0e8c3b80` |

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
