# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Can the Phase 1 preview in bee7427f..e0d49acf satisfy the approved phase-1-spec.md and milestone obligations O1, O2 and O8 for #171? Try to refute each claim with inputs beyond the six examples. Trace roadmap.py, native reader integration, test assertions and both installed delivery paths. Keep later dispatch, authority and recovery features outside this review. Use numbered findings F1, F2 and so on, with repository path and line, concrete reproduction, expected and actual behavior, and consequence. Separate inspection from execution. State which claims held up and what the read-only packet could not establish.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. The committed manifest and the effective plan determine phase order and a complete dependency graph even with selection. Invalid requests fail before any partial result or effect.
- C2. Only verified prefixes, current bindings, ancestry, producer records and committed input histories advance a phase, including native and ordinary cases observed from a third checkout.
- C3. Current gates, capacity, activity and conflicting writes determine eligibility. Missing, stale or moving observations cannot silently enable a later phase or authorize work.
- C4. The preview is read-only, handles arbitrary supported names and planning roots, and preserves existing workflows across both installed plugins and sync. The tests and parity probes detect regressions in these claims.

## The change under review

The work from `bee7427f5b2700cb680f87cb5271f88748b99b5f` to the working tree at `e0d49acf85a5`. Its diff is `.planning/milestones/parallel-milestones/notes/reviews/phase-1-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/parallel-milestones/notes/reviews/phase-1-r1/diff.patch` | `691e4cd18004cee0afd37a4b911b4ed401409b91c6746c9ce2265a0ad3d842ce` |
| `.devtools/components/COMPONENTS.md` | `297971141fa0e8d5e5e4df77749cc4df030af3a9fecae7dcefd11e5f29657559` |
| `.devtools/components/decisions/1a516c12ebae4c668817c5b7341c98f4.json` | `a5ea7a5619d03d87ba5b9151c6ec21eb53c984b6d5206cb60ae84576d3a01bff` |
| `.devtools/components/decisions/1f418ca6748e4861b87e119a044daa80.json` | `227b4fb5473dce3bf8685ef3a42d3d8a6acfc784a4e5b96e1a941d7e27ca1b1e` |
| `.devtools/components/decisions/91b080f295344428944d3f9214a659c0.json` | `fd7d4aafa76128d869e2b774e0e663bd8afcc3661328a7f700c2efcc17393b7a` |
| `.devtools/components/graph.md` | `c1a2bd204e14c5bc00b0def46d8566f3e86eaa50d8285285551598ebe87be128` |
| `.devtools/components/modules/_root.md` | `34df1e01732b1d8fb99d9ac714948f264f76cf1daffd6ec4db60878de2ca406d` |
| `.devtools/components/modules/skills.md` | `09a6a126b71de251afe740fc13ca7236cfb263deb7f8126a03c12737f7697433` |
| `.devtools/components/receipts/07406836834944d5ba7ba5b9e57a4348.json` | `4d4de41140e7667b9d3385da7af667557bd411320c9640bd858ea1b510b2ca5c` |
| `.devtools/components/receipts/1e2d58c3548d400b875bbaea874cd08e.json` | `36befc032b8e49d262abe152edb2e866a7743d99f6dd1ecc2fc78175cc874cb9` |
| `.devtools/components/receipts/2f0705670164494a8479332208091ac7.json` | `3818c60b84b58f59c81d85307692d14552e251335ae908b832ecab61e9b5a127` |
| `.devtools/components/receipts/4d9f2f8dc1d049ae8ca1264647727194.json` | `df3f5249bec05eafbd4338efc0af07c6c42f5d8fe329f8498462bf3a60d4f87b` |
| `.devtools/components/receipts/544c00003e6f4909bc6c3c1ff5e6eb55.json` | `d6f5b91a4a85a5f10cd8f2b7c166a87c63006f46e74ce4c35abbac213f024783` |
| `.devtools/components/receipts/57ff1a77d4b849b49033ca477c2db841.json` | `1ed29421da3a0f87f5e0a1816be5bbd8841cd1a69a59a56b0ae6c4e733f75417` |
| `.devtools/components/receipts/66752f20e6b5460f93a996d4b37ee69c.json` | `05f2367bd5adfb6724eea0e00b949682ac98157ec8dd19a3b69039c6f96c0c9b` |
| `.devtools/components/receipts/73b0b404f7f34d2e86eb35c3181486c0.json` | `540ae74bf48983c6d3d5eb1085d617cfc03daa44aa5f8cceb1e0bd85d4709457` |
| `.devtools/components/receipts/8e1dd0d78ff049e1a6340c2015e61abb.json` | `a67a9deb8de259ddc3ac992323a03837b3b49cfe10c11d71a65d927f0d97457e` |
| `.devtools/components/receipts/90f9fc12d8f94a1286ef673573e86d14.json` | `1fb42229185e5fba550ef551f37ca162c01139976d9037fee5417abf973bc85b` |
| `.devtools/components/receipts/b9a887c47cda4931b2cad56f58b8123e.json` | `2fd13ddde6bdfc4dd6083cdd09042a837c4c04460c0b2abae470193e7bdec165` |
| `.devtools/components/receipts/e928806e88d843d2bc0264a6124fcbff.json` | `88dcbe4672820e865fed63433189b027d09a90fa879b2e66d5305b66f2a95d93` |
| `.devtools/components/receipts/f80aea653bd849ebb455c67bfced53ee.json` | `e2f95000447b102b07f5c9c40c01f3f987b2ec484074c46d67844010931a81a7` |
| `.devtools/components/receipts/faea1e45251649329d53923e5f96b130.json` | `5f0886d3379262bcb681581365a991b22f4252f5617a7c1465fbd8ea79ecde33` |
| `.devtools/reach-evidence.json` | `da5d3f34422f36692581a69185a3fe93c2b655a49ce2e48b8711b9b09cd6d2de` |
| `.planning/milestones/parallel-milestones/evidence/phase-1/entry.md` | `75075210281210ecf07cac9558a08bc1d1db2693449f897997afb03fa3fa5cd2` |
| `.planning/milestones/parallel-milestones/evidence/phase-1/first-run.md` | `463a93337e739533323bf7ca22858557f27a75446d0f0ae8b0e7a913f18365ba` |
| `.planning/milestones/parallel-milestones/evidence/phase-1/reach-start.json` | `40ad43c9a9a477f83194485bb1efea75dcfbcd27e77ac1ebb5d7954d45b98312` |
| `.planning/milestones/parallel-milestones/evidence/phase-1/readiness.json` | `d9578b733e93050a8e319e66780492602649cb36a9bf438a85f792462b8e14a6` |
| `.planning/milestones/parallel-milestones/evidence/phase-1/runs/g1-native.txt` | `723bc18d9941a2a7f79338998fb5d9e9bb19cb38900bb6747471118bdb244205` |
| `.planning/milestones/parallel-milestones/evidence/phase-1/runs/g1.txt` | `3f2be5e1b2ce940864cb84b2cab0730805bd3a4b569ead1df24b7a3eeef1ae32` |
| `.planning/milestones/parallel-milestones/evidence/phase-1/runs/native-reach.json` | `ae4d2713163b59f01c97f28607f7078f8549e9ebb922e248be1dcdbc2c86ba49` |
| `.planning/milestones/parallel-milestones/evidence/phase-1/runs/preview-reach.json` | `3a936951ec3224650f5bedd3fa0ff01b00aa39e6ca5edb36a971aff0dc8ad5f3` |
| `.planning/milestones/parallel-milestones/evidence/phase-1/verification.md` | `61279f3a559ade5d92f234a11c16d5a0c81161d54f1042bc42fcbe54de964c85` |
| `.planning/milestones/parallel-milestones/notes/phase-1-answers/README.md` | `cdcadd0c5480a15e47d311a9d05f11e3c47bb71a06be1e17981659228bd62bab` |
| `.planning/milestones/parallel-milestones/notes/phase-1-answers/drafts.txt` | `cf2adb611a92ab6f99e28592ef11278866ebdc81d3f2b8048aeed6b0928ad9ae` |
| `.planning/milestones/parallel-milestones/notes/phase-1-answers/early.txt` | `e7551801d0f65b684c212d567a0d9080bddacbc0ab3d914371472b750b886418` |
| `.planning/milestones/parallel-milestones/notes/phase-1-corpus/README.md` | `b2caa55906a59ac87e52529dea7d5725d645271fd26f4e882bc347c55003bb6b` |
| `.planning/milestones/parallel-milestones/notes/phase-1-corpus/derivation-backends.json` | `2d617d164b1da0000db9fdb97cd23e45ad7545c92ac9fd54b6910757bceccbe5` |
| `.planning/milestones/parallel-milestones/notes/phase-1-gate.md` | `71a290d2e3857788613e56d031217251343e09faf2311180c6b52b5ac553b988` |
| `.planning/milestones/parallel-milestones/notes/phase-1-spec.md` | `a1ef41cf03d2a5e2efe722cf9601878861301ebcaf43a8e4e8643398535cc70e` |
| `README.md` | `4dbd128ec8e09955add678fd8a2e9d488eb0c75d0bbb1f1e0c5d8dc0587d08e6` |
| `devtools/PLUGIN_VERSION` | `8dac04ed095a93b566f2817709084d1edff1cf338a57d2793c456e575b3aba73` |
| `devtools/build_plugins.py` | `37dea45035e4fe18019f2a94949ab3aa0ef08d8a12d41c427bad10ff5a9bba43` |
| `devtools/ci_local.sh` | `1fca195472b8b7aa94724458efe45cd2b7001b38e2692febb47f9db9aa4f85cc` |
| `devtools/plugin_inventory.json` | `59a76ae167b63380cd93828e4739a65aea897f95c92b284d31f5767596ab80f8` |
| `devtools/plugin_parity.py` | `dfedf6331f91d4799335b5f0bd6564b3a0255e80bbfcce5bb3aa80fd09b8dfd3` |
| `devtools/release_plugins.py` | `c2f733f081d516a78060919b5b8f2294a301b75e7f4527193802869e81906649` |
| `docs/milestone.html` | `91c4f9a4f6194c9bfa8cf032553b03d24669356d593218e76ac90d1df08a6a80` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `f192677a0cc5bc41336ed6420ded53e16327d81add1f4a28d81dc7ce83980c0c` |
| `plugins/dvtm/skills/process-roadmap/SKILL.md` | `78d70f4cc88ff0db424f354e5cac341852c1629dd0be0b9ad8812120520d23b0` |
| `plugins/dvtm/skills/process-roadmap/agents/openai.yaml` | `a1499d95abd8447558c535fe5554adcc3c9b988a0a39264a6283d430effe1e94` |
| `plugins/dvtm/skills/process-roadmap/examples/derivation-backends.json` | `2d617d164b1da0000db9fdb97cd23e45ad7545c92ac9fd54b6910757bceccbe5` |
| `plugins/dvtm/skills/process-roadmap/references/preview.md` | `3ff8af71e40504c6360f39b3669b3534d13518e12f6ea5a209e8f5574dcf390f` |
| `plugins/dvtm/skills/process-roadmap/scripts/roadmap.py` | `4f0ad9218e78ca2c3a0a675a1af44ca109c6a4100ea910af3f5b9b3fc9ef439d` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `943668a3d2e278ee103aeb476292e6fef12e87935ca1a7b0a435e88723831450` |
| `plugins/dvtp/skills/process-roadmap/SKILL.md` | `5043712b33288cb15fad82ee02a26efbe7dc03349069f0bc128547f34de48c96` |
| `plugins/dvtp/skills/process-roadmap/agents/openai.yaml` | `a1499d95abd8447558c535fe5554adcc3c9b988a0a39264a6283d430effe1e94` |
| `plugins/dvtp/skills/process-roadmap/examples/derivation-backends.json` | `2d617d164b1da0000db9fdb97cd23e45ad7545c92ac9fd54b6910757bceccbe5` |
| `plugins/dvtp/skills/process-roadmap/references/preview.md` | `3ff8af71e40504c6360f39b3669b3534d13518e12f6ea5a209e8f5574dcf390f` |
| `plugins/dvtp/skills/process-roadmap/scripts/roadmap.py` | `4f0ad9218e78ca2c3a0a675a1af44ca109c6a4100ea910af3f5b9b3fc9ef439d` |
| `skills/milestone/process-roadmap/SKILL.md` | `da698a8d3cac9e276875bf33952647ba56dc78f0c4666b6b7192ca45e76d9a88` |
| `skills/milestone/process-roadmap/agents/openai.yaml` | `a1499d95abd8447558c535fe5554adcc3c9b988a0a39264a6283d430effe1e94` |
| `skills/milestone/process-roadmap/examples/derivation-backends.json` | `2d617d164b1da0000db9fdb97cd23e45ad7545c92ac9fd54b6910757bceccbe5` |
| `skills/milestone/process-roadmap/references/preview.md` | `3ff8af71e40504c6360f39b3669b3534d13518e12f6ea5a209e8f5574dcf390f` |
| `skills/milestone/process-roadmap/scripts/roadmap.py` | `4f0ad9218e78ca2c3a0a675a1af44ca109c6a4100ea910af3f5b9b3fc9ef439d` |
| `tests/fixtures/plugin-parity/cells.json` | `b74a5423fc5620e74473c3261fbb18a4e0ec284b34733d920249ba815f07648f` |
| `tests/test_plugin_parity.py` | `d35b975a48401916f9cc310390f601529d637e4a8ba2737b302e6828ec171b79` |
| `tests/test_plugins.py` | `ba9cea2c8ddbf21eda3fa69e3b0ffeb4621baef075268ecdac5192449eb2851b` |
| `tests/test_process_roadmap.py` | `60fad481d9d9e93ff3deb4d382d9077bde66e573b2dd80116bc9432b976d6db0` |
| `tests/test_release_plugins.py` | `4812bb632beea61a892f9bd1be85625fd5819b81ea86c19b264a73fdd2041eea` |
| `tests/test_sync.py` | `2c70124f789cac4963e58be5003156fe3c212e48618b0324257b4cfcc173e148` |
| `.planning/milestones/parallel-milestones/notes/parallel-milestones-plan.md` | `90c7db935b365558ba15f147d73f696660a46c49bd14641bbb7234432bbd5973` |
| `plugins/dvtm/skills/process-phase/scripts/milestone_state.py` | `a2fdd9d9f26d3783b3b74d3111c7f993ed70cffdc269d66d3afd54c07d6bb257` |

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
