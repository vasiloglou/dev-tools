# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Does the scoped Phase 1 diff establish C1 over its pinned synthetic corpus and bounded retained pilot? Assess identity and counter semantics, potential false acceptance, replay coverage and privacy. Use the supplied packet and synthetic inputs only. Report any runtime check that the restricted review cannot execute.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. F1–F4, F6 and F8 use independent expected rows and dirty inputs
- C2. F5, F7 and F9 disclose actual source availability and preserve private traces

## The change under review

The work from `911765bcd40966adb8bb7c38ee9637d159024871` to the working tree at `d2a01a045ea8`. Its diff is `.planning/milestones/development-token-accounting/notes/reviews/phase-1-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/development-token-accounting/notes/reviews/phase-1-r1/diff.patch` | `8ed784060b5b3adf8b8a2707ed769639df1d17b829a8b3b7f30d2e352e6ecf29` |
| `.planning/milestones/development-token-accounting/notes/phase-1-corpus/README.md` | `f53b82acade5141155f066e2737d1dcac114505ebf2a8fa4a6fb41d70dc90a15` |
| `.planning/milestones/development-token-accounting/notes/phase-1-corpus/expected.json` | `8df107b2c33ad255fb967cac0ddb092c0490310aefc5a82bdda274bd4b81464b` |
| `.planning/milestones/development-token-accounting/notes/phase-1-corpus/inputs/claude-buckets.json` | `b3e4d33826bce0bbe78bf9c0b94c3175fac9e88f59e5be00096b276467ccf726` |
| `.planning/milestones/development-token-accounting/notes/phase-1-corpus/inputs/claude-interrupted.json` | `40d9cc23d57ec086a18e0fa6d0ff52c2c9175065589d6df383beea0a8cb53b5a` |
| `.planning/milestones/development-token-accounting/notes/phase-1-corpus/inputs/claude-priced.json` | `80349baca33e3d030a98a6a4d7ddbd9d48f3daf330d750eee0e06df830d5272d` |
| `.planning/milestones/development-token-accounting/notes/phase-1-corpus/inputs/claude-repeated.json` | `5d25bf2b2b063a237fb33a3858eec8257bc1a6f8e5e4d14e55fd5394a2124f8b` |
| `.planning/milestones/development-token-accounting/notes/phase-1-corpus/inputs/codex-attribution.json` | `8ed5d785cfa3c44f5e142063d8a933cb7cfcddb9175af57a8fca1fe11527aa38` |
| `.planning/milestones/development-token-accounting/notes/phase-1-corpus/inputs/codex-buckets.json` | `448febb4331826cf2e6db77b4d93ae9282b777ef70e3e6d1d24cca4ddbd9f5c2` |
| `.planning/milestones/development-token-accounting/notes/phase-1-corpus/inputs/codex-cache-write.json` | `ff7190b85508a89c72c9e743b6be55dc24fd8fdecada776f67661b58bfcb1140` |
| `.planning/milestones/development-token-accounting/notes/phase-1-corpus/inputs/codex-repeated.json` | `c33c2c1a7057e1cb271d48493f6fbb76ea06cadb97a0d431311bcacf8153e570` |
| `.planning/milestones/development-token-accounting/notes/phase-1-corpus/verify.py` | `8c4d1e13fba85e12189a9079caa63660f9bb19bb018bc94f3def6dc1f4f1beb6` |
| `.planning/milestones/development-token-accounting/notes/phase-1-gate.md` | `68019b92c72f7f3d73453985b84b311f6f00e81940481e0e70ccfbad8e1731a1` |
| `.planning/milestones/development-token-accounting/notes/phase-1-pilot.json` | `8c54283293c635afc6cfecb3e06d052604e820e31b014cf0b9b158e3a990163b` |
| `.planning/milestones/development-token-accounting/notes/phase-1-pilot.md` | `2e350d8870a24e58f9e6085654a65e9906393df0d9bcf7493f182591580c694a` |
| `.planning/milestones/development-token-accounting/notes/phase-1-pilot.py` | `f091d0a1879f2a190d04b3d6a6fac270d3c5665b05d6950a371239d05ef06522` |
| `.planning/milestones/development-token-accounting/notes/phase-1-reach-start.json` | `3e2ae2e1d5d71396f4a60e05ae36af9cf24c5c1366ee9b3861db0d5edea231b9` |
| `.planning/milestones/development-token-accounting/notes/phase-1-spec.md` | `931c51754957bc323a3f2da81660874807fec064007ca022f04a09edfe037ae2` |
| `.planning/milestones/development-token-accounting/notes/source-contract.md` | `b5c7a1ba2b792e05dc144d116a5ed61b9d88e234bec7d2f7fb9e8e8f3f61dfb4` |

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
