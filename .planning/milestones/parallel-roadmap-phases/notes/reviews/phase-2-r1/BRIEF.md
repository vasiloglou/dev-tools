# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Final read-only Claude verification of repaired #248 Phase 2 against the approved spec on the rebuilt branch. Prior review and F1-F11 dispositions are retained at .planning/milestones/parallel-roadmap-phases/evidence/phase-2/original-review. Review this clean revision, with particular focus on whether the repairs work and any material regressions. Read current source and tests directly, ignore archived diff.patch, generated duplicates and catalog noise. No execution of project code, tests, SSH, other agents or writes. Give a concise verdict. Report only concrete outstanding defects with reproduction inputs. Start each new finding on its own line F1., F2., etc. If none, say No findings. End VERDICT: APPROVE or VERDICT: CHANGES_REQUESTED.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. The shared dispatcher fills free slots using verified prerequisites and holds stale or conflicting work.
- C2. The authorized coordinator alone can publish verified phase changes, retaining both parents and protecting other work.
- C3. Recovery reconciles saved effects and charges without duplicating workers. The two plugins retain their legacy routes.

## The change under review

The work from `7f002ac76b1223e7c2f487327e2797c7acae54c8` to the working tree at `787f22200202`. Its diff is `.planning/milestones/parallel-roadmap-phases/notes/reviews/phase-2-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/parallel-roadmap-phases/notes/reviews/phase-2-r1/diff.patch` | `df23e3b3cbc2f92bb4ffa90fdb9454e55e4164cfac558d6423814828cb5aaf87` |
| `.devtools/components/COMPONENTS.md` | `e7bdb189bc7fdb13821fce17713570cbfe746bf126071c7200f34f03cbaf9197` |
| `.devtools/components/modules/_root.md` | `ddb82a3742305c0c711e0987190dce5e45fd18bc7a185e2d382398abe8f1f097` |
| `.devtools/components/modules/skills.md` | `35b3c9c80b81b286b9ba768c09feac9a6c0842530698fe1414d2badb6f1813cc` |
| `.devtools/components/scope-rulings/generated-dvtm.json` | `b1a2f043dba6981e03ff8ecd8bb4dcfecaaab20c6dfc1cd383f0039498fcb540` |
| `.devtools/components/scope-rulings/generated-dvtp.json` | `0d3fe48d06d02b2122491c9e300c8e028d4768fe5b48af6931f9bd93e4179bc8` |
| `.devtools/components/scope.json` | `485380b1f64339698ef728745fba22a300cd000407a134afce67651bdad18e3f` |
| `.devtools/components/verification.json` | `4f17bc993f7d66214df6732b78289c96f38334840ce6b4f2dc81d6997700e462` |
| `.devtools/reach-evidence.json` | `58a9ad798f055ffabb84ee585898ec92fca370ea312c4416a38cf8b177e9c1a8` |
| `.planning/milestones/parallel-roadmap-phases/evidence/phase-2/original-review/BRIEF.md` | `52f14608d4dcd1d153eb3bd00f36d002d385f0b30037d6065ab76efc9a4ef6bb` |
| `.planning/milestones/parallel-roadmap-phases/evidence/phase-2/original-review/FINDINGS.md` | `bab09696b6264a1bc2cc1d5afaa5c9178c126d5692cb5d3f0c822d39abe0c37f` |
| `.planning/milestones/parallel-roadmap-phases/evidence/phase-2/original-review/blocking.txt` | `50929bbf42563647a9de954c957997fd0ebae610d186eb9ad6f5da9916ce32d3` |
| `.planning/milestones/parallel-roadmap-phases/evidence/phase-2/original-review/brief.json` | `a5279f5f8db89458ef924d8cfe0c4ee32f65a7bc5cfbcb2e5e4ab383b1c2fb9b` |
| `.planning/milestones/parallel-roadmap-phases/evidence/phase-2/original-review/diff.patch` | `87e2ba56882f6fd85a63644b10770d005ae375fe90f85aa57ece07a2911774b2` |
| `.planning/milestones/parallel-roadmap-phases/evidence/phase-2/original-review/edge.txt` | `d5b83b4f8a2dbe18ee32cdab958173fee6f6ae5ad9b2f30a7df3cbd2da81fd5d` |
| `.planning/milestones/parallel-roadmap-phases/evidence/phase-2/original-review/review.md` | `26ba80ee651b9e0b28521131e2b6b5ca6db67df8bb5cc1b8e0c3a02841d56ed2` |
| `.planning/milestones/parallel-roadmap-phases/evidence/phase-2/original-review/run.json` | `89c2916c6a1752fb4aebff65ce6b1e733c928791bf285995db1b7977c1ddd50d` |
| `.planning/milestones/parallel-roadmap-phases/notes/phase-2-REACH-START.json` | `e914d77a238382335ef0abfa4029835e1d50c3661df3a1d10524403841656ac5` |
| `.planning/milestones/parallel-roadmap-phases/notes/phase-2-progress.json` | `7c97f9b6f4a128c5ae8ac77174ddc50285dda169b248e6fee770f37808bf8b6e` |
| `devtools/PLUGIN_VERSION` | `e66339f385a3b63070c9026979eebdc697fa1ed851b28030cca4564cec2f827b` |
| `devtools/build_plugins.py` | `9f9a0251d85dd8f4cfc0bacccf58b0528dc2c89c3b094ed2ba06440d62c8ad47` |
| `docs/coders.html` | `9e522b0ef100fdfb65f3cd0e1b4baf4891e2895b29739b312d39b8e14f8e4b8c` |
| `docs/milestone.html` | `bd96f801581c35ad63cf14cb9b06f230fc4df8f695437e008f7578b905ce1efc` |
| `docs/phase.html` | `b566075219edff4e85d790bf75d2e556b61916492df1f67b4f22ba27ce15411e` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `588325c2635c776666691bd5c38afb1c859d0b631dbfd8e7d8c952684a2f7121` |
| `plugins/dvtm/skills/process-roadmap/SKILL.md` | `f7416a75b375aa170c89f5fe2b74b0cc3bd7c5d74b3b6dd5b379652b016dccc0` |
| `plugins/dvtm/skills/process-roadmap/references/dispatch.md` | `cf78f070a8b8526711f6444122548616e5944c76f582c72432cfa5be09f928d2` |
| `plugins/dvtm/skills/process-roadmap/references/preview.md` | `71d40828f1df8974cc8696ba323a4dfdb5a94dc22c9057476f6e9facd48b52c7` |
| `plugins/dvtm/skills/process-roadmap/scripts/dispatch.py` | `a08f9f0ff3f40a4be56438ec15834afbb17c681715c3f56e4e50cd6aa8718929` |
| `plugins/dvtm/skills/process-roadmap/scripts/roadmap.py` | `61cdb050ebff43ae0fa9fd3b1d159945dbab8cc187bf9c0bf9432e54e7a067e6` |
| `plugins/dvtm/skills/process-roadmap/scripts/worker.py` | `fdec4c0fc2c543ffb7291e3009bf1ce04fea38f33c4bef4231fbf7ff684d8ad0` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `c8c78e5fe95bd18b2f01789a850d4271709d28bf98bee609752a8d4138bde65d` |
| `plugins/dvtp/skills/process-roadmap/SKILL.md` | `5be12697c37a0f5218cd45664e309ea87cbf0b905a6ef7756721c2e06128afc6` |
| `plugins/dvtp/skills/process-roadmap/references/dispatch.md` | `cf78f070a8b8526711f6444122548616e5944c76f582c72432cfa5be09f928d2` |
| `plugins/dvtp/skills/process-roadmap/references/preview.md` | `71d40828f1df8974cc8696ba323a4dfdb5a94dc22c9057476f6e9facd48b52c7` |
| `plugins/dvtp/skills/process-roadmap/scripts/dispatch.py` | `a08f9f0ff3f40a4be56438ec15834afbb17c681715c3f56e4e50cd6aa8718929` |
| `plugins/dvtp/skills/process-roadmap/scripts/roadmap.py` | `61cdb050ebff43ae0fa9fd3b1d159945dbab8cc187bf9c0bf9432e54e7a067e6` |
| `plugins/dvtp/skills/process-roadmap/scripts/worker.py` | `fdec4c0fc2c543ffb7291e3009bf1ce04fea38f33c4bef4231fbf7ff684d8ad0` |
| `skills/milestone/process-roadmap/SKILL.md` | `5cd35f9dbf5ba50c0ce78734118e598bf5857f6dd717ebd70f8f9cfef6a5a43c` |
| `skills/milestone/process-roadmap/references/dispatch.md` | `cf78f070a8b8526711f6444122548616e5944c76f582c72432cfa5be09f928d2` |
| `skills/milestone/process-roadmap/references/preview.md` | `71d40828f1df8974cc8696ba323a4dfdb5a94dc22c9057476f6e9facd48b52c7` |
| `skills/milestone/process-roadmap/scripts/dispatch.py` | `a08f9f0ff3f40a4be56438ec15834afbb17c681715c3f56e4e50cd6aa8718929` |
| `skills/milestone/process-roadmap/scripts/roadmap.py` | `61cdb050ebff43ae0fa9fd3b1d159945dbab8cc187bf9c0bf9432e54e7a067e6` |
| `skills/milestone/process-roadmap/scripts/worker.py` | `fdec4c0fc2c543ffb7291e3009bf1ce04fea38f33c4bef4231fbf7ff684d8ad0` |
| `tests/test_process_roadmap.py` | `55cf8e99a84ecb7b7035f592c17c4b4f909512b3dece96225e8261a4bbf7fc6c` |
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
