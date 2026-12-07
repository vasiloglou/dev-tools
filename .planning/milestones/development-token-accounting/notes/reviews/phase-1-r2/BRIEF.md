# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Did the Phase 1 review repairs close the material findings for the pinned synthetic and retained-source evidence? Read the first findings ledger and review the repaired code and neighboring cases. Execute ./check-packet to verify digests and run synthetic controls. Consider whether a new legal synthetic input refutes the claims. Private trace data and tools outside this packet are outside scope.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. Fixture controls detect wrong evidence rather than accepting invalid quantities or identities
- C2. The bounded pilot distinguishes measured availability from unimplemented phase binding and review joins

## The change under review

The work from `4c72fa219e184486a962814dd26fa3bda0f86792` to the working tree at `0a24447f1634`. Its diff is `.planning/milestones/development-token-accounting/notes/reviews/phase-1-r2/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/development-token-accounting/notes/reviews/phase-1-r2/diff.patch` | `b2ee7248c1ec3f5fe86b9a66a621370969232076745ce02f3a8df3e8f1e4bb16` |
| `.planning/milestones/development-token-accounting/notes/phase-1-corpus/README.md` | `4eabfbdb47c415eaf31867c47812a61c98f2efdd84aab2af4e7616407478cb7a` |
| `.planning/milestones/development-token-accounting/notes/phase-1-corpus/expected.json` | `1386e633d560ad242241a8ea5ff51fd58aa2dab34027524e1b1c145ce259f4ee` |
| `.planning/milestones/development-token-accounting/notes/phase-1-corpus/inputs/claude-buckets.json` | `d79b8b9bc5e4caa33eef80ffa482c99358043661b807a6c8ad7d56f6fcbc66fa` |
| `.planning/milestones/development-token-accounting/notes/phase-1-corpus/inputs/claude-interrupted.json` | `c020458d3384255a5650f5764ef682fc614e847f0139dcc2f850c5e7bfca6308` |
| `.planning/milestones/development-token-accounting/notes/phase-1-corpus/inputs/claude-priced.json` | `2bba3076281fbe005446371156d5dfe4cd2ec738568208ccacb9862ba2a4ec57` |
| `.planning/milestones/development-token-accounting/notes/phase-1-corpus/inputs/claude-repeated.json` | `475ac3018f54978e5fa23c9e8c278075f8e4f043f45c55a0349d21de74c88dae` |
| `.planning/milestones/development-token-accounting/notes/phase-1-corpus/inputs/codex-attribution.json` | `6cce54e1996ca9c8fa1c7a3438222bc83f65468e159cb27bc83a3c4678e08a5b` |
| `.planning/milestones/development-token-accounting/notes/phase-1-corpus/inputs/codex-buckets.json` | `02e308cf9b898661935fe7a969a1c091cab310ab855b859805f0fa218c8c2736` |
| `.planning/milestones/development-token-accounting/notes/phase-1-corpus/inputs/codex-cache-write.json` | `2582b09a6d7fedee446d455934264a77f18252cb47af8b235a5a0fbf8b7bd479` |
| `.planning/milestones/development-token-accounting/notes/phase-1-corpus/inputs/codex-repeated.json` | `7182af45c5cd5a5871c0b795a342527d113a1bd4aad8c8b191b31c09e82ad05d` |
| `.planning/milestones/development-token-accounting/notes/phase-1-corpus/review_controls.py` | `d4cd1a9580a9217930126037736ff95961154f58f60f58488d3e92944bba24f0` |
| `.planning/milestones/development-token-accounting/notes/phase-1-corpus/verify.py` | `4305b3f538ff30cb734bd08b2097f6290e39d9e4831ca531e3db3612e88ab2d9` |
| `.planning/milestones/development-token-accounting/notes/phase-1-gate.md` | `ef171fd304b28de45d2ec8f19186f326ba055949c75769322e8462f6a79c0f05` |
| `.planning/milestones/development-token-accounting/notes/phase-1-pilot.json` | `9f9d677c689766f3caeb95218c7fe993e0ee90a9a2e95bcc2ccfc4a8717acd7e` |
| `.planning/milestones/development-token-accounting/notes/phase-1-pilot.md` | `c7c9de870a5dda72904e0752e3899f0e9fbadd9c2248dce0c3bdb3d9285eb023` |
| `.planning/milestones/development-token-accounting/notes/phase-1-pilot.py` | `91c2157d394c53635c76fd011bc1cc9ab60bdda8197a5f3fd031efc9ae75828f` |
| `.planning/milestones/development-token-accounting/notes/phase-1-reach-start.json` | `3e2ae2e1d5d71396f4a60e05ae36af9cf24c5c1366ee9b3861db0d5edea231b9` |
| `.planning/milestones/development-token-accounting/notes/phase-1-spec.md` | `5f083aea231da1d4474667982dc26a029cecc93bad82fe5b420f30d35de1f11c` |
| `.planning/milestones/development-token-accounting/notes/reviews/phase-1-r1/BRIEF.md` | `18bbac261d67be79d9fe67ecac20406669bbfbfbeb7b79025262a782144e5d49` |
| `.planning/milestones/development-token-accounting/notes/reviews/phase-1-r1/FINDINGS.md` | `cf5d7fb5b862b7ab58e45b40120e91ca5732e226d94d926d1d58342bfb3be15c` |
| `.planning/milestones/development-token-accounting/notes/reviews/phase-1-r1/brief.json` | `756ea8e3f22a91c0d44854bf7b35edf4ec18d9b4731aa801aeedb70a43bba926` |
| `.planning/milestones/development-token-accounting/notes/reviews/phase-1-r1/review.md` | `be73049bee6a91fa263f978aae8aedd2c59e77da3e807ca9fcfdc34e9e1e4ee7` |
| `.planning/milestones/development-token-accounting/notes/reviews/phase-1-r1/run.json` | `babb556abfe80ace6cc097d359236758f8e9e03fce318230f618496cce010677` |
| `.planning/milestones/development-token-accounting/notes/source-contract.md` | `4c6e48517f035130c3e1057109f7b2e95f4d57cc55e8eeee35716727ef821971` |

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
