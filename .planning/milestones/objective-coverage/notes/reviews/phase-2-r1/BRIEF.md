# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Independent phase 2 diff and refactoring review under #323. Read the approved phase 2 spec, cases and plan. Do actual stage observations and output checks flow into milestone attestation and replay and roadmap completion in both installations? Assess implementation, evidence, trust boundaries and compatibility. Identify concrete defects and distinguish blockers from optional hardening. The project accepts manually reported observations like existing verification gates. Phase 3 owns scope-change rulings and close. Read only. No tests, commands executing reviewed code or builds on this Mac. Never write temporary files. Use unique explicit IDs F1. F2. etc at the start of a line exactly once per current finding. No other lines or bullet items beginning with finding IDs, including references to past rounds. End with one VERDICT line.

## The change under review

The work from `a8f0900e31c1b191bab0bd4d1120a688402efe87` to the working tree at `cc2fb9522617`. Its diff is `.planning/milestones/objective-coverage/notes/reviews/phase-2-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/objective-coverage/notes/reviews/phase-2-r1/diff.patch` | `3b4e31c98d1acbc83d797aa50154ac94b282833439c5f250d3518ee727f91ad3` |
| `.devtools/components/COMPONENTS.md` | `ce66435ea73fa1f1004a286363e018b11a692c17540508a08b6a5e3cf5edffbf` |
| `.devtools/components/modules/_root.md` | `6142f6bd47020f0479b84dc6ac48ac45cd604e8ab1614590462fe82069bda10c` |
| `.devtools/components/modules/skills.md` | `420bb77b83fd847537ee52fed8c8c3cf941890d963d4aed7ad069572fefb13d8` |
| `.devtools/components/verification.json` | `96cc81a9abc453bb8af9b02604189610dd9989b4883460a523d68e0239ed47f2` |
| `.devtools/reach-evidence.json` | `12a6d9642f54ee9facdf45f7ab5154f87efaabb5d150befbc8f772158debb2ea` |
| `.planning/milestones/objective-coverage/notes/phase-2-REACH-START.json` | `fe0a09b5ca4295fa0c1f7bd101b041e19be86cc177bfe4bc345ce10f6bf28594` |
| `.planning/milestones/objective-coverage/notes/phase-2-progress.json` | `eb458022d059dbd9d3d002bb9c9f0d3b9acf78f13d6b3d5047c0b0d815bbe9f8` |
| `devtools/plugin_parity.py` | `89b256d15363bd1d97f4eb1b4cd9a7925909fd0e9841bf8d35a20f549720a82d` |
| `docs/milestone.html` | `d30d1e15633097d799fba103eef14824d418982a9b05516502b81cce16e72517` |
| `docs/phase.html` | `0d64f5d5818c8c295c1b5cd69b98729dee718251e68b51ad882cd90b12a9a1f1` |
| `plugins/dvtm/skills/coders/scripts/usage_accounting.py` | `098d327351fae6e378f7135b299e86d0dd4eefe4ad9b48c8950b5b7b8a187761` |
| `plugins/dvtm/skills/commit-checks/references/phase_tool.sha256` | `4d42a6aaab4f1587996f5c7452cb7c39604973f6774b7a03fee2224174402f4a` |
| `plugins/dvtm/skills/components/references/phase-prerequisite-rules.json` | `8c4958f3fe1f9e86437e63aab8542113fdee94f962fbcfb091ff607f19bc81ad` |
| `plugins/dvtm/skills/components/scripts/rules_check.py` | `a473a83ab0e103e41d156b598f91e1afc6b672be029f93a66c715d5b710e5e80` |
| `plugins/dvtm/skills/process-milestone-phase/SKILL.md` | `9a09f734fb000b7badaeb3c3439252114a93a678f989e8fc1eb295890891ad90` |
| `plugins/dvtm/skills/process-phase/references/plan.md` | `6b72b897abe3d82672a6160af74a108a2cfa83aa7984a1fdc8af0ee9aa99da00` |
| `plugins/dvtm/skills/process-phase/scripts/milestone_state.py` | `1560ebc9016884fa3e09f97280213646987b859743b5fab8a46f93bd303ddee6` |
| `plugins/dvtm/skills/process-phase/scripts/phase_tool.py` | `445e6537d63b55ed0048cf3e04d8835070a7f4915f53e0b25ea623bbe27985d9` |
| `plugins/dvtm/skills/process-phase/scripts/phase_verification.py` | `8c55de949b07ac21ff13e88ae7f9b7ace830ebd80053a9979dc630760a46cc4c` |
| `plugins/dvtm/skills/process-roadmap-phase/SKILL.md` | `42d4e5a92e7d0b56f966d3b9c66dfa6f11c7505e8b8e74079910aecff7384978` |
| `plugins/dvtm/skills/process-roadmap-phase/references/plan.md` | `6b72b897abe3d82672a6160af74a108a2cfa83aa7984a1fdc8af0ee9aa99da00` |
| `plugins/dvtm/skills/process-roadmap-phase/scripts/milestone_state.py` | `1560ebc9016884fa3e09f97280213646987b859743b5fab8a46f93bd303ddee6` |
| `plugins/dvtm/skills/process-roadmap-phase/scripts/phase_tool.py` | `445e6537d63b55ed0048cf3e04d8835070a7f4915f53e0b25ea623bbe27985d9` |
| `plugins/dvtm/skills/process-roadmap-phase/scripts/phase_verification.py` | `8c55de949b07ac21ff13e88ae7f9b7ace830ebd80053a9979dc630760a46cc4c` |
| `plugins/dvtp/skills/coders/scripts/usage_accounting.py` | `098d327351fae6e378f7135b299e86d0dd4eefe4ad9b48c8950b5b7b8a187761` |
| `plugins/dvtp/skills/commit-checks/references/phase_tool.sha256` | `4d42a6aaab4f1587996f5c7452cb7c39604973f6774b7a03fee2224174402f4a` |
| `plugins/dvtp/skills/components/references/phase-prerequisite-rules.json` | `8c4958f3fe1f9e86437e63aab8542113fdee94f962fbcfb091ff607f19bc81ad` |
| `plugins/dvtp/skills/components/scripts/rules_check.py` | `a473a83ab0e103e41d156b598f91e1afc6b672be029f93a66c715d5b710e5e80` |
| `plugins/dvtp/skills/process-milestone-phase/SKILL.md` | `7f387c5a1fbb45694b8ec3a3668c3676e93f953c7b840c9558d212f7cc442a86` |
| `plugins/dvtp/skills/process-phase/references/plan.md` | `52eb825bff72fa48d93a6ae1910ebfc7be9a19a8c35b80f452d307e142333a6a` |
| `plugins/dvtp/skills/process-phase/scripts/milestone_state.py` | `1560ebc9016884fa3e09f97280213646987b859743b5fab8a46f93bd303ddee6` |
| `plugins/dvtp/skills/process-phase/scripts/phase_tool.py` | `445e6537d63b55ed0048cf3e04d8835070a7f4915f53e0b25ea623bbe27985d9` |
| `plugins/dvtp/skills/process-phase/scripts/phase_verification.py` | `8c55de949b07ac21ff13e88ae7f9b7ace830ebd80053a9979dc630760a46cc4c` |
| `plugins/dvtp/skills/process-roadmap-phase/SKILL.md` | `7e0dfb421f5fb3aeae60e3aeaed3d94fa64e10a223e671789da821f80752dad8` |
| `plugins/dvtp/skills/process-roadmap-phase/references/plan.md` | `52eb825bff72fa48d93a6ae1910ebfc7be9a19a8c35b80f452d307e142333a6a` |
| `plugins/dvtp/skills/process-roadmap-phase/scripts/milestone_state.py` | `1560ebc9016884fa3e09f97280213646987b859743b5fab8a46f93bd303ddee6` |
| `plugins/dvtp/skills/process-roadmap-phase/scripts/phase_tool.py` | `445e6537d63b55ed0048cf3e04d8835070a7f4915f53e0b25ea623bbe27985d9` |
| `plugins/dvtp/skills/process-roadmap-phase/scripts/phase_verification.py` | `8c55de949b07ac21ff13e88ae7f9b7ace830ebd80053a9979dc630760a46cc4c` |
| `skills/coders/references/gnd-decisions.json` | `3f23d15eb8c5f3c279164c7d3b3752d616543301e4e871593fcae386416b3a81` |
| `skills/coders/scripts/usage_accounting.py` | `098d327351fae6e378f7135b299e86d0dd4eefe4ad9b48c8950b5b7b8a187761` |
| `skills/components/references/phase-prerequisite-rules.json` | `8c4958f3fe1f9e86437e63aab8542113fdee94f962fbcfb091ff607f19bc81ad` |
| `skills/components/scripts/rules_check.py` | `a473a83ab0e103e41d156b598f91e1afc6b672be029f93a66c715d5b710e5e80` |
| `skills/milestone/process-phase/SKILL.md` | `8ec8e0fb8e8f3095f907e8115d356e82b6aa7d4497dae71a1f1944ed983bb24b` |
| `skills/phase/process-phase/SKILL.md` | `41a28b36307a1f987b028538b63f385665e4fc9e851f555364fdf25d7ed0f9f9` |
| `skills/phase/process-phase/references/plan.md` | `4b432906cfdc1b8f57052e53ffe5f7e48c8cbfd2a7d4548eb80708f648afade5` |
| `skills/phase/process-phase/scripts/milestone_state.py` | `1560ebc9016884fa3e09f97280213646987b859743b5fab8a46f93bd303ddee6` |
| `skills/phase/process-phase/scripts/phase_tool.py` | `445e6537d63b55ed0048cf3e04d8835070a7f4915f53e0b25ea623bbe27985d9` |
| `skills/phase/process-phase/scripts/phase_verification.py` | `8c55de949b07ac21ff13e88ae7f9b7ace830ebd80053a9979dc630760a46cc4c` |
| `tests/fixtures/plugin-parity/cells.json` | `1a9bcb16446e2a6fe4fdf60a20f9f157f1be37e5b5ce2c5a596d0cb6126d2aef` |
| `tests/fixtures/plugin-parity/documents.json` | `03e91b6bdc98485ce672bf3ecea42ea22974cd6dcfbe9eca93fee9bb2bc3a3dc` |
| `tests/test_objective_coverage.py` | `1a4ed9318f3ed14f6d1aaeda18b98c0c1be74eba37f1c3a0d0268b4caec8174d` |
| `tests/test_tools.py` | `5a21ee293de6ae823e70a558fdd76945cfc1e2dcf0be63a3ce870f508b1dbd4c` |
| `.planning/milestones/objective-coverage/notes/phase-2-spec.md` | `167c734e1cf344dfb2543eecfc61e13fcc44791634a1860f708f3a63fefda835` |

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
