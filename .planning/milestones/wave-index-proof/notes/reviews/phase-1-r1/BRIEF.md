# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Does this diff admit anything other than a valid refreshed component index proof into a wave, or break replay of waves accepted earlier? Try to refute both. Check milestone_execution.py inspect, packet and project_checks, INDEX_FILES in phase_tool.py, and whether each test can fail for its stated reason. Generated copies under plugins/ need no separate review.

## The change under review

The work from `origin/main` to the working tree at `7c57c0cd099b` with uncommitted changes. Its diff is `.planning/milestones/wave-index-proof/notes/reviews/phase-1-r1/diff.patch`.
- new: .devtools/components/decisions/9f8559db1f824a39a8363e3ee2f01290.json (not tracked yet, so not in the diff: read it whole)
- new: .devtools/components/receipts/531a05b4c54949a79ac82ffb547c3085.json (not tracked yet, so not in the diff: read it whole)
- new: .devtools/components/receipts/82a0a48ca4a74b77947637c5f9b5c8d7.json (not tracked yet, so not in the diff: read it whole)
- new: .devtools/components/receipts/c9d496036fb04bd4acccb52dfeaecaa4.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/wave-index-proof/notes/phase-1-spec.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/wave-index-proof/notes/wave-index-proof-plan.md (not tracked yet, so not in the diff: read it whole)
- new: tests/test_wave_index_proof.py (not tracked yet, so not in the diff: read it whole)

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/wave-index-proof/notes/reviews/phase-1-r1/diff.patch` | `22f96298a5ab7b28bdfd727ad4737eccbbd016bdb0c6bf684cd32c4f7d9360d4` |
| `.devtools/components/COMPONENTS.md` | `5cb8f844e84921331b6e2cd916035eda9fc4b2b47c49386d2a433acc3807c144` |
| `.devtools/components/modules/skills.md` | `86e405ac7e8e4e9817f43539ddda14b6234235e5ae58f6ce37b49b919d88e478` |
| `.devtools/components/verification.json` | `5b0a98124d15f5c9209396f0e6f213a83979d572a4a0347834495508414f1ea8` |
| `devtools/PLUGIN_VERSION` | `d5d1d767be9218f02ebda081a83a2b2fede85055e910e5a94a09329966486fcc` |
| `docs/milestone.html` | `383b1416145130cdb9fe70cac77f48133d5c30417c311e7bfe45c1784b9374d5` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `6daee1e63d4cd0dff3bdec8992dc3d472e5d7e2e5b8a512b8c00007f5d7856ae` |
| `plugins/dvtm/skills/commit-checks/references/phase_tool.sha256` | `3b0a4b57df5bc9bc76a4116e8ecc440d66d6983a1275346440c52c8f13c14341` |
| `plugins/dvtm/skills/process-milestone-phase/SKILL.md` | `114ed1d2e64bfa0c0e7ba77b5ddf52e2d612213277ea622fab709c42adb1ec37` |
| `plugins/dvtm/skills/process-phase/scripts/milestone_execution.py` | `8c64cb0f26333aead42975637210849c4fe092c46d3abc0b2c86c7d6c299f07d` |
| `plugins/dvtm/skills/process-phase/scripts/phase_tool.py` | `e40b46daf4fca7c5c7608af30c9925308f6636874763c9ffe99955411e9704a9` |
| `plugins/dvtm/skills/process-roadmap-phase/scripts/milestone_execution.py` | `8c64cb0f26333aead42975637210849c4fe092c46d3abc0b2c86c7d6c299f07d` |
| `plugins/dvtm/skills/process-roadmap-phase/scripts/phase_tool.py` | `e40b46daf4fca7c5c7608af30c9925308f6636874763c9ffe99955411e9704a9` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `2b7d2370cd6b0f9da39fdcfa1b7d2692ed898b8371f303630a7a675047ef269d` |
| `plugins/dvtp/skills/commit-checks/references/phase_tool.sha256` | `3b0a4b57df5bc9bc76a4116e8ecc440d66d6983a1275346440c52c8f13c14341` |
| `plugins/dvtp/skills/process-milestone-phase/SKILL.md` | `003c03531f79f657431ad9a5386165505a86fea3df44b83bf8c8c5d6928ce00e` |
| `plugins/dvtp/skills/process-phase/scripts/milestone_execution.py` | `8c64cb0f26333aead42975637210849c4fe092c46d3abc0b2c86c7d6c299f07d` |
| `plugins/dvtp/skills/process-phase/scripts/phase_tool.py` | `e40b46daf4fca7c5c7608af30c9925308f6636874763c9ffe99955411e9704a9` |
| `plugins/dvtp/skills/process-roadmap-phase/scripts/milestone_execution.py` | `8c64cb0f26333aead42975637210849c4fe092c46d3abc0b2c86c7d6c299f07d` |
| `plugins/dvtp/skills/process-roadmap-phase/scripts/phase_tool.py` | `e40b46daf4fca7c5c7608af30c9925308f6636874763c9ffe99955411e9704a9` |
| `skills/milestone/process-phase/SKILL.md` | `6c181820b3ff3d1b23033dcf7bd6fef87289e7e1faaf737846838991392aa3bf` |
| `skills/phase/process-phase/scripts/milestone_execution.py` | `8c64cb0f26333aead42975637210849c4fe092c46d3abc0b2c86c7d6c299f07d` |
| `skills/phase/process-phase/scripts/phase_tool.py` | `e40b46daf4fca7c5c7608af30c9925308f6636874763c9ffe99955411e9704a9` |
| `tests/fixtures/plugin-parity/documents.json` | `ae3aa3e40d6954e3399eab52368a864f0202f64cdaa8aa9507281a67e5339291` |
| `tests/test_tools.py` | `ddd2dabc2d4de2d6d4fa05a1981d8be9f868ce2a5fb6341fc31bbac2d1799c57` |
| `.devtools/components/decisions/9f8559db1f824a39a8363e3ee2f01290.json` | `91ea9bd3e90e1fd9814662cbbc54283a7c8e7c75eba6ed4771f454bd0d2b8f33` |
| `.devtools/components/receipts/531a05b4c54949a79ac82ffb547c3085.json` | `a5ff630cbc4b98451906a9626935ef1527695adeb762ea14103ffe2050e47d62` |
| `.devtools/components/receipts/82a0a48ca4a74b77947637c5f9b5c8d7.json` | `40230f61dc5816ceac287b42f898a333e87adc53588eec7e66a01a6e08c0c5eb` |
| `.devtools/components/receipts/c9d496036fb04bd4acccb52dfeaecaa4.json` | `9a99ef2be04040363371d5c904e907fe534606cef75e5d81280926cd5fd05166` |
| `.planning/milestones/wave-index-proof/notes/phase-1-spec.md` | `3993fcc97986ac0c5d8a1cebe01cef01695448197175861b20fb7852d30533f0` |
| `.planning/milestones/wave-index-proof/notes/wave-index-proof-plan.md` | `5a01e2571eb133efe672079cf5933c60fbc70d20c75144da7425651c78f0e645` |
| `tests/test_wave_index_proof.py` | `fea48c32b9facc041425f8882ff5d17cc8497a5b0cf0340e92520dbeab58d708` |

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
