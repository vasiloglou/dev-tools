# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Try to refute the first-entry behavior in #177 for real consumers. Check the direct milestone, roadmap, sync and installed routes, refusal safety, reuse and source scope. Identify concrete counterexamples with exact paths, reproduction, violated obligation and severity. This is phase 1 only. Independently flag unnecessary new complexity in a separate refactoring section. Do not infer live client evidence from scripted tests. The live client observations and final gates are pending.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. C1. Workflow entry diagnoses missing coverage and gates planning independently of ownership mode without writing from selectors.
- C2. C2. The reader checks coverage, approved exclusions, evidence freshness and search ranking before reuse, preserving author material.
- C3. The directory copy and both plugin reviewers stay byte-identical to their one source.

## The change under review

The work from `899d574d584227334a1e2a4ccc8ec3285986642d` to the working tree at `43fa3c031f37`. Its diff is `.planning/milestones/required-component-index/notes/reviews/phase-1-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/required-component-index/notes/reviews/phase-1-r1/diff.patch` | `a864edcad252937223f4eaf2d0d953f14019d2dea5afe3c646fc684634642734` |
| `.devtools/components/COMPONENTS.md` | `37188fa5b186b184018adb6d192cd68fd0eb2b63103ac2d82810f126ae5a3a7b` |
| `.devtools/components/modules/_root.md` | `570d44be5663f72e9d9631163c2a9be493b3dc022e7d1f5ead3f26f3ea4663c9` |
| `.devtools/components/modules/skills.md` | `ecb8f54b263583abcfceb4b446c4e3e16daea2004da2c25cf46a064cdf11c6c3` |
| `.devtools/components/receipts/66ce979c04764801929b823667b94e59.json` | `6d0bb473d34e58e0a3f9c4f3cfe881c3009512ae2e33cb72896b55bea5160531` |
| `.devtools/components/scope-rulings/automatic-workflow-routing-evidence.json` | `8786a378ba88fdadff89eca6b2be0a5962b81f25f54ced4e54d5ce8ff55989e0` |
| `.devtools/components/scope-rulings/ci-local.json` | `30a862d606cd535464b0170ae6ae3c2cf56d6157c0cc47892cc0b840f3064b35` |
| `.devtools/components/scope-rulings/dependency-update-routing-notes.json` | `b4b809f48ce7de876d5ab76ce7547de5b3eb401b8487ac12708306c3f65c8011` |
| `.devtools/components/scope-rulings/development-token-accounting-notes.json` | `5c9022a09b7e91b45caba5ec31aa35315488d9b3e7eb8dd6bafef83537d79f3b` |
| `.devtools/components/scope-rulings/examples-dependency-exposure.json` | `9d608191006b15be4807827ef6d4e773569a9f2f7c146db448553b68a17a9aea` |
| `.devtools/components/scope-rulings/examples-dispatch-context.json` | `4f65bdccbb236af2d0c69804f96404585458c514b900a10bf77e3855dda820f8` |
| `.devtools/components/scope-rulings/examples-gnd-application.json` | `fa543cf6a08525993093e74d61659f7267c100093389436c871a48695ac2cc15` |
| `.devtools/components/scope-rulings/examples-prove-lending.json` | `257a2aaade8b2379481555fb27fe98147100c08e4f42e204f4b935e581374517` |
| `.devtools/components/scope-rulings/examples-python-safety.json` | `9c3e5fd0e5c6bc08de9c8da089f3608e709a9aad20c992ead736674d85bf6547` |
| `.devtools/components/scope-rulings/generated-dvtm.json` | `4b66d21eeb1dea769b5819f8987b2ac67d5d4b304c57b19ae2cc86bc0624b8ca` |
| `.devtools/components/scope-rulings/generated-dvtp.json` | `8a671b6f08ca39454aa51348e365f9ed3c0c284b98a65799968286ad5cbe049e` |
| `.devtools/components/scope-rulings/gnd-application-skill-notes.json` | `dce291efbe94027f88a3c3c09ded5260bb0fecb1d5ffad5269d3ddbed633148f` |
| `.devtools/components/scope-rulings/held-by-checks-notes.json` | `b208dfa94360d7fd5343acf702c1b280fce3a7d18f7c2cdcb3a0f732eb3823b0` |
| `.devtools/components/scope-rulings/python-command-reachability-notes.json` | `42e411d81646e4e58ea69ce9f67a52e5b99e7da4d5cb5b7ba190cbd7ffc311b6` |
| `.devtools/components/scope-rulings/python-reachability-evidence.json` | `1f20bfd889d5abe46137f48e9f16845ee604aaf495ede60e308ee0423b40a8df` |
| `.devtools/components/scope-rulings/python-reachability-notes.json` | `0f7786a87ed0805764e6ec3e375619c68382cef24f5493ea5f31fe3b70225f65` |
| `.devtools/components/scope-rulings/python-safety-contracts-notes.json` | `c62f2db2e0958c6ceac28821c315459afae2c20a4101ee0ff15fa6f52e69c310` |
| `.devtools/components/scope-rulings/reachability-upgrade-notes.json` | `db20933d644bceba1eb415edf183b247c5069449070864261477fbec99031134` |
| `.devtools/components/scope-rulings/required-component-index-notes.json` | `fffc752f9f9eec4615a259f54afed16f10012f4ea6623be7d0074698fc58c73a` |
| `.devtools/components/scope-rulings/review-panel-notes.json` | `26e03e4e14215b32fe8f7c7b38c811eedb6c47a13e292ff2cc0bc69df858dd05` |
| `.devtools/components/scope-rulings/unattended-phase-progress-notes.json` | `d492d3526df8e580a67b2ed7890f005fcad4f1f6fed6746a7478ae36a6e2a7d0` |
| `.devtools/components/scope.json` | `38e1abe083eb032f3903c3e447295e021bb02b02449dded56482bd739b24ee51` |
| `.devtools/components/verification.json` | `071ae493bf78429071d3dcc39926e17de714e1d96e1b57b015fc39a95801b2da` |
| `.planning/milestones/required-component-index/evidence/phase-1/project-queries.json` | `f39c571f1e9a03070a53c0a7d8b61ece8e5ca042b15fc92e2549d79c4f89af72` |
| `.planning/milestones/required-component-index/notes/phase-1-REACH-START.json` | `c74dd459e2c24059129959832ab2173c9cef2ba5c2bdb64c1cc2db59e02fd2dc` |
| `.planning/milestones/required-component-index/notes/phase-1-progress.json` | `b157a40c8ea6d61e8938e784056980703eb28f67fe4ea2d792ffe124651323cd` |
| `CONTRIBUTING.md` | `2afc77b6d3ba0154e23af50d75a7dcbaba79b85131a076b6eabb88ed3a8088dc` |
| `devtools/PLUGIN_VERSION` | `44b138785fdb8f6cd34c24aa53c5e6b6451d64b55826c69e66a3d1499cbb075c` |
| `devtools/build_plugins.py` | `ebf2dc21563a0b20df8472d41bb7142864919befcb7a4e7f4e33eb62925ccf9a` |
| `devtools/ci_local.sh` | `e20b51afa6229503f7d6eba597f6614d314969a71284e5c48f965c415f7c1c82` |
| `devtools/plugin_parity.py` | `6e4640fb7fe137a6504385be60aa45e5068c9ea5ac6b765e5f5bba39df98b3be` |
| `devtools/release_plugins.py` | `1237aa36a9d0e4d34936cd35f50c08e4b9008b705283b07a425b4a33f6a5280f` |
| `docs/adopt.html` | `39b7a00f847a9de3888a1471cc3f79b158a83ce70f9055e19fef34f78243586f` |
| `docs/components.html` | `0c8d077775787cec574271b0bc49f572662db88cc07eead0209d014378c36607` |
| `docs/milestone.html` | `0dbd7cd0928bb70e3501eb7bdff9052da6dc7be9179092a8aa54494629301c57` |
| `docs/ontology.html` | `f270ff25b1385d06e59cf4cea4a92cb2a755ae630f128c4b4881eacbec0f745a` |
| `docs/phase.html` | `cafacd102ed332ff70108ffd91f19313892c97bbfb6ef15d6a0560f0df49ea64` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `9b3854bf475b12e3f5b76de6df3e6fb3976b7e95eec65f22e7f704c99ff7c7dd` |
| `plugins/dvtm/skills/commit-checks/references/phase_tool.sha256` | `25d9117bfa5a3b26170cb495702966c306fe1c68ce790fc8365da0056adfc80d` |
| `plugins/dvtm/skills/commit-checks/scripts/install.py` | `b2d9765682f9b40e31248d435ada1e129144f5d12a3d53b894bb5d69cc1e7f72` |
| `plugins/dvtm/skills/components/SKILL.md` | `507bacec2cf5c814f7ecb7025505adeecc3021ee29a7ad6f1b8d9f4ced395ff1` |
| `plugins/dvtm/skills/components/references/build.md` | `e7e48d42e35afe5ddd1f3592968202cc8dcce411d70114f403fb82a419b65b93` |
| `plugins/dvtm/skills/components/scripts/components_index.py` | `86934dfa0dda54dd9d4598a8ff8d5e444a8346db06c4091788c8fe555e6f7496` |
| `plugins/dvtm/skills/components/scripts/ontology_admission.py` | `4483e8af30fef2ac59cc318d34f9f85854c99c50c0ca36c27499076d174976f0` |
| `plugins/dvtm/skills/process-phase/scripts/phase_tool.py` | `b7da2a5cfa06e95f6b326e7565dfd0c0fee63ce6f74c06010e098b8d27179ee7` |
| `plugins/dvtm/skills/process-roadmap-phase/SKILL.md` | `c619c43c088c4dbeb8403b0c0702a994b9e1b5b9634968013fb75501da9d1c0b` |
| `plugins/dvtm/skills/process-roadmap-phase/scripts/phase_tool.py` | `b7da2a5cfa06e95f6b326e7565dfd0c0fee63ce6f74c06010e098b8d27179ee7` |
| `plugins/dvtm/skills/route-roadmap-phase/SKILL.md` | `0bf9c107b01a1ef3ca3c24b0982c279f51e5d987d1df30e915e8c9c1ab462c54` |
| `plugins/dvtm/skills/start-milestone/SKILL.md` | `178e48d2cb5cc0c79704d2b297f268ce588fec2627740b7bf7e0463982142684` |
| `plugins/dvtm/skills/workflow-routing/SKILL.md` | `c730e697f6b87f6846e6ad078cb327beb31aad065371131417bbc5e101483acd` |
| `plugins/dvtm/skills/workflow-routing/scripts/setup.py` | `10ed31a6cd9fef4f284c1ed751672689574c85090f1575f1052e2ccf44941ccb` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `eacd89c2e437286f6aac72a4b86a430c83c0dba8011e83b1a933594c19bbf792` |
| `plugins/dvtp/skills/commit-checks/references/phase_tool.sha256` | `25d9117bfa5a3b26170cb495702966c306fe1c68ce790fc8365da0056adfc80d` |
| `plugins/dvtp/skills/commit-checks/scripts/install.py` | `b2d9765682f9b40e31248d435ada1e129144f5d12a3d53b894bb5d69cc1e7f72` |
| `plugins/dvtp/skills/components/SKILL.md` | `8d9ee67b90383c23fcdeb9deac5bfadde123e8b1f037fabe4846a0d9e8fb896a` |
| `plugins/dvtp/skills/components/references/build.md` | `e7e48d42e35afe5ddd1f3592968202cc8dcce411d70114f403fb82a419b65b93` |
| `plugins/dvtp/skills/components/scripts/components_index.py` | `86934dfa0dda54dd9d4598a8ff8d5e444a8346db06c4091788c8fe555e6f7496` |
| `plugins/dvtp/skills/components/scripts/ontology_admission.py` | `4483e8af30fef2ac59cc318d34f9f85854c99c50c0ca36c27499076d174976f0` |
| `plugins/dvtp/skills/process-phase/scripts/phase_tool.py` | `b7da2a5cfa06e95f6b326e7565dfd0c0fee63ce6f74c06010e098b8d27179ee7` |
| `plugins/dvtp/skills/process-roadmap-phase/SKILL.md` | `0d64855dd0f367143cb538ebefdda5ae8028cb68b329a16e0b2df7d32f8a1d4f` |
| `plugins/dvtp/skills/process-roadmap-phase/scripts/phase_tool.py` | `b7da2a5cfa06e95f6b326e7565dfd0c0fee63ce6f74c06010e098b8d27179ee7` |
| `plugins/dvtp/skills/route-roadmap-phase/SKILL.md` | `4483a59e0fb958910b0b867a2e1f187c0bb52bb518b28d81e08b030ae5dbfbaf` |
| `plugins/dvtp/skills/start-milestone/SKILL.md` | `7ed91c7716a8872aa5e1f1f7c538d253f459af680ce6be3fe51c2f9a16947c22` |
| `plugins/dvtp/skills/workflow-routing/SKILL.md` | `5985acf182b3803c496d617cc4b71afa56a2b44c87ebc787468a0e8eb50e0a18` |
| `plugins/dvtp/skills/workflow-routing/scripts/setup.py` | `10ed31a6cd9fef4f284c1ed751672689574c85090f1575f1052e2ccf44941ccb` |
| `skills/adopt-devtools/SKILL.md` | `0e8a0fecc191397ef8c218a7138a6a79dbe8c1a8bf80ccb2cd5328a2016ae079` |
| `skills/commit-checks/scripts/install.py` | `b2d9765682f9b40e31248d435ada1e129144f5d12a3d53b894bb5d69cc1e7f72` |
| `skills/components/SKILL.md` | `83416b9a82f8078089de4e4c9a477d70a7a7c8d8c86f3d8311a7b04bea780b8e` |
| `skills/components/references/build.md` | `f6d7b5bb6f2e061e738c6670711729a81a00ed6964d4ba14494bd0d385b5b68b` |
| `skills/components/scripts/components_index.py` | `86934dfa0dda54dd9d4598a8ff8d5e444a8346db06c4091788c8fe555e6f7496` |
| `skills/components/scripts/ontology_admission.py` | `4483e8af30fef2ac59cc318d34f9f85854c99c50c0ca36c27499076d174976f0` |
| `skills/milestone/start-milestone/SKILL.md` | `c46b16253c7fd3566319ebc2d450b2136c244b3a0c8f3e065cb7c6050573bf67` |
| `skills/phase/process-phase/SKILL.md` | `11008b0e01783f1cd9bed41c877fc86965f336faa5f9e8eee3c7b3a3b4502ec3` |
| `skills/phase/process-phase/scripts/phase_tool.py` | `b7da2a5cfa06e95f6b326e7565dfd0c0fee63ce6f74c06010e098b8d27179ee7` |
| `skills/phase/process-phase/scripts/review_tool.py` | `1be35187880b1af1f115b43aee6a0ce29d64d1d274df7fcd1c2309e0c68c308e` |
| `skills/route-roadmap-phase/SKILL.md` | `7ae6db706b8751f2df5f88c53472a143a06a3151ec76436943c6c63a53c248ad` |
| `skills/workflow-routing/SKILL.md` | `356e92d87136be986c6dce7773b0373c60c2616800420a14f05f169cbaf9493e` |
| `skills/workflow-routing/scripts/setup.py` | `10ed31a6cd9fef4f284c1ed751672689574c85090f1575f1052e2ccf44941ccb` |
| `tests/fixtures/plugin-parity/cells.json` | `71cb5cb30d0fe9ff55b21b0d8f34409c1cacadb392d8f18c3c6ae6355e296d62` |
| `tests/test_commit_install.py` | `688b95dfb9fef938ee1707226e81ae82ecf4a5a7acc5fb12aca2ee2fe6b6216e` |
| `tests/test_consumer_startup.py` | `07647702c084cd15352f1b169fdc95f0a0d73bbb6547dba469ce9ee8d72de5e2` |
| `tests/test_index_cache.py` | `bec9368efffaa064835deb06833e7f761df0d0618fc44ab2f0ed4ebdc3f8f9f6` |
| `tests/test_ontology_admission.py` | `90857af3e84db98e6d31d43746f6924f3cdd2b4275c19e5d7429749a11204614` |
| `tests/test_plugin_parity.py` | `43109a66985c99724ee0bc0f59d36ffb977cb0c5ce89cd719d68e41ee4d5870f` |
| `tests/test_plugins.py` | `31289b273eb41434679a48b3210a35d8803fd9eca7d128dd78e5b192ab858a96` |
| `tests/test_sync.py` | `90c976f3d3d1a1814bed110517d756faa1e97a9546f6e8dca2930750016aec4d` |
| `tests/test_tools.py` | `f221110f46b23147e890d5d933c1ffc5f930c1cef1ac7d052ff3d68fbebcaebc` |
| `tests/test_workflow_routing_setup.py` | `36de57170569e39d683040cfb38db6547dec2b533af6468de7a6e736f0252c77` |
| `.planning/milestones/required-component-index/notes/phase-1-spec.md` | `52eb3d5afafce2bcd7de6b210e14da96c09f9ffcea5f6511f99b8786aba45fdc` |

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
