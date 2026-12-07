# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Which valid commit or module-fact cases, if any, fail the approved capability and ownership outcomes?

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. The normal staged and committed checks rank a prior counterpart in the same component and leave an unrelated edit below threshold without adding a blocking verdict.
- C2. The configured GND example accepts a direct write from its owning component and rejects the same write from another component.

## The change under review

The work from `0b08a4b` to the working tree at `0b08a4b69e8f` with uncommitted changes. Its diff is `.planning/milestones/reliable-phase-checks/notes/reviews/phase-4-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/reliable-phase-checks/notes/reviews/phase-4-r1/diff.patch` | `fcf616e237885d7024639cb4a9f6c9557ca51920d553c8ff761b7fb8294bfcd9` |
| `.devtools/components/COMPONENTS.md` | `8076cec19b9218d6b0ea7d2be4bf49dbd717dc188cb23e241dbf2d00eb784c0a` |
| `.devtools/components/modules/skills.md` | `edce4cdc9a261c8f3e909e75b7f17d42e9c461316d7e9067379ebace3c1ea35e` |
| `.devtools/reach-evidence.json` | `4a3727e1ff9966e829efa4f3f4d8e24cc7bcafbe6c1faf91aa86335764c21015` |
| `devtools/PLUGIN_VERSION` | `021a2d1e81aaab7dc8ba6a28db5f8398971078647e3869defe45ab6d628f8d22` |
| `docs/components.html` | `c03c5fffccdf1877f3adc5873c5fcc86d4b74395ceb65bbe99f4a67bcf550d46` |
| `examples/ledger-ownership.rules.json` | `853fd7c161eb7890ffc7a310d11a6562ec008f8cfb3a36049ce6693080dc7faa` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `c92f8d8bad96abbe370f8e513b43a60157cfa7e277757437ebe741a5929eb5ab` |
| `plugins/dvtm/skills/commit-checks/references/upgrade-prior.json` | `3f12dae3f5bffbcfd38cf9a27e421a0dc5897bddb4e96ecfecf52d74bb127954` |
| `plugins/dvtm/skills/components/SKILL.md` | `f3719affaa1fa4d74caec88d56d89356e8019ac451f8a3ac69b4e9b8811117b5` |
| `plugins/dvtm/skills/components/references/rules.md` | `ddabb6fdf4b0ed277d11ee93e928264b89b512f4fe1d61b064e184cd10f527c6` |
| `plugins/dvtm/skills/components/scripts/components_index.py` | `74622cbf8e41976b64a9c43d4b866bb07ae4504afca29adb85017bb5fe5a8991` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `c96f9ea9b0c577f90a5635c0658f1d91c252ba5d2990aa160b2107c54e757b69` |
| `plugins/dvtp/skills/commit-checks/references/upgrade-prior.json` | `3f12dae3f5bffbcfd38cf9a27e421a0dc5897bddb4e96ecfecf52d74bb127954` |
| `plugins/dvtp/skills/components/SKILL.md` | `8cc717a61ecd3d26523007e8c408faf4b12f7fd8753f1ef642a6bcd2c6632af9` |
| `plugins/dvtp/skills/components/references/rules.md` | `ddabb6fdf4b0ed277d11ee93e928264b89b512f4fe1d61b064e184cd10f527c6` |
| `plugins/dvtp/skills/components/scripts/components_index.py` | `74622cbf8e41976b64a9c43d4b866bb07ae4504afca29adb85017bb5fe5a8991` |
| `skills/commit-checks/references/upgrade-prior.json` | `3f12dae3f5bffbcfd38cf9a27e421a0dc5897bddb4e96ecfecf52d74bb127954` |
| `skills/components/SKILL.md` | `b73a829e22515dfb3849878add8d3b378399d7d5b2864505a1a8d2f126fd3f1d` |
| `skills/components/references/rules.md` | `96868052ffd826a6866efffaac39af4f1c99a43b6345505fbe0c43c542ff3977` |
| `skills/components/scripts/components_index.py` | `74622cbf8e41976b64a9c43d4b866bb07ae4504afca29adb85017bb5fe5a8991` |
| `tests/test_commit_checks.py` | `e73a143cac23554ab3375e23013688b53cfc480bbc0ea7ed743cda8d5820c8a7` |
| `.planning/milestones/reliable-phase-checks/notes/phase-4-spec.md` | `2f65f12f8d897ea8097463d3537515a4debc9201601e35a8c6718857fa0ef953` |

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
