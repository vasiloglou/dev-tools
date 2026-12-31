# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Independent phase 4 diff review for #323. Part 1 is in phase_tool.py StageSnapshot.results. A phase completed under releases 0.3.21 to 0.3.26 has a version 1 proof and no objective report. The new tool called it pending. It now accepts the missing report on replay only, when every assigned proof is version 1. Look for any way that current work, or a version 2 phase, could reach this branch and pass without outcome evidence, in the milestone and the roadmap workflow, including attestation, completion, dependencies and close. Part 2 is in tests/test_objective_coverage.py. The three close tests now run their cases in separate processes. Compare the case lists before and after and look for a dropped case or argument, a swallowed failure, or shared state that makes parallel runs unreliable. The long close tests have not been run on this revision. They run once at close. Start each finding with a unique label in the form F1: description. If there are none say No findings.

## The change under review

The work from `3590931ca3c534c45adfb356db23f62a51572b83` to the working tree at `9e2077ed4708`. Its diff is `.planning/milestones/objective-coverage/notes/reviews/phase-4-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/objective-coverage/notes/reviews/phase-4-r1/diff.patch` | `6cfdd9a9b5296adf4a5bcdd66013d159f285be02089b1baa34eca484cb559aa4` |
| `.devtools/components/COMPONENTS.md` | `38506b3b3b79b6d1c7ecee613e60c9e07b0932e4bccc445b6bdce6ce15f74c1b` |
| `.devtools/components/modules/skills.md` | `8471c8eb56b0fff2d0ea74e957c7c8d548cf2e96588c6a238470db9de0e190dd` |
| `.devtools/components/verification.json` | `d7909fef754e13a258569bf64fd904b526dde86b3f2d4b56312aea595b6479cd` |
| `.devtools/reach-evidence.json` | `ce98de13fec768f51ae464206263e691d9044106fc6652192e84fe2061e6aaba` |
| `.planning/milestones/objective-coverage/notes/phase-4-REACH-START.json` | `d155adf4f086f75c493be781d1be5ae1f4d7535f72ea6d9fc3ec8d4b1d831325` |
| `.planning/milestones/objective-coverage/notes/phase-4-progress.json` | `867bec5a3304d832f061d77a85ca58b85d413453a84c980fddc6b0ad020e748c` |
| `devtools/release_plugins.py` | `0733ece35834489a81324b5c6838796d114a38964bea6d8ecab286cf410c8c3b` |
| `plugins/dvtm/skills/commit-checks/references/phase_tool.sha256` | `380e1560fe3ceb8cbc08b756aa77a441de3957246a5c3e5ff4397c17544cfcba` |
| `plugins/dvtm/skills/process-phase/scripts/phase_tool.py` | `af5b4471848e69c248d797fc115caeb0c8f204d5a90696e868a16df5e0f25211` |
| `plugins/dvtm/skills/process-roadmap-phase/scripts/phase_tool.py` | `af5b4471848e69c248d797fc115caeb0c8f204d5a90696e868a16df5e0f25211` |
| `plugins/dvtp/skills/commit-checks/references/phase_tool.sha256` | `380e1560fe3ceb8cbc08b756aa77a441de3957246a5c3e5ff4397c17544cfcba` |
| `plugins/dvtp/skills/process-phase/scripts/phase_tool.py` | `af5b4471848e69c248d797fc115caeb0c8f204d5a90696e868a16df5e0f25211` |
| `plugins/dvtp/skills/process-roadmap-phase/scripts/phase_tool.py` | `af5b4471848e69c248d797fc115caeb0c8f204d5a90696e868a16df5e0f25211` |
| `skills/phase/process-phase/scripts/phase_tool.py` | `af5b4471848e69c248d797fc115caeb0c8f204d5a90696e868a16df5e0f25211` |
| `tests/test_objective_coverage.py` | `d73c96670b382c1559d2ef8d5992f7339325e72b74da0c5f931feff9e0278f09` |
| `tests/test_objective_repairs.py` | `73ad6c6e1e323e7c10841b70b2b150f6f91b95f17d02c41329a311fac1928297` |
| `.planning/milestones/objective-coverage/notes/phase-4-spec.md` | `b116c10205420a655665b9f72fc4effc297de3ecd664ec9db7f18608ff2d7b47` |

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
