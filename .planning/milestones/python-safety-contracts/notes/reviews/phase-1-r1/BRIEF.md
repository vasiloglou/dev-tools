# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Independently review the Phase 1 product changes and locked cases S1–R4. Can a corrupt receipt still escape from a public command, or can report publication change the previous destination, leak a file, or lose an existing contract? The plan amendment is a separate review; judge Phase 1 only.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. C1: both reproduced failure paths are repaired through their public commands with baseline cases and healthy controls.

## The change under review

The work from `92c5717` to the working tree at `92c571750ad5` with uncommitted changes. Its diff is `.planning/milestones/python-safety-contracts/notes/reviews/phase-1-r1/diff.patch`.
- new: .planning/milestones/python-safety-contracts/notes/reviews/plan-r5/BRIEF.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/python-safety-contracts/notes/reviews/plan-r5/FINDINGS.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/python-safety-contracts/notes/reviews/plan-r5/brief.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/python-safety-contracts/notes/reviews/plan-r5/review.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/python-safety-contracts/notes/reviews/plan-r5/run.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/python-safety-contracts/notes/reviews/plan-r6/BRIEF.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/python-safety-contracts/notes/reviews/plan-r6/FINDINGS.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/python-safety-contracts/notes/reviews/plan-r6/brief.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/python-safety-contracts/notes/reviews/plan-r6/review.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/python-safety-contracts/notes/reviews/plan-r6/run.json (not tracked yet, so not in the diff: read it whole)

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/python-safety-contracts/notes/reviews/phase-1-r1/diff.patch` | `ea9424d48f55d7fff6ea26fb6615884978418075839f516a7025be1e8e98a064` |
| `.devtools/components/modules/_root.md` | `ee10896c04484fc22c4f4a9eeb2d098ccbbb2567aed37e5084a79041c604c8c4` |
| `.planning/milestones/python-safety-contracts/notes/python-safety-contracts-plan.md` | `5ee74dcf3b63e064792b92d0254dc52b81d7ae1a12681ed701873fae75478192` |
| `devtools/PLUGIN_VERSION` | `286efde49a317bfa3895b15a1e782bc090c5ba40f71ca0f9c6eaae470d1dfb68` |
| `devtools/sync.py` | `70df4dd49851d75c32f1750f0c1c4ada905a94db404e2f59ca76d45e6e5573ae` |
| `docs/adopt.html` | `3e2aefeb481b5c95fe6bd4bb027e398c227344794ff7d0d9956481640267d2c6` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `98fe84ca20ed9113c06e613dae7eab2cfc75836baea9c74c34a408905580359a` |
| `plugins/dvtm/skills/commit-checks/scripts/reach_gate.py` | `fd3dedef1e84f46b6dfd1ee9bb3a72c224850cfaf40e4c71ffe8fe9a6120010b` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `b386081e37f192e69407569c19968d4a96df2b4e613700e57c87f3ed2d7d5f08` |
| `plugins/dvtp/skills/commit-checks/scripts/reach_gate.py` | `fd3dedef1e84f46b6dfd1ee9bb3a72c224850cfaf40e4c71ffe8fe9a6120010b` |
| `skills/commit-checks/scripts/reach_gate.py` | `fd3dedef1e84f46b6dfd1ee9bb3a72c224850cfaf40e4c71ffe8fe9a6120010b` |
| `.planning/milestones/python-safety-contracts/notes/reviews/plan-r5/BRIEF.md` | `dfc45f4378ee859836f0e6f128dd7dedf39dee9a650cf74a2e3ddc0e4d4d4570` |
| `.planning/milestones/python-safety-contracts/notes/reviews/plan-r5/FINDINGS.md` | `e4de1d3052a7d58436903459c7995b71859d5abbdf643328a4ed6375f4527530` |
| `.planning/milestones/python-safety-contracts/notes/reviews/plan-r5/brief.json` | `d65c37fc2889071cad11c00ef87bbef7261fe678f38203d667928fc42750850e` |
| `.planning/milestones/python-safety-contracts/notes/reviews/plan-r5/review.md` | `6bc252bd8c31f963e555039a333825a89f1c0fc1c08b9e556a7afc02d2a6fdac` |
| `.planning/milestones/python-safety-contracts/notes/reviews/plan-r5/run.json` | `1dbbc8c09f51e7f7710bfc727b12ec786b6d3c49bf44841c46cd04818ce6e6d7` |
| `.planning/milestones/python-safety-contracts/notes/reviews/plan-r6/BRIEF.md` | `c2a3e41e88b48ea953839ed37e48f816771e70ba495f84d1c5db6c7d8d6b35f5` |
| `.planning/milestones/python-safety-contracts/notes/reviews/plan-r6/FINDINGS.md` | `3e3e3fa8a78a6462982fcddaf04990b34744c97dfd8a7a88f08211447af12cde` |
| `.planning/milestones/python-safety-contracts/notes/reviews/plan-r6/brief.json` | `9ef4103d15bd0c1db6946caece12606669244669546786bd6048a3dc887b48bb` |
| `.planning/milestones/python-safety-contracts/notes/reviews/plan-r6/review.md` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `.planning/milestones/python-safety-contracts/notes/reviews/plan-r6/run.json` | `cc74215240dd649c43d15f1ead6a48c7fb43edc503fd4630cfbde71035c2fdcc` |
| `.planning/milestones/python-safety-contracts/notes/phase-1-spec.md` | `cc29d833ad3885fa5ed7339939580a762fc69930515f3e8d9bc4d7a3a09b8540` |
| `.planning/milestones/python-safety-contracts/notes/phase-1-corpus/answers.md` | `1f8e5a1c02965e8ead84299725a51d25f72e7fa3a3655ed1e812689e2bfa2d69` |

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
