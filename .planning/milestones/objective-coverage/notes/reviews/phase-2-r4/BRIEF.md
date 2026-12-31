# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Independent phase 2 diff and refactoring review under #323. Verify the three round 3 repairs and focus on demonstrated regressions in mandatory behavior. A legacy approval requires committed history. Review the supported single commit gap reapproval and legacy pre-wave context changes. Bound context appends precede the tested revision. Read the approved phase 2 spec, cases and plan. Do actual stage observations and output checks flow into milestone attestation and replay and roadmap completion in both installations? Assess implementation, evidence, trust boundaries and compatibility. Identify concrete defects and distinguish blockers from optional hardening. The project accepts manually reported observations like existing verification gates. Phase 3 owns scope-change rulings and close. Read only. No tests, commands executing reviewed code or builds on this Mac. Never write temporary files. Use unique explicit IDs F1. F2. etc at the start of a line exactly once per current finding. No other lines or bullet items beginning with finding IDs, including references to past rounds. End with one VERDICT line.

## The change under review

The work from `a8f0900e31c1b191bab0bd4d1120a688402efe87` to the working tree at `90d238922e82`. Its diff is `.planning/milestones/objective-coverage/notes/reviews/phase-2-r4/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/objective-coverage/notes/reviews/phase-2-r4/diff.patch` | `a98d6f27979f53d865479edc05e7c8c7e200b7b3c0a37cefc63e82bf17fdd327` |
| `.devtools/components/COMPONENTS.md` | `a0f50622110c84ef93e55b5b5cf0accf77f1272aa501a8f5bcaf009c79acdaae` |
| `.devtools/components/modules/_root.md` | `6142f6bd47020f0479b84dc6ac48ac45cd604e8ab1614590462fe82069bda10c` |
| `.devtools/components/modules/skills.md` | `a7c8d60f7e794f7e5aa49ef2b321eeb5f1b74d45065310ce50e34e21d7528ffe` |
| `.devtools/components/verification.json` | `532c100229a95264686189a8acca3c29c9bb07fbf7b6a9375c20750f6bb88efc` |
| `.devtools/reach-evidence.json` | `a07ebaed82a95aa6c61a8053be62410f0c2b6915e0055a4c298947a9726bc9c4` |
| `.planning/milestones/objective-coverage/notes/phase-2-REACH-START.json` | `fe0a09b5ca4295fa0c1f7bd101b041e19be86cc177bfe4bc345ce10f6bf28594` |
| `.planning/milestones/objective-coverage/notes/phase-2-progress.json` | `eb458022d059dbd9d3d002bb9c9f0d3b9acf78f13d6b3d5047c0b0d815bbe9f8` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-2-r1/BRIEF.md` | `fda5ae9bbccdd40e814ce46d3191045569022335aaa1ffba92040981afd3b7d4` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-2-r1/FINDINGS.md` | `0d29f6f9bba9540a03708ed7a2dbbfaa035734d99998e03e8df4d544e642479b` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-2-r1/brief.json` | `c6f89ff0069b2eeb1050f04ff6af4b6454de8647e5a2432e734cb8abe830052b` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-2-r1/diff.patch` | `3b4e31c98d1acbc83d797aa50154ac94b282833439c5f250d3518ee727f91ad3` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-2-r1/review.md` | `f4463afdc266baa729b9ad7f2ea46d573cd31eee701bd2e2712e344bd94f1d9c` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-2-r1/run.json` | `d2f3943680b10589c1d3f42345b90ad0735cc1c1fc7d8c327084e6a0723174f8` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-2-r2/BRIEF.md` | `ead6df345ba5eb9630d2a669aa0375f062566538af30c27e745b6b5a48b3d2aa` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-2-r2/FINDINGS.md` | `d82847324aa12e2ca3494d15e130047350384f01886dbdde1a40e84b5ac28481` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-2-r2/brief.json` | `ddc3050846ad031cc7d38f7c396470b3ff936079ab592a025ba918d958dd35fd` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-2-r2/diff.patch` | `996c234ee779f983791336f4c871858febdbb3adc3159d8be2f8247ec1876d67` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-2-r2/review.md` | `0b5ffba59339aeb8e28075339fd07a0176f95db5af16c203534b767dd04f458b` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-2-r2/run.json` | `226b6bcb57a7a695fcaf171524b222675c975e483b2e695ee3a40cf39b4e7a18` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-2-r3/BRIEF.md` | `9ec7d79a5fec25682c27426d78e9c6b70f6ab4620891027acb56508db3b9fd2e` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-2-r3/FINDINGS.md` | `f9854be005dd6d8f08aefc4f9ffc05e53f8241236f1f63d977136b2b9d3d02f6` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-2-r3/brief.json` | `e91b9d0e6cf50f750412eb5117769831df09dbadb00074ba68e7a69e4b2725bd` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-2-r3/diff.patch` | `00ce877a618af851f09282f651b6e72b647fd71b389d5de3e3b96cf66168b43c` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-2-r3/review.md` | `a1545c515351dd8baaa03654868cdd1beb3249efcd9a98a33dcbc9b167a1af6e` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-2-r3/run.json` | `194d66ad7f091d24c2987926dd569f3ab2b5f4169204c4e5ebabbd86713b7489` |
| `devtools/plugin_parity.py` | `e2f63fcaad7afbc29369566ff21e477a18924b5a731d6e756be3ad0885e08094` |
| `docs/milestone.html` | `c2dcd8b537fd934055b8ece40c3fe91f0be49dd3b65e2b41660a95cb262dc901` |
| `docs/phase.html` | `012d930438ee6988a8995cee9faeff2029e3fa08172cdafa0197fbadb319cb3b` |
| `plugins/dvtm/skills/coders/scripts/usage_accounting.py` | `7d542993c0b87653dea5aa202ba70398e7d942fffdf173ff2c56b0a95966cb76` |
| `plugins/dvtm/skills/commit-checks/references/phase_tool.sha256` | `d436a45197510855449a46631f6df7d89ae18d6dc67e6ef4f1cc3ab6e41aacf6` |
| `plugins/dvtm/skills/components/references/phase-prerequisite-rules.json` | `c7a7578e757e23f8f8af0407b668d263be238292f1eb9cebe099c5cbe486fd8c` |
| `plugins/dvtm/skills/components/scripts/rules_check.py` | `a068a418805474922df571bd723e1082cc1c59c91b8e6c3dca6000f321279bf9` |
| `plugins/dvtm/skills/process-milestone-phase/SKILL.md` | `9a09f734fb000b7badaeb3c3439252114a93a678f989e8fc1eb295890891ad90` |
| `plugins/dvtm/skills/process-phase/references/plan.md` | `a8d88a99a307734cefc47af5481e4088e86f79c627d26e9e1525ece365e45fa5` |
| `plugins/dvtm/skills/process-phase/scripts/milestone_state.py` | `b3fa7a1d2f0dbf41eec79f448f9d144d2e26b053c168fecd8d66477abfc36068` |
| `plugins/dvtm/skills/process-phase/scripts/phase_tool.py` | `12544db24360b17378a28f854e6d9de81673fae3235456031026842418594d0d` |
| `plugins/dvtm/skills/process-phase/scripts/phase_verification.py` | `8c55de949b07ac21ff13e88ae7f9b7ace830ebd80053a9979dc630760a46cc4c` |
| `plugins/dvtm/skills/process-roadmap-phase/SKILL.md` | `2632cd2d0294cdf0bf394420d207260591268738fbe928a674ec08831b52f359` |
| `plugins/dvtm/skills/process-roadmap-phase/references/plan.md` | `a8d88a99a307734cefc47af5481e4088e86f79c627d26e9e1525ece365e45fa5` |
| `plugins/dvtm/skills/process-roadmap-phase/scripts/milestone_state.py` | `b3fa7a1d2f0dbf41eec79f448f9d144d2e26b053c168fecd8d66477abfc36068` |
| `plugins/dvtm/skills/process-roadmap-phase/scripts/phase_tool.py` | `12544db24360b17378a28f854e6d9de81673fae3235456031026842418594d0d` |
| `plugins/dvtm/skills/process-roadmap-phase/scripts/phase_verification.py` | `8c55de949b07ac21ff13e88ae7f9b7ace830ebd80053a9979dc630760a46cc4c` |
| `plugins/dvtp/skills/coders/scripts/usage_accounting.py` | `7d542993c0b87653dea5aa202ba70398e7d942fffdf173ff2c56b0a95966cb76` |
| `plugins/dvtp/skills/commit-checks/references/phase_tool.sha256` | `d436a45197510855449a46631f6df7d89ae18d6dc67e6ef4f1cc3ab6e41aacf6` |
| `plugins/dvtp/skills/components/references/phase-prerequisite-rules.json` | `c7a7578e757e23f8f8af0407b668d263be238292f1eb9cebe099c5cbe486fd8c` |
| `plugins/dvtp/skills/components/scripts/rules_check.py` | `a068a418805474922df571bd723e1082cc1c59c91b8e6c3dca6000f321279bf9` |
| `plugins/dvtp/skills/process-milestone-phase/SKILL.md` | `7f387c5a1fbb45694b8ec3a3668c3676e93f953c7b840c9558d212f7cc442a86` |
| `plugins/dvtp/skills/process-phase/references/plan.md` | `4855cc1ec23082fd3b25ac8c00a9256ea4307095f3b3a80caded31d8d0961e3b` |
| `plugins/dvtp/skills/process-phase/scripts/milestone_state.py` | `b3fa7a1d2f0dbf41eec79f448f9d144d2e26b053c168fecd8d66477abfc36068` |
| `plugins/dvtp/skills/process-phase/scripts/phase_tool.py` | `12544db24360b17378a28f854e6d9de81673fae3235456031026842418594d0d` |
| `plugins/dvtp/skills/process-phase/scripts/phase_verification.py` | `8c55de949b07ac21ff13e88ae7f9b7ace830ebd80053a9979dc630760a46cc4c` |
| `plugins/dvtp/skills/process-roadmap-phase/SKILL.md` | `41b1a672cc613203a0206554d2051c71c7fc65d7dd8bb4bf7f86e06a8ebbc324` |
| `plugins/dvtp/skills/process-roadmap-phase/references/plan.md` | `4855cc1ec23082fd3b25ac8c00a9256ea4307095f3b3a80caded31d8d0961e3b` |
| `plugins/dvtp/skills/process-roadmap-phase/scripts/milestone_state.py` | `b3fa7a1d2f0dbf41eec79f448f9d144d2e26b053c168fecd8d66477abfc36068` |
| `plugins/dvtp/skills/process-roadmap-phase/scripts/phase_tool.py` | `12544db24360b17378a28f854e6d9de81673fae3235456031026842418594d0d` |
| `plugins/dvtp/skills/process-roadmap-phase/scripts/phase_verification.py` | `8c55de949b07ac21ff13e88ae7f9b7ace830ebd80053a9979dc630760a46cc4c` |
| `skills/coders/references/gnd-decisions.json` | `4429f08c35af508ae62cfe5abbdd854db8a0023e12a473bdbc8be0670b007009` |
| `skills/coders/scripts/usage_accounting.py` | `7d542993c0b87653dea5aa202ba70398e7d942fffdf173ff2c56b0a95966cb76` |
| `skills/components/references/phase-prerequisite-rules.json` | `c7a7578e757e23f8f8af0407b668d263be238292f1eb9cebe099c5cbe486fd8c` |
| `skills/components/scripts/rules_check.py` | `a068a418805474922df571bd723e1082cc1c59c91b8e6c3dca6000f321279bf9` |
| `skills/milestone/process-phase/SKILL.md` | `8ec8e0fb8e8f3095f907e8115d356e82b6aa7d4497dae71a1f1944ed983bb24b` |
| `skills/phase/process-phase/SKILL.md` | `199aba8f66cb7736a8be53c0b55207a1c5617e8c69af1e9c9a2408550d607ca0` |
| `skills/phase/process-phase/references/plan.md` | `d27439c241514e3ae2e988c7d89b47ce05727112f715f6393d81d7c208a99fb3` |
| `skills/phase/process-phase/scripts/milestone_state.py` | `b3fa7a1d2f0dbf41eec79f448f9d144d2e26b053c168fecd8d66477abfc36068` |
| `skills/phase/process-phase/scripts/phase_tool.py` | `12544db24360b17378a28f854e6d9de81673fae3235456031026842418594d0d` |
| `skills/phase/process-phase/scripts/phase_verification.py` | `8c55de949b07ac21ff13e88ae7f9b7ace830ebd80053a9979dc630760a46cc4c` |
| `tests/fixtures/plugin-parity/cells.json` | `e5426ca71d30d96f11a41b96bf77c771db1d74f141259abc5207c8777775fd63` |
| `tests/fixtures/plugin-parity/documents.json` | `02f70e3070905550d41fb704dc0cdfeaeebb649c96f79c21b1f98c605e541d7b` |
| `tests/test_objective_coverage.py` | `b915a19149bf3adcc0a56b0d5710e60dc226cd78d1b5c05b321eb93df6437809` |
| `tests/test_objective_repairs.py` | `1c3f7414381cb23b42e05721eba55efb8c0226bdd131b9dc2e9b0c8b27a19553` |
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
