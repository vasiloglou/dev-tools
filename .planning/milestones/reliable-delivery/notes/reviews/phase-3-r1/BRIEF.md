# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

The diff should: compile the usage reader's two decision tables only after the installed GND revision matches the pin; bind models, evaluator, revision and results in one manifest; render every path from it; let a valid manifest build without GND, also in a source-only export with no .devtools folder; refuse a damaged, stale or missing manifest, an edited table and an unverifiable GND before anything is written; keep repeated builds byte identical. Is there any manifest content, folder layout, GND installation or edit order for which a build or --check exits 0 with a wrong or unverified table, writes a partial result, or refuses a valid tree? Does each test fail when its rule is bypassed? Is the contributor text true? Report wrong behavior with a reproducer first, then missing coverage.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. A build with a valid manifest never runs GND.
- C2. Every refusal leaves all files unchanged.
- C3. Usage accounting is unchanged: only the reader's stamp line differs.

## The change under review

The work from `ba0c9c9b` to the working tree at `2e64a2aba7f9`. Its diff is `.planning/milestones/reliable-delivery/notes/reviews/phase-3-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/reliable-delivery/notes/reviews/phase-3-r1/diff.patch` | `437e71d1d1d165a68770bc3b85610ba4167936c7bdfd6b53176d11f594877f88` |
| `.devtools/components/COMPONENTS.md` | `f44260d605aff7eab29de486af3753d34327d986ef9c67ed971c5a70051b08a2` |
| `.devtools/components/graph.md` | `06edb5fba833d2dbff60f0f79fc4e3b1a73b8020d0307f5223ce4d2d056f2c4a` |
| `.devtools/components/modules/_root.md` | `d7ed072949b9fe921acee54a34130c6df38fffa6546d81af71785a46c96cb63e` |
| `.devtools/components/verification.json` | `754e4d37a91e960582d76bf05d31104a32cf04ced26f35f157425a1a434e7141` |
| `.devtools/reach-evidence.json` | `8d8c071bd048eeb9a3d9894c28fd0aa0ec33b492f356fe7ed5272ec33c7e7b1e` |
| `.planning/milestones/reliable-delivery/notes/phase-3-model/model.orm.yaml` | `5b64fb0abf430004bf1df7de3644048613212c182e6e9f96cafcf1ed652f32e4` |
| `.planning/milestones/reliable-delivery/notes/reach-start-phase-3.json` | `57b998808fca1154ea1542f5f145bce814e92332a08ae8cdc086c4a9ede7a76f` |
| `CONTRIBUTING.md` | `0288d53effefbc78902203d955a33a9d6172ad0d8e7e8b80facab0b9acd8afc6` |
| `devtools/build_plugins.py` | `5c19c7cbb0e3c032fc8dc54d6838db80cad06ce9fc7b72c227616e0a864b9a25` |
| `plugins/dvtm/skills/coders/scripts/usage_accounting.py` | `4f6a6185f001703d038620594d8037d5b715722bb9e5584065cb29ecd612a4ed` |
| `plugins/dvtp/skills/coders/scripts/usage_accounting.py` | `4f6a6185f001703d038620594d8037d5b715722bb9e5584065cb29ecd612a4ed` |
| `skills/coders/references/gnd-decisions.json` | `854ac48a28e77475ef6e1f163852a9455550289e6057ad434c03aeeb9449a028` |
| `skills/coders/scripts/usage_accounting.py` | `4f6a6185f001703d038620594d8037d5b715722bb9e5584065cb29ecd612a4ed` |
| `tests/test_plugins.py` | `77be8adcfa369c3d0154e5ca68b10fe0545f5ab28832a0af224e870acf56fe0e` |
| `tests/test_release_plugins.py` | `db6c8ccd806eab379ee742e2c624148ff006227223e9234444a4ef0f87cad9eb` |
| `.planning/milestones/reliable-delivery/notes/phase-3-spec.md` | `4d49210cfbdb53517c42fc0d09888eec224f7ac5ae0d5e8ca4bbc8f5410b1829` |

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

Form your initial opinion independently. Compare the diff with its approved baseline.
For each material new or changed decision, check the following evidence.

- GND-first. Name the decision owner and guarded rule for each changed public outcome.
  Trace facts to sources. Unless Legacy applies, compare the diff with the declarations
  even when checks are clean. Challenge a procedural claim. Flag an undeclared policy or
  ignored verdict with an input and consumer. For an external predicate, inspect the unsupported
  capability, input and result contracts, unavailable case, scoped ruling and regression.
- MVP-first. Identify the first real input, public action, expected output and checkpoint.
  Challenge each prerequisite with an omission result or a scoped constraint.
- Structured inputs. Follow the existing reader from source bytes to typed values
  and check each consumer for a second parse of rendered output.
- General repairs. State the failed invariant. Reproduce the original case, then vary
  a legal input with the model fixed. For a modeled decision, try a changed model
  with the original input fixed. Show which public result changes in each challenge.
- Reuse first. Name the existing component, the search or implementation evidence,
  and what the change reuses, adapts or adds.
- Executable evidence. Record independent expected and observed public outcomes for
  the allowed case, refusal and bypass control. Report missing proof, a second decision
  owner or a reproduced failure against the affected change in the existing ledger.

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
