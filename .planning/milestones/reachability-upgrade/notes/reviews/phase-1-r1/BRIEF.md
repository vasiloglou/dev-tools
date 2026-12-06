# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Review the read-only inspector against the approved phase 1 contract. Prioritize reproducible false-ready, root-binding and false-negative findings; distinguish phase 2/3 concerns.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. The inspector checks committed regular files against independent released bytes, evaluates both revisions and preserves the project.

## The change under review

The work from `049891d` to the working tree at `049891de9192` with uncommitted changes. Its diff is `.planning/milestones/reachability-upgrade/notes/reviews/phase-1-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/reachability-upgrade/notes/reviews/phase-1-r1/diff.patch` | `1b74e5b1c0ee85094622716940575aa32cb56fe44d2bfe1e0dad091bd2bb1f5b` |
| `.devtools/components/COMPONENTS.md` | `a35eabafa1f88b52949de4d933b22fc6c74ea7b2c1f6f04d6652476bb9c4882c` |
| `.devtools/components/decisions/1521b6bd611c4ca6858cb62eb4d5c15a.json` | `a73611f460a480845cd39ea0762de4b5cc3336673284c25b60c2211299fb6add` |
| `.devtools/components/modules/_root.md` | `e017bdb3f3f5a4006f9ac0a70bce2b3335e84139c038226fd9e34da2a39c6bbc` |
| `.devtools/components/modules/skills.md` | `872dae20b159e604b19e15bfd208fd40019ac22dd07a00850416289b67318b1d` |
| `.planning/milestones/reachability-upgrade/notes/phase-1-start.json` | `9834e661462b2e467c70a8f8e01ef4c861287cd03f2a6763be1fecd7d689ec4f` |
| `devtools/PLUGIN_VERSION` | `339576cb65d219c73663037939204654d18f39683f3b38ed72ecd3edba722f57` |
| `devtools/build_plugins.py` | `4e6e70cf47effa242b2d2a4002b4d366b51471a8ecb2e28e79e2e3aca2e1f512` |
| `docs/adopt.html` | `6147fb6c7a0d64d2b9481ee3f8a3a140a55e195525cf8d5ff8edec39fd78a8ae` |
| `plugins/dvt-milestone/.claude-plugin/plugin.json` | `8b921ced8f8d4cc2865a946c05c3fd7dd1438741861b0e005f92389ec7515e59` |
| `plugins/dvt-milestone/skills/commit-checks/references/components-check.yml` | `d0ede0c38babb4852329351d3487fc6617f33992bd709e0063dec6f0d13a17cf` |
| `plugins/dvt-milestone/skills/commit-checks/scripts/reach_gate.py` | `99c46e6261833853edb84d1b21c245307f828154457e8f20e4b9a194b374df14` |
| `plugins/dvt-milestone/skills/commit-checks/scripts/reach_upgrade.py` | `3baa86bcf5a3fbef3093116dadcdf1306d470e1937ec3620ba246d7cc7b4129c` |
| `plugins/dvt-phase/.claude-plugin/plugin.json` | `baa454e77fd14590f0c24230f0605cbd7d26e7c53918a8bbb96b1e78efcc2273` |
| `plugins/dvt-phase/skills/commit-checks/references/components-check.yml` | `d0ede0c38babb4852329351d3487fc6617f33992bd709e0063dec6f0d13a17cf` |
| `plugins/dvt-phase/skills/commit-checks/scripts/reach_gate.py` | `99c46e6261833853edb84d1b21c245307f828154457e8f20e4b9a194b374df14` |
| `plugins/dvt-phase/skills/commit-checks/scripts/reach_upgrade.py` | `3baa86bcf5a3fbef3093116dadcdf1306d470e1937ec3620ba246d7cc7b4129c` |
| `skills/commit-checks/scripts/reach_gate.py` | `99c46e6261833853edb84d1b21c245307f828154457e8f20e4b9a194b374df14` |
| `skills/commit-checks/scripts/reach_upgrade.py` | `3baa86bcf5a3fbef3093116dadcdf1306d470e1937ec3620ba246d7cc7b4129c` |
| `tests/test_reach_upgrade.py` | `7846ee302077d1114ef0325aff7de9e1860e9bb926ec8b099306522d857cc405` |
| `.planning/milestones/reachability-upgrade/notes/phase-1-spec.md` | `13f8bb17cbd58b47a7796462d58dd69906865ca7c22e29d421f9936963b90737` |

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
