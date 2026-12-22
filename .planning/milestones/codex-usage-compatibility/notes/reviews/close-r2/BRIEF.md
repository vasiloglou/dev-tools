# Review brief: the milestone close

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Does #256 meet O1–O5 after the six close-r1 repairs? Give the full independent close review on the integrated b5a90938 base. Read record 003 and evidence/close/r2 for the current results at 4e982f8d. Prior records refer to their own revisions. acd57873 integrates #259 and rebuilds 0.2.112. 4e982f8d changes schema root and union checks, missing property handling, registered worktree exclusion and tests. Compare the prior ledger and the rerun of the original failures with the actual boundaries in the controller. Assess evidence quality, version pins, qualification, drift, usage and remaining risks. This is a procedural milestone with an owner exception for phase 1 development capture, and no live pilot. Verify digests and limit large generated files to the relevant changes. Read only. Do not run tests, project code, gates, helpers, network commands or client probes. Never inspect private state. Return concise numbered findings with criteria, locations, concrete reproductions, effect and whether a repair caused each one.

## The change under review

The files below, as they stand at `bebde99779a1`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/codex-usage-compatibility/notes/codex-usage-compatibility-plan.md` | `4636ecc0581e15ce9346e29a3140b4dea94631845a5de93b4295a21a0c6766e7` |
| `.planning/milestones/codex-usage-compatibility/001-plan.md` | `8033c7c5fbd4f6f4d4c90ffa6cb422b336f34de0d9af444411774ce88ff320dc` |
| `.planning/milestones/codex-usage-compatibility/002-phase-1.md` | `696346f095ba4573896f015b4694c58cd9c5a0e251b87f5d8eeaed66f35b92e8` |
| `.planning/milestones/codex-usage-compatibility/003-repairs.md` | `371a4d9532ffb76f0725446b0ddeccca0801e3ff529f80e833b784dabc860f5a` |
| `.planning/milestones/codex-usage-compatibility/evidence/close/r2/verification.json` | `208b1ea2b21cb5599f60fe90fb3428c529ddb3d7baae8e333f5facd607455d5e` |
| `.planning/milestones/codex-usage-compatibility/evidence/close/r2/observations.json` | `859afbbb3df75410762cb99779075c5bf509a2149ae53122b5255066b85d54fe` |
| `.planning/milestones/codex-usage-compatibility/notes/reviews/close-r1/FINDINGS.md` | `acb4e7e74f5904509bcb72327220cc292d5122beefa0964496ba5ca711d7d535` |
| `.planning/milestones/codex-usage-compatibility/notes/reviews/close-r1/review.md` | `70596e009bb1b2613a467800b38bccc04075508ba25878d5b01c4d78a5a474e1` |
| `.planning/milestones/codex-usage-compatibility/evidence/close/controls.md` | `52927c9025a46e50e49d7a679138c4d82e403bf38bfe77ecf17ddcfb49c1832d` |
| `.planning/milestones/codex-usage-compatibility/evidence/close/controls.json` | `e56b01b3a9e88e03cc2807ceacc18ff1d8f0092a32aa52b0bf08b0f0bda6cca3` |
| `.planning/milestones/codex-usage-compatibility/notes/phase-1-spec.md` | `d25b9747179169edd75112ef390325d97832d94291b678645b21e7f184a57308` |
| `.planning/milestones/codex-usage-compatibility/notes/phase-1-capture.md` | `10bd2b93f8590e295ab9271869f2c58c84d53709d98f530988c1d996c67ab223` |
| `.planning/milestones/codex-usage-compatibility/notes/phase-1-gate.md` | `9e21e4938a8dd3344596a5f5931287719ebe2a671e906cf6940ff66a60331735` |
| `.planning/milestones/codex-usage-compatibility/notes/reviews/phase-1-r1/FINDINGS.md` | `1b698e7847e5ac00bfa7b7c3d1c37e463ddf3050e56dfaa8405b1978fed0407f` |
| `.devtools/components/COMPONENTS.md` | `ba58b40e232d38d0c4ccb4d6779605a42a3bfe47821ed8266dce54ea5ffa1371` |
| `.devtools/components/modules/skills.md` | `dae43ff353ddbb158676c0fc064e223fc2e44d1f5d03159204b364114de71e58` |
| `.devtools/components/verification.json` | `04981a88e7674614b84c31734082e20a66aa78e4fc3a5d34713a5fad57014ba1` |
| `.devtools/reach-evidence.json` | `d870f2b0b8fcdf8835e563a523163e1fc16d15c117f38b50d48a4f2cebccae62` |
| `plugins/dvtm/skills/coders/scripts/usage_controller.py` | `e2c8de1a84906e39b8b30adba872090bc05039bbd93dfc65d6b87cbef47ee4f9` |
| `plugins/dvtp/skills/coders/scripts/usage_controller.py` | `e2c8de1a84906e39b8b30adba872090bc05039bbd93dfc65d6b87cbef47ee4f9` |
| `skills/coders/scripts/usage_controller.py` | `e2c8de1a84906e39b8b30adba872090bc05039bbd93dfc65d6b87cbef47ee4f9` |
| `tests/test_usage_controller.py` | `f06d1e7d04034b21ddbe9f279cfb0acb1de9fed848e7ee63ab022451db26c4d9` |
| `tests/test_usage_progress.py` | `785d738a80611e6b1e5581cb6fce72e538a904c0cf7aa393054f8867f34e3a3c` |
| `skills/coders/SKILL.md` | `4e7116275d01258b843904a24d8e4a5b021c66e2ff6e07342fa817305ec8ce16` |
| `devtools/PLUGIN_VERSION` | `47ca808260033c904afecf92f4f5e48668c9624c2b2e8d3e9b98aead0c3e7d8a` |
| `devtools/ci_local.sh` | `2ffc4669cc5dbc0e6890760de7e13fc1eefbafe8e0b1d56d57ee1e31d2954303` |
| `devtools/plugin_parity.py` | `ea48e08821e09733105d3d8ae1c984d4a965aaeb0e8373c431da565c62ef66b8` |
| `devtools/release_plugins.py` | `4127f96759e7a333f8c80e8ab3109dd52c70de7152f7a44e1dd699a8c7263cda` |
| `tests/fixtures/plugin-parity/cells.json` | `8d7a6936beaba2aaa479c991c26575a4500471935bd5744d7a5e3003cebcc8ed` |
| `.devtools/components/scope.json` | `fad2bb63e07153b4d5edb2ccf3fe639ebe9c4bce75c54b226ab4a60c4cbb27f0` |
| `.devtools/components/scope-rulings/ci-local.json` | `30e7d05c51c1bcf489d8e63ce4fd619887d4bea0cefc43ad4677da0cc8ad4004` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `292925c055978c2937d770c8a934ac34919ffbbb885feefc2a7adb291ccd6782` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `b1209911e130128685a5ee4a4a0ca15ec8fc893b0425baa55fd77741833946a2` |

You may read anything else in the repository that helps you answer.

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
