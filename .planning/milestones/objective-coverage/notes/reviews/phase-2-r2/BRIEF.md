# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Independent phase 2 diff and refactoring review under #323. Check the six phase-2-r1 dispositions in context, including exact configured CRLF, legacy gap approvals, global ignores, instructions, filename selection and explicit dependency alternatives. Read the approved phase 2 spec, cases and plan. Do actual stage observations and output checks flow into milestone attestation and replay and roadmap completion in both installations? Assess implementation, evidence, trust boundaries and compatibility. Identify concrete defects and distinguish blockers from optional hardening. The project accepts manually reported observations like existing verification gates. Phase 3 owns scope-change rulings and close. Read only. No tests, commands executing reviewed code or builds on this Mac. Never write temporary files. Use unique explicit IDs F1. F2. etc at the start of a line exactly once per current finding. No other lines or bullet items beginning with finding IDs, including references to past rounds. End with one VERDICT line.

## The change under review

The work from `a8f0900e31c1b191bab0bd4d1120a688402efe87` to the working tree at `e2da640ac51f`. Its diff is `.planning/milestones/objective-coverage/notes/reviews/phase-2-r2/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/objective-coverage/notes/reviews/phase-2-r2/diff.patch` | `996c234ee779f983791336f4c871858febdbb3adc3159d8be2f8247ec1876d67` |
| `.devtools/components/COMPONENTS.md` | `9d3e47ef2acff3c9ec731948678015a56fab2c9bd2ad5f80dbbc4d6473e317ba` |
| `.devtools/components/modules/_root.md` | `6142f6bd47020f0479b84dc6ac48ac45cd604e8ab1614590462fe82069bda10c` |
| `.devtools/components/modules/skills.md` | `c3de727e67b48767011b4d4267f696e4d10bcfae748e946a5978463e0336e12a` |
| `.devtools/components/verification.json` | `c438312ed3030890e6e60fc87fdde4d4c7fde06398c15f28f408ad891a22ca05` |
| `.devtools/reach-evidence.json` | `65dcf46204bdb2a4dda3762074f4fc6992e4b96fc5dd8cbc2c03fdae6ab527d8` |
| `.planning/milestones/objective-coverage/notes/phase-2-REACH-START.json` | `fe0a09b5ca4295fa0c1f7bd101b041e19be86cc177bfe4bc345ce10f6bf28594` |
| `.planning/milestones/objective-coverage/notes/phase-2-progress.json` | `eb458022d059dbd9d3d002bb9c9f0d3b9acf78f13d6b3d5047c0b0d815bbe9f8` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-2-r1/BRIEF.md` | `fda5ae9bbccdd40e814ce46d3191045569022335aaa1ffba92040981afd3b7d4` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-2-r1/FINDINGS.md` | `0d29f6f9bba9540a03708ed7a2dbbfaa035734d99998e03e8df4d544e642479b` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-2-r1/brief.json` | `c6f89ff0069b2eeb1050f04ff6af4b6454de8647e5a2432e734cb8abe830052b` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-2-r1/diff.patch` | `3b4e31c98d1acbc83d797aa50154ac94b282833439c5f250d3518ee727f91ad3` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-2-r1/review.md` | `f4463afdc266baa729b9ad7f2ea46d573cd31eee701bd2e2712e344bd94f1d9c` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-2-r1/run.json` | `d2f3943680b10589c1d3f42345b90ad0735cc1c1fc7d8c327084e6a0723174f8` |
| `devtools/plugin_parity.py` | `e2f63fcaad7afbc29369566ff21e477a18924b5a731d6e756be3ad0885e08094` |
| `docs/milestone.html` | `945415f4320efea1b776b8767aaa33ad2694f922cb5da0bc036b6162ee36f25a` |
| `docs/phase.html` | `4c4690f5fbbae07635be8f2b606b2054a72fa93cd60ecd0cccd3c82673ded3bb` |
| `plugins/dvtm/skills/coders/scripts/usage_accounting.py` | `7d542993c0b87653dea5aa202ba70398e7d942fffdf173ff2c56b0a95966cb76` |
| `plugins/dvtm/skills/commit-checks/references/phase_tool.sha256` | `b241d76812e64446e7c1f92e3d132ff3230e739f73ee1750fe59de8de4dc8c87` |
| `plugins/dvtm/skills/components/references/phase-prerequisite-rules.json` | `c7a7578e757e23f8f8af0407b668d263be238292f1eb9cebe099c5cbe486fd8c` |
| `plugins/dvtm/skills/components/scripts/rules_check.py` | `a068a418805474922df571bd723e1082cc1c59c91b8e6c3dca6000f321279bf9` |
| `plugins/dvtm/skills/process-milestone-phase/SKILL.md` | `9a09f734fb000b7badaeb3c3439252114a93a678f989e8fc1eb295890891ad90` |
| `plugins/dvtm/skills/process-phase/references/plan.md` | `c2c2263c5ee780fb1099d803609c06bd578cb7320926e1ad9219bb128a1a4f36` |
| `plugins/dvtm/skills/process-phase/scripts/milestone_state.py` | `b3fa7a1d2f0dbf41eec79f448f9d144d2e26b053c168fecd8d66477abfc36068` |
| `plugins/dvtm/skills/process-phase/scripts/phase_tool.py` | `96a96af06c2b16055aee3d4b204249c7580364489aaa8667d4e81dff31e82694` |
| `plugins/dvtm/skills/process-phase/scripts/phase_verification.py` | `8c55de949b07ac21ff13e88ae7f9b7ace830ebd80053a9979dc630760a46cc4c` |
| `plugins/dvtm/skills/process-roadmap-phase/SKILL.md` | `88ec2eb0d8c522bf641b8907256c7b7e6af5b4885d07146f6671c49c157c3933` |
| `plugins/dvtm/skills/process-roadmap-phase/references/plan.md` | `c2c2263c5ee780fb1099d803609c06bd578cb7320926e1ad9219bb128a1a4f36` |
| `plugins/dvtm/skills/process-roadmap-phase/scripts/milestone_state.py` | `b3fa7a1d2f0dbf41eec79f448f9d144d2e26b053c168fecd8d66477abfc36068` |
| `plugins/dvtm/skills/process-roadmap-phase/scripts/phase_tool.py` | `96a96af06c2b16055aee3d4b204249c7580364489aaa8667d4e81dff31e82694` |
| `plugins/dvtm/skills/process-roadmap-phase/scripts/phase_verification.py` | `8c55de949b07ac21ff13e88ae7f9b7ace830ebd80053a9979dc630760a46cc4c` |
| `plugins/dvtp/skills/coders/scripts/usage_accounting.py` | `7d542993c0b87653dea5aa202ba70398e7d942fffdf173ff2c56b0a95966cb76` |
| `plugins/dvtp/skills/commit-checks/references/phase_tool.sha256` | `b241d76812e64446e7c1f92e3d132ff3230e739f73ee1750fe59de8de4dc8c87` |
| `plugins/dvtp/skills/components/references/phase-prerequisite-rules.json` | `c7a7578e757e23f8f8af0407b668d263be238292f1eb9cebe099c5cbe486fd8c` |
| `plugins/dvtp/skills/components/scripts/rules_check.py` | `a068a418805474922df571bd723e1082cc1c59c91b8e6c3dca6000f321279bf9` |
| `plugins/dvtp/skills/process-milestone-phase/SKILL.md` | `7f387c5a1fbb45694b8ec3a3668c3676e93f953c7b840c9558d212f7cc442a86` |
| `plugins/dvtp/skills/process-phase/references/plan.md` | `36b7ea11a0014aff4802263d511bb074d6dcdba2800ac76634ea66eb87815293` |
| `plugins/dvtp/skills/process-phase/scripts/milestone_state.py` | `b3fa7a1d2f0dbf41eec79f448f9d144d2e26b053c168fecd8d66477abfc36068` |
| `plugins/dvtp/skills/process-phase/scripts/phase_tool.py` | `96a96af06c2b16055aee3d4b204249c7580364489aaa8667d4e81dff31e82694` |
| `plugins/dvtp/skills/process-phase/scripts/phase_verification.py` | `8c55de949b07ac21ff13e88ae7f9b7ace830ebd80053a9979dc630760a46cc4c` |
| `plugins/dvtp/skills/process-roadmap-phase/SKILL.md` | `c5d6ac0475aec446f1289a51b59f527286bd2666cc5c96a1f9583915e81862b4` |
| `plugins/dvtp/skills/process-roadmap-phase/references/plan.md` | `36b7ea11a0014aff4802263d511bb074d6dcdba2800ac76634ea66eb87815293` |
| `plugins/dvtp/skills/process-roadmap-phase/scripts/milestone_state.py` | `b3fa7a1d2f0dbf41eec79f448f9d144d2e26b053c168fecd8d66477abfc36068` |
| `plugins/dvtp/skills/process-roadmap-phase/scripts/phase_tool.py` | `96a96af06c2b16055aee3d4b204249c7580364489aaa8667d4e81dff31e82694` |
| `plugins/dvtp/skills/process-roadmap-phase/scripts/phase_verification.py` | `8c55de949b07ac21ff13e88ae7f9b7ace830ebd80053a9979dc630760a46cc4c` |
| `skills/coders/references/gnd-decisions.json` | `4429f08c35af508ae62cfe5abbdd854db8a0023e12a473bdbc8be0670b007009` |
| `skills/coders/scripts/usage_accounting.py` | `7d542993c0b87653dea5aa202ba70398e7d942fffdf173ff2c56b0a95966cb76` |
| `skills/components/references/phase-prerequisite-rules.json` | `c7a7578e757e23f8f8af0407b668d263be238292f1eb9cebe099c5cbe486fd8c` |
| `skills/components/scripts/rules_check.py` | `a068a418805474922df571bd723e1082cc1c59c91b8e6c3dca6000f321279bf9` |
| `skills/milestone/process-phase/SKILL.md` | `8ec8e0fb8e8f3095f907e8115d356e82b6aa7d4497dae71a1f1944ed983bb24b` |
| `skills/phase/process-phase/SKILL.md` | `6efc958ca20fc8cdf2f7c9149d9955bfb424f1369835e6ff73d8f5b8a5588d66` |
| `skills/phase/process-phase/references/plan.md` | `6e29062bfc42e4cf321f756ce4bede06d96eb4964d2918a41ea974b9b74f7bdf` |
| `skills/phase/process-phase/scripts/milestone_state.py` | `b3fa7a1d2f0dbf41eec79f448f9d144d2e26b053c168fecd8d66477abfc36068` |
| `skills/phase/process-phase/scripts/phase_tool.py` | `96a96af06c2b16055aee3d4b204249c7580364489aaa8667d4e81dff31e82694` |
| `skills/phase/process-phase/scripts/phase_verification.py` | `8c55de949b07ac21ff13e88ae7f9b7ace830ebd80053a9979dc630760a46cc4c` |
| `tests/fixtures/plugin-parity/cells.json` | `e5426ca71d30d96f11a41b96bf77c771db1d74f141259abc5207c8777775fd63` |
| `tests/fixtures/plugin-parity/documents.json` | `5f48d54e8b891425e2877249e98c602776a453b4822847a9aeb81272d55b9d9f` |
| `tests/test_objective_coverage.py` | `b915a19149bf3adcc0a56b0d5710e60dc226cd78d1b5c05b321eb93df6437809` |
| `tests/test_objective_repairs.py` | `99a0f4896137f6dba44be4e93743ee8170f510f0758ab99e52229cf3aacff17b` |
| `tests/test_tools.py` | `5a21ee293de6ae823e70a558fdd76945cfc1e2dcf0be63a3ce870f508b1dbd4c` |
| `.planning/milestones/objective-coverage/notes/phase-2-spec.md` | `167c734e1cf344dfb2543eecfc61e13fcc44791634a1860f708f3a63fefda835` |

Earlier patches are listed by hash only. Read the current diff and prior findings.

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
