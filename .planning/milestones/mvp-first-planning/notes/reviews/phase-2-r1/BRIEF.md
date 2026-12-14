# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Review the phase 2 changes adversarially for violations of C3 and the approved spec. Review the shared source first, then tests and docs. Check direct, historical and delegated paths, locked contract coverage, actual prototype call on exact candidate, stale evidence, wave replay, gaps, adoption, aliases and permitted independent leaves. Separate demonstrated regressions from optional additions. If truncated, identify the precise coverage boundary. Reachability evidence follows review at the record gate. Read only. Do not invoke external tools or other reviewers. Report each finding with a distinct F-number and concrete counterexample. Do not access .codex, credentials or personal files.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. New phases require coverage of all retained contract tests and bind the first plan to a locked case.
- C2. The broken scanner blocks progression. An explicitly observed success admits the filter in both installations.
- C3. Prior unmarked phases continue. The same current phase cannot silently lose the new contract.
- C4. The 22 focused cases, 30 impact and 302 packaging checks and 42 paired probes exited 0.

## The change under review

The work from `1b5b7569c1846871c5e25b1136b2c0fcc6c3e19a` to the working tree at `816fb60b95f2`. Its diff is `.planning/milestones/mvp-first-planning/notes/reviews/phase-2-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/mvp-first-planning/notes/reviews/phase-2-r1/diff.patch` | `fd1dd95727ae6ca55d3f2436116ec390b0f076ef7051b10157e252c13a33beb8` |
| `.planning/milestones/mvp-first-planning/notes/phase-2-spec.md` | `4206fcf1f4b55acf9c22df2575386eb53283784dc87619980be426566346d6c9` |
| `skills/phase/phase-tests/SKILL.md` | `3bad2aa7628bc2f0204b4836abc55f3df176e77109096b12906e51bb898c0f1c` |
| `skills/phase/process-phase/SKILL.md` | `79ef89d518fbf057ac97539768b6f24636f92ec8dba28f06257222ec8c4b60b1` |
| `skills/phase/process-phase/references/artifact-formats.md` | `e9e73768e85064dccacac15118fa31f75742d69e371279c6ae76f9cedc9a9ce9` |
| `skills/phase/process-phase/references/discuss.md` | `2c3af0bfa62072cf3d81ce0288d2426700bd9e8a0470cd0ac747dd6a522bc4aa` |
| `skills/phase/process-phase/references/implement.md` | `85b893bf3c6f2c0fbf4d0821985e98ab19e1efbacfe02a0588fe9567c5a8a1dd` |
| `skills/phase/process-phase/references/plan.md` | `6f825835c344ce54b23e86b02c7e8f8f29b5bf0b7a0602b4e2f5100ccdebe24c` |
| `skills/phase/process-phase/references/specify.md` | `c024360e0a2294867326f6ed79074fdf9085047fc5b56810f960b785aaa90fa4` |
| `skills/phase/process-phase/references/verify.md` | `437457d910d2bf97e312847cb1291b1e9498268675adc5fe0f4ac6d62a9f4876` |
| `skills/phase/process-phase/scripts/milestone_tests.py` | `907da042e3dff9e8041823dc0476354cf2184aa19a9c46c04184b4ada73942ee` |
| `skills/phase/process-phase/scripts/phase_tool.py` | `507a19e7521895f8161301898dc2cc40b3e6e05cfd27cb263b72f9a68fe7ac7b` |
| `skills/phase/process-phase/templates/CONTEXT.md` | `4b48fe9cf9811dc944707fba13cfd245509a2ef6407a374b2c2ff1bf061e1169` |
| `skills/phase/process-phase/templates/PLAN.md` | `7cf3105e92bcef20001d58eafe29a79a9a5347d84c96348095450eb87dd0ded5` |
| `skills/phase/process-phase/templates/SUMMARY.md` | `8b0d070b7bf850d2af874cdf6930b75ebf595a709f7f35b0d776c753866d286e` |
| `skills/phase/process-phase/templates/TESTS.md` | `b1a6e0a7470955117e677fa75b6f05fc7e6589d7b4e85a577b1132ee29e724b2` |
| `skills/process-phase.md` | `5ec1fa87f2b2e28ec16c28a7276399d38e4937efb27cdf1c0b9252914bf679e7` |
| `devtools/PLUGIN_VERSION` | `40c43ab8e7ce30cc40918279add8264f655245245092136cf31362f990100836` |
| `devtools/ci_local.sh` | `b199abadc75ed9551df43c85f8e3c18467980fd409775b6632f8f56991aeeea0` |
| `devtools/plugin_parity.py` | `06f9fa102036f6aafc8d0293b8bd2579d1b63d4e9cdd550bef677862dc0c44bd` |
| `devtools/release_plugins.py` | `8e2d7644c782660a6fe044e4ecf86ed5851554a539bf6ba8135d1037a0a9053d` |
| `tests/fixtures/plugin-parity/cells.json` | `4e54650bc8afa86b638cbedf1ccf8e605563380307c863eb3bc29c1b30d9e3dd` |
| `tests/test_phase_rehearsal.py` | `73bb5467db00cd97166da7bf7641839c67b17f6d9727e56e5c64364683e3d8ef` |
| `tests/test_plugin_parity.py` | `1c022c8014fad41e23109fcebd864aeb1de977041db85bc11cc369bd451606c2` |
| `tests/test_plugins.py` | `a2d79d34c212aa1a4a4b6da7aa742234d9dbe50b5e6cc26fcbc200f254f2d242` |
| `tests/test_tools.py` | `b0f961a17bbec45f0818e207e862e10c4f3a3a3851fc6cdc8528bfe2f9766eb8` |
| `docs/phase.html` | `32aefbee20237e862139da2eaf6b64b0ef1786f1f01113fd8c3faf1a69a5c3f2` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `19e59db9954b5111cbb02818a971412446a97e6b5434a3d9c38ee66eed846a79` |
| `plugins/dvtm/skills/commit-checks/references/phase_tool.sha256` | `703541d83ca628ff69a2a935275b24b2b54eebc490ccaf5da692bdb32612e2ec` |
| `plugins/dvtm/skills/phase-tests/SKILL.md` | `3c1f93838b2e94059d92fd96cd88ab5e99107108a44a970595521cf2ff48e72b` |
| `plugins/dvtm/skills/process-phase/SKILL.md` | `3af033e07c60bdedaad8aeff3b73d741c534e428f6bdfdffa633ade6d7299b7e` |
| `plugins/dvtm/skills/process-phase/references/artifact-formats.md` | `6a16d2585687edb8b8718e0cfaa1efb0f2ea1f88b04e27d9385d193f39022e0d` |
| `plugins/dvtm/skills/process-phase/references/discuss.md` | `36beb3aadf6eed15757de9ca888e716ea4244dd85143b40cdde27e62a0e2182d` |
| `plugins/dvtm/skills/process-phase/references/implement.md` | `2cebd0ebdbaae48e2472132ef50710488a7559e7f1bd0fb7e46365e840a54bda` |
| `plugins/dvtm/skills/process-phase/references/plan.md` | `272d76cfdb3af69b9c9d2d5056fa3af3a2e2016342156d0b1f5cfb69971a8697` |
| `plugins/dvtm/skills/process-phase/references/specify.md` | `6fd0afe6e4966c2dfb5879dcd36df8311d9df219251074d18bbeed5079a37070` |
| `plugins/dvtm/skills/process-phase/references/verify.md` | `73c326f3ef2bb2b47078c683c06b9e31926c7110111832fd49fa098f779104e2` |
| `plugins/dvtm/skills/process-phase/scripts/milestone_tests.py` | `907da042e3dff9e8041823dc0476354cf2184aa19a9c46c04184b4ada73942ee` |
| `plugins/dvtm/skills/process-phase/scripts/phase_tool.py` | `507a19e7521895f8161301898dc2cc40b3e6e05cfd27cb263b72f9a68fe7ac7b` |
| `plugins/dvtm/skills/process-phase/templates/CONTEXT.md` | `4b48fe9cf9811dc944707fba13cfd245509a2ef6407a374b2c2ff1bf061e1169` |
| `plugins/dvtm/skills/process-phase/templates/PLAN.md` | `0635a0ecb564379103133ab2b94cee188f02836c394e9c1f9087cd0b63f3372b` |
| `plugins/dvtm/skills/process-phase/templates/SUMMARY.md` | `8b0d070b7bf850d2af874cdf6930b75ebf595a709f7f35b0d776c753866d286e` |
| `plugins/dvtm/skills/process-phase/templates/TESTS.md` | `b1a6e0a7470955117e677fa75b6f05fc7e6589d7b4e85a577b1132ee29e724b2` |
| `plugins/dvtm/skills/process-roadmap-phase/SKILL.md` | `01b630d08c0157c3f55871888d560c2a0bcebb72a972761b4b86c77be4d64f38` |
| `plugins/dvtm/skills/process-roadmap-phase/references/artifact-formats.md` | `6a16d2585687edb8b8718e0cfaa1efb0f2ea1f88b04e27d9385d193f39022e0d` |
| `plugins/dvtm/skills/process-roadmap-phase/references/discuss.md` | `36beb3aadf6eed15757de9ca888e716ea4244dd85143b40cdde27e62a0e2182d` |
| `plugins/dvtm/skills/process-roadmap-phase/references/implement.md` | `2cebd0ebdbaae48e2472132ef50710488a7559e7f1bd0fb7e46365e840a54bda` |
| `plugins/dvtm/skills/process-roadmap-phase/references/plan.md` | `272d76cfdb3af69b9c9d2d5056fa3af3a2e2016342156d0b1f5cfb69971a8697` |
| `plugins/dvtm/skills/process-roadmap-phase/references/specify.md` | `6fd0afe6e4966c2dfb5879dcd36df8311d9df219251074d18bbeed5079a37070` |
| `plugins/dvtm/skills/process-roadmap-phase/references/verify.md` | `73c326f3ef2bb2b47078c683c06b9e31926c7110111832fd49fa098f779104e2` |
| `plugins/dvtm/skills/process-roadmap-phase/scripts/milestone_tests.py` | `907da042e3dff9e8041823dc0476354cf2184aa19a9c46c04184b4ada73942ee` |
| `plugins/dvtm/skills/process-roadmap-phase/scripts/phase_tool.py` | `507a19e7521895f8161301898dc2cc40b3e6e05cfd27cb263b72f9a68fe7ac7b` |
| `plugins/dvtm/skills/process-roadmap-phase/templates/CONTEXT.md` | `4b48fe9cf9811dc944707fba13cfd245509a2ef6407a374b2c2ff1bf061e1169` |
| `plugins/dvtm/skills/process-roadmap-phase/templates/PLAN.md` | `0635a0ecb564379103133ab2b94cee188f02836c394e9c1f9087cd0b63f3372b` |
| `plugins/dvtm/skills/process-roadmap-phase/templates/SUMMARY.md` | `8b0d070b7bf850d2af874cdf6930b75ebf595a709f7f35b0d776c753866d286e` |
| `plugins/dvtm/skills/process-roadmap-phase/templates/TESTS.md` | `b1a6e0a7470955117e677fa75b6f05fc7e6589d7b4e85a577b1132ee29e724b2` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `9ce17f085a30cdfc8580a4d963b424d751907cf7c2a83703956a22e396452f94` |
| `plugins/dvtp/skills/commit-checks/references/phase_tool.sha256` | `703541d83ca628ff69a2a935275b24b2b54eebc490ccaf5da692bdb32612e2ec` |
| `plugins/dvtp/skills/phase-tests/SKILL.md` | `072fce5744bbc4d2afacd8203168dc4655ff30cab73d2ac578ed081677254879` |
| `plugins/dvtp/skills/process-phase/SKILL.md` | `2fe93fdfcd6674eac54fee69b5ab8c7126067557c70891df259ff2ac5596e046` |
| `plugins/dvtp/skills/process-phase/references/artifact-formats.md` | `6a16d2585687edb8b8718e0cfaa1efb0f2ea1f88b04e27d9385d193f39022e0d` |
| `plugins/dvtp/skills/process-phase/references/discuss.md` | `36beb3aadf6eed15757de9ca888e716ea4244dd85143b40cdde27e62a0e2182d` |
| `plugins/dvtp/skills/process-phase/references/implement.md` | `9b56aabb5a87d698bad2faf9ff92ce24b57b48c2e5ee5f401da48ec1da6b5ec8` |
| `plugins/dvtp/skills/process-phase/references/plan.md` | `8efc77572230bc14f99bd6118f5f24b909df01e8b5a466dae44e5c4c7304d5c6` |
| `plugins/dvtp/skills/process-phase/references/specify.md` | `174722c656956d48553fb789c727871c917b46b2325099d0f22be2ac3f8b7ce5` |
| `plugins/dvtp/skills/process-phase/references/verify.md` | `6b713e885793efb6cc362de54c29f9947fa97594d62d943cac30bd660c2cd558` |
| `plugins/dvtp/skills/process-phase/scripts/milestone_tests.py` | `907da042e3dff9e8041823dc0476354cf2184aa19a9c46c04184b4ada73942ee` |
| `plugins/dvtp/skills/process-phase/scripts/phase_tool.py` | `507a19e7521895f8161301898dc2cc40b3e6e05cfd27cb263b72f9a68fe7ac7b` |
| `plugins/dvtp/skills/process-phase/templates/CONTEXT.md` | `4b48fe9cf9811dc944707fba13cfd245509a2ef6407a374b2c2ff1bf061e1169` |
| `plugins/dvtp/skills/process-phase/templates/PLAN.md` | `0635a0ecb564379103133ab2b94cee188f02836c394e9c1f9087cd0b63f3372b` |
| `plugins/dvtp/skills/process-phase/templates/SUMMARY.md` | `8b0d070b7bf850d2af874cdf6930b75ebf595a709f7f35b0d776c753866d286e` |
| `plugins/dvtp/skills/process-phase/templates/TESTS.md` | `b1a6e0a7470955117e677fa75b6f05fc7e6589d7b4e85a577b1132ee29e724b2` |
| `plugins/dvtp/skills/process-roadmap-phase/SKILL.md` | `d5ac276186834935bff9041c9dc6bec5d06183bb8e9d6a5c451d8036b0a8b73d` |
| `plugins/dvtp/skills/process-roadmap-phase/references/artifact-formats.md` | `6a16d2585687edb8b8718e0cfaa1efb0f2ea1f88b04e27d9385d193f39022e0d` |
| `plugins/dvtp/skills/process-roadmap-phase/references/discuss.md` | `36beb3aadf6eed15757de9ca888e716ea4244dd85143b40cdde27e62a0e2182d` |
| `plugins/dvtp/skills/process-roadmap-phase/references/implement.md` | `9b56aabb5a87d698bad2faf9ff92ce24b57b48c2e5ee5f401da48ec1da6b5ec8` |
| `plugins/dvtp/skills/process-roadmap-phase/references/plan.md` | `8efc77572230bc14f99bd6118f5f24b909df01e8b5a466dae44e5c4c7304d5c6` |
| `plugins/dvtp/skills/process-roadmap-phase/references/specify.md` | `174722c656956d48553fb789c727871c917b46b2325099d0f22be2ac3f8b7ce5` |
| `plugins/dvtp/skills/process-roadmap-phase/references/verify.md` | `6b713e885793efb6cc362de54c29f9947fa97594d62d943cac30bd660c2cd558` |
| `plugins/dvtp/skills/process-roadmap-phase/scripts/milestone_tests.py` | `907da042e3dff9e8041823dc0476354cf2184aa19a9c46c04184b4ada73942ee` |
| `plugins/dvtp/skills/process-roadmap-phase/scripts/phase_tool.py` | `507a19e7521895f8161301898dc2cc40b3e6e05cfd27cb263b72f9a68fe7ac7b` |
| `plugins/dvtp/skills/process-roadmap-phase/templates/CONTEXT.md` | `4b48fe9cf9811dc944707fba13cfd245509a2ef6407a374b2c2ff1bf061e1169` |
| `plugins/dvtp/skills/process-roadmap-phase/templates/PLAN.md` | `0635a0ecb564379103133ab2b94cee188f02836c394e9c1f9087cd0b63f3372b` |
| `plugins/dvtp/skills/process-roadmap-phase/templates/SUMMARY.md` | `8b0d070b7bf850d2af874cdf6930b75ebf595a709f7f35b0d776c753866d286e` |
| `plugins/dvtp/skills/process-roadmap-phase/templates/TESTS.md` | `b1a6e0a7470955117e677fa75b6f05fc7e6589d7b4e85a577b1132ee29e724b2` |
| `.devtools/components/COMPONENTS.md` | `81adff40fe1ebee16019568e2fc55ca6999d6e08c9d33b2379714ab7261c2ec0` |
| `.devtools/components/decisions/0ca5364f7c684247ac4bbc71bee52710.json` | `6ea82bb00b923370b84621e398ffe236cfd6dfa8c358cfc854613f1d07d90958` |
| `.devtools/components/decisions/a59a7550aef540ccb1ae6fed4b1a88a0.json` | `394ba46b1060784b3e23a7ff2712ff3b626b683223818b35689e0997315f0074` |
| `.devtools/components/decisions/e68c08a3be794167b889661bd3f0be35.json` | `405480a8a401ef6a5a4066c96935dd51cfa264994e2851899c9ecf98d542e4b1` |
| `.devtools/components/modules/_root.md` | `4f7c7a485b7d7b666a79fbc79eec916792bdb2ee12f081955632df057567a473` |
| `.devtools/components/modules/skills.md` | `ff563044fa3c87e49f2da7af4f72a611d832565d5d4c4ea43780a7523ca1924a` |
| `.devtools/components/receipts/6aef28f1fb16447abe16599ae861f68c.json` | `37151ad052621008abc7d2b970c08e10dbfc0473254fea509827d7bc15987797` |
| `.devtools/components/receipts/76493fe525924537b50c2a52fe3e2310.json` | `fe5f160e8501dc3c811ffcfa99e418b5c144cbe46857c88b1cf4a388709cbb6e` |
| `.devtools/components/receipts/7ce04f82d08a4b93956d099db83634c9.json` | `a82cb01a024a7211223a9db2118a40aad46bb1d560d9deed41444fe54bd6442c` |
| `.devtools/components/receipts/a1ec0a00ae784d8ea98361adfb12b6c7.json` | `208c634d6f06193457588809b0288d1219e66c31be22e5111c24c9e9bb8dc4c8` |
| `.devtools/components/receipts/ecb1f25603dd46a8af6e0bba0e2c3c4b.json` | `91cc37baa6daeafb25420e22171ff6bca4e40c34be2bb8fb1d01ff73e213e92f` |
| `.devtools/components/receipts/f4ea5cd22ac34ab8abba191f984a1d96.json` | `daa823218abc0e7fe6bd25e18cbd4f62b1ded6d4d0096e5648d570f79e07faa3` |
| `.planning/milestones/mvp-first-planning/notes/phase-2-answers.json` | `dd9fcf0f8246130733c10c345cf28838a592b3b53bc15fa966af39e20032e4c0` |
| `.planning/milestones/mvp-first-planning/notes/phase-2-corpus/README.md` | `8a85471683d4c05f305622b80c794df84aa354536fcc0c67cff9b5f52c6c22f1` |
| `.planning/milestones/mvp-first-planning/notes/phase-2-gate.md` | `3cfadd33413c3f1a2cedd0b670542c9919fefd5149b66fffe1141fadb209178f` |
| `.planning/milestones/mvp-first-planning/notes/phase-2/findings.md` | `ce97269c5ffd3869315b757ccd32b5c0152dcdb52baeae24054ee515924c3e55` |
| `.planning/milestones/mvp-first-planning/notes/phase-2/reach-start.json` | `c541724c9855ba5bf2d900b0ef8cf328d3e56a9ccf037f61db40c9d4a36fb53d` |
| `.planning/milestones/mvp-first-planning/notes/phase-2/readiness-initial.json` | `e01f66d1b0f66dca7ffc4a23ac7e65d9c80b3fb040d5b9cf282ecefc3af68b37` |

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
