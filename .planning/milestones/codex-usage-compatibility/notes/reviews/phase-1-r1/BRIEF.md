# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Try to refute O1–O5 in the approved phase 1 spec for #256. The original phase anchor b3e43b2e is preserved. Use the owner-approved integrated base 80cd27ce to exclude three unrelated upstream changes. Review the probe, schema projections, launch and effect boundaries, claim of observed usage, fixed progress reasons, operation bindings, fixture assumptions, both plugin exports, guidance and release inputs. Give concrete legal counterexamples, expected effect and source lines. Driver capture for this development phase was explicitly excepted by the owner. Read-only inspection only. Do not run tests, checks, product code, client probes, other helpers or network commands. Never read private state.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. Both real CLI versions admit static inspection only. Unverified usage or mismatched session identity cannot establish success. Only confirmed configuration drift can trigger the existing retry.

## The change under review

The work from `80cd27ce3f47236a255bb1f544ffc6f0cf6bb5a1` to the working tree at `630216e7bfc6`. Its diff is `.planning/milestones/codex-usage-compatibility/notes/reviews/phase-1-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/codex-usage-compatibility/notes/reviews/phase-1-r1/diff.patch` | `61820c20a29cccf54c272c63beba08ee93dba76ea14d9c1794e3e331ec061504` |
| `.devtools/components/COMPONENTS.md` | `e43b0fa3eb19daf8b5f82bf3e74c9ab00e0500e745846df2cb910cd563fe0c6b` |
| `.devtools/components/modules/_root.md` | `01ef0174ff458833eefe4dfa739dcebd1d4d83f85c76e61158f40c89ee44700a` |
| `.devtools/components/modules/skills.md` | `d8d782a757d14fee5326d532c235574ea2979461c6cc2bf1aa4fc34f4d130469` |
| `.devtools/components/scope-rulings/ci-local.json` | `9fcc2598c5e03f1e0cb4bf468ad45832d1448c76e35f855b70a2c067b7e1bb73` |
| `.devtools/components/scope.json` | `e33f273fe58dbee591a783904e470134b142fa9ff84c3b9a1893035a5f23c601` |
| `.devtools/components/verification.json` | `abdfa7ec2c747458aa010f12192f4c6e7369176d71190e6dcea1f8b926e62f90` |
| `.devtools/reach-evidence.json` | `78126d50f44f0023c549fe40e07dc5638637ec6a2a6a216ac9628c900683a14d` |
| `.planning/milestones/codex-usage-compatibility/001-plan.md` | `8033c7c5fbd4f6f4d4c90ffa6cb422b336f34de0d9af444411774ce88ff320dc` |
| `.planning/milestones/codex-usage-compatibility/notes/codex-usage-compatibility-plan.md` | `4636ecc0581e15ce9346e29a3140b4dea94631845a5de93b4295a21a0c6766e7` |
| `.planning/milestones/codex-usage-compatibility/notes/phase-1-capture.md` | `10bd2b93f8590e295ab9271869f2c58c84d53709d98f530988c1d996c67ab223` |
| `.planning/milestones/codex-usage-compatibility/notes/phase-1-checkpoint.md` | `094781b61283ebe1cc3e22695e02c559c943f609d72d993f4c0930771520e4f9` |
| `.planning/milestones/codex-usage-compatibility/notes/phase-1-corpus/README.md` | `5dbccd75cbec09ebeee6e23a95233a7af72cee31e9b6c0938a681a4c71055d9f` |
| `.planning/milestones/codex-usage-compatibility/notes/phase-1-corpus/baseline-inspect.txt` | `bcbf29516015ab0a35a726cb3157aa589aa0a8682d5c010b133a15c24eef3500` |
| `.planning/milestones/codex-usage-compatibility/notes/phase-1-corpus/expected.json` | `419079f6391346e965b2e02a48639e27c1f16056d69b21981bdbad5bb0de210b` |
| `.planning/milestones/codex-usage-compatibility/notes/phase-1-corpus/export-metadata.json` | `6a83999236c8d7aa9bf84256767260e04444b233d849be838bd4e24b0ad14d2f` |
| `.planning/milestones/codex-usage-compatibility/notes/phase-1-corpus/export-summary.txt` | `1e711af51db0772db4a694535cd058da228442910cf285f2cf5616d790fa4911` |
| `.planning/milestones/codex-usage-compatibility/notes/phase-1-gate.md` | `9e21e4938a8dd3344596a5f5931287719ebe2a671e906cf6940ff66a60331735` |
| `.planning/milestones/codex-usage-compatibility/notes/phase-1-implementation.md` | `2afb48d55f6d816c2509deb7aeb0ac313c7089f33724a50f0b456ead3b76b08e` |
| `.planning/milestones/codex-usage-compatibility/notes/phase-1-model/README.md` | `29a4fc936384934c433bc6b21582d43a6ff4020b321deab04e7cc57a8de1ceec` |
| `.planning/milestones/codex-usage-compatibility/notes/phase-1-model/bindings.txt` | `aae56e9bd993bb2c8fe2f04459243d285d984f7b79cda0c45256ee41b41530fa` |
| `.planning/milestones/codex-usage-compatibility/notes/phase-1-model/challenges.json` | `b479f01a504ec0575bad37d2b32b1cce4ac1d6eaf54b858d36d10e3b1408bf38` |
| `.planning/milestones/codex-usage-compatibility/notes/phase-1-model/codex-protocol/bindings.txt` | `f4cae31b7e9529389f123b5c059fc3616ce5105f1872289114429901d2203c90` |
| `.planning/milestones/codex-usage-compatibility/notes/phase-1-model/codex-protocol/conformance.json` | `16549acf1a10979766df8dffc83ef99315d1a115db4952f73e11b6410db60cf5` |
| `.planning/milestones/codex-usage-compatibility/notes/phase-1-model/codex-protocol/generated.log` | `1964e46f50cb0b8e13ef011578e32fc5b960e9e06cbfd0c913c6191eeb6acdf1` |
| `.planning/milestones/codex-usage-compatibility/notes/phase-1-model/codex-protocol/model.orm.yaml` | `46d1f09ca821cf3df7c017fc1f47e039748d93b027c392dc4eb4bfc0525beba5` |
| `.planning/milestones/codex-usage-compatibility/notes/phase-1-model/codex-protocol/model.verbalization.txt` | `57306a16db89b937311e32aef2d26d994bf79f8c16010589424a569ea53757ec` |
| `.planning/milestones/codex-usage-compatibility/notes/phase-1-model/evolution.json` | `ba7d5b90906d6a437fe1602e2871e23d3ed9090358594716b71a1c17569d5b18` |
| `.planning/milestones/codex-usage-compatibility/notes/phase-1-model/inventory.json` | `a8b69faafb37ffe3e9f7b917fe3ce4a88dc4aa4edb63dfcf41f7284148fbc297` |
| `.planning/milestones/codex-usage-compatibility/notes/phase-1-model/model.orm.yaml` | `2722fccb1a5ba9b8bba64a3489d098a06ce4b057362878271a841f00e7784490` |
| `.planning/milestones/codex-usage-compatibility/notes/phase-1-model/model.recovery.json` | `18e6baa4aa083aeaf0ab24ef83ca440db332187690391e871b622d07064eda22` |
| `.planning/milestones/codex-usage-compatibility/notes/phase-1-model/model.verbalization.txt` | `faa61350f84337cd2d2c83316b06febb2cee0a0d14359fe65d305b0fc2a6bd2b` |
| `.planning/milestones/codex-usage-compatibility/notes/phase-1-model/old.json` | `c0d9053ccf0768c3be8342db7b64324f4abd51b799ce62fe517bf1c6b62334a8` |
| `.planning/milestones/codex-usage-compatibility/notes/phase-1-model/reader-audit.json` | `1a4466b9b7e84f21c234813dd993793a6e3ce08f787788409210f628e2a1985d` |
| `.planning/milestones/codex-usage-compatibility/notes/phase-1-model/reader-selection.json` | `8cc99f19a38d20d42a2fb55bbe7b92d5338de7d24f630d76a8099cc4306d04b4` |
| `.planning/milestones/codex-usage-compatibility/notes/phase-1-model/real-inspection.json` | `2ff269f32105a96cb6bd3f6fb6f547eb33b88dd7029e0e256ce1668ded1549c6` |
| `.planning/milestones/codex-usage-compatibility/notes/phase-1-model/reversals.diff` | `c56da9d0125349ebd4f4881560ac5eb37cfb4f4266deda1ab0cd8782cba7b669` |
| `.planning/milestones/codex-usage-compatibility/notes/phase-1-model/spans.json` | `00efd4e2ae6765f859890b454be36cf2c6aca4822ff441a105293cb3d2e7e563` |
| `.planning/milestones/codex-usage-compatibility/notes/phase-1-model/verified.json` | `e32f680c82821d08702bfdd1f738346571db6cd76fdca41c4703c3f1a106ae61` |
| `.planning/milestones/codex-usage-compatibility/notes/phase-1-readiness.json` | `3cc15ee5142df215cf466df0a89e1e7887d0030fa8527f4ec13acac496300738` |
| `.planning/milestones/codex-usage-compatibility/notes/phase-1-spec.md` | `d25b9747179169edd75112ef390325d97832d94291b678645b21e7f184a57308` |
| `.planning/milestones/codex-usage-compatibility/notes/reach-start.json` | `d740ec654c18a1b7898367bc63c506be3080881e1dde480f3989b4ab335ec1bb` |
| `.planning/milestones/codex-usage-compatibility/notes/reviews/plan-r1/BRIEF.md` | `7d52e09d60bbd34fc3d39c58f9891607c9207fdaf2b08e2a56d5c7c4cbfbfbc9` |
| `.planning/milestones/codex-usage-compatibility/notes/reviews/plan-r1/FINDINGS.md` | `dedd202f84dbcfd93be1a41daa8b0977e24bee56f9df359d56c62ba267e9b068` |
| `.planning/milestones/codex-usage-compatibility/notes/reviews/plan-r1/brief.json` | `df18a03d888fb49d0bd5cf6846b7834c1bc4694a8368f596e5e9dab082fc8253` |
| `.planning/milestones/codex-usage-compatibility/notes/reviews/plan-r1/review.md` | `1ac559c8942457e01246576ad207ea46d32d27d30b8cb2e88c79757a8c2f5bf3` |
| `.planning/milestones/codex-usage-compatibility/notes/reviews/plan-r1/run.json` | `7533cf45d44bc59aaba41599730948324a0c2e6c2ae19936e3a8058eb1d655ae` |
| `devtools/PLUGIN_VERSION` | `6edc125f4bf7b8eb2750da8100c895cab0aba25e028a58d13469065acf3b4e80` |
| `devtools/ci_local.sh` | `728fd098b9e501a60d9f1398dc27662d487d7126c5dfc2a303de8c201fb6aa0c` |
| `devtools/plugin_parity.py` | `64e244546740594cce0f02208f1155142079ee1293896b31edd3808b742d04cb` |
| `devtools/release_plugins.py` | `372268987b62eca6ea030d96c863211a1da2f6428994cb6fe42d8dcf766accf8` |
| `docs/coders.html` | `b82c822e6a9fd8852c970c25384f7a12ffdad2c088de21b78e9792bf2121c03d` |
| `docs/milestone.html` | `a47e310aa4da2886257777b2dd216c8f1b248f5729276148fcad3953d9d66638` |
| `docs/phase.html` | `249dcf70b7c868aa50e9148b8a5bceb3d550660275c7e59e598fd9ebd8faf053` |
| `docs/token-accounting.html` | `f3ce7084f0c11fe736c3ee51d19c940e11a1d93b426af01ceab8d60e6551c994` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `cf8c9d5bc38e8633b111a58e4483c988ffdaaf742b87e40a20e2bf3c0836e517` |
| `plugins/dvtm/skills/coders/SKILL.md` | `290d82b5e2082092d86d1152ec9bdb43fe281dfd033b3f5d6b660286e2f7f90c` |
| `plugins/dvtm/skills/coders/scripts/usage_controller.py` | `df1766e22527eead5b0df96f3b565dc779f5508c83a742226efc0cfca36b2cd7` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `bc93d4c55ad8cec4aebd073e6cdc7561df87236c99a61f6bed49ccd0036ed1ed` |
| `plugins/dvtp/skills/coders/SKILL.md` | `db0f9ba06b4923575fcf59624d2df28f43a0a7dfd94c8030e1ebd1bd296ee81d` |
| `plugins/dvtp/skills/coders/scripts/usage_controller.py` | `df1766e22527eead5b0df96f3b565dc779f5508c83a742226efc0cfca36b2cd7` |
| `skills/coders/SKILL.md` | `4e7116275d01258b843904a24d8e4a5b021c66e2ff6e07342fa817305ec8ce16` |
| `skills/coders/scripts/usage_controller.py` | `df1766e22527eead5b0df96f3b565dc779f5508c83a742226efc0cfca36b2cd7` |
| `tests/fixtures/codex-protocol/0.177.4.json` | `7d47ca597a4d145b35dc42114c7ebf0d69efe8a699949796301ba346c5dfeefc` |
| `tests/fixtures/codex-protocol/0.179.0.json` | `46316fd838fd66bafdc5c43b54834f7614743549c4c0a8a4d07551aa70828547` |
| `tests/fixtures/plugin-parity/cells.json` | `8ce175d7611a1f8be512b051fdca9fe21aa52730cc34fb12c1d22688e2120ae4` |
| `tests/test_plugin_parity.py` | `4dbe3990118b1a0d84c954def6fe574a46028b8ea9ee0a06984f41d226473398` |
| `tests/test_process_roadmap_dispatch.py` | `ec33cbb9a55fb59ac9bde055a8cef8933d13ed830a146615b8145207b69ddeb7` |
| `tests/test_release_plugins.py` | `308c5733649d3f077962bdfa0ca0b656b26c1bbc3d9c3f171cce93c248443c6f` |
| `tests/test_usage_controller.py` | `8917e4f0f5eefb6529560e47eb515651fbab6dcdff6832ec5facc0f0b9443893` |
| `tests/test_usage_journey.py` | `4c3dbe383e88656d51abe0d315bf647876762888fc4555d6474286932c6ad2e8` |
| `tests/test_usage_progress.py` | `9671e555c8a8afcc325a6cd704a78504d7425923dd4f1ce91be5cbf0b080ae36` |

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
