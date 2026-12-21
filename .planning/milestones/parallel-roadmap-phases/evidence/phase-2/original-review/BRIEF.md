# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Independently review the committed #248 Phase 2 implementation against the approved spec. Prioritize concrete wrong behavior in dispatch, guarded publication, worker verification, restart and compatibility. Inspect shared source once, compare generated copies by digest. The six focused verification commands exited 0 on beast-3. Read-only inspection only. No project execution or tests on this Mac, no SSH or other agents. Give precise inputs for driver reproduction on beast-3. Keep concise and distinguish required repairs from optional suggestions. Start each finding on a separate line F1., F2., etc. End with VERDICT: APPROVE or VERDICT: CHANGES_REQUESTED.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. The shared dispatcher fills free slots using verified prerequisites and holds stale or conflicting work.
- C2. The authorized coordinator alone can publish verified phase changes, retaining both parents and protecting other work.
- C3. Recovery reconciles saved effects and charges without duplicating workers. The two plugins retain their legacy routes.

## The change under review

The work from `bae01174221a541b8bded012078cc9626d232589` to the working tree at `ab58a3cae590`. Its diff is `.planning/milestones/parallel-roadmap-phases/notes/reviews/phase-2-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/parallel-roadmap-phases/notes/reviews/phase-2-r1/diff.patch` | `87e2ba56882f6fd85a63644b10770d005ae375fe90f85aa57ece07a2911774b2` |
| `.devtools/components/COMPONENTS.md` | `97f6728ee54b854e45cb99127a4d66c6c270094d12bfe20fcf67128559e242c4` |
| `.devtools/components/modules/_root.md` | `ddb82a3742305c0c711e0987190dce5e45fd18bc7a185e2d382398abe8f1f097` |
| `.devtools/components/modules/skills.md` | `8f2fe35e6dc87cdd7d9fc7d97bf1a5aaf4e986fd9da35f6da30dd5896a726110` |
| `.devtools/components/scope-rulings/generated-dvtm.json` | `9a55e192be64c3ee9c6648521ea71b993cb1b0f12e8258b45a1c52c0f30c1241` |
| `.devtools/components/scope-rulings/generated-dvtp.json` | `803fca4c4fd67d3099252304a47f15746f2b5697cfee0d99e69fad6df73eaae4` |
| `.devtools/components/scope.json` | `75044066c6caddd40931cc049e18f9bd5cab3843a22e4f0cf88b99604e8e7cd6` |
| `.devtools/components/verification.json` | `2c6614d1ef4528cace0d773392e611ce5568b000f7952ce59e3a44f03036343a` |
| `.devtools/reach-evidence.json` | `ec2936623d926dbdd160d17c442bad9533916a1312962431d05b1df43e9ee9ca` |
| `.planning/milestones/parallel-roadmap-phases/notes/phase-2-REACH-START.json` | `38a925590de67316ca98748cc6abfc66ea4ae3383d8b953d8dbced1777023191` |
| `.planning/milestones/parallel-roadmap-phases/notes/phase-2-progress.json` | `8ebeace1ad01d06884ee0653e758edb8dff7682c9994d1b601af51421c95ec51` |
| `devtools/PLUGIN_VERSION` | `e66339f385a3b63070c9026979eebdc697fa1ed851b28030cca4564cec2f827b` |
| `devtools/build_plugins.py` | `9f9a0251d85dd8f4cfc0bacccf58b0528dc2c89c3b094ed2ba06440d62c8ad47` |
| `docs/coders.html` | `9e522b0ef100fdfb65f3cd0e1b4baf4891e2895b29739b312d39b8e14f8e4b8c` |
| `docs/milestone.html` | `bd96f801581c35ad63cf14cb9b06f230fc4df8f695437e008f7578b905ce1efc` |
| `docs/phase.html` | `b566075219edff4e85d790bf75d2e556b61916492df1f67b4f22ba27ce15411e` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `588325c2635c776666691bd5c38afb1c859d0b631dbfd8e7d8c952684a2f7121` |
| `plugins/dvtm/skills/process-roadmap/SKILL.md` | `f7416a75b375aa170c89f5fe2b74b0cc3bd7c5d74b3b6dd5b379652b016dccc0` |
| `plugins/dvtm/skills/process-roadmap/references/dispatch.md` | `a4d04c1ae53a9aee777d7ccbfa9ed98ec6d8799a4d797a9eda8e919cf657830a` |
| `plugins/dvtm/skills/process-roadmap/references/preview.md` | `71d40828f1df8974cc8696ba323a4dfdb5a94dc22c9057476f6e9facd48b52c7` |
| `plugins/dvtm/skills/process-roadmap/scripts/dispatch.py` | `e20a7f43af67208b0319dc3376fd8004c372fab3f947429df06ed703051c1770` |
| `plugins/dvtm/skills/process-roadmap/scripts/roadmap.py` | `5b162a0e5c518984c73d33693ef34074c01dd036ebf7ac48fbb5a93dab6a947a` |
| `plugins/dvtm/skills/process-roadmap/scripts/worker.py` | `fdec4c0fc2c543ffb7291e3009bf1ce04fea38f33c4bef4231fbf7ff684d8ad0` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `c8c78e5fe95bd18b2f01789a850d4271709d28bf98bee609752a8d4138bde65d` |
| `plugins/dvtp/skills/process-roadmap/SKILL.md` | `5be12697c37a0f5218cd45664e309ea87cbf0b905a6ef7756721c2e06128afc6` |
| `plugins/dvtp/skills/process-roadmap/references/dispatch.md` | `a4d04c1ae53a9aee777d7ccbfa9ed98ec6d8799a4d797a9eda8e919cf657830a` |
| `plugins/dvtp/skills/process-roadmap/references/preview.md` | `71d40828f1df8974cc8696ba323a4dfdb5a94dc22c9057476f6e9facd48b52c7` |
| `plugins/dvtp/skills/process-roadmap/scripts/dispatch.py` | `e20a7f43af67208b0319dc3376fd8004c372fab3f947429df06ed703051c1770` |
| `plugins/dvtp/skills/process-roadmap/scripts/roadmap.py` | `5b162a0e5c518984c73d33693ef34074c01dd036ebf7ac48fbb5a93dab6a947a` |
| `plugins/dvtp/skills/process-roadmap/scripts/worker.py` | `fdec4c0fc2c543ffb7291e3009bf1ce04fea38f33c4bef4231fbf7ff684d8ad0` |
| `skills/milestone/process-roadmap/SKILL.md` | `5cd35f9dbf5ba50c0ce78734118e598bf5857f6dd717ebd70f8f9cfef6a5a43c` |
| `skills/milestone/process-roadmap/references/dispatch.md` | `a4d04c1ae53a9aee777d7ccbfa9ed98ec6d8799a4d797a9eda8e919cf657830a` |
| `skills/milestone/process-roadmap/references/preview.md` | `71d40828f1df8974cc8696ba323a4dfdb5a94dc22c9057476f6e9facd48b52c7` |
| `skills/milestone/process-roadmap/scripts/dispatch.py` | `e20a7f43af67208b0319dc3376fd8004c372fab3f947429df06ed703051c1770` |
| `skills/milestone/process-roadmap/scripts/roadmap.py` | `5b162a0e5c518984c73d33693ef34074c01dd036ebf7ac48fbb5a93dab6a947a` |
| `skills/milestone/process-roadmap/scripts/worker.py` | `fdec4c0fc2c543ffb7291e3009bf1ce04fea38f33c4bef4231fbf7ff684d8ad0` |
| `tests/test_process_roadmap.py` | `ff85a0197f26d0dee30eb0c801928773cf2a434db360c07a6c6ebaf4b3631dd7` |
| `.planning/milestones/parallel-roadmap-phases/notes/phase-2-spec.md` | `ecc44f306a6915401b4530e961f7ee0e504f1e60d7e8256ccf1a803d0322c79f` |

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
