# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Do the fixes close the four verified blockers from round one? Focus on the exact contract for dependency identity, replacement, retirement, and local transition proofs. Distinguish release blockers from hardening.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. A valid phase-start replacement must pass the independent prior transition investigation. An unchanged unrelated destination and a still-callable retirement are refused.

## The change under review

The work from `a87c6b8` to the working tree at `a87c6b8c1669` with uncommitted changes. Its diff is `.planning/milestones/reachability-evidence/notes/reviews/phase-2-r2/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/reachability-evidence/notes/reviews/phase-2-r2/diff.patch` | `affee40e5f8663de718fed623c68cc55808135d7bdb856c977220122387dea37` |
| `.devtools/components/COMPONENTS.md` | `deb1a39f8ed5cd9eed22e7c8a8fdf51cd96f7b2576954216e09a43b859e7b251` |
| `.devtools/components/decisions/3d17f98429a342b3a3e510009499f8b6.json` | `58f8905fc23d444d9282812326aaaab0ea6caf5bf7ba097c6f31f9a9d0690639` |
| `.devtools/components/modules/skills.md` | `a670df90a9c3013a8926199177860c8e731954096d0320351884bbc92ba56ed1` |
| `.devtools/components/receipts/8c20156202374d5b8c0096f137ff2bbf.json` | `5ab4c122ab4878db60b45060436700b98bc7daea88b92c1c27e0fe4a64e50919` |
| `.planning/milestones/reachability-evidence/notes/phase-2-approval.sha256` | `fac109b59829d284eb9e0936dafc171298a7d7fd28f8b7cfa20194cd595f3f3d` |
| `.planning/milestones/reachability-evidence/notes/phase-2-spec.md` | `e8af07d20bc875b0e22af7250dd0240106f1f4197b0ef4bffccd905e76d84a02` |
| `.planning/milestones/reachability-evidence/notes/reviews/phase-2-r1/BRIEF.md` | `c067238d094ef46fb7e48f2a4995c17ed91e54f3de11c0411f40981e25165225` |
| `.planning/milestones/reachability-evidence/notes/reviews/phase-2-r1/FINDINGS.md` | `d32e17c3e4b080fdf54e43b57a767ae9c4fe46c1154b365df005887ab58cae2a` |
| `.planning/milestones/reachability-evidence/notes/reviews/phase-2-r1/brief.json` | `1aa9c9e71f44aa48f9d8e8cfc73931e9636d805edbe804a146f725cb6446e7b8` |
| `.planning/milestones/reachability-evidence/notes/reviews/phase-2-r1/diff.patch` | `eb2c220ad98536cf76b3e4e660e9eadb0fb4efe239feb368f7e2ec485c6ee43a` |
| `.planning/milestones/reachability-evidence/notes/reviews/phase-2-r1/review.md` | `831cbed5115df8d2fea87efb6c405f714f8ec566798f55842dc1ae9ff8fd18ea` |
| `.planning/milestones/reachability-evidence/notes/reviews/phase-2-r1/run.json` | `6e2494245064e5e9408c7fb1fbaa6103fd4d68dd696464d613a15f2eaeb8ecac` |
| `devtools/PLUGIN_VERSION` | `8f84ade2d56d086e8307558b6e50be1c3bf36534e464e9d9f58942e6a37e2d4c` |
| `docs/adopt.html` | `95f680530983fb5fc880c2dac9f57dfb6f9e7c1e0447256971b9d039b4ff5ebe` |
| `plugins/dvt-milestone/.claude-plugin/plugin.json` | `7d29ce475209ec5cdb0fb0cec92711a9b2c788ab3a4c896256b094d3fa4d236a` |
| `plugins/dvt-milestone/skills/commit-checks/scripts/install.py` | `c5ebf0225ba7d9fef02056dd3e340bb4b6ed2e31a1c6aa3568552b62d625f316` |
| `plugins/dvt-milestone/skills/commit-checks/scripts/reach_evidence.orm.json` | `864ff776cbd6bf5fa2bc392300213652ac9dccf0e7f73ac637be87214c2f41a3` |
| `plugins/dvt-milestone/skills/commit-checks/scripts/reach_evidence.py` | `2dcd4be7935f2d94edc3e3c9db45252015ff81e909898684128718159e0dc1bb` |
| `plugins/dvt-milestone/skills/commit-checks/scripts/reach_probe.py` | `e31d3505563e06d13c7652390aec6da4a493abfef4dd92c28f2a348453160fe5` |
| `plugins/dvt-milestone/skills/components/scripts/python_reach.py` | `6ac35e862e48ac213cb8d4db58ff986301a99ac5b76c0c10d36e764d41050bfa` |
| `plugins/dvt-phase/.claude-plugin/plugin.json` | `5b6c460530621355a03aab150ba9f8699cd846f77d5703da30f33df9ea207291` |
| `plugins/dvt-phase/skills/commit-checks/scripts/install.py` | `c5ebf0225ba7d9fef02056dd3e340bb4b6ed2e31a1c6aa3568552b62d625f316` |
| `plugins/dvt-phase/skills/commit-checks/scripts/reach_evidence.orm.json` | `864ff776cbd6bf5fa2bc392300213652ac9dccf0e7f73ac637be87214c2f41a3` |
| `plugins/dvt-phase/skills/commit-checks/scripts/reach_evidence.py` | `2dcd4be7935f2d94edc3e3c9db45252015ff81e909898684128718159e0dc1bb` |
| `plugins/dvt-phase/skills/commit-checks/scripts/reach_probe.py` | `e31d3505563e06d13c7652390aec6da4a493abfef4dd92c28f2a348453160fe5` |
| `plugins/dvt-phase/skills/components/scripts/python_reach.py` | `6ac35e862e48ac213cb8d4db58ff986301a99ac5b76c0c10d36e764d41050bfa` |
| `skills/commit-checks/scripts/install.py` | `c5ebf0225ba7d9fef02056dd3e340bb4b6ed2e31a1c6aa3568552b62d625f316` |
| `skills/commit-checks/scripts/reach_evidence.orm.json` | `864ff776cbd6bf5fa2bc392300213652ac9dccf0e7f73ac637be87214c2f41a3` |
| `skills/commit-checks/scripts/reach_evidence.py` | `2dcd4be7935f2d94edc3e3c9db45252015ff81e909898684128718159e0dc1bb` |
| `skills/commit-checks/scripts/reach_probe.py` | `e31d3505563e06d13c7652390aec6da4a493abfef4dd92c28f2a348453160fe5` |
| `skills/components/scripts/python_reach.py` | `6ac35e862e48ac213cb8d4db58ff986301a99ac5b76c0c10d36e764d41050bfa` |
| `tests/test_reach_evidence.py` | `c52d95ba0b159d51e391a1a2fba737d75b7dc196353519fa31a3d0289447221b` |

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
