# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Find a concrete counterexample to this catalog migration, especially wrong-mode writes, implicit invocation, pool or branch activation, misdirected or missing resources, and legacy setup. Inspect both isolated installations. Distinguish catalog and mode prerequisites from future cross-mode execution and setup in phases 3–9. Review read-only without writing test repositories.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. 2A Each plugin provides the 18 skill names, required original exports, helpers, roles and templates in isolation.
- C2. 2B Both installations use a shared catalog and workflow-aware consumers. No one-sided inventory exception or unintended authority survives.
- C3. 2C The canonical headers, alias restrictions, arguments, permissions, original protocols and legacy paths are preserved under D7 and D8.

## The change under review

The work from `bdece9da` to the working tree at `f546b6b4d5ac`. Its diff is `.planning/milestones/plugin-feature-parity/notes/reviews/phase-2-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/plugin-feature-parity/notes/reviews/phase-2-r1/diff.patch` | `6fdb640b6b76fcfe7009f82ed67fa04b988e4a6f33732c55dfc3a89a71fda4f9` |
| `.claude-plugin/marketplace.json` | `c702f3807e4cbd0c88d0850a8ab2bafce3f96981a6cff44e610712d804c64840` |
| `.devtools/components/COMPONENTS.md` | `88072362703a8978182b628582b5147b8be9156063a04bb2655297e8eb3a95c0` |
| `.devtools/components/decisions/114c01f165d14a3a9f9e46d61c48c682.json` | `8163122ee3dcfbd58ee31eec16c6e43542177b47e14e6138640faa2796f9294f` |
| `.devtools/components/decisions/2c67f35907e445b096474058a6a324ea.json` | `7ca405e84fd29913fdea3a3c941466227a112ebeaa21744daeb4ea25eb987d68` |
| `.devtools/components/decisions/91f3df2f70a648fe8cfa85fcedbd7923.json` | `468fc6eb35222a98db93d2095206fe15d68edf934d9ae0fc195ba3b9eb3722fd` |
| `.devtools/components/decisions/a570dc1e5b75435ca2de7e069ed46aeb.json` | `a63beeac4f6ab54030628c1347acee376bc03355d9e8f97dbbd5159107d5f995` |
| `.devtools/components/decisions/c675948775f346dd8ed8572de2a24b2d.json` | `1695217c2581546d963aa15578ac2e0be2ffa5a0595e61984fe1ec325677a64f` |
| `.devtools/components/graph.md` | `edecd953c49c21670e77563a90438ff689ae32fcb3fb118b414fc56d88f86990` |
| `.devtools/components/modules/_root.md` | `4fda5664fee63132e5133d1914680640f336b25dce14844da0e3a573283292ae` |
| `.devtools/components/modules/skills.md` | `5edaf37e417b412aa9ffd75f1fcdf9eebec77db6605c87615d6f565c4b57efbf` |
| `.devtools/components/receipts/0ba010d208364b20ae17efbc31426e52.json` | `439a32eb81680aac8cc0ec3aaff002ad1a7ae6b414b201aed90650195e6cb312` |
| `.devtools/components/receipts/1a8c72d34f3f4856a47fd67602038bb0.json` | `159c57c1101e0ec1b6f07050ef965b1cc977f2d1aa13c2a66f7f591df32bb553` |
| `.devtools/components/receipts/214e080b3ecc4662b09f536a9c27fd7c.json` | `5bedc9631679cb68d5f65452ed83845f99911453c27d919c3ce65578b071b0cc` |
| `.devtools/components/receipts/3442f2b318ef4032a04aef2f44a695a0.json` | `b2ee4b569123bd6c5ed2dbda05c80b8dcd8a1bc5013c66244291ab127d0d5095` |
| `.devtools/components/receipts/68551b6bdc4a49188da7ff4ea6957594.json` | `0c2fd49529a7ea827b23a982cb949dc2a032327f810def672b5ba0ca2dfc4fb4` |
| `.devtools/components/receipts/6d0c8e5c2808429b85f08f1dde6ded91.json` | `e17c419a88e5f1acba87c4119b89f17dff16b5e79b21c3e2288d6bb859b1f514` |
| `.devtools/components/receipts/999c2e138381480f9fc0140c8d2c0267.json` | `df3ca1bc8c1ed50693866c5e056f7d2884cd886fc580b3b7230538587fe072ce` |
| `.devtools/components/receipts/a915f9f8fd124bb7a332fa63560f4d0a.json` | `f96ac2fb124b72135a4d7877b9e81e6f78bff6ca06146277d1e88e9279392507` |
| `.devtools/components/receipts/b10046b0afd44fc6a24073fee3f7a538.json` | `5f831b3ece4cb1ed75e28f18eea429535f4b58207815691b551870a41d1f04b0` |
| `.devtools/components/receipts/e09d887236c54773b41c5eb90f033878.json` | `e8c33fcb1e12c38efbc9a90948202e92486b27cf2f5d645f12c8656356ffe82c` |
| `.devtools/reach-evidence.json` | `5213a9601a23f2f922742b71772514b71ce204b71292421e11dacf4530dff6aa` |
| `.planning/milestones/plugin-feature-parity/README.md` | `f02dfed4c34a337d5ff09df4d20768d2d7ca8cafbc7c31331235d60fd7cb3a6c` |
| `.planning/milestones/plugin-feature-parity/notes/phase-2-ruling.md` | `acff334c4772dbc364906d74b0f5ee01a209ed7ec9820b1ef70742256f12a8e8` |
| `.planning/milestones/plugin-feature-parity/notes/phase-2-spec.md` | `d1a0e92fa31598d08e82639654be3e22fbf143abfe938cbc0fda04256885cf67` |
| `.planning/milestones/plugin-feature-parity/notes/phase-2/component-review.md` | `6acc77232562fa79f21c449fc4cfb091f9b10f42d3d6fc3e845a79e5b79bf858` |
| `.planning/milestones/plugin-feature-parity/notes/phase-2/reach-start.json` | `abe07e1636357b9e2f318c5abbebf31241511a31b6c3248fd2cbb059f27d5c9d` |
| `.planning/milestones/plugin-feature-parity/notes/phase-2/readiness-initial.json` | `dde302ebaa9776d6a2ac8426d2111b17f7ae2701c524ae15e5085496d4a0768b` |
| `CONTRIBUTING.md` | `69e1b5566b8f0eb9f6a24b15117dda1936cdd772e1b08732191e1daef119b96d` |
| `README.md` | `ca67a665c9383ea81c6525c0c9d40dcc8afba7bc900b6fe0310c8d6df0dcf927` |
| `devtools/PLUGIN_VERSION` | `71015c979ccb0fc8a0be7ca0ae83046ab045cdc2c8faa09fb2f0f7e440f9b4a6` |
| `devtools/build_plugins.py` | `7fd41dd099fa1ef079aa8df96962ff62619096c482d0bc51054c9389f84855a9` |
| `devtools/plugin_inventory.json` | `4030477c628f625651d0d5a200ab883786de4cdaaac827c01b71cad25cd26767` |
| `docs/adopt.html` | `232c9948a3373deed633d66a7c86fa7412ab950d14f1c163eda521bac1ffd8d8` |
| `docs/index.html` | `8ecf86a51be909c6ec22ae8b2215b77b23698b8c5c870f27179725d388e774b8` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `74eb54950eaf11a545b5d0e40369a07d58f2e284940c70f4864ade110032ac01` |
| `plugins/dvtm/agents/phase-code-reviewer.md` | `278e8205a1764935834f4a9800d4b0192d9696b566051fa57dfaf7a2db4d3a36` |
| `plugins/dvtm/agents/phase-implementer.md` | `dce8dbed29903bf4b66559998c191b953c5b51eda89e0c0268a636c53a52648d` |
| `plugins/dvtm/agents/phase-researcher.md` | `90b8685b2a3e195d6b347941fbfbbc1f55c907e8a49cf9e7206e7e9ed50748b5` |
| `plugins/dvtm/agents/phase-test-writer.md` | `d4268f0b6b35141aca00b7349a67018a475306df49afbb92921a65244f2b22a0` |
| `plugins/dvtm/agents/phase-verifier.md` | `0ecea29e1ec2bc687a4bb988e6dbb37e8ba2931ab412abf82082734b4eb40afe` |
| `plugins/dvtm/skills/coders/SKILL.md` | `2d6e1a45a9b6bc4e1af62b91ecc6af698fc6fa1b8021a4326da1d2aa548db87c` |
| `plugins/dvtm/skills/coders/scripts/coders_tool.py` | `ddf55ef303aa951374c386c301e7dd6648964fc09877a7b1fb22e2382e89cd60` |
| `plugins/dvtm/skills/commit-checks/scripts/check.py` | `c3eb39b284e348b6bf34fda3b754e656d3e2ebdb0c3c83e37472f685fedef83d` |
| `plugins/dvtm/skills/commit-checks/scripts/install.py` | `9c622ada5df95a7e49a10c62a9c528b42d891e02b55466a11e32de6665bea932` |
| `plugins/dvtm/skills/commit-checks/scripts/reach_adopt.py` | `2acff30f3f9b8e9e67e07bf2be242c838125044faa4c691b46294fe3cbabfa61` |
| `plugins/dvtm/skills/commit-checks/scripts/reach_upgrade.py` | `b3b3985343dc9542275b8cd01ab47d12f0936f0ede8e9a4e97615dd04bebd409` |
| `plugins/dvtm/skills/components/scripts/rules_check.py` | `9f89d4d632ffb8464e8d72afd345e33051164965a70c66cf2fef1ab79d724047` |
| `plugins/dvtm/skills/phase-tests/SKILL.md` | `0993c9c849759a5e6c9a603114fa541c489c8b083a80d66a08a1803e78af3ae3` |
| `plugins/dvtm/skills/phase-tests/references/checklist.md` | `981bd70f6185d722e2a1505735a7b8c970f3048b137f5d86eed5271d93ad3469` |
| `plugins/dvtm/skills/phase-tests/references/examples.md` | `6255f2070ecea2a973a1233c469dd74db21b000f1bd8f3becdeb530bd9dbc23e` |
| `plugins/dvtm/skills/process-milestone-phase/SKILL.md` | `1bfa91be2bea655d0400f75cfa8b5b9c73f24808c254984193e31f5959d521e0` |
| `plugins/dvtm/skills/process-milestone-phase/references/agent-delegation.md` | `820a8f256d3b5f3b9b10eae7482752b2f96620fae3802a027204c8266da65164` |
| `plugins/dvtm/skills/process-milestone-phase/references/architect-overrides.md` | `468d535ea4216e7974ef2c285677088dd5ab976782f591d7dea0d21d70180638` |
| `plugins/dvtm/skills/process-milestone-phase/references/milestone-record-format.md` | `996d893a53c8986eb5237d71876e9745d82e3265358d6a5eee7660471b571ddc` |
| `plugins/dvtm/skills/process-milestone-phase/references/review-and-record.md` | `034ad8ce0d410a47eb3398fa8c18a60cf052416b3caa625120e17bf6e819e14d` |
| `plugins/dvtm/skills/process-milestone-phase/references/review-convergence.md` | `6a7bbf58729302332db99aba16fc4cb20ac5777ca08410fc993e482a01db387e` |
| `plugins/dvtm/skills/process-milestone-phase/references/review-tool.md` | `82104f5c8ac722e2323a453ff9f4139ffca82db3c9fd5023c6edafb5c462d198` |
| `plugins/dvtm/skills/process-milestone-phase/references/routing-planning-root.md` | `375ae9aa7332311a94cec997f3602832c1ba355167b856f840d773e1c0897194` |
| `plugins/dvtm/skills/process-milestone-phase/references/spec-note-contract.md` | `e356e3d61c9e6910e1641fe97d486ddf4b78686282ed8494d768c7023026a156` |
| `plugins/dvtm/skills/process-milestone-phase/references/standing-rules.md` | `83b979d30c05d2bb6eebbd790fa331fcada930bc5150ff3d62fd237eb3bb03c9` |
| `plugins/dvtm/skills/process-milestone-phase/references/verification-selection.md` | `d3d3474d848df9cc6b80e4ac1d04a53daae2c4e8d41e6c1606fb2a6aaa098165` |
| `plugins/dvtm/skills/process-milestone-phase/scripts/review_tool.py` | `8993c70bed7f8d22848d07d28326dde4f3433de801d85b54433905be49580a0a` |
| `plugins/dvtm/skills/process-phase/SKILL.md` | `ea57917daa647cbd5e07dcfb7266d3e24be30a2ebae5da0c461589bfe2361b35` |
| `plugins/dvtm/skills/process-phase/agents/openai.yaml` | `8619a54e8c098122a7f3881394f84ca89b684366e848233a29ad18b6ec363935` |
| `plugins/dvtm/skills/process-phase/pytest/phase_selection.py` | `fb3aa9072b96e0f994059f99a031ef9593374ba57db30926b39850cfb2303e8b` |
| `plugins/dvtm/skills/process-phase/references/artifact-formats.md` | `ec3d175a1cfd7b9e839045a09af061329e06ed27ec54b6fd0f11c913acd37b20` |
| `plugins/dvtm/skills/process-phase/references/close.md` | `fc778b2eb0e35ebfe91b39c4cb544010f0f974083796352b6bb2f6ab58e2ccd0` |
| `plugins/dvtm/skills/process-phase/references/discuss.md` | `9a1a1255f478d7489b8c9e4df7d7cdc1265a0648b8e67f5b5b70275771e7c9f6` |
| `plugins/dvtm/skills/process-phase/references/gates.md` | `08db12d8bf58d9008f490790e2b431a9e27679c732ecd8fbc88e099df368a5fc` |
| `plugins/dvtm/skills/process-phase/references/implement.md` | `8ae4c77d8fc39180388281370a6f62cb2da1e8bcc6f037e3e552d23d717046e4` |
| `plugins/dvtm/skills/process-phase/references/orient.md` | `b71053f8fb5e8de06887c151499ffb5ba3232a1bd1fb8a53c534007adf76905b` |
| `plugins/dvtm/skills/process-phase/references/plan.md` | `cf11d3f80214ef757e450008d0a58b981dd2cf5a779c79ba53afdc1a5fbe55ee` |
| `plugins/dvtm/skills/process-phase/references/specify.md` | `ed9494aafedae941f321a4c7b49136e5ae09e15ac0d8f09fecc297c65baaadfd` |
| `plugins/dvtm/skills/process-phase/references/trials.md` | `83c1e024d030694ce635a002a68a4fb00eb417b23cfacd61eb9ecffc267676c7` |
| `plugins/dvtm/skills/process-phase/references/verify.md` | `2b4f5a28eac6714b7dd605d2d45ffe297eb0609345ecd8540ec7803d54253039` |
| `plugins/dvtm/skills/process-phase/scripts/coder_pool.py` | `2c2aceb1fd50a81e653404033630a7faabeb6652179bb0729bdf967089d61e79` |
| `plugins/dvtm/skills/process-phase/scripts/codex_gate.py` | `b395000778edd894e3a7f194d0fa8f401ab050b02cd622070c26c6068a88ebdb` |
| `plugins/dvtm/skills/process-phase/scripts/gates.json` | `7f827b4ee5e9ad11705eee98834b328b6fb946b8de5aa03bbaafbfbed4870446` |
| `plugins/dvtm/skills/process-phase/scripts/phase_tool.py` | `d8857d9006f8f2aff9bbc2923fe3e5c9dcb5b0b2c3e4380a7b9a1077f22d7016` |
| `plugins/dvtm/skills/process-phase/templates/BRIEF.md` | `5aa45626767a6e246f19f8cc47ce6bfc34a33c953e890aa1f55823bcd382d4a9` |
| `plugins/dvtm/skills/process-phase/templates/CONTEXT.md` | `b160128f6f74fd47b2cc904e0daf0a4eaa3cdec264f52f69398da52daed064ab` |
| `plugins/dvtm/skills/process-phase/templates/DEFERRED.md` | `961b7fe97943eaffbcb23adeffe9b7ca9df6c158216a349bdc673fe712882010` |
| `plugins/dvtm/skills/process-phase/templates/DISCUSSION-LOG.md` | `da60454eecf5144fe95e7bcf89930502d602a9bf266efcb0c9e827054fbdaa53` |
| `plugins/dvtm/skills/process-phase/templates/PLAN.md` | `dd840bb77041c55ce968db9eaa3ce49ea8538947eedc201f6d907d58ec0be6b0` |
| `plugins/dvtm/skills/process-phase/templates/PROVE.md` | `707f337bfea44800c0ddc68fbfafc924618db402d7687b1201992f9071d8cbd7` |
| `plugins/dvtm/skills/process-phase/templates/RESEARCH.md` | `ba2762023a953850979c5ebb45b7dc23386bfb19e3c779c684c77d8cfc38966f` |
| `plugins/dvtm/skills/process-phase/templates/SUMMARY.md` | `b4b3b0c63b1014d0a1b4787cb9120277a5bb71abe3c785d3f5be2dc18badb6d3` |
| `plugins/dvtm/skills/process-phase/templates/TESTS.md` | `f13d5a436a3ba3f1bfcd508426d5ad12c4e07b819e5fb77b55ea58de20c472c5` |
| `plugins/dvtm/skills/process-phase/templates/UAT.md` | `e915f1c8120c3784d89f474aa57a2a1068fb5b05b855274e8781c3c0518c7ccd` |
| `plugins/dvtm/skills/process-phase/templates/VERIFICATION.md` | `9f9415fa7e27a29d2878c8021a907fa42690c6856e78ff384479a3da18c527db` |
| `plugins/dvtm/skills/process-phase/templates/continue-here.md` | `aedf5ce00543908cfa432cfa8ef01def9fed1f2c0a180c1957b92f0c789b77b7` |
| `plugins/dvtm/skills/process-phase/templates/planning/DECISIONS.md` | `13c00fee4527425568d8606d8ab649207e1332594d9a9b56b4de6e5210124d05` |
| `plugins/dvtm/skills/process-phase/templates/planning/GLOSSARY.md` | `52fb3c314fc650505aa0d2e21eb69792e130d787a70baa103954b5fe1691da87` |
| `plugins/dvtm/skills/process-phase/templates/planning/MANIFESTO.md` | `4ed2f1b4cd85a1100891fa5c5a610cc5aa32fa17dab4264d57c6dbfa58e4da8e` |
| `plugins/dvtm/skills/process-phase/templates/planning/MIGRATION.md` | `32736fdf3c52e43dc5e3b935771d3263d57a74f8995926c4608a5279af61b583` |
| `plugins/dvtm/skills/process-phase/templates/planning/OPEN-QUESTIONS.md` | `2e8f279ed419e8342dc67ca43784efb41e668a2035199c022d80b63e8bd4d4e8` |
| `plugins/dvtm/skills/process-phase/templates/planning/README.md` | `d34b90fa8975bcf3125ead79b7fd5e13710fb3599d28e90f268cb3b0bc846f50` |
| `plugins/dvtm/skills/process-phase/templates/planning/REQUIREMENTS.md` | `ea9c527ddd1a84fe8a9293ff2ec4ad70e0fb5249fe5e91f40e9253704f9b8869` |
| `plugins/dvtm/skills/process-phase/templates/planning/RISKS.md` | `ecbd01057ac80ee25771ac13b559ead6f2d3e1aa54bfea329286fc7dba38118a` |
| `plugins/dvtm/skills/process-phase/templates/planning/ROADMAP.md` | `026b3d95481d18870e1e336a24b9b992b45db6f197aaee730a0d976de2ff42e2` |
| `plugins/dvtm/skills/process-phase/templates/planning/STATE.md` | `f9b3b2220f1de1e4c650f518e8ae6908e149e5891e12838503a6a62038bb6f18` |
| `plugins/dvtm/skills/process-phase/templates/planning/planned-paths.txt` | `c80a9dc7795da4f574ba2e82d02035ac64e4077ef707b39cafb5e85d9c2418f5` |
| `plugins/dvtm/skills/process-roadmap-phase/SKILL.md` | `38afd9f91c6e86194148d59521fab21c3d2f2924ed5736d5a5f98602295c7074` |
| `plugins/dvtm/skills/process-roadmap-phase/agents/openai.yaml` | `a1499d95abd8447558c535fe5554adcc3c9b988a0a39264a6283d430effe1e94` |
| `plugins/dvtm/skills/process-roadmap-phase/references/artifact-formats.md` | `ec3d175a1cfd7b9e839045a09af061329e06ed27ec54b6fd0f11c913acd37b20` |
| `plugins/dvtm/skills/process-roadmap-phase/references/close.md` | `fc778b2eb0e35ebfe91b39c4cb544010f0f974083796352b6bb2f6ab58e2ccd0` |
| `plugins/dvtm/skills/process-roadmap-phase/references/discuss.md` | `9a1a1255f478d7489b8c9e4df7d7cdc1265a0648b8e67f5b5b70275771e7c9f6` |
| `plugins/dvtm/skills/process-roadmap-phase/references/gates.md` | `08db12d8bf58d9008f490790e2b431a9e27679c732ecd8fbc88e099df368a5fc` |
| `plugins/dvtm/skills/process-roadmap-phase/references/implement.md` | `8ae4c77d8fc39180388281370a6f62cb2da1e8bcc6f037e3e552d23d717046e4` |
| `plugins/dvtm/skills/process-roadmap-phase/references/orient.md` | `b71053f8fb5e8de06887c151499ffb5ba3232a1bd1fb8a53c534007adf76905b` |
| `plugins/dvtm/skills/process-roadmap-phase/references/plan.md` | `cf11d3f80214ef757e450008d0a58b981dd2cf5a779c79ba53afdc1a5fbe55ee` |
| `plugins/dvtm/skills/process-roadmap-phase/references/specify.md` | `ed9494aafedae941f321a4c7b49136e5ae09e15ac0d8f09fecc297c65baaadfd` |
| `plugins/dvtm/skills/process-roadmap-phase/references/trials.md` | `83c1e024d030694ce635a002a68a4fb00eb417b23cfacd61eb9ecffc267676c7` |
| `plugins/dvtm/skills/process-roadmap-phase/references/verify.md` | `2b4f5a28eac6714b7dd605d2d45ffe297eb0609345ecd8540ec7803d54253039` |
| `plugins/dvtm/skills/process-roadmap-phase/scripts/coder_pool.py` | `2c2aceb1fd50a81e653404033630a7faabeb6652179bb0729bdf967089d61e79` |
| `plugins/dvtm/skills/process-roadmap-phase/scripts/codex_gate.py` | `b395000778edd894e3a7f194d0fa8f401ab050b02cd622070c26c6068a88ebdb` |
| `plugins/dvtm/skills/process-roadmap-phase/scripts/gates.json` | `7f827b4ee5e9ad11705eee98834b328b6fb946b8de5aa03bbaafbfbed4870446` |
| `plugins/dvtm/skills/process-roadmap-phase/scripts/phase_tool.py` | `d8857d9006f8f2aff9bbc2923fe3e5c9dcb5b0b2c3e4380a7b9a1077f22d7016` |
| `plugins/dvtm/skills/process-roadmap-phase/templates/BRIEF.md` | `5aa45626767a6e246f19f8cc47ce6bfc34a33c953e890aa1f55823bcd382d4a9` |
| `plugins/dvtm/skills/process-roadmap-phase/templates/CONTEXT.md` | `b160128f6f74fd47b2cc904e0daf0a4eaa3cdec264f52f69398da52daed064ab` |
| `plugins/dvtm/skills/process-roadmap-phase/templates/DEFERRED.md` | `961b7fe97943eaffbcb23adeffe9b7ca9df6c158216a349bdc673fe712882010` |
| `plugins/dvtm/skills/process-roadmap-phase/templates/DISCUSSION-LOG.md` | `da60454eecf5144fe95e7bcf89930502d602a9bf266efcb0c9e827054fbdaa53` |
| `plugins/dvtm/skills/process-roadmap-phase/templates/PLAN.md` | `dd840bb77041c55ce968db9eaa3ce49ea8538947eedc201f6d907d58ec0be6b0` |
| `plugins/dvtm/skills/process-roadmap-phase/templates/PROVE.md` | `707f337bfea44800c0ddc68fbfafc924618db402d7687b1201992f9071d8cbd7` |
| `plugins/dvtm/skills/process-roadmap-phase/templates/RESEARCH.md` | `ba2762023a953850979c5ebb45b7dc23386bfb19e3c779c684c77d8cfc38966f` |
| `plugins/dvtm/skills/process-roadmap-phase/templates/SUMMARY.md` | `b4b3b0c63b1014d0a1b4787cb9120277a5bb71abe3c785d3f5be2dc18badb6d3` |
| `plugins/dvtm/skills/process-roadmap-phase/templates/TESTS.md` | `f13d5a436a3ba3f1bfcd508426d5ad12c4e07b819e5fb77b55ea58de20c472c5` |
| `plugins/dvtm/skills/process-roadmap-phase/templates/UAT.md` | `e915f1c8120c3784d89f474aa57a2a1068fb5b05b855274e8781c3c0518c7ccd` |
| `plugins/dvtm/skills/process-roadmap-phase/templates/VERIFICATION.md` | `9f9415fa7e27a29d2878c8021a907fa42690c6856e78ff384479a3da18c527db` |
| `plugins/dvtm/skills/process-roadmap-phase/templates/continue-here.md` | `aedf5ce00543908cfa432cfa8ef01def9fed1f2c0a180c1957b92f0c789b77b7` |
| `plugins/dvtm/skills/process-roadmap-phase/templates/planning/DECISIONS.md` | `13c00fee4527425568d8606d8ab649207e1332594d9a9b56b4de6e5210124d05` |
| `plugins/dvtm/skills/process-roadmap-phase/templates/planning/GLOSSARY.md` | `52fb3c314fc650505aa0d2e21eb69792e130d787a70baa103954b5fe1691da87` |
| `plugins/dvtm/skills/process-roadmap-phase/templates/planning/MANIFESTO.md` | `4ed2f1b4cd85a1100891fa5c5a610cc5aa32fa17dab4264d57c6dbfa58e4da8e` |
| `plugins/dvtm/skills/process-roadmap-phase/templates/planning/MIGRATION.md` | `32736fdf3c52e43dc5e3b935771d3263d57a74f8995926c4608a5279af61b583` |
| `plugins/dvtm/skills/process-roadmap-phase/templates/planning/OPEN-QUESTIONS.md` | `2e8f279ed419e8342dc67ca43784efb41e668a2035199c022d80b63e8bd4d4e8` |
| `plugins/dvtm/skills/process-roadmap-phase/templates/planning/README.md` | `d34b90fa8975bcf3125ead79b7fd5e13710fb3599d28e90f268cb3b0bc846f50` |
| `plugins/dvtm/skills/process-roadmap-phase/templates/planning/REQUIREMENTS.md` | `ea9c527ddd1a84fe8a9293ff2ec4ad70e0fb5249fe5e91f40e9253704f9b8869` |
| `plugins/dvtm/skills/process-roadmap-phase/templates/planning/RISKS.md` | `ecbd01057ac80ee25771ac13b559ead6f2d3e1aa54bfea329286fc7dba38118a` |
| `plugins/dvtm/skills/process-roadmap-phase/templates/planning/ROADMAP.md` | `026b3d95481d18870e1e336a24b9b992b45db6f197aaee730a0d976de2ff42e2` |
| `plugins/dvtm/skills/process-roadmap-phase/templates/planning/STATE.md` | `f9b3b2220f1de1e4c650f518e8ae6908e149e5891e12838503a6a62038bb6f18` |
| `plugins/dvtm/skills/process-roadmap-phase/templates/planning/planned-paths.txt` | `c80a9dc7795da4f574ba2e82d02035ac64e4077ef707b39cafb5e85d9c2418f5` |
| `plugins/dvtm/skills/route-roadmap-phase/SKILL.md` | `2bc4d6e542fe9f764276413031e6f3f4d6c9df507ae046aa5f7d373d06d36891` |
| `plugins/dvtm/skills/route-roadmap-phase/agents/openai.yaml` | `8619a54e8c098122a7f3881394f84ca89b684366e848233a29ad18b6ec363935` |
| `plugins/dvtm/skills/workflow-routing/scripts/setup.py` | `656c2150974c78255ceea35eb559dd196ea082e8cb642dcd79c94bfd3df65795` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `1e9d501ea9e2737deaa49f69fb5bc302e6c583deeebc09c7ee35ea885cf30a7f` |
| `plugins/dvtp/skills/coders/SKILL.md` | `c2e9ed4f77d9f097cb4cf1344011c3c8c058688dd4a42d0ec47fa57a64774230` |
| `plugins/dvtp/skills/coders/scripts/coders_tool.py` | `ddf55ef303aa951374c386c301e7dd6648964fc09877a7b1fb22e2382e89cd60` |
| `plugins/dvtp/skills/commit-checks/scripts/check.py` | `c3eb39b284e348b6bf34fda3b754e656d3e2ebdb0c3c83e37472f685fedef83d` |
| `plugins/dvtp/skills/commit-checks/scripts/install.py` | `9c622ada5df95a7e49a10c62a9c528b42d891e02b55466a11e32de6665bea932` |
| `plugins/dvtp/skills/commit-checks/scripts/reach_adopt.py` | `2acff30f3f9b8e9e67e07bf2be242c838125044faa4c691b46294fe3cbabfa61` |
| `plugins/dvtp/skills/commit-checks/scripts/reach_upgrade.py` | `b3b3985343dc9542275b8cd01ab47d12f0936f0ede8e9a4e97615dd04bebd409` |
| `plugins/dvtp/skills/components/scripts/rules_check.py` | `9f89d4d632ffb8464e8d72afd345e33051164965a70c66cf2fef1ab79d724047` |
| `plugins/dvtp/skills/process-milestone-phase/SKILL.md` | `4fea1c877498477b758cccd9a49732b52aa105e6c760b9164e7e4382b16eef19` |
| `plugins/dvtp/skills/process-milestone-phase/references/agent-delegation.md` | `820a8f256d3b5f3b9b10eae7482752b2f96620fae3802a027204c8266da65164` |
| `plugins/dvtp/skills/process-milestone-phase/references/architect-overrides.md` | `468d535ea4216e7974ef2c285677088dd5ab976782f591d7dea0d21d70180638` |
| `plugins/dvtp/skills/process-milestone-phase/references/milestone-record-format.md` | `996d893a53c8986eb5237d71876e9745d82e3265358d6a5eee7660471b571ddc` |
| `plugins/dvtp/skills/process-milestone-phase/references/review-and-record.md` | `034ad8ce0d410a47eb3398fa8c18a60cf052416b3caa625120e17bf6e819e14d` |
| `plugins/dvtp/skills/process-milestone-phase/references/review-convergence.md` | `6a7bbf58729302332db99aba16fc4cb20ac5777ca08410fc993e482a01db387e` |
| `plugins/dvtp/skills/process-milestone-phase/references/review-tool.md` | `82104f5c8ac722e2323a453ff9f4139ffca82db3c9fd5023c6edafb5c462d198` |
| `plugins/dvtp/skills/process-milestone-phase/references/routing-planning-root.md` | `375ae9aa7332311a94cec997f3602832c1ba355167b856f840d773e1c0897194` |
| `plugins/dvtp/skills/process-milestone-phase/references/spec-note-contract.md` | `e356e3d61c9e6910e1641fe97d486ddf4b78686282ed8494d768c7023026a156` |
| `plugins/dvtp/skills/process-milestone-phase/references/standing-rules.md` | `83b979d30c05d2bb6eebbd790fa331fcada930bc5150ff3d62fd237eb3bb03c9` |
| `plugins/dvtp/skills/process-milestone-phase/references/verification-selection.md` | `d3d3474d848df9cc6b80e4ac1d04a53daae2c4e8d41e6c1606fb2a6aaa098165` |
| `plugins/dvtp/skills/process-milestone-phase/scripts/review_tool.py` | `8993c70bed7f8d22848d07d28326dde4f3433de801d85b54433905be49580a0a` |
| `plugins/dvtp/skills/process-milestone/SKILL.md` | `23707110cba5e80d4c3957dfcc34ecc8d888da1136196e0d0d8e9f08cdcd2874` |
| `plugins/dvtp/skills/process-phase/SKILL.md` | `783ca3f5a3a09dbbb7c47943d625195b65c2900c06aa4dabc4641534deb8c3bf` |
| `plugins/dvtp/skills/process-phase/references/architect-overrides.md` | `468d535ea4216e7974ef2c285677088dd5ab976782f591d7dea0d21d70180638` |
| `plugins/dvtp/skills/process-phase/references/routing-planning-root.md` | `375ae9aa7332311a94cec997f3602832c1ba355167b856f840d773e1c0897194` |
| `plugins/dvtp/skills/process-phase/references/spec-note-contract.md` | `e356e3d61c9e6910e1641fe97d486ddf4b78686282ed8494d768c7023026a156` |
| `plugins/dvtp/skills/process-phase/references/verification-selection.md` | `d3d3474d848df9cc6b80e4ac1d04a53daae2c4e8d41e6c1606fb2a6aaa098165` |
| `plugins/dvtp/skills/process-roadmap-phase/SKILL.md` | `e1a2a5df201933ceda3ca32bcc7024834d0672f3182167a12977d027c7a8d3fe` |
| `plugins/dvtp/skills/process-roadmap-phase/agents/openai.yaml` | `a1499d95abd8447558c535fe5554adcc3c9b988a0a39264a6283d430effe1e94` |
| `plugins/dvtp/skills/process-roadmap-phase/references/artifact-formats.md` | `ec3d175a1cfd7b9e839045a09af061329e06ed27ec54b6fd0f11c913acd37b20` |
| `plugins/dvtp/skills/process-roadmap-phase/references/close.md` | `fc778b2eb0e35ebfe91b39c4cb544010f0f974083796352b6bb2f6ab58e2ccd0` |
| `plugins/dvtp/skills/process-roadmap-phase/references/discuss.md` | `9a1a1255f478d7489b8c9e4df7d7cdc1265a0648b8e67f5b5b70275771e7c9f6` |
| `plugins/dvtp/skills/process-roadmap-phase/references/gates.md` | `08db12d8bf58d9008f490790e2b431a9e27679c732ecd8fbc88e099df368a5fc` |
| `plugins/dvtp/skills/process-roadmap-phase/references/implement.md` | `293ed557e707a096164726e268bab0f017474f092673e8c81d8fab430b1b6482` |
| `plugins/dvtp/skills/process-roadmap-phase/references/orient.md` | `b71053f8fb5e8de06887c151499ffb5ba3232a1bd1fb8a53c534007adf76905b` |
| `plugins/dvtp/skills/process-roadmap-phase/references/plan.md` | `58d79e4ff5a1c70247c7ef1dd381b78ba9111be5dee5651b5b0983ec0408a53b` |
| `plugins/dvtp/skills/process-roadmap-phase/references/specify.md` | `a42eb39aa6e84657b1c328ffe6f8cd3645a7a076798d45334c8eb4ff20c7b855` |
| `plugins/dvtp/skills/process-roadmap-phase/references/trials.md` | `83c1e024d030694ce635a002a68a4fb00eb417b23cfacd61eb9ecffc267676c7` |
| `plugins/dvtp/skills/process-roadmap-phase/references/verify.md` | `b0a9167bfd901feb73e293e6d1aa991321e33a5bd1a7fbbeb395e586013b65e9` |
| `plugins/dvtp/skills/process-roadmap-phase/scripts/coder_pool.py` | `2c2aceb1fd50a81e653404033630a7faabeb6652179bb0729bdf967089d61e79` |
| `plugins/dvtp/skills/process-roadmap-phase/scripts/codex_gate.py` | `b395000778edd894e3a7f194d0fa8f401ab050b02cd622070c26c6068a88ebdb` |
| `plugins/dvtp/skills/process-roadmap-phase/scripts/gates.json` | `7f827b4ee5e9ad11705eee98834b328b6fb946b8de5aa03bbaafbfbed4870446` |
| `plugins/dvtp/skills/process-roadmap-phase/scripts/phase_tool.py` | `d8857d9006f8f2aff9bbc2923fe3e5c9dcb5b0b2c3e4380a7b9a1077f22d7016` |
| `plugins/dvtp/skills/process-roadmap-phase/templates/BRIEF.md` | `5aa45626767a6e246f19f8cc47ce6bfc34a33c953e890aa1f55823bcd382d4a9` |
| `plugins/dvtp/skills/process-roadmap-phase/templates/CONTEXT.md` | `b160128f6f74fd47b2cc904e0daf0a4eaa3cdec264f52f69398da52daed064ab` |
| `plugins/dvtp/skills/process-roadmap-phase/templates/DEFERRED.md` | `961b7fe97943eaffbcb23adeffe9b7ca9df6c158216a349bdc673fe712882010` |
| `plugins/dvtp/skills/process-roadmap-phase/templates/DISCUSSION-LOG.md` | `da60454eecf5144fe95e7bcf89930502d602a9bf266efcb0c9e827054fbdaa53` |
| `plugins/dvtp/skills/process-roadmap-phase/templates/PLAN.md` | `dd840bb77041c55ce968db9eaa3ce49ea8538947eedc201f6d907d58ec0be6b0` |
| `plugins/dvtp/skills/process-roadmap-phase/templates/PROVE.md` | `707f337bfea44800c0ddc68fbfafc924618db402d7687b1201992f9071d8cbd7` |
| `plugins/dvtp/skills/process-roadmap-phase/templates/RESEARCH.md` | `ba2762023a953850979c5ebb45b7dc23386bfb19e3c779c684c77d8cfc38966f` |
| `plugins/dvtp/skills/process-roadmap-phase/templates/SUMMARY.md` | `b4b3b0c63b1014d0a1b4787cb9120277a5bb71abe3c785d3f5be2dc18badb6d3` |
| `plugins/dvtp/skills/process-roadmap-phase/templates/TESTS.md` | `f13d5a436a3ba3f1bfcd508426d5ad12c4e07b819e5fb77b55ea58de20c472c5` |
| `plugins/dvtp/skills/process-roadmap-phase/templates/UAT.md` | `e915f1c8120c3784d89f474aa57a2a1068fb5b05b855274e8781c3c0518c7ccd` |
| `plugins/dvtp/skills/process-roadmap-phase/templates/VERIFICATION.md` | `9f9415fa7e27a29d2878c8021a907fa42690c6856e78ff384479a3da18c527db` |
| `plugins/dvtp/skills/process-roadmap-phase/templates/continue-here.md` | `aedf5ce00543908cfa432cfa8ef01def9fed1f2c0a180c1957b92f0c789b77b7` |
| `plugins/dvtp/skills/process-roadmap-phase/templates/planning/DECISIONS.md` | `13c00fee4527425568d8606d8ab649207e1332594d9a9b56b4de6e5210124d05` |
| `plugins/dvtp/skills/process-roadmap-phase/templates/planning/GLOSSARY.md` | `52fb3c314fc650505aa0d2e21eb69792e130d787a70baa103954b5fe1691da87` |
| `plugins/dvtp/skills/process-roadmap-phase/templates/planning/MANIFESTO.md` | `4ed2f1b4cd85a1100891fa5c5a610cc5aa32fa17dab4264d57c6dbfa58e4da8e` |
| `plugins/dvtp/skills/process-roadmap-phase/templates/planning/MIGRATION.md` | `32736fdf3c52e43dc5e3b935771d3263d57a74f8995926c4608a5279af61b583` |
| `plugins/dvtp/skills/process-roadmap-phase/templates/planning/OPEN-QUESTIONS.md` | `2e8f279ed419e8342dc67ca43784efb41e668a2035199c022d80b63e8bd4d4e8` |
| `plugins/dvtp/skills/process-roadmap-phase/templates/planning/README.md` | `d34b90fa8975bcf3125ead79b7fd5e13710fb3599d28e90f268cb3b0bc846f50` |
| `plugins/dvtp/skills/process-roadmap-phase/templates/planning/REQUIREMENTS.md` | `ea9c527ddd1a84fe8a9293ff2ec4ad70e0fb5249fe5e91f40e9253704f9b8869` |
| `plugins/dvtp/skills/process-roadmap-phase/templates/planning/RISKS.md` | `ecbd01057ac80ee25771ac13b559ead6f2d3e1aa54bfea329286fc7dba38118a` |
| `plugins/dvtp/skills/process-roadmap-phase/templates/planning/ROADMAP.md` | `026b3d95481d18870e1e336a24b9b992b45db6f197aaee730a0d976de2ff42e2` |
| `plugins/dvtp/skills/process-roadmap-phase/templates/planning/STATE.md` | `f9b3b2220f1de1e4c650f518e8ae6908e149e5891e12838503a6a62038bb6f18` |
| `plugins/dvtp/skills/process-roadmap-phase/templates/planning/planned-paths.txt` | `c80a9dc7795da4f574ba2e82d02035ac64e4077ef707b39cafb5e85d9c2418f5` |
| `plugins/dvtp/skills/start-milestone/SKILL.md` | `3d3fc05449a90afb64e57a7a109b36930fb17b6f9e4b8e003825f4eac910bb37` |
| `plugins/dvtp/skills/workflow-routing/scripts/setup.py` | `656c2150974c78255ceea35eb559dd196ea082e8cb642dcd79c94bfd3df65795` |
| `skills/coders/SKILL.md` | `b8ba44488009de90a60e3275202173680ec3422f4d2a8ae24506ac3bdf48b63b` |
| `skills/coders/scripts/coders_tool.py` | `ddf55ef303aa951374c386c301e7dd6648964fc09877a7b1fb22e2382e89cd60` |
| `skills/commit-checks/scripts/check.py` | `c3eb39b284e348b6bf34fda3b754e656d3e2ebdb0c3c83e37472f685fedef83d` |
| `skills/commit-checks/scripts/install.py` | `9c622ada5df95a7e49a10c62a9c528b42d891e02b55466a11e32de6665bea932` |
| `skills/commit-checks/scripts/reach_adopt.py` | `2acff30f3f9b8e9e67e07bf2be242c838125044faa4c691b46294fe3cbabfa61` |
| `skills/commit-checks/scripts/reach_upgrade.py` | `b3b3985343dc9542275b8cd01ab47d12f0936f0ede8e9a4e97615dd04bebd409` |
| `skills/components/scripts/rules_check.py` | `9f89d4d632ffb8464e8d72afd345e33051164965a70c66cf2fef1ab79d724047` |
| `skills/process-phase.md` | `645fc65b1185caf6bd6e225d2535b08de0a872b2b2ca573f57a5e8ac71c8bbf5` |
| `skills/workflow-routing/scripts/setup.py` | `656c2150974c78255ceea35eb559dd196ea082e8cb642dcd79c94bfd3df65795` |
| `tests/test_coders.py` | `5fd1bebaf080fd0ba06d396a7f3b503d9e83e59d0be41baf0a6118ffd15139d1` |
| `tests/test_commit_checks.py` | `ace97690c3cdf8b81edf9267a127723c39b091269d2b6e5ae82862c11fff8d23` |
| `tests/test_own_index.py` | `5e7a32a75ae8767190f5965fbe82c355255264082b627623653b77c26a39de88` |
| `tests/test_plugins.py` | `e7681e08ad8b411ec2288c795b4c6ae5cdc8d58b8d3ba1172372a8904c354b34` |
| `tests/test_reach_upgrade.py` | `d0b43a6e559b81a23e5ccc453d8e587466201cb7d2548fe996a15c986e6e0ee3` |
| `tests/test_release_plugins.py` | `fc77ec4e590c190794be2ddc51f50766a49f76c0e91defc5433a1de123847bc6` |
| `tests/test_toolchain.py` | `68237da8e93c612ac0f3e4edd266df05e5bc528e6d6144397d7dc547b713b48a` |
| `tests/test_workflow_routing_setup.py` | `fcd13098268b66a56311f2d448c7b9d292a8e217515de0636909b582fe205481` |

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
