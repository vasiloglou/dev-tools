# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Do the phase 1 changes satisfy the approved Python runtime and GND revision contract for shipped, synced, legacy and copied-CI installations? Look for regressions in trusted-base replay, Git hook dispatch, pin materialization, and GND provenance for the resolved command. Treat generated copies as delivery evidence and read the source for behavior.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. P1.1: configured Python reaches the delivered tools, unsupported Python refuses before startup, and Python 3.11 exercises the entry-point inventory.
- C2. P1.2 and F5: local GND provenance is tied to the selected executable, one declaration supplies the tested pin, and the copied-workflow procedure preserves adopter edits.

## The change under review

The work from `6708719625aaf3f22dded65ac1c3a4b6411c33a8` to the working tree at `6708719625aa` with uncommitted changes. Its diff is `.planning/milestones/reliable-phase-checks/notes/reviews/phase-1-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/reliable-phase-checks/notes/reviews/phase-1-r1/diff.patch` | `987be7cf533974e2ea9ce4f5b6216cbdd90977defe57f47e096455e2547d3bbe` |
| `.devtools/components/COMPONENTS.md` | `8f1789b7bba915d58a66ced3cb5d046e98b7925ec0bb907ec2b68718bc463fc3` |
| `.devtools/components/modules/_root.md` | `73cdcf6f0a572cefe9377701a3b17a574dfb376a49501d86c9413bb0e2885f27` |
| `.devtools/components/modules/skills.md` | `79807eacc9529e361e4ae3b920f5917c71e822d79301552adcdecc8e7283791d` |
| `.devtools/reach-evidence.json` | `a216ed27cc3038e5a0e5d68eb6a194cedf19082ac2dfa099c25bb83f2b84427d` |
| `.github/workflows/gates.yml` | `9735f55fddc584e5ec880b1ceea2a7f300b6a7bef32362cfe54eec075ab80baf` |
| `README.md` | `4dcd93acfdd2c3164aa7f632671ce5f98260331640d931a7dd41e7da69af1415` |
| `agents/phase-test-writer.md` | `99be7e724aaab67c65dfe45bad29fc1650f6ceb4cfcd3f1420674694ebf4d7b6` |
| `devtools/PLUGIN_VERSION` | `f9053f799affbb63b8aee3aae069e12943ea1e19d0d952a4449eea43c56ec94b` |
| `devtools/build_plugins.py` | `9425eb97c33d5ece4792627f338f8d32df419ca6cc3d2d99ccdf6c42d4a57240` |
| `skills/commit-checks/hooks/dvt-python` | `ef0ebd0855f6bd81e38c764def4e68db2ce2e127c1c575d6abc3056d33b798ce` |
| `devtools/from_gsd.py` | `2049280b1552aeeb676c74f772eef7d3ce68e1882fd3db6a44de157d0a1fc31f` |
| `devtools/release_plugins.py` | `dcd5d11f152e9ff1d9c5c6a719e1fecb0971da3d1377baa5ea0c75a838355a36` |
| `devtools/sync.py` | `c200a60f934b4c539d7897662e0ad5d697d2a294d8fd29006dfdd6dfe8256dba` |
| `skills/commit-checks/references/toolchain.json` | `849c2cf26a36dc71dc2e4a2cc35a1e4fa11f9aa4d922ace75bfd5844fca560b2` |
| `docs/adopt.html` | `0afe921b91f6c2282a6246bea486ab854b35e9ce3e2fbe8fff6929b1e76348b0` |
| `docs/rules.html` | `2ab63e60156f1a841c4b00422a34ac0fba7517d7996c7b83ab2a7b47fa1e48d2` |
| `examples/milestone-project.devtools.toml` | `2ca1fbce60122cd5894a838806f70954bb03621b78d89b89555e21a5be00ef55` |
| `examples/phase-project.devtools.toml` | `2ed44748f0268a33d7f8e33266eea72db4bfadeb2f03329c6757185a476e66e0` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `3889a0d6186f969d61f14d47469a771f81bccc830d1db2dd689802930bc3ef7b` |
| `plugins/dvtm/bin/dvt-python` | `ef0ebd0855f6bd81e38c764def4e68db2ce2e127c1c575d6abc3056d33b798ce` |
| `plugins/dvtm/skills/coders/SKILL.md` | `319803cc8a3b20a6fb3726c53b3c6133fa8045abe69020d69d2d437bf36e2126` |
| `plugins/dvtm/skills/coders/scripts/coders_tool.py` | `1cf9a26dfd109ce9b3bcb1a4cd826da95755c65ef80efb047e51458ca7ab6bed` |
| `plugins/dvtm/skills/commit-checks/SKILL.md` | `8d2b9635b309d62731af40751b2f969a535878988e716416d008ef35ad66d8f6` |
| `plugins/dvtm/skills/commit-checks/hooks/dvt-python` | `ef0ebd0855f6bd81e38c764def4e68db2ce2e127c1c575d6abc3056d33b798ce` |
| `plugins/dvtm/skills/commit-checks/hooks/pre-commit` | `9ea75bb0c75cc454c18c73feaf0a0373baffbe661c1cd27f6f1e3fe456e6d956` |
| `plugins/dvtm/skills/commit-checks/references/phase_tool.sha256` | `a2b925d7a7c7054e8343ebb3a607c16514316eae52f70d9b078773cf045b1a4f` |
| `plugins/dvtm/skills/commit-checks/references/toolchain.json` | `849c2cf26a36dc71dc2e4a2cc35a1e4fa11f9aa4d922ace75bfd5844fca560b2` |
| `plugins/dvtm/skills/commit-checks/references/upgrade-prior.json` | `83f90cd36fc39fd63802a2b7d6a236e5639d49e3230ca9cf76b9566788291d39` |
| `plugins/dvtm/skills/commit-checks/scripts/check.py` | `6c8b55d2848d0f06dd46819dfdcdd32692f50f42077dab27bd0a44b05832f712` |
| `plugins/dvtm/skills/commit-checks/scripts/install.py` | `7b05e04a8e241511c94f9c0dce458afcff87b907f34fcc52f71ebf6cb7af2416` |
| `plugins/dvtm/skills/commit-checks/scripts/reach_changes.py` | `064fc5643c49a5b548e4374755903a227dea045486a9ce018c3c2b754b747503` |
| `plugins/dvtm/skills/commit-checks/scripts/reach_evidence.py` | `467f0ee2d215ccc31fe170cd9c1aaac2fef0df5930d34832a375642ab5f32769` |
| `plugins/dvtm/skills/commit-checks/scripts/reach_gate.py` | `c4632d7547b24565f32a01ff92e41be38eb053abc800266e20b11d3f3dbd12e1` |
| `plugins/dvtm/skills/commit-checks/scripts/reach_probe.py` | `94c44240a1d2a0ec2e4bd60bb733faad52a71ba001e41b58cdc2ba19aabe4faa` |
| `plugins/dvtm/skills/commit-checks/scripts/reach_upgrade.py` | `3f20a1bbb9a0e9160e01e3240ba2dc99b53f77235ef6f736c91c037cd1c3d722` |
| `plugins/dvtm/skills/components/SKILL.md` | `b04754ae3e445f29cc85105d681aaa6e93cd7506e454e3d61cd0a4cc8326b3cf` |
| `plugins/dvtm/skills/components/references/build.md` | `1098f1dd2f80107d85f951819f59553b9383ca32aa7d611e216ffa97f1ef1639` |
| `plugins/dvtm/skills/components/references/review.md` | `f08cc78ca94b6f41b0a9db592423e6e614aba48e7363ecad93b2f714485ecf4d` |
| `plugins/dvtm/skills/components/references/rules.md` | `f948ec8b2954bb49ff9abef51c43ae2a190b30b27d36f4bfd569dd15d83638db` |
| `plugins/dvtm/skills/components/scripts/components_index.py` | `7fe79c2733a3b4933b3d4b260fd2b185325f8feefe88a50740781632521a1166` |
| `plugins/dvtm/skills/components/scripts/python_reach.py` | `16cbe4b75f50ba31e57e9173279fe51156481ec85a2b21d8026cc088223c2b1e` |
| `plugins/dvtm/skills/components/scripts/rules_check.py` | `ef397739fef79a6241a68607a160f6b1299521411dda1e6bb1409f76575c5076` |
| `plugins/dvtm/skills/dev-handoff/SKILL.md` | `c1f49cf45ba3484c867fd8b970c3a29856094e804d33a47b2e37f92f5733c250` |
| `plugins/dvtm/skills/dev-handoff/references/handoff.md` | `e597956e05f1e64f22586427d66445251919ed29ed7eec02bf9a8cc92f37a381` |
| `plugins/dvtm/skills/dev-handoff/scripts/handoff.py` | `0a92fbce276801cc27c14c7966fc565d3da001b82ba8b972d0ee2357a2de6c51` |
| `plugins/dvtm/skills/dev-takeover/SKILL.md` | `257c03a793a4a7edac4db82309c5e47e43de4d532cdc68d2f228b6c13ef75498` |
| `plugins/dvtm/skills/disk-cleanup/SKILL.md` | `499bab469a3c610623333c8859c011cbf8c01deef75fe68c4a290504dff6c119` |
| `plugins/dvtm/skills/disk-cleanup/scripts/disk_cleanup.py` | `c276fbb013ca22cd7f476cbf5d702ada47c51512036d5cf9c4501a4764bb82d5` |
| `plugins/dvtm/skills/process-milestone/SKILL.md` | `b57dcf89e1217f3e7ee45b6c720a829f51c29a799abaee103bc6fa4254478f17` |
| `plugins/dvtm/skills/process-phase/SKILL.md` | `e1695653ba2bf197da216779440a45ffa6cb5375fe7fc3a6cf8f2e3b3bd334c8` |
| `plugins/dvtm/skills/process-phase/references/review-tool.md` | `7038f0145950a04c3b4dd236b8c62844c4f9bdf78d9af835bebad9d10ea04b33` |
| `plugins/dvtm/skills/process-phase/scripts/review_tool.py` | `e8e9d33adc5c657b5cc31d7dfc1b3f46cca91dcc008e5403ecfd5abfc26bfd64` |
| `plugins/dvtm/skills/review-pr/SKILL.md` | `44921ee49099a214cfd580e7f81a9c7688f08c68f81fb97bb1743453fbe7802a` |
| `plugins/dvtm/skills/start-milestone/SKILL.md` | `9cc948b264a042cbb6d9e97af8df7a1fadde4d87672e7e8d1a41df7f3343e807` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `0ea5f011575f6dd64d1e5165b123fe17182a887b89280aa2a04625e2f94e8bcc` |
| `plugins/dvtp/agents/phase-test-writer.md` | `d4268f0b6b35141aca00b7349a67018a475306df49afbb92921a65244f2b22a0` |
| `plugins/dvtp/bin/dvt-python` | `ef0ebd0855f6bd81e38c764def4e68db2ce2e127c1c575d6abc3056d33b798ce` |
| `plugins/dvtp/skills/coders/SKILL.md` | `a5e40a5b95db7e4b6ca04976f0810222622f46bf81ade047aa15ee6dd0e75867` |
| `plugins/dvtp/skills/coders/scripts/coders_tool.py` | `1cf9a26dfd109ce9b3bcb1a4cd826da95755c65ef80efb047e51458ca7ab6bed` |
| `plugins/dvtp/skills/commit-checks/SKILL.md` | `da6fabfdcec577e0d953aef63adecf449765abc24a68ca38999223f6e6c10919` |
| `plugins/dvtp/skills/commit-checks/hooks/dvt-python` | `ef0ebd0855f6bd81e38c764def4e68db2ce2e127c1c575d6abc3056d33b798ce` |
| `plugins/dvtp/skills/commit-checks/hooks/pre-commit` | `9ea75bb0c75cc454c18c73feaf0a0373baffbe661c1cd27f6f1e3fe456e6d956` |
| `plugins/dvtp/skills/commit-checks/references/phase_tool.sha256` | `a2b925d7a7c7054e8343ebb3a607c16514316eae52f70d9b078773cf045b1a4f` |
| `plugins/dvtp/skills/commit-checks/references/toolchain.json` | `849c2cf26a36dc71dc2e4a2cc35a1e4fa11f9aa4d922ace75bfd5844fca560b2` |
| `plugins/dvtp/skills/commit-checks/references/upgrade-prior.json` | `83f90cd36fc39fd63802a2b7d6a236e5639d49e3230ca9cf76b9566788291d39` |
| `plugins/dvtp/skills/commit-checks/scripts/check.py` | `6c8b55d2848d0f06dd46819dfdcdd32692f50f42077dab27bd0a44b05832f712` |
| `plugins/dvtp/skills/commit-checks/scripts/install.py` | `7b05e04a8e241511c94f9c0dce458afcff87b907f34fcc52f71ebf6cb7af2416` |
| `plugins/dvtp/skills/commit-checks/scripts/reach_changes.py` | `064fc5643c49a5b548e4374755903a227dea045486a9ce018c3c2b754b747503` |
| `plugins/dvtp/skills/commit-checks/scripts/reach_evidence.py` | `467f0ee2d215ccc31fe170cd9c1aaac2fef0df5930d34832a375642ab5f32769` |
| `plugins/dvtp/skills/commit-checks/scripts/reach_gate.py` | `c4632d7547b24565f32a01ff92e41be38eb053abc800266e20b11d3f3dbd12e1` |
| `plugins/dvtp/skills/commit-checks/scripts/reach_probe.py` | `94c44240a1d2a0ec2e4bd60bb733faad52a71ba001e41b58cdc2ba19aabe4faa` |
| `plugins/dvtp/skills/commit-checks/scripts/reach_upgrade.py` | `3f20a1bbb9a0e9160e01e3240ba2dc99b53f77235ef6f736c91c037cd1c3d722` |
| `plugins/dvtp/skills/components/SKILL.md` | `8b30db2da2c5f86c0a8aed9e556f18df495048ed753bd1465d0ab6b0b3eb263d` |
| `plugins/dvtp/skills/components/references/build.md` | `1098f1dd2f80107d85f951819f59553b9383ca32aa7d611e216ffa97f1ef1639` |
| `plugins/dvtp/skills/components/references/review.md` | `f08cc78ca94b6f41b0a9db592423e6e614aba48e7363ecad93b2f714485ecf4d` |
| `plugins/dvtp/skills/components/references/rules.md` | `f948ec8b2954bb49ff9abef51c43ae2a190b30b27d36f4bfd569dd15d83638db` |
| `plugins/dvtp/skills/components/scripts/components_index.py` | `7fe79c2733a3b4933b3d4b260fd2b185325f8feefe88a50740781632521a1166` |
| `plugins/dvtp/skills/components/scripts/python_reach.py` | `16cbe4b75f50ba31e57e9173279fe51156481ec85a2b21d8026cc088223c2b1e` |
| `plugins/dvtp/skills/components/scripts/rules_check.py` | `ef397739fef79a6241a68607a160f6b1299521411dda1e6bb1409f76575c5076` |
| `plugins/dvtp/skills/dev-handoff/SKILL.md` | `238334c3014d1a0161e4ed800e585b9a2810c42d19268e116e8739c94d85b941` |
| `plugins/dvtp/skills/dev-handoff/references/handoff.md` | `e597956e05f1e64f22586427d66445251919ed29ed7eec02bf9a8cc92f37a381` |
| `plugins/dvtp/skills/dev-handoff/scripts/handoff.py` | `0a92fbce276801cc27c14c7966fc565d3da001b82ba8b972d0ee2357a2de6c51` |
| `plugins/dvtp/skills/dev-takeover/SKILL.md` | `f319bec428f32f200977f4d490028fd10fedc70c9de9da3f50f98997cb7b97bf` |
| `plugins/dvtp/skills/disk-cleanup/SKILL.md` | `6ba0d7cc1e4b2d5613df8b5ecdb50e28547d3ce2c37897152454621bde303364` |
| `plugins/dvtp/skills/disk-cleanup/scripts/disk_cleanup.py` | `c276fbb013ca22cd7f476cbf5d702ada47c51512036d5cf9c4501a4764bb82d5` |
| `plugins/dvtp/skills/phase-tests/SKILL.md` | `5fc4aff6542a7778788eed6d30117533c7bac8febb75dbbbff039e75ddf707bf` |
| `plugins/dvtp/skills/process-phase/SKILL.md` | `1246fc801f6a074b0e9e5d67c27b4245ffba7bd6ff843e373cf9ee514d4c331c` |
| `plugins/dvtp/skills/process-phase/references/artifact-formats.md` | `ec3d175a1cfd7b9e839045a09af061329e06ed27ec54b6fd0f11c913acd37b20` |
| `plugins/dvtp/skills/process-phase/references/close.md` | `fc778b2eb0e35ebfe91b39c4cb544010f0f974083796352b6bb2f6ab58e2ccd0` |
| `plugins/dvtp/skills/process-phase/references/discuss.md` | `9a1a1255f478d7489b8c9e4df7d7cdc1265a0648b8e67f5b5b70275771e7c9f6` |
| `plugins/dvtp/skills/process-phase/references/implement.md` | `455e5920c66c9e1743813bedbdda92a8d3fb520ede30346e6da2664a30056c0d` |
| `plugins/dvtp/skills/process-phase/references/orient.md` | `b71053f8fb5e8de06887c151499ffb5ba3232a1bd1fb8a53c534007adf76905b` |
| `plugins/dvtp/skills/process-phase/references/plan.md` | `7d9ea2530888d00df938b7b456f3546e705e89d7f5eb2c0fc3350a5d6643931c` |
| `plugins/dvtp/skills/process-phase/references/review-tool.md` | `7038f0145950a04c3b4dd236b8c62844c4f9bdf78d9af835bebad9d10ea04b33` |
| `plugins/dvtp/skills/process-phase/references/specify.md` | `a42eb39aa6e84657b1c328ffe6f8cd3645a7a076798d45334c8eb4ff20c7b855` |
| `plugins/dvtp/skills/process-phase/references/trials.md` | `83c1e024d030694ce635a002a68a4fb00eb417b23cfacd61eb9ecffc267676c7` |
| `plugins/dvtp/skills/process-phase/scripts/coder_pool.py` | `6866806de363e90ecd652cc29c33a654d35226d19c0bef4538a38e2befc2d81f` |
| `plugins/dvtp/skills/process-phase/scripts/codex_gate.py` | `b289de57247475bfae6f22974a340d6cf07e6ab8c1cec6501d65cecd947b0105` |
| `plugins/dvtp/skills/process-phase/scripts/phase_tool.py` | `a4cf51d49231db781694561e120893221c50a9b0772a459d4f893df2eb896562` |
| `plugins/dvtp/skills/process-phase/scripts/review_tool.py` | `e8e9d33adc5c657b5cc31d7dfc1b3f46cca91dcc008e5403ecfd5abfc26bfd64` |
| `plugins/dvtp/skills/process-phase/templates/continue-here.md` | `aedf5ce00543908cfa432cfa8ef01def9fed1f2c0a180c1957b92f0c789b77b7` |
| `plugins/dvtp/skills/process-phase/templates/planning/README.md` | `d34b90fa8975bcf3125ead79b7fd5e13710fb3599d28e90f268cb3b0bc846f50` |
| `plugins/dvtp/skills/review-pr/SKILL.md` | `8ee9976034c0e2b66a79dde2405baa211fe43a7cafd9397153c902dc09a313c2` |
| `skills/adopt-devtools/SKILL.md` | `648f637d42f408811c06b1ec12544466f2c319a06d124f5e826c17afc4b89d2c` |
| `skills/coders/SKILL.md` | `c450afcc7bc8c8c98a87d2feadd560073c30927936fa867c941cef6c03b82a49` |
| `skills/coders/scripts/coders_tool.py` | `1cf9a26dfd109ce9b3bcb1a4cd826da95755c65ef80efb047e51458ca7ab6bed` |
| `skills/commit-checks/SKILL.md` | `312e33a4d9dfc79e41035bfaaaa8523e21b37c3095ac005c26811894e48a4e0d` |
| `skills/commit-checks/hooks/pre-commit` | `9ea75bb0c75cc454c18c73feaf0a0373baffbe661c1cd27f6f1e3fe456e6d956` |
| `skills/commit-checks/references/upgrade-prior.json` | `83f90cd36fc39fd63802a2b7d6a236e5639d49e3230ca9cf76b9566788291d39` |
| `skills/commit-checks/scripts/check.py` | `6c8b55d2848d0f06dd46819dfdcdd32692f50f42077dab27bd0a44b05832f712` |
| `skills/commit-checks/scripts/install.py` | `7b05e04a8e241511c94f9c0dce458afcff87b907f34fcc52f71ebf6cb7af2416` |
| `skills/commit-checks/scripts/reach_changes.py` | `064fc5643c49a5b548e4374755903a227dea045486a9ce018c3c2b754b747503` |
| `skills/commit-checks/scripts/reach_evidence.py` | `467f0ee2d215ccc31fe170cd9c1aaac2fef0df5930d34832a375642ab5f32769` |
| `skills/commit-checks/scripts/reach_gate.py` | `c4632d7547b24565f32a01ff92e41be38eb053abc800266e20b11d3f3dbd12e1` |
| `skills/commit-checks/scripts/reach_probe.py` | `94c44240a1d2a0ec2e4bd60bb733faad52a71ba001e41b58cdc2ba19aabe4faa` |
| `skills/commit-checks/scripts/reach_upgrade.py` | `3f20a1bbb9a0e9160e01e3240ba2dc99b53f77235ef6f736c91c037cd1c3d722` |
| `skills/components/SKILL.md` | `8559213318a64abb4104bac0804a809de8b673b9d08f9a0a881cc2907249837a` |
| `skills/components/references/build.md` | `c84b5a665e5b179c8d712c7e14e956bd59e8ee85cf17820010f798471653bcf8` |
| `skills/components/references/review.md` | `5ce475a4d919f16ad80ccf5197d1293adc54b8dce73df2d87ff3a3467931a3ad` |
| `skills/components/references/rules.md` | `ccdda596c6286a1604e4ec13ec45e7f0253bac44004745f2c64c3fd9ef9dfdc7` |
| `skills/components/scripts/components_index.py` | `7fe79c2733a3b4933b3d4b260fd2b185325f8feefe88a50740781632521a1166` |
| `skills/components/scripts/python_reach.py` | `16cbe4b75f50ba31e57e9173279fe51156481ec85a2b21d8026cc088223c2b1e` |
| `skills/components/scripts/rules_check.py` | `ef397739fef79a6241a68607a160f6b1299521411dda1e6bb1409f76575c5076` |
| `skills/dev-handoff/SKILL.md` | `f3bc6153a9bfb8ebae5fd0dd784b6ef5f48f48550416497b0ae44af8a723686e` |
| `skills/dev-handoff/references/handoff.md` | `d2d61dc87428c1db9e0db24235a58985ec2373283ff6d15856d4ac5643899048` |
| `skills/dev-handoff/scripts/handoff.py` | `0a92fbce276801cc27c14c7966fc565d3da001b82ba8b972d0ee2357a2de6c51` |
| `skills/dev-takeover/SKILL.md` | `9a653db30fa2c383231a0a6fc726f76c5443c30d08affe9a714427b68bed6729` |
| `skills/disk-cleanup/SKILL.md` | `c2c7c58c82f3997b5207339ad6917857fde86da6b7f382296ecfc691d906f937` |
| `skills/disk-cleanup/scripts/disk_cleanup.py` | `c276fbb013ca22cd7f476cbf5d702ada47c51512036d5cf9c4501a4764bb82d5` |
| `skills/milestone/process-milestone/SKILL.md` | `121b4f94f62d90117f54696a6f1aeb4b674153ff02a30983bd722020f5f43ddc` |
| `skills/milestone/process-phase/SKILL.md` | `064a2aeed8e41af57bef754fefd4845bda7310df30c21f78aeb5c4a4e5f772a6` |
| `skills/milestone/process-phase/references/review-tool.md` | `a307d426550a8654fb35f4f742c30d6dbf777453048f85671edd83367479c4a7` |
| `skills/milestone/process-phase/scripts/review_tool.py` | `e8e9d33adc5c657b5cc31d7dfc1b3f46cca91dcc008e5403ecfd5abfc26bfd64` |
| `skills/milestone/review-pr/SKILL.md` | `b9a1b9c626c45b4e4d2f5545255914ce65f17a4164e2195d786c6a4fc3cdf0dd` |
| `skills/milestone/start-milestone/SKILL.md` | `18669e139497df43347d71a31801b1a485814109310bc15b95b76b38fa0da848` |
| `skills/move-from-gsd/SKILL.md` | `c353b948c5f0b077919e88bd2d2abf2d88bddc3f481a740406f5bd448b393616` |
| `skills/phase/phase-tests/SKILL.md` | `712d042e1e6b63ef19ddc6822c03e5d9eced69a634e97f86aeb88a68b38cd79d` |
| `skills/phase/process-phase/SKILL.md` | `e4027a7fea2f078941508ab4d0dca0551be1c0aef0eae7f40c9f1e63dcc00a62` |
| `skills/phase/process-phase/references/artifact-formats.md` | `618534deb5a21b31e43fe4815e2dc7d109a5225568d429cc0bac5eb18abd3eba` |
| `skills/phase/process-phase/references/close.md` | `9f524da4b139f906c0a8a73776cf6fc0261923400fd44b584dfc715dad1fe9d8` |
| `skills/phase/process-phase/references/discuss.md` | `3244ac5495bf7a7c7c98cb12d0272d90433cec36ae640d1f7c7fc93116f825ac` |
| `skills/phase/process-phase/references/implement.md` | `24f020ddd52d766bb22da3e62b53206756cba38c7e1bf906529e7506d3d56b1d` |
| `skills/phase/process-phase/references/orient.md` | `71b865c27324744d1cca300a4c48406a589fd780811bfd0c08ecdf974c3ab5ed` |
| `skills/phase/process-phase/references/plan.md` | `047b26fb1b0cb28e79d027163f0b4fa6969cfcfc3253bfc03a2872d0a354d48e` |
| `skills/phase/process-phase/references/specify.md` | `96450e9a281426affe9b01cc8690ba7d40444df4e3d7084da57eb7905479ff3c` |
| `skills/phase/process-phase/references/trials.md` | `14e865188a58095ea2840cbfd16231c681105bc4f1e411580f50045d15204562` |
| `skills/phase/process-phase/scripts/coder_pool.py` | `6866806de363e90ecd652cc29c33a654d35226d19c0bef4538a38e2befc2d81f` |
| `skills/phase/process-phase/scripts/codex_gate.py` | `b289de57247475bfae6f22974a340d6cf07e6ab8c1cec6501d65cecd947b0105` |
| `skills/phase/process-phase/scripts/phase_tool.py` | `a4cf51d49231db781694561e120893221c50a9b0772a459d4f893df2eb896562` |
| `skills/phase/process-phase/templates/continue-here.md` | `fa7bb1093aa180528fdb1d89dba533143196a312783314f9dc421b1df21b4eec` |
| `skills/phase/process-phase/templates/planning/README.md` | `662d8a1bf908731dc042a12f35f717bc50d6141e0334fb785048f8cd97187bad` |
| `tests/test_ci_local.py` | `b0926159d8fb1c6f6734ecc19bea49c47bcb6d3900b5e6fe0657bd8ad4f10065` |
| `tests/test_handoff.py` | `81a6e25ed9d5db7695f1248533558d10710d299d5e8b0d2c2a5493becd2f3d88` |
| `tests/test_plugins.py` | `f61dbce15b180024c65cedb54c36e9b5adb4e4e4190d59000f05e29253d43e64` |
| `tests/test_release_plugins.py` | `101c0a610ba3dcb2132f5d522179436843fef62335599ae56b506b3cca7efa43` |
| `tests/test_sync.py` | `21aeadbb00bc9c43a08fd365ed2f7d977ad4ebc1cc76991d8ec73a0f898f7b74` |
| `tests/test_toolchain.py` | `844f887fe9a18819c51f6ce58e553c0df60aa530e6af99503925cdcb16237429` |
| `.planning/milestones/reliable-phase-checks/notes/phase-1-spec.md` | `a9134831fee4ab3bc79c3665fbc53813dc60fc82f6ddb0e39b97bdba74c008f9` |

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
