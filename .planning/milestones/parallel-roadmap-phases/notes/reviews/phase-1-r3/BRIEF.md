# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Can the committed #248 Phase 1 diff violate the approved spec? This is the one authorized repair follow-up. Focus on the reproductions from phase-1-r2 and the changed lines since db601162. Verify their fixes and any regression they introduced. Keep the answer concise. Prior verification stays committed until the new review completes per verification-selection.md. Independent driver has the final gates running on beast-3. Limit the follow-up to repair validation and directly introduced regressions. Read the shared source once and verify matching generated copies by digest. Concentrate on concrete wrong results for explicit selection, observed readiness and offline routing. Read-only inspection only. No project execution or tests on this Mac, no SSH. Supply exact inputs for driver reproduction on beast-3. Label each finding F1., F2. etc on its own line. End with VERDICT: APPROVE or VERDICT: CHANGES_REQUESTED.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. The two plugins select the correct workflow and preserve legacy operations.
- C2. Malformed inputs are rejected and no unavailable, stale or conflicting observation grants a slot.
- C3. Preview reads committed data without effects and never launches work.

## The change under review

The work from `585e0b33109fbdab6b7a760a3d0ee7d2cffec896` to the working tree at `64e25a08eeb8`. Its diff is `.planning/milestones/parallel-roadmap-phases/notes/reviews/phase-1-r3/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/parallel-roadmap-phases/notes/reviews/phase-1-r3/diff.patch` | `2d169a44b391d17351e61fb33d0c3c60aa276e56febc8072945259db7103f8fc` |
| `.devtools/components/COMPONENTS.md` | `1fea4344a0e12e9ff91c1041b7251617928523f14032cf541f69b191928284c5` |
| `.devtools/components/modules/_root.md` | `f9ca285cdcd5cc8b3409ac04f341572f7798d6543d897a6f7e4b91b78f5c2472` |
| `.devtools/components/modules/skills.md` | `f0858929f50ac4cb86aaca608107b154f88641efb39e67261d2ebec117311f42` |
| `.devtools/components/scope-rulings/ci-local.json` | `66970f4a8c2a7a1345557552a45723f05a34abe669f4d01e03d511f06d60579e` |
| `.devtools/components/scope-rulings/generated-dvtm.json` | `fe2639eca15a935c2706f110d67ba329729e28be932c436a740a9ca2ef86d7b8` |
| `.devtools/components/scope-rulings/generated-dvtp.json` | `3ee7ede21052dc8003a60695dcfbae15f23ec22c50e981c7413809460105979e` |
| `.devtools/components/scope.json` | `729c66844c0938fb0f521f9b9d197ec9f88f7675f6fac0744d3e41faae390566` |
| `.devtools/components/verification.json` | `5fa8f3eb767069702c75beaf5b16a0d9869bd0d77b3fdaf2bef03207149ca53a` |
| `.devtools/reach-evidence.json` | `f98cf5073f69e7052496c2bd78f00d2da3a0888519bf8dbad6ec5eb9a29d58eb` |
| `.planning/milestones/parallel-roadmap-phases/evidence/phase-1/initial-reading/BRIEF.md` | `d3977c2064496d4b5c7a8491c345575e4def2545f2c7dfd5d1af03a2c8db0c56` |
| `.planning/milestones/parallel-roadmap-phases/evidence/phase-1/initial-reading/FINDINGS.md` | `95f1483280894a62dd97a7c8bec92734bb8962748e1334273caccd862819ba4e` |
| `.planning/milestones/parallel-roadmap-phases/evidence/phase-1/initial-reading/brief.json` | `2c926f5664063f27853957a77178fa03c87d908ffd48ae1005286c7a4a0633be` |
| `.planning/milestones/parallel-roadmap-phases/evidence/phase-1/initial-reading/review.md` | `7a7f47eacf6dee9a6835489e2c4b036786fdc0f85ad155f4fb808fc7abf11b89` |
| `.planning/milestones/parallel-roadmap-phases/evidence/phase-1/initial-reading/run.json` | `db38b8f59819350971e816a72d00d1eff2de104acbb604ec3ca0d5c13367b999` |
| `.planning/milestones/parallel-roadmap-phases/evidence/phase-1/model-comparison.md` | `12df82429d402861a4202bd212712daa36ed93fb7056428c45d45768618b31c6` |
| `.planning/milestones/parallel-roadmap-phases/evidence/phase-1/model-results.json` | `21ca79de85dbfb3e746b2d5cb757e42d35bdff402f8348adaba22a3219f30763` |
| `.planning/milestones/parallel-roadmap-phases/evidence/phase-1/verification.json` | `99b535c88364fc60cf1aa3deec2887a5996655f2d04f8b80d4a31153c3034527` |
| `.planning/milestones/parallel-roadmap-phases/notes/phase-1-REACH-START.json` | `5678e8cf3adeec757290b603d10b9bcf005b5d5ac25513c11e6fcfc539cfcf46` |
| `.planning/milestones/parallel-roadmap-phases/notes/phase-1-progress.json` | `5cd5c9b43ae0da9131d8c5f784606ae4d4dc7d4f6a9c157adbcad9ea48ff27bc` |
| `.planning/milestones/parallel-roadmap-phases/notes/reviews/phase-1-r1/BRIEF.md` | `95e7301713d50b7f6fd4f07dab486ab369ab95281363b7a3728bb1aaa294bf29` |
| `.planning/milestones/parallel-roadmap-phases/notes/reviews/phase-1-r1/FINDINGS.md` | `5ba64cbe02d82644ff3353c8bd090cd87b53a773fa95a57bbd64f7902914e092` |
| `.planning/milestones/parallel-roadmap-phases/notes/reviews/phase-1-r1/brief.json` | `2e822860be361cb4481a6d76a699f3978fa22e71b143c4480ada3a254c79f7e1` |
| `.planning/milestones/parallel-roadmap-phases/notes/reviews/phase-1-r1/diff.patch` | `e2366ae6faaa13b21d675c97ef797b76d767affac494952f0f6f4540ac2d2a01` |
| `.planning/milestones/parallel-roadmap-phases/notes/reviews/phase-1-r1/review.md` | `8d2b133487556e9a9c164a7a9b4cf713225ed89c8234f6d86d0dd5a7847f0609` |
| `.planning/milestones/parallel-roadmap-phases/notes/reviews/phase-1-r1/run.json` | `752fc5bda667c56c3ff60d0500b54607c123f16460ccc0174b4db811687232d2` |
| `.planning/milestones/parallel-roadmap-phases/notes/reviews/phase-1-r2/BRIEF.md` | `af892c7b68c6195b9ccc598775b510422bf6a4ffe2e91c9708f553eb1079dba2` |
| `.planning/milestones/parallel-roadmap-phases/notes/reviews/phase-1-r2/FINDINGS.md` | `23cf42489ddf8815c56ee4c15cba722c4dfcf77bc449ac9891d4361ea4077e24` |
| `.planning/milestones/parallel-roadmap-phases/notes/reviews/phase-1-r2/brief.json` | `fa712e2186acd3885fb703e3470f6e0fb4e98c791d8dfb1273a4303c0efbe7fb` |
| `.planning/milestones/parallel-roadmap-phases/notes/reviews/phase-1-r2/diff.patch` | `ce164492dba0095069be7b6ff3e18754a4335a6c0d3ec2ae7183e37915be3a02` |
| `.planning/milestones/parallel-roadmap-phases/notes/reviews/phase-1-r2/review.md` | `b3bc7d3eee46e83c493577e24d55117473790f6cf918563cf8b5a2b800c9004a` |
| `.planning/milestones/parallel-roadmap-phases/notes/reviews/phase-1-r2/run.json` | `871b24ab0b5f3e54d2692d4947ba3fb8938db5b4a41e66d7f999d409366bc1e3` |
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
| `plugins/dvtm/skills/process-roadmap/scripts/roadmap.py` | `13d6ce8fc2def7233525b9fd2ab43f855de45c6977196ca59a543b4f874113a6` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `f8027d74c874ac0766d475f680b3ff67af7a41b1a3245ee9a4f88e485bc978ae` |
| `plugins/dvtp/skills/process-roadmap/SKILL.md` | `f06041e26a1a3f02e22b6ab94f780b7bc584a6201e997770306354e7d6499428` |
| `plugins/dvtp/skills/process-roadmap/phase-preview/model.orm.json` | `c043803a1e2dad5adbd070e9f94e2159c610366a8cf6c0f7c484b138f6f8ca66` |
| `plugins/dvtp/skills/process-roadmap/references/preview.md` | `9e56a52a6f6bfac918697642fa6f9934150a4c29287fd2c98b582bb97be175e0` |
| `plugins/dvtp/skills/process-roadmap/scripts/roadmap.py` | `13d6ce8fc2def7233525b9fd2ab43f855de45c6977196ca59a543b4f874113a6` |
| `skills/milestone/process-roadmap/SKILL.md` | `1d7928bb860a4f9671a4bade5cb3a3bc01b6f5303ddbc595891d0267739d413e` |
| `skills/milestone/process-roadmap/phase-preview/model.orm.json` | `c043803a1e2dad5adbd070e9f94e2159c610366a8cf6c0f7c484b138f6f8ca66` |
| `skills/milestone/process-roadmap/references/preview.md` | `9e56a52a6f6bfac918697642fa6f9934150a4c29287fd2c98b582bb97be175e0` |
| `skills/milestone/process-roadmap/scripts/roadmap.py` | `13d6ce8fc2def7233525b9fd2ab43f855de45c6977196ca59a543b4f874113a6` |
| `tests/fixtures/plugin-parity/cells.json` | `73f0074f417dc95ca940aa22e8a3517c282b2bfca40a2e3130ec84d9e3808d69` |
| `tests/test_dispatch_delivery.py` | `95457917a6c74596d0d88d8aea1c0bb31aceecf293bf69b06a7ac746a1143438` |
| `tests/test_plugin_parity.py` | `80f4ce195b3ed8351dad6613e4270875a2710cac7300f16521647e50a0926415` |
| `tests/test_plugins.py` | `a1da071418b8a0925740dcde5d9b4f25073c74c550e86d405a671264de96cf58` |
| `tests/test_process_roadmap.py` | `ba6d8837859089669446f2adf3d26f837ec4678839a5791697f7cf5d3c69fdd4` |
| `tests/test_release_plugins.py` | `26e8ac955633c66be677d0b54911d0b8e52587b72dba881dd76bce7528b78708` |
| `.planning/milestones/parallel-roadmap-phases/notes/phase-1-spec.md` | `263a87847a49faaf92c760c122c8143d741eaaa6be5d84ed5aa77c56383dc593` |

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
