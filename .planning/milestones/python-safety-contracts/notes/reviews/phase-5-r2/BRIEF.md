# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Review Phase 5 against its approved spec and round 1 findings. Are the evidence, denominators, direct-child boundary, allocation limits, and rollout defensible for downstream documentation? The repair is bd1be89. Use only the disclosed files and local read-only tools.

## The change under review

The work from `f6fef04` to the working tree at `bd1be897d02c`. Its diff is `.planning/milestones/python-safety-contracts/notes/reviews/phase-5-r2/diff.patch`.
- new: .planning/milestones/python-safety-contracts/notes/phase-6-spec.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/python-safety-contracts/notes/reviews/phase-5-r1/BRIEF.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/python-safety-contracts/notes/reviews/phase-5-r1/FINDINGS.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/python-safety-contracts/notes/reviews/phase-5-r1/brief.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/python-safety-contracts/notes/reviews/phase-5-r1/diff.patch (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/python-safety-contracts/notes/reviews/phase-5-r1/review.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/python-safety-contracts/notes/reviews/phase-5-r1/run.json (not tracked yet, so not in the diff: read it whole)

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/python-safety-contracts/notes/reviews/phase-5-r2/diff.patch` | `7e8a62c23700f84d39a473988fe38d3181de73a95c457e17ef8862518e3814a6` |
| `.planning/milestones/python-safety-contracts/notes/phase-5-natural.json` | `ebd1121e4d57a3a9ae0913112bd7c1f7258c70b7fa14388598cbeaf054b84725` |
| `.planning/milestones/python-safety-contracts/notes/phase-5-pilot-summary.md` | `02101e3c9f6f1a94d7ec5a5d564170ac8467c1064ef87900eba255fdf39dc46a` |
| `.planning/milestones/python-safety-contracts/notes/phase-5-pilot.json` | `fdef1bfc33a0c7275747c4fbb586ebfd41f3f3af2d707d8d9ab90f0d3002ec76` |
| `.planning/milestones/python-safety-contracts/notes/phase-5-reach-report.json` | `043123b40d1e5b8c5bfac3eb17ef99fc3e98c11ece88e76ca985e783c97c80b6` |
| `examples/python-safety/README.md` | `188a77ea8f74ee87e2f7de7aec5254d03a9a1e5a4f6825233021f5cc41b21683` |
| `examples/python-safety/pilot.py` | `faedd441f63f06314ebf443557b72e849610e6d20d5fd2e5e87036f2443b32fc` |
| `examples/python-safety/workloads.py` | `a70c3ff8c4ab97de6d49dae6b94a716b7b4d75325522ff1812ffb8c0ba7199ee` |
| `.planning/milestones/python-safety-contracts/notes/phase-6-spec.md` | `f23c6fa5eebd37f6edd11c5dcc10e8756ee1f91e870822032764111a695a8779` |
| `.planning/milestones/python-safety-contracts/notes/reviews/phase-5-r1/BRIEF.md` | `7cde198b4cef0eaf5eee400004a3f76a91d1687f4e0b1520df23dbb58945b944` |
| `.planning/milestones/python-safety-contracts/notes/reviews/phase-5-r1/FINDINGS.md` | `526acfb265660d4f242ff6dd5e776c63c108cfde13052bc38a8a537d695f46d7` |
| `.planning/milestones/python-safety-contracts/notes/reviews/phase-5-r1/brief.json` | `29d51637d7d435458fb4218bcea60eb993f3a442ed4908e1101cde7ed33b5698` |
| `.planning/milestones/python-safety-contracts/notes/reviews/phase-5-r1/diff.patch` | `7c25823738e614f7beabbc6b00a182a5726ce1cf4d79c24326be3e87b03d76ff` |
| `.planning/milestones/python-safety-contracts/notes/reviews/phase-5-r1/review.md` | `95f16c9a9f4d1acc42d39ee397a21df8ff835ad6d52f9cb2b4e114a14cfb8997` |
| `.planning/milestones/python-safety-contracts/notes/reviews/phase-5-r1/run.json` | `9d3c93dcb2cf98d46969fe668902985c27bc7fbcf0eabe5cf1af8288b31ee94b` |
| `.planning/milestones/python-safety-contracts/notes/phase-5-spec.md` | `7e41e136819e667486c3e2e74819ec6c485d95a3633b3cb450f4ae76fc39b08e` |
| `tests/test_python_safety_workloads.py` | `d5f693fee24fd92eb23ed8fd4aeb732d443f888447754376770917d80f5aa56d` |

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
