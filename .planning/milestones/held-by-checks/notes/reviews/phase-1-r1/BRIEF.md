# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Phase 1 of milestone held-by-checks makes the component index see one Python script running another (issue 39). Does the change do what the approved spec says, for the class of input and not only the cases in the tests, and what in it is wrong, missing, untested, slower than it need be, or in conflict with the spec, the skill text or the code around it? You may run the scripts and the tests read-only (for example in a temporary copy outside the repository).

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. run_loads reads every form the spec's section on what is read names (runpy, subprocess and os calls with the running interpreter, importlib, wrappers that pass a path through) and resolve_loads turns each into the right target file; a load it cannot read is reported as unread and never guessed, and no input makes it name a file the script does not run.
- C2. Name resolution is sound: a name is followed to its value only when it is bound exactly once in its scope; rebinding, deletion, augmented assignment, loops, comprehension targets, parameters, global and nonlocal, and shadowing by an inner scope all make it unreadable rather than wrong.
- C3. The generated runs and run_by lines, the authored also_runs line, the graph, the facts component_runs and module_runs with their evidence, the review groups, show, and the warning of changed for a new caller of a retired component agree with one another and with the spec, and validate refuses every bad also_runs the spec lists.
- C4. With no run-time load in a project, every command prints the same bytes and exits the same as the released script at tag plugins-v0.1.9, and an index written by that script is still accepted; a cache written by an earlier version is never read as this version's rows.
- C5. Each test added would fail if the behaviour it names were removed (notes/phase-1-red.txt shows them failing on the base code), and none is fitted to its examples in a way that lets a wrong implementation pass.
- C6. The skill text, the two reference pages and the two site pages say what the code does, and the project's own index (COMPONENTS.md, graph.md) is true of the code: components.rules does run components.index and phase.state, and the four loads review lists as unread cannot be read from the source.
- C7. A cold run of the check over this repository costs no more than about twice what it did before the change, and nothing in run_loads is quadratic in the size of a file.

## The change under review

The work from `dce37e4` to the working tree at `dce37e40a46a` with uncommitted changes. Its diff is `.planning/milestones/held-by-checks/notes/reviews/phase-1-r1/diff.patch`.
- new: .planning/milestones/held-by-checks/notes/phase-1-red.txt (not tracked yet, so not in the diff: read it whole)

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/held-by-checks/notes/reviews/phase-1-r1/diff.patch` | `ed0c28ec7c4da59607521d841b349e1a0c0ec113bc751432c2467bd46334fbc6` |
| `.devtools/components/COMPONENTS.md` | `94e54003d07fd8b760923e98e11ae11edb0fd2bba8d7f207bb31c503047d273f` |
| `.devtools/components/graph.md` | `01caa7800bec1d98dab5d9784855b7309596481253b274988ea40ef7e0fb7b70` |
| `.devtools/components/modules/skills.md` | `a7d45e22a6fe300ce47b46c9ea2bc562eb81656797104f7e47e811f86fc84b34` |
| `.planning/milestones/held-by-checks/notes/phase-1-spec.md` | `1806e35ac7a5c01bcee6d701214539cf440a922a97d4b658874e76a4f50be7b4` |
| `devtools/PLUGIN_VERSION` | `fecf23c4b3c2c29381d4c14cacb998939eb53f5791b99ab7e4e0bc7972c44524` |
| `docs/components.html` | `5eccfc310c5b9428faf59fa0e63c9a09719cedef12ed3e56311a910f6d90587a` |
| `docs/rules.html` | `8097859bd09af1fd67eb894eff15641b46823c412c0b2cb4b4dc4b0ebb43c0e3` |
| `plugins/dvt-milestone/.claude-plugin/plugin.json` | `239dad9b9aa62c1d690e55227fd76d5108cd353feee7063d0ac7674be7d16d9d` |
| `plugins/dvt-milestone/skills/components/SKILL.md` | `7e26c57c243967bd719392680abf5941f61abd9cce9fb07b504e0c79da11a9cb` |
| `plugins/dvt-milestone/skills/components/references/build.md` | `d8e682e7c23caa9d2405ee38f56b1441cbdf670131c35688039c637da45768be` |
| `plugins/dvt-milestone/skills/components/references/review.md` | `1452655f60221ada0bfc9b22e1d8dcc02f781075391c77d80f9e7bb8a5d3d49c` |
| `plugins/dvt-milestone/skills/components/references/rules.md` | `8587d31bcff56068c79263fe4469e2273e1c33cb07da762d44d481f1ce60579a` |
| `plugins/dvt-milestone/skills/components/scripts/components_index.py` | `673288eb0c5ccceee48a852d0d1345cbe6f1b72a8b245dc3cca4fc880334c7cd` |
| `plugins/dvt-phase/.claude-plugin/plugin.json` | `d644144ec869c26f063279fac62d3a04230add0f8b1c6bed5182d93d56beed4e` |
| `plugins/dvt-phase/skills/components/SKILL.md` | `443f280baac83750df141995d4542b1ab26d37ad0b8452c73b26c07ab8fad194` |
| `plugins/dvt-phase/skills/components/references/build.md` | `d8e682e7c23caa9d2405ee38f56b1441cbdf670131c35688039c637da45768be` |
| `plugins/dvt-phase/skills/components/references/review.md` | `1452655f60221ada0bfc9b22e1d8dcc02f781075391c77d80f9e7bb8a5d3d49c` |
| `plugins/dvt-phase/skills/components/references/rules.md` | `8587d31bcff56068c79263fe4469e2273e1c33cb07da762d44d481f1ce60579a` |
| `plugins/dvt-phase/skills/components/scripts/components_index.py` | `673288eb0c5ccceee48a852d0d1345cbe6f1b72a8b245dc3cca4fc880334c7cd` |
| `skills/components/SKILL.md` | `406e7ae315fe010c77d9d491ca618b255ce4709303f6bc6c271e5a643a67caea` |
| `skills/components/references/build.md` | `559dc4642e679906471af0115cbf12705efbf0cefa3cbdbf880fe46d2dab1ce0` |
| `skills/components/references/review.md` | `fd8056656cc0a6f04ebc385ea41c3b4e2732c3a9a3eea8569d461110719d7741` |
| `skills/components/references/rules.md` | `58d4d6cc51b4faaceed5f9a410229e09e0145cf7519e4d7fd71224a40dc37458` |
| `skills/components/scripts/components_index.py` | `673288eb0c5ccceee48a852d0d1345cbe6f1b72a8b245dc3cca4fc880334c7cd` |
| `tests/test_index_cache.py` | `39f5235f9c2c902c64ba8932d467c2cb82e3f2a150646423076e52c1ed162276` |
| `tests/test_own_index.py` | `a5ea90a812a272d061540526d8e61f4845fbca37a6a1fb61c2a469509c976fa0` |
| `tests/test_tools.py` | `5101d15941f8a63a78e6b80df9628e59bf23afa9bfdf64ddf37e63b746476f03` |
| `.planning/milestones/held-by-checks/notes/phase-1-red.txt` | `03df9d8acb1db3b5502c459b7cf65de34f9846392ba8633facc6cd8ddb16b845` |
| `.devtools/project.md` | `407c6dab4a56b6276f17e18efce48b831b35eb7d5b9d92271ebb6a2e64546ca6` |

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
