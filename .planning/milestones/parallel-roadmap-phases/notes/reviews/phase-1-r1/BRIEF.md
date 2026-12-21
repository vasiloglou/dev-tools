# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Can the committed #248 Phase 1 diff violate the approved spec? Aim for a short time-bounded review, about five minutes. Inspect all relevant code and evidence. Read the shared source once and verify matching generated copies by digest. Concentrate on concrete wrong results for explicit selection, observed readiness and offline routing. Read-only inspection only. No project execution or tests on this Mac, no SSH. Supply exact inputs for driver reproduction on beast-3. Label each finding F1., F2. etc on its own line. End with VERDICT: APPROVE or VERDICT: CHANGES_REQUESTED.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. The two plugins select the correct workflow and preserve legacy operations.
- C2. Malformed inputs are rejected and no unavailable, stale or conflicting observation grants a slot.
- C3. Preview reads committed data without effects and never launches work.

## The change under review

The work from `585e0b33109fbdab6b7a760a3d0ee7d2cffec896` to the working tree at `c90673af5e1a`. Its diff is `.planning/milestones/parallel-roadmap-phases/notes/reviews/phase-1-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/parallel-roadmap-phases/notes/reviews/phase-1-r1/diff.patch` | `e2366ae6faaa13b21d675c97ef797b76d767affac494952f0f6f4540ac2d2a01` |
| `.devtools/components/COMPONENTS.md` | `4b18ccf6e59a1884b377f843e665ec76d0a5282671a745637ec90b7b12836786` |
| `.devtools/components/modules/_root.md` | `f9ca285cdcd5cc8b3409ac04f341572f7798d6543d897a6f7e4b91b78f5c2472` |
| `.devtools/components/modules/skills.md` | `acbd255a0bc300538f50834105ee7264a27d0d74589e6bcfd6eae40ac9f87bcc` |
| `.devtools/components/scope-rulings/ci-local.json` | `66970f4a8c2a7a1345557552a45723f05a34abe669f4d01e03d511f06d60579e` |
| `.devtools/components/scope-rulings/generated-dvtm.json` | `ee2b77360043d058df438517f205f95ae976c0f354e649db4c7497489e5a6edf` |
| `.devtools/components/scope-rulings/generated-dvtp.json` | `30da00215446c7f7e345a8f98ab0796da236f1f3de8fb401dabfd12427fede54` |
| `.devtools/components/scope.json` | `299c739a807c86b20e53b38674b17cafdc56087e1345fa2d09693e0e787c4716` |
| `.devtools/components/verification.json` | `03a7a57b2cebc27ef2a43a6ce2dc39899571512061ecbe11508efb8a8f81fd33` |
| `.devtools/reach-evidence.json` | `315de237993fe039662096c9779f66f524ce451050dbf525496b723f60694d68` |
| `.planning/milestones/parallel-roadmap-phases/evidence/phase-1/initial-reading/BRIEF.md` | `d3977c2064496d4b5c7a8491c345575e4def2545f2c7dfd5d1af03a2c8db0c56` |
| `.planning/milestones/parallel-roadmap-phases/evidence/phase-1/initial-reading/FINDINGS.md` | `95f1483280894a62dd97a7c8bec92734bb8962748e1334273caccd862819ba4e` |
| `.planning/milestones/parallel-roadmap-phases/evidence/phase-1/initial-reading/brief.json` | `2c926f5664063f27853957a77178fa03c87d908ffd48ae1005286c7a4a0633be` |
| `.planning/milestones/parallel-roadmap-phases/evidence/phase-1/initial-reading/review.md` | `7a7f47eacf6dee9a6835489e2c4b036786fdc0f85ad155f4fb808fc7abf11b89` |
| `.planning/milestones/parallel-roadmap-phases/evidence/phase-1/initial-reading/run.json` | `db38b8f59819350971e816a72d00d1eff2de104acbb604ec3ca0d5c13367b999` |
| `.planning/milestones/parallel-roadmap-phases/evidence/phase-1/model-comparison.md` | `12df82429d402861a4202bd212712daa36ed93fb7056428c45d45768618b31c6` |
| `.planning/milestones/parallel-roadmap-phases/evidence/phase-1/model-results.json` | `7a8fbbe639e8f70e67d500272908432b3b4cfd12cb01fa269bd34fbe38a7aebc` |
| `.planning/milestones/parallel-roadmap-phases/notes/phase-1-REACH-START.json` | `5678e8cf3adeec757290b603d10b9bcf005b5d5ac25513c11e6fcfc539cfcf46` |
| `.planning/milestones/parallel-roadmap-phases/notes/phase-1-progress.json` | `5cd5c9b43ae0da9131d8c5f784606ae4d4dc7d4f6a9c157adbcad9ea48ff27bc` |
| `devtools/PLUGIN_VERSION` | `5c4a143e5b3305de27e0a1415e559b392899dedb99bc2f0d12286ac8e45b1a48` |
| `devtools/build_plugins.py` | `611cd4e2fc124bdcf90a901f8d6d46a09c2ba879a869a3b73b0c3953e3a93596` |
| `devtools/ci_local.sh` | `4ae80cc82f3d6d4bfc5cacbbc6a5ad1e69f1ed407cd3777f0caf8444fc82ae9f` |
| `devtools/plugin_inventory.json` | `4f092deb2012d1194caf2d723fa9e9004c69cf758802b3309bb5c56268c9585d` |
| `devtools/plugin_parity.py` | `b5684f4a352859018aa3e8304883e038f2efba83ffc6844f06e35bb619ba6364` |
| `devtools/release_plugins.py` | `e34257575e35fd1c6b4ed455ffa3784cb30840126c75bb412233c9b5c473890d` |
| `docs/milestone.html` | `c7822083308b4199c02afd1186d42a2c46b20aff2a56277c8b12eea6fd0a2738` |
| `docs/phase.html` | `5bac45c59388c976e07b81c229e43edfe611f60c37ad500a6db53b4b85906470` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `343fc0bf38da3cff260ebcfad710a0264f5583852d0717ef405751b8d72cec72` |
| `plugins/dvtm/skills/process-roadmap/SKILL.md` | `7aac39f622d475e7803cff0a9a696efe0b6ff120c26ce1b10405e746f2a88681` |
| `plugins/dvtm/skills/process-roadmap/phase-preview/model.orm.json` | `c043803a1e2dad5adbd070e9f94e2159c610366a8cf6c0f7c484b138f6f8ca66` |
| `plugins/dvtm/skills/process-roadmap/references/preview.md` | `9e56a52a6f6bfac918697642fa6f9934150a4c29287fd2c98b582bb97be175e0` |
| `plugins/dvtm/skills/process-roadmap/scripts/roadmap.py` | `a87c5b8f80566d2e17b4672af0ee81dad7769e74a72c532e104b9d74e6729530` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `f8027d74c874ac0766d475f680b3ff67af7a41b1a3245ee9a4f88e485bc978ae` |
| `plugins/dvtp/skills/process-roadmap/SKILL.md` | `f06041e26a1a3f02e22b6ab94f780b7bc584a6201e997770306354e7d6499428` |
| `plugins/dvtp/skills/process-roadmap/phase-preview/model.orm.json` | `c043803a1e2dad5adbd070e9f94e2159c610366a8cf6c0f7c484b138f6f8ca66` |
| `plugins/dvtp/skills/process-roadmap/references/preview.md` | `9e56a52a6f6bfac918697642fa6f9934150a4c29287fd2c98b582bb97be175e0` |
| `plugins/dvtp/skills/process-roadmap/scripts/roadmap.py` | `a87c5b8f80566d2e17b4672af0ee81dad7769e74a72c532e104b9d74e6729530` |
| `skills/milestone/process-roadmap/SKILL.md` | `1d7928bb860a4f9671a4bade5cb3a3bc01b6f5303ddbc595891d0267739d413e` |
| `skills/milestone/process-roadmap/phase-preview/model.orm.json` | `c043803a1e2dad5adbd070e9f94e2159c610366a8cf6c0f7c484b138f6f8ca66` |
| `skills/milestone/process-roadmap/references/preview.md` | `9e56a52a6f6bfac918697642fa6f9934150a4c29287fd2c98b582bb97be175e0` |
| `skills/milestone/process-roadmap/scripts/roadmap.py` | `a87c5b8f80566d2e17b4672af0ee81dad7769e74a72c532e104b9d74e6729530` |
| `tests/fixtures/plugin-parity/cells.json` | `73f0074f417dc95ca940aa22e8a3517c282b2bfca40a2e3130ec84d9e3808d69` |
| `tests/test_dispatch_delivery.py` | `95457917a6c74596d0d88d8aea1c0bb31aceecf293bf69b06a7ac746a1143438` |
| `tests/test_plugin_parity.py` | `80f4ce195b3ed8351dad6613e4270875a2710cac7300f16521647e50a0926415` |
| `tests/test_plugins.py` | `a1da071418b8a0925740dcde5d9b4f25073c74c550e86d405a671264de96cf58` |
| `tests/test_process_roadmap.py` | `de451f59575ab59c46e5c5e53102d4825b8a99b79382af61abf320e2f41aeeab` |
| `tests/test_release_plugins.py` | `26e8ac955633c66be677d0b54911d0b8e52587b72dba881dd76bce7528b78708` |
| `.planning/milestones/parallel-roadmap-phases/notes/phase-1-spec.md` | `263a87847a49faaf92c760c122c8143d741eaaa6be5d84ed5aa77c56383dc593` |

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
