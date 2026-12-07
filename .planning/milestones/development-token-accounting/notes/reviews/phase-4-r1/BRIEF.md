# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Review the exact Phase 4 changes against the phase spec and locked corpus. Do replay, privacy, scope reconciliation, pricing coverage, and the public entry point hold? Run ./check-packet with synthetic fixtures. Stay inside this packet. Report concrete reproducible findings and their severity.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. C4: exact replay, disjoint tokens, scoped rollups, dated pricing, visible unpriced evidence
- C2. C5: one documented entry point in each generated plugin

## The change under review

The work from `0d1b2e6bf55892ede8d56d6c90f0eb7a050b93a9` to the working tree at `f4400fa5ecd5`. Its diff is `.planning/milestones/development-token-accounting/notes/reviews/phase-4-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/development-token-accounting/notes/reviews/phase-4-r1/diff.patch` | `04c76d7872b07d31ca1c7b40e97bb8938915caeb19e9ec28eda21df7b1c27bfe` |
| `.planning/milestones/development-token-accounting/notes/phase-4-gate.md` | `8f869eaf39e964f2ddf94a1424e813c84178dadda74140ad04d51e8702ec2dec` |
| `.planning/milestones/development-token-accounting/notes/phase-4-spec.md` | `45e0493986b634d85eba77b6360304171f98fdbfde81e6cd40f657cc72918cb6` |
| `docs/coders.html` | `a43f314a4292f1c28ac95c75a46633fdea3a111a5eede5fada973ed675a1e053` |
| `examples/token-accounting-api-rates.json` | `05152194670ec6ec4c71cceda5f4c06ea9652ed3a7ba1c96ff3daa11417a1424` |
| `skills/coders/scripts/usage_accounting.py` | `30fbf078e6be1c9c56976109a5f50b6aed8d2681e33f1003e602f1b35eab130a` |
| `tests/test_usage_reporting.py` | `831aff9b0c2dfca40aad183c74993ce17288b053b6ddccdb9d72b5078c17b6f8` |
| `.planning/milestones/development-token-accounting/notes/phase-2-historical-holdout.json` | `e49621b38765a73bc25c454b017fb14499986371de94b58ef439d9a76dfed4fe` |
| `.planning/milestones/development-token-accounting/notes/phase-3-live-evidence.json` | `31a81bb30b7c7049b603d4c16323b30414d0d3214b2c21255d062db743ec4dcf` |
| `check-packet` | `80fee24f8646b49382118570f3eed4cdd6b61517bd9b11e70e9b061e7d54c599` |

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
