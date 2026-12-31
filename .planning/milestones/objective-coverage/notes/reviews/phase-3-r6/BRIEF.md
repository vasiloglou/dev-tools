# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Independent phase 3 diff review for #323. Round 5 approved 20d79d138c49. Two changes follow. First, 7a06a7bd merges upstream main at 25e15a31 (PR 337 to 340), resolves conflicts, bumps the version to 0.3.27 and regenerates output. Check that the merge keeps both sides: the witness and evidence rules here and the reachability changes upstream, in skills/commit-checks, milestone_state.py, the tests and the component index. Second, 40cb958a lets the live approval check in review_tool.py PlanHistory.validate accept the exact brief suffix that releases 0.3.21 to 0.3.26 wrote, without the outcomes line. Without it every plan approved under those releases is refused after the upgrade. Check that this cannot approve a changed or unreviewed declaration and that new briefs still carry the outcomes. Read the approved phase 3 spec and check affected callers in the full diff. Focus on demonstrated blockers for the approved contract. Two round 5 findings are deferred with targets in its ledger. Read only. No tests, commands executing reviewed code or builds on this Mac or any other host. Never write files. Use unique explicit IDs F1: F2: and so on at the start of a line exactly once per current finding. No other line or bullet may begin with a finding ID, including references to past rounds. If there are no findings write the single line No findings. End with one VERDICT line.

## The change under review

The work from `3a1c0da0ab584ffc8234613f13400b7bd1c6825a` to the working tree at `40cb958a6055`. Its diff is `.planning/milestones/objective-coverage/notes/reviews/phase-3-r6/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/objective-coverage/notes/reviews/phase-3-r6/diff.patch` | `1bbacd554cd9ada27685dfac83e525ca088145ff163b30d4870e749fa7bcab44` |
| `.claude/settings.json` | `3f6434f56a747ded04387be929bff2dab8876fb027bff2617915883bf3f05612` |
| `.devtools/components/COMPONENTS.md` | `e7230cd98faa86be1163e55838eb2a9494cdbf787d9d4365ab28017475da5b62` |
| `.devtools/components/decisions/2cad12c6cea440b891f1fce032004785.json` | `ec4f7f2a5debcf70ea548395178fd703af08535dbf94ce9e7aabbd6a80764bb4` |
| `.devtools/components/decisions/b99554120716463ba1e3da8569803f4a.json` | `3e12f8e9bb6958aca9f76d5725380bf7216d24fb489e710c9e20b1f6b6ae6211` |
| `.devtools/components/modules/_root.md` | `0fb37d6644e26a6a5e030078b6661ce868fac0ea89e771a7e1488da57bd12ead` |
| `.devtools/components/modules/skills.md` | `277d441303ed5c83d69a321d9fcb2a514d7f100bfe3ce382fe9c0ae260502ce4` |
| `.devtools/components/receipts/19a0911e313e4dd09aec4d0133cf0ab3.json` | `2b09893fe948d702038e56261bad9436d3c538034e5346a6392ff4ce2a90285b` |
| `.devtools/components/scope-rulings/ci-local.json` | `bd457747a6272c48d5f103e1f2caf7fb804ee89c0bd606e3e3f1f16001556b86` |
| `.devtools/components/scope-rulings/generated-dvtm.json` | `9957dd92a4ff18d5db8fc52b3fc2d5d1d50801919d4499bfc34903151417956b` |
| `.devtools/components/scope-rulings/generated-dvtp.json` | `7099402ac6bf6141574599d10fca06f47ccbf7dde9b7d7ae8ea8f054b8a8207e` |
| `.devtools/components/scope.json` | `a3558fa50526d7736905ba5548869c646df73277dd95a0daec29ce7ffc2cf68e` |
| `.devtools/components/verification.json` | `46249af130371de453fe19063386574518952c0e0a92ef49bbf40b70e55b6de7` |
| `.devtools/reach-evidence.json` | `32a3562b12fd0eb1c34d94bb1ba0ba6c9e172239efb859aecdae0ce2f06ef174` |
| `.github/workflows/gates.yml` | `1858b226687163940f6621fff89eb06982ac9f8cca0a9331c60d3324cead1e54` |
| `.planning/handoffs/.gitattributes` | `6262b7a3eaf97de6abdfaf8c8314e3e278e766a9d408104e19d2204a841c5456` |
| `.planning/handoffs/codex-objective-coverage-run.inventory.json` | `382fc7d550a9132a258055522ff31974fd10ad50b1358ee4f310540e8c85e548` |
| `.planning/handoffs/codex-objective-coverage-run.md` | `9d0405fbe5ebc80bcd4cadc06a0dd978e4f89451ff9f7ae3c11d2ef0cf0fa2d8` |
| `.planning/milestones/objective-coverage/evidence/phase-3/verification.json` | `8efe9f8721001833843e08715337f706af95d08a2e8e32abebe43bdf25d73164` |
| `.planning/milestones/objective-coverage/notes/auto-intake.md` | `a768c0709a49eaad6c70c102a2be5aa885f4d69fa95c06ef8e4259d5285dc08e` |
| `.planning/milestones/objective-coverage/notes/phase-3-REACH-START.json` | `cbcf25440498e5e3d23f67c06192c4af9d0088592fae400a1544697181ac2410` |
| `.planning/milestones/objective-coverage/notes/phase-3-approval.json` | `6bbab092fc7fb94dae5d1cea22354ff0f5a28c25d16ca21b8b760efa1686dd2e` |
| `.planning/milestones/objective-coverage/notes/phase-3-progress.json` | `0298f0214b52b1e2a75b6fcfb732af6831fa2a0fbe797e1eb85df58677ca5fcb` |
| `.planning/milestones/objective-coverage/notes/phase-3-ruling.md` | `8152b584247992a3eb0bc5bfccac5006a2836e91da4aa5c71920648b5f698d1e` |
| `.planning/milestones/objective-coverage/notes/phase-3-spec.md` | `d4467006cbe4a00e1099a09a6627e8b69cc894b6264df3cd554339060615173e` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-3-r1/BRIEF.md` | `69bd4795c6ce6c6b0dcd97b8073aa47824676a723cb6feb07e2cbfb3f2e1818d` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-3-r1/FINDINGS.md` | `02f5a39a75ad6b3b42d978bbc49163c5fecc44b43acea4abad5eb7ab2ff99222` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-3-r1/brief.json` | `4089980a17cd6f20b6ac6a94bcadea1a5f319beabe03cc369706b952d1e3cfc9` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-3-r1/diff.patch` | `c1fe5aefa8ce48b4e8741028eca2033ca5ce0a5241e443811c47a7c48a723823` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-3-r1/review.md` | `cfecf8d1521f37b2017f0c8dc35a93a6d1ac5bc9e4977ebaf95141f34c1b4f4f` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-3-r1/run.json` | `d72962fa3157a0e1dd438867152ab53c7348b9bfcbdf700a2852d382c97e2038` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-3-r2/BRIEF.md` | `14517b2c3f21e5d259c2f92fa6336ec816c71a1f0c1f9b9d96e00d09ebd44350` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-3-r2/FINDINGS.md` | `e9982de99c9e3ea0bb7e0080ac6be8b69a12ee7edc75413d103dbad098e6c004` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-3-r2/brief.json` | `7527ecb2cd746db74e6b1f48ba89b85d432f49d40ccb35b3fa263b795bb335f2` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-3-r2/diff.patch` | `a1540c7e1fc1c6594b6c34598828b3e8d235ff6fba6a5fdd7d00f66a5600666c` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-3-r2/review.md` | `4525051609acb883a4be85d936548f143b8e72eeddf3a47daace8d6212e294fa` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-3-r2/run.json` | `23a55bb73fdbd8ebb8b2ae3e2d9abbb017be7e2246bf13814d4278a377a8bfba` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-3-r3/BRIEF.md` | `6f124107f53cb7aefa0a377d5f7db0fd09187cc47208bb25e12825aa2ab0635d` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-3-r3/FINDINGS.md` | `9e83b9cd53c48f0cc819e163963a6b77135b2cc1d9ede8e9fb9d0dbac82318f1` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-3-r3/brief.json` | `cc4d1dd54db54cda8183a1307d293922a038e933b9fc799e42ef637bacb03b68` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-3-r3/diff.patch` | `7fe65b87ed7e1a862f6eb93da8e39aa27c13a7832c6b4676747b46414743481e` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-3-r3/review.md` | `c60d00c62e85c738150df0f76c53246f0e8281a2ea2c7188de6037953189217d` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-3-r3/run.json` | `f92bb14a2fcc675b182a4f401628afc81aa837a616bcb815e26710e513c3d4a3` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-3-r4/BRIEF.md` | `5803b4580d9d85b4f12d0ff2f4a6c9c00f626d6eaa770d35a4352452dae0f141` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-3-r4/FINDINGS.md` | `bcf8bd615c0105589efd5309c713d349d28c4491ef9160a22a0cff34d16031aa` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-3-r4/brief.json` | `8f671ebbb94ee83b4ba92245a9ebafa39c59bab9e867f0e1942fd4d5bdb7bb0e` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-3-r4/diff.patch` | `7c36092b9351d9c17ac129f886166064bb24a90d5d004de3826a800fa5578233` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-3-r4/review.md` | `0be71142855cc65fcad9e04e12cc91750ee109d0f1bbe9914da5d2e1f7fad3d8` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-3-r4/run.json` | `c1a25d4447a51e90d53c9cba5ec495ffc8a2c3f7f9f95731ab1df67dbcf5316e` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-3-r5/BRIEF.md` | `2d0fb828eff816f3b69e83d38e40915e3e522135ae03c41a1ed95021b192b73a` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-3-r5/FINDINGS.md` | `52c9e957d061d4a78ee1233303d63983aa148c3b59defb67aa95ee66c0cfb773` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-3-r5/brief.json` | `078bd32579445fd89a255bed6380eb5abf0c277a6ee4aab21078254cb8952ff4` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-3-r5/diff.patch` | `d53ae0283f3cf01238a6c945892e822d5ea8a0fbd72fd3a78af772b5bec07af7` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-3-r5/review.md` | `dd3a92fffb28b254c05c2391fdbc76970d1091c54cc0c2cc6cd4cb0714cddde2` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-3-r5/run.json` | `b6e1e36d5d743f817247c7d0b87ce165b15aa648be70b1543b2628f26662495d` |
| `.planning/milestones/reach-gate-reduction/notes/phase-1-spec.md` | `e16da54fa6602b61d6823b7f3f6d72b6040861457f6d9409bb405a95a575bff7` |
| `.planning/reviews/pr-321-r1-target.json` | `321ef63b4488c1384b8188dc1c9149dc5c76565337db305e7878d19c03de2b26` |
| `.planning/reviews/pr-321-r1/BRIEF.md` | `ae7c32928bde8d36cbfcbbaf0b52e17a1da3246ce5bb7ec9e2eda2fdffe0e3f8` |
| `.planning/reviews/pr-321-r1/FINDINGS.md` | `29f85d6edab269f1287e71c9e6fcdf01b24b7e072a756ed17ad02a0edbc59e09` |
| `.planning/reviews/pr-321-r1/brief.json` | `e72d81419657cd27bed77825c26df7911a5e6bc2b20d8a586c5813bb662ae374` |
| `.planning/reviews/pr-321-r1/diff.patch` | `8fa0af9ecc911e376e2a25525763caa95c8df283b20e67a073fa1a7bcc05b1ea` |
| `.planning/reviews/pr-321-r1/posted.json` | `5d5637d8291ab60412f163a051fa657bb75cfeade0649fbaad22037da709febc` |
| `.planning/reviews/pr-321-r1/review.md` | `a83db7ffb50e52da31160392c0846afbbeaf9931554bdba12f11aee488cea6bb` |
| `.planning/reviews/pr-321-r1/run.json` | `b5a38aac7e6d6b6fb0011b1c6f86e9fad10624e7abb69fe481b1de5bca628611` |
| `.planning/reviews/pr-322-r1-target.json` | `d23fd83d808989561fa83b4f387dc04f74ea4856d1a099a47bdf416994d6c488` |
| `.planning/reviews/pr-322-r1/BRIEF.md` | `0c8bc289e3a7bb3a4272a7afe9ea8f3205a7c9e43908ec9a98d927264e398418` |
| `.planning/reviews/pr-322-r1/FINDINGS.md` | `1662c3bdc6e2ee6c696611c47f64048bafcd8e47cc6cb2ba405532fe49851c44` |
| `.planning/reviews/pr-322-r1/brief.json` | `af2c0c68bef39fe184843dee5b3c98e6e1141035753e32def37f59132630f71d` |
| `.planning/reviews/pr-322-r1/diff.patch` | `b0a0134734a72906e3bc901bebaf653000f34711cf66d674266c0da86544569e` |
| `.planning/reviews/pr-322-r1/review.md` | `13d621b6b74e6b834f7158f24501b3e5e03dd994099f96868c44cd63985db602` |
| `.planning/reviews/pr-322-r1/run.json` | `78348d3b8f33c67d946b87edb4daaa35f219ef440dbc0653e049333cbc789d27` |
| `.planning/reviews/pr-322-r2-preview.md` | `cce22013aa8e1c612dadf82c70659ee6fb8d450cec4a1cd3ae36f77e06a2436c` |
| `.planning/reviews/pr-322-r2-target.json` | `2c8c6397bd9f219f7dbcf282f0c5467a378e7f6ca7d0a8a8ab48237715ba819d` |
| `.planning/reviews/pr-322-r2/BRIEF.md` | `32634f124cf32ab2bf7fcdd26a88f86b0f25261ddb43127e7ee5636084cc199d` |
| `.planning/reviews/pr-322-r2/FINDINGS.md` | `0714680117bbeb7a23534137518bcb53064d1dac2efc13988ff98ff8d75f6e42` |
| `.planning/reviews/pr-322-r2/brief.json` | `ff7e2e16e9cb9bc5143b5f7b063b971583b3af99f2882d31254b7ad89a72659b` |
| `.planning/reviews/pr-322-r2/diff.patch` | `ed709d35b96af59d31219db78fb112c623c5b67fdfaf3f08e118931404dcfe6e` |
| `.planning/reviews/pr-322-r2/posted.json` | `7799666f5b5bd9a1cc67848a9ed657dba4e96ef2b8b9e9cae9e457a6e41ddd4a` |
| `.planning/reviews/pr-322-r2/review.md` | `873fa98a15e57fc439997d41243f1acaa78673aa267ee9f39780e1c259e2e88e` |
| `.planning/reviews/pr-322-r2/run.json` | `92a04d82739a035a80f02c36176824146b69740c68a602bb393a6eafaa35239d` |
| `.planning/reviews/pr-322-r3-preview.md` | `9d4e6321e1012f3b1e45469d7ddafaecaf1ea120482f06baada232798dd092e3` |
| `.planning/reviews/pr-322-r3-repairs.patch` | `817e5e69e5fb7b909ba63fe3bdcc6179b4e19e797f768f051a798bbc2d02a2b4` |
| `.planning/reviews/pr-322-r3-target.json` | `d27df079ade7dfb883a57fba92b049d74ccb133c92f1b4cdbfadade717160bfb` |
| `.planning/reviews/pr-322-r3/BRIEF.md` | `22e14723adc81b3ba1de57b4efa3ea2e8d12d45dfc1d5def562577939462c06d` |
| `.planning/reviews/pr-322-r3/FINDINGS.md` | `7fa64b73eb8d010c3a16031d21bbd649bbb100daaf8e01d49752628551832571` |
| `.planning/reviews/pr-322-r3/brief.json` | `ca5a975b8da46bfb6b1fcbf4fbe97a215c84da11a532611a84052727db1067d4` |
| `.planning/reviews/pr-322-r3/diff.patch` | `709a6ce5609275c79048ed36beed4d362cb2dc11c9bcd6e35aa5cd757ef516a5` |
| `.planning/reviews/pr-322-r3/posted.json` | `ead639c081dd355382181aea559c9960b526f780c85410731707effe5585ae23` |
| `.planning/reviews/pr-322-r3/review.md` | `b4653fe6ed0a7e7926340046c8d08fdf2dfaec336b39c2ab37cf70426ab068fb` |
| `.planning/reviews/pr-322-r3/run.json` | `40fbb0b9d4b329a11dd54fb1fd48518dba0e1d59791653f5926ca6f9bb6d26c2` |
| `.planning/reviews/pr-322-r4-repairs.patch` | `63a00a5d869b495d64428545610cc9890504d2eed6c1cb47119ab5b32e215b58` |
| `.planning/reviews/pr-322-r4-target.json` | `25560ef12e24c11ce122894b7da73e1c3b5c21c5f48cce83681164ea0d9d5ea4` |
| `.planning/reviews/pr-322-r4/BRIEF.md` | `c8a9ae5d98ea8fc52d8dddfac744fe97b68277acc7011bdc5ada1492342f1daa` |
| `.planning/reviews/pr-322-r4/FINDINGS.md` | `177e0650b4f2be3ea9b30ace83f9393bf1a5d061b77119cc5e78ad9a127e7907` |
| `.planning/reviews/pr-322-r4/brief.json` | `ca6ec3741ebc3637df02c561b4e9440e0460e592a0d1f8bcd2a85e5fb86c8c79` |
| `.planning/reviews/pr-322-r4/diff.patch` | `8e578385a0d782aadde9d6147f331bdd4d05dfcaf34847004d53b5a3cfccd0f3` |
| `.planning/reviews/pr-322-r4/posted.json` | `1a7c956522aa3aa6534ff61a175168afdcd19c41dd3f3fb70237e51762831198` |
| `.planning/reviews/pr-322-r4/review.md` | `763ba3bde722eb2ddd61f35a4bc91a37e2e589c920b681628b81e79598207c3e` |
| `.planning/reviews/pr-322-r4/run.json` | `4c7760b8dceab7829830622953bfe416280fce73973011ed7f04e98db29473a1` |
| `.planning/reviews/pr-338-r2-target.json` | `77b666e769bd3cf80bee77d99b1fb20e196cab684f75d3549224d5d1e7e05649` |
| `.planning/reviews/pr-338-r2/BRIEF.md` | `8514d7c51940664024c522a0985ef7bd621a5861704a47923fcb7886707acd18` |
| `.planning/reviews/pr-338-r2/FINDINGS.md` | `ec1748cbf28466208c93f7be4b61c4f5b11c6d397c1b7e2fb40c26cb0787a4d2` |
| `.planning/reviews/pr-338-r2/brief.json` | `87fda4e86961674980b46d68ff167b499b3c3d62571a8d787ba11d39a6316bac` |
| `.planning/reviews/pr-338-r2/diff.patch` | `f3796b5181f38283857e59860dbed650314d3572fd7a6114cda7dfd7ed93ec8e` |
| `.planning/reviews/pr-338-r2/review.md` | `89e0a87da0937954d84befadbefa9f046e3e24b5e7bf4a38c539cba64f832dc7` |
| `.planning/reviews/pr-338-r2/run.json` | `101e587c94ec1e8381bd923edd84149812d0c358a8ed1fcc0363e3122a8fcc1d` |
| `.planning/reviews/pr-338-r3/BRIEF.md` | `a088c3b4eabd5e0a6c896f78d6b583474d507efb226d17995f52cfcee86468c6` |
| `.planning/reviews/pr-338-r3/FINDINGS.md` | `4294f7ee313d92950a43df6ebffa583afe4bb778902b14ca7ebe2ee6d4a540fb` |
| `.planning/reviews/pr-338-r3/brief.json` | `4fb0562c4fa5f411c91b9af2b6994fe3aaff5a05ad892d624f465eaec8be2612` |
| `.planning/reviews/pr-338-r3/diff.patch` | `a869a95acfa79164c9163b0cf2922b14a8fdf889b4fbaa946098225f0ebba6ee` |
| `.planning/reviews/pr-338-r3/review.md` | `89fb2d74c4876230d56d656b0d97643e0d8946ed6afb53eaa8acc883d18e22ff` |
| `.planning/reviews/pr-338-r3/run.json` | `a4c54d4377f3701829bf1f7f1c8f1940bc56ca8302d29ff3f81ac1b0cb2e85d1` |
| `.planning/reviews/pr-78-r1/BRIEF.md` | `9644df1bfdf78a251a427da09e254d3a28b4088eeab6dfb1f90844712b15e214` |
| `.planning/reviews/pr-78-r1/FINDINGS.md` | `fadca8bbc586915d50ad879856a40995fee2d72003dcb9547f6f7fcc98620cb7` |
| `.planning/reviews/pr-78-r1/brief.json` | `81f9b559eae0bd446c2174efa886f7899eba3b226c496181ab1736d896d7ba93` |
| `.planning/reviews/pr-78-r1/diff.patch` | `281d1a2edc88443328d6a8fa19af0badaaf1ebaf21540b6cb0b292330efd64b3` |
| `.planning/reviews/pr-78-r1/review.md` | `2c5c8833cda9af5fb9a3c89ac477736770ac5ac3f079fcbdc2b4fd6528bc4eb9` |
| `.planning/reviews/pr-78-r1/run.json` | `90b46267b9e4a25d29984e506a9d02bbfb96e391481d7fe369f11a7aef8daf4e` |
| `.planning/reviews/pr-78-r2/BRIEF.md` | `59b2cfa655dcbdabcd599e2faae76f5047e23cfe6565ac957b7827aa24d6af53` |
| `.planning/reviews/pr-78-r2/FINDINGS.md` | `0f4764f56e5635c7f3d17a8720a0360b27f87165195bdb406f208f4383f395cb` |
| `.planning/reviews/pr-78-r2/brief.json` | `34fb870fab8a8215f67807df72f858817378443632a787475653d5112ef0f90c` |
| `.planning/reviews/pr-78-r2/diff.patch` | `8e39ba1ed2a8f16728d9b90711792cd0e090c61cc84db6a208beba11938a8675` |
| `.planning/reviews/pr-78-r2/review.md` | `a8bd0e97d6566c9fdbad1479b1067aea7db30934cf0875a9a454879252fd88ee` |
| `.planning/reviews/pr-78-r2/run.json` | `1da10a09e2285d1e00b6023b1677ec69d33b4b94c48791bd6df1c1c15b0909f4` |
| `.planning/reviews/pr-78-r3/BRIEF.md` | `c537eeef94e1d281504d8e784258701b0b5b4b8ba01356c8192f7e6f0d30ec7f` |
| `.planning/reviews/pr-78-r3/FINDINGS.md` | `7b596dda36f5bd877861a98deef51ffb5a059db90c90527275d970410c866fba` |
| `.planning/reviews/pr-78-r3/brief.json` | `e9936c1f2c5ba0bacb1a2930e452d2723dd69d6236ba5b1f044f520c5e6a5c7d` |
| `.planning/reviews/pr-78-r3/diff.patch` | `fcaafa344a2e4ee0aac48dff0d92b0c95b786ca540bf73b92a2d7593e8a6e27b` |
| `.planning/reviews/pr-78-r3/review.md` | `4e0b2395aab6a9cf0138e00e2632e462cf73f0075caedd8b821913db04e2ae04` |
| `.planning/reviews/pr-78-r3/run.json` | `d91f658da921cbb67595039770eeb2ffc0ed5d3ba5a00dcbddaabd7ac0d4b87e` |
| `.planning/reviews/pr-78-r4/BRIEF.md` | `95699b071eb5eac4b4ff14af6b77d70d8d754f24de2a78ecca4499c5d6f6a3f8` |
| `.planning/reviews/pr-78-r4/FINDINGS.md` | `0993f08455e8034f0b48a642572745ba9ab1bf70d6cdc3c27aaf72133738b0bb` |
| `.planning/reviews/pr-78-r4/brief.json` | `e94ab053969e42d2214140839a7de5febf61141c5789afd3616579b4edd1bf4c` |
| `.planning/reviews/pr-78-r4/diff.patch` | `09e53455949df3fdf108ba8518014526ce6a00ac1661b3fb79776dca6823be3c` |
| `.planning/reviews/pr-78-r4/review.md` | `f1bdd05dedc88ca5fa6af11f148448b7406bdf7441d8f8ab52815abc4523788b` |
| `.planning/reviews/pr-78-r4/run.json` | `b588904f25e4766a20274ce17ae6165ccafc94c39647ec7e7e5d855a3a232b3a` |
| `.planning/reviews/pr-78-r6/BRIEF.md` | `d580b60f1e40620590b9e9375803a06bb82ff6d198d7332fae2c5cdd9e9273fa` |
| `.planning/reviews/pr-78-r6/FINDINGS.md` | `e9b8338178984335c944376108027168b59bb3765d6de37f958d335a6da8256a` |
| `.planning/reviews/pr-78-r6/brief.json` | `7bd9341313455ca401dce976ee05fc906ad58ce6e33c6bee54d7bdc14b3f300d` |
| `.planning/reviews/pr-78-r6/diff.patch` | `0171ff501ef95b9c465715b781902392d7af1afa925d6a15c544f932c71a4aec` |
| `.planning/reviews/pr-78-r6/review.md` | `29aa2081d413d6e9b0c847ba5d9df6ab1f3fd4332f47bd24f362160e755db775` |
| `.planning/reviews/pr-78-r6/run.json` | `d0e4228ab54c8888e2af03da42a1621cbf58aed587ffdb181ad1122d13e17e5c` |
| `.planning/reviews/pr-82-r1/BRIEF.md` | `c7077ad6f6be84c771446e41ded518abd91018c23cfdbcccf0a19f01142bd332` |
| `.planning/reviews/pr-82-r1/FINDINGS.md` | `f8a8ed7716153ca2713ddc1a012e4050e5ce99deb3ea15d20f223c10c7f1d877` |
| `.planning/reviews/pr-82-r1/brief.json` | `b003210a16591c1f89571c7811cc806e615af1f8fea0b86cc25d3414079ba90a` |
| `.planning/reviews/pr-82-r1/diff.patch` | `031bc44c90caec84da9c5ef0874bdb579ac8ff56d366229da1cec74f1a708b13` |
| `.planning/reviews/pr-82-r1/review.md` | `184244050aba3b43207eb19b20e55d6611d1ebb7fb59a2ada1a8e03f27a49b43` |
| `.planning/reviews/pr-82-r1/run.json` | `dcf287b1bcf6416982aeb40616b451e29b26975724907b493e134e3b9a1e60f0` |
| `.planning/reviews/pr-82-r1/verification.md` | `cb11ca0338f6092f35be8379424311ddc4fa856d87fd10c63cc0a529ed2514d5` |
| `.planning/reviews/pr-82-r2/BRIEF.md` | `c5104c881bda9a49b6e454bd5465b85d61e188f94b8979815af2d11aa987c588` |
| `.planning/reviews/pr-82-r2/FINDINGS.md` | `c73cf407111aa03de1acdb773796caea257922270a8b196fb580f47ed5809ce7` |
| `.planning/reviews/pr-82-r2/brief.json` | `da4dd8da6705e310d7987b820ec9b256a7b0f5e267aaf2859d643c25f601dd77` |
| `.planning/reviews/pr-82-r2/diff.patch` | `031bc44c90caec84da9c5ef0874bdb579ac8ff56d366229da1cec74f1a708b13` |
| `.planning/reviews/pr-82-r2/review.md` | `8eabea23eab164fb6bdd30751debdd83ff77b5ee0f3562f2f1a3cbb190ab1fbb` |
| `.planning/reviews/pr-82-r2/run.json` | `6943f45a687730737269b4e01da54b61f5d770d18b25989f451ed1528e4d9897` |
| `.planning/reviews/pr-82-r3/BRIEF.md` | `f2657baaaa6f59333d089794f3b7972a89d257448030da061b97698bd3d1b173` |
| `.planning/reviews/pr-82-r3/FINDINGS.md` | `f034302a849f69af4949c5b1b8b2e9fb2efb79a18f63bcbdf37cc7b9d7646f44` |
| `.planning/reviews/pr-82-r3/brief.json` | `3a66f186b1b2fe7f84d0c267ba67ba75eaba75c07b5740b34c233e7ee92a21a9` |
| `.planning/reviews/pr-82-r3/diff.patch` | `819db10b610ad2dbf2041a2177f1c67ade2d2ed62ac2c02e0ca44991545c2b59` |
| `.planning/reviews/pr-82-r3/review.md` | `50896c778b63ce97b9fe3bb70a2d992ae06b05930dd9335c55f7f2802e3d6b4f` |
| `.planning/reviews/pr-82-r3/run.json` | `dba8c075053fbbfd6d7c7576a3d55f5aaa9522e3f53e01a4d6d517c8815e69d0` |
| `.planning/reviews/pr-82-r4/BRIEF.md` | `6cffd5bda4fb9311e6b9f718b5ebd49f18ee9445f37c8c0d96f3e6e09f8cfbe7` |
| `.planning/reviews/pr-82-r4/FINDINGS.md` | `aafea9dc5e5ef2e943cac028341d4958f0c73140218cad29ceba24ed10410cbb` |
| `.planning/reviews/pr-82-r4/brief.json` | `6e48994cbb0bd970f2b5cc5fa68e2fd036b3dca837e71c5335b7c41e1499acb6` |
| `.planning/reviews/pr-82-r4/diff.patch` | `f094a5c44ca7a8d60be2230a6074eb3b4eba2a6e6e8d3186126627df25f1fff4` |
| `.planning/reviews/pr-82-r4/review.md` | `9eb6441e4e147ef9819ad8bc78f109bf056c3a979f37c7ba4d6b89e30a0e57b2` |
| `.planning/reviews/pr-82-r4/run.json` | `487c368f7779ac690bab69b23dc7833083ee4e52401c96301827e9ef98b75050` |
| `.planning/reviews/pr-85-r1/BRIEF.md` | `17bd17a4f2d10c1ad5e3a14cf71e481f3a101f9742d821a07373327ae33fa3a4` |
| `.planning/reviews/pr-85-r1/FINDINGS.md` | `9256e7011fe2042674408df5a44d3d8262af2334e235340fedb8fac272f6416c` |
| `.planning/reviews/pr-85-r1/brief.json` | `b9101d11914576cc2744677467521199a41bc982846a74e0c25309eb7ae9a5ef` |
| `.planning/reviews/pr-85-r1/diff.patch` | `2c66e16a9b96466215249673bd8478f2e56fd1dde10e88cf20fbbd4fe9daea50` |
| `.planning/reviews/pr-85-r1/review.md` | `9a87bd48e6e7971a4b321090893b937b5987a0d1436c636af628d29046ba0fe7` |
| `.planning/reviews/pr-85-r1/run.json` | `ac9e964314def890dae13c63180b67123103ea919cf7ef837ff51e25795a1530` |
| `.planning/reviews/pr-85-r2/BRIEF.md` | `6aa6e6e1605f43954e58c9d7c12c85590bdea2fe280c26151b36120fb2f90f3d` |
| `.planning/reviews/pr-85-r2/FINDINGS.md` | `f7e95912d8c84120dcf0e152212003761a607867fb3cc23c4d381bc170601153` |
| `.planning/reviews/pr-85-r2/brief.json` | `ee4cbcfed2fdeaf460702b56db7db7e64c1c09ed2c00a6ea31ff25350ba16fd0` |
| `.planning/reviews/pr-85-r2/diff.patch` | `38334337853cb19f67c6779b03e27e777e46c19e31e51c489f8b68ff1d4b154f` |
| `.planning/reviews/pr-85-r2/posted.json` | `eb15219a6e9314b68b2a4bc3721966d6d779cb64177bb7523d756555d8c3d74f` |
| `.planning/reviews/pr-85-r2/review.md` | `40c75d7affdb0537d70578f944cb05fbf00cb1ed44b92b86b656f9a6dd3ff280` |
| `.planning/reviews/pr-85-r2/run.json` | `c95ccf57343c4bbc5a3524c470ab57af5f2de157f3d2d332b31dc271d4a8b7bb` |
| `CONTRIBUTING.md` | `c5c064994bdc58e0ed91ca7f71c95a0ce17c51f6084710903208557fafc04515` |
| `devtools/PLUGIN_VERSION` | `85f9e05c931b6015a876210d7c0e6b9eb3250192eaf5562b3a4a59f719f1a0c0` |
| `devtools/auto_close.py` | `85ddaa75125a923ba3e022a3d08312d30f4c1b48297c0f5b4a42d87d801e58d1` |
| `devtools/ci_local.sh` | `c29855a2db024042ba7b3aed9152ef42ef5f69aedab66053ab0b7b3c6b849399` |
| `devtools/plugin_inventory.json` | `a2d64a2521169c4e7fadad299a82f293a07201991fa383beaee9f1047bd84a1e` |
| `devtools/plugin_parity.py` | `1bacb803302040084d87c36b7567257b2307083b01a1a53a255f0a653fb5e3b6` |
| `devtools/release_plugins.py` | `cbc9f09efa9fc06a116667bc3d16b80af2b8fdcdcf34d3c44388fdf7fa0c4a5c` |
| `docs/adopt.html` | `a1bdcf412e7db0f0bcae59b89f111b4f77c540f036138bdf213e1d57dd998bd1` |
| `docs/milestone.html` | `2a4b761abce92df9171399ac0eb0d2451faf3b47c7be7da485b07e5378ebe2c0` |
| `docs/phase.html` | `627bd7b6448b0be4d321a486f186a551530c2ecd2d788cd699e860a3dec33cc1` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `6d20cce6405e2d5fb8cd1f20b195d0cef304a8d10ca3a015bc867490fcfbbd07` |
| `plugins/dvtm/skills/coders/scripts/usage_accounting.py` | `8aa920f5117007d17160a83c56fd33bab6717a56468d06cbfff8ce3d6a0d9a7c` |
| `plugins/dvtm/skills/commit-checks/references/phase_tool.sha256` | `6a582286e5c981faf82ff3974fd2622fb1d81995be4eb4be28a12554cfa56493` |
| `plugins/dvtm/skills/commit-checks/scripts/reach_changes.py` | `5fb1ea1c6b7c336258eb0ce2142fb917c13e381793a645b347a4522ac973ce73` |
| `plugins/dvtm/skills/commit-checks/scripts/reach_evidence.orm.json` | `c08270f10a76903689b575f6912c23c28e13ec9ba8f66b549484e19f1077e5d4` |
| `plugins/dvtm/skills/commit-checks/scripts/reach_evidence.py` | `12caf5810790f096a48f2991d310cf72c391a9aacc641a4fb21d43db7efad74e` |
| `plugins/dvtm/skills/commit-checks/scripts/reach_gate.py` | `e72a3b11663042659947d15d749f99e0a780ac58c61db1f519159087259bf5e5` |
| `plugins/dvtm/skills/components/references/phase-prerequisite-rules.json` | `fd5259d8035fa3d737618cc934ab16aa70a672cf64f9b482ab5cfde820a4cf88` |
| `plugins/dvtm/skills/components/scripts/components_index.py` | `7d82365f2e673db0b4da4b0a4d5b2907ed8d3580612d090647200967fea5196b` |
| `plugins/dvtm/skills/components/scripts/rules_check.py` | `ed493edc0b9480a9869283c1820daa49898d3d1e82c4d0f65fe401e47457c84a` |
| `plugins/dvtm/skills/process-milestone-phase/SKILL.md` | `69560f30b05c67a6672128857e2d8a306845dd9e1e14562ce79899bf50f5192c` |
| `plugins/dvtm/skills/process-milestone-phase/references/review-tool.md` | `f2e47b9ca0dc2f397316b5166a3fb50c3f009a608c4f556e40332d0c8510abc1` |
| `plugins/dvtm/skills/process-milestone-phase/references/verification-selection.md` | `96093daa5c1c3055e19f74f89435799743d6486c63d51bf21d5df62618e8676e` |
| `plugins/dvtm/skills/process-milestone-phase/scripts/review_tool.py` | `f09aeab02cb0117624a997a9dfc1a054a2f5f830849e7d1d2a9d2758af84cc06` |
| `plugins/dvtm/skills/process-milestone/SKILL.md` | `00288e63eb552c7be6be0ce00d5b37fb8fa1d571d46e354e47363506e4055810` |
| `plugins/dvtm/skills/process-phase/references/plan.md` | `4c448385a605f101b9985500d29b548359bd9659dbaf37a74e7efe636af173f6` |
| `plugins/dvtm/skills/process-phase/references/review-tool.md` | `f2e47b9ca0dc2f397316b5166a3fb50c3f009a608c4f556e40332d0c8510abc1` |
| `plugins/dvtm/skills/process-phase/references/verification-selection.md` | `96093daa5c1c3055e19f74f89435799743d6486c63d51bf21d5df62618e8676e` |
| `plugins/dvtm/skills/process-phase/scripts/milestone_state.py` | `0aac9280db5d661e37237f8466975d21dec9e29101f92b6179ea56a46db331b9` |
| `plugins/dvtm/skills/process-phase/scripts/objective_witness.py` | `c708de0b2aadacd9f3037029f602526c657caaf4c1e614e79aa50aa47df8b415` |
| `plugins/dvtm/skills/process-phase/scripts/phase_tool.py` | `7877f0e01bffddd08c4922b6993dfa8c2198cfab2816e824081e69ee1aef644a` |
| `plugins/dvtm/skills/process-phase/scripts/phase_verification.py` | `e3f4b4db1c3917932f8e9393709b4994beec176932d1a434c54280352e157567` |
| `plugins/dvtm/skills/process-phase/scripts/review_tool.py` | `f09aeab02cb0117624a997a9dfc1a054a2f5f830849e7d1d2a9d2758af84cc06` |
| `plugins/dvtm/skills/process-phase/templates/PLAN.md` | `7b24b0fd961b229a3ddee332e37e42a9ec3795d9f14fba65fbfec18601d1a1ae` |
| `plugins/dvtm/skills/process-roadmap-phase/SKILL.md` | `a4325f4889115845c47b39570d10baca931e4920f3c3cfde6467321ae8313f3f` |
| `plugins/dvtm/skills/process-roadmap-phase/references/plan.md` | `4c448385a605f101b9985500d29b548359bd9659dbaf37a74e7efe636af173f6` |
| `plugins/dvtm/skills/process-roadmap-phase/scripts/milestone_state.py` | `0aac9280db5d661e37237f8466975d21dec9e29101f92b6179ea56a46db331b9` |
| `plugins/dvtm/skills/process-roadmap-phase/scripts/objective_witness.py` | `c708de0b2aadacd9f3037029f602526c657caaf4c1e614e79aa50aa47df8b415` |
| `plugins/dvtm/skills/process-roadmap-phase/scripts/phase_tool.py` | `7877f0e01bffddd08c4922b6993dfa8c2198cfab2816e824081e69ee1aef644a` |
| `plugins/dvtm/skills/process-roadmap-phase/scripts/phase_verification.py` | `e3f4b4db1c3917932f8e9393709b4994beec176932d1a434c54280352e157567` |
| `plugins/dvtm/skills/process-roadmap-phase/templates/PLAN.md` | `7b24b0fd961b229a3ddee332e37e42a9ec3795d9f14fba65fbfec18601d1a1ae` |
| `plugins/dvtm/skills/start-milestone/SKILL.md` | `6f9cc32ee2054d6bfdda918c847884496537411931b15c27a0fbe198f715ffdd` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `e13fea7fa094b15134815ac44a54486b4ecb1815c4611cc120b5cfa2a0076bc9` |
| `plugins/dvtp/skills/coders/scripts/usage_accounting.py` | `8aa920f5117007d17160a83c56fd33bab6717a56468d06cbfff8ce3d6a0d9a7c` |
| `plugins/dvtp/skills/commit-checks/references/phase_tool.sha256` | `6a582286e5c981faf82ff3974fd2622fb1d81995be4eb4be28a12554cfa56493` |
| `plugins/dvtp/skills/commit-checks/scripts/reach_changes.py` | `5fb1ea1c6b7c336258eb0ce2142fb917c13e381793a645b347a4522ac973ce73` |
| `plugins/dvtp/skills/commit-checks/scripts/reach_evidence.orm.json` | `c08270f10a76903689b575f6912c23c28e13ec9ba8f66b549484e19f1077e5d4` |
| `plugins/dvtp/skills/commit-checks/scripts/reach_evidence.py` | `12caf5810790f096a48f2991d310cf72c391a9aacc641a4fb21d43db7efad74e` |
| `plugins/dvtp/skills/commit-checks/scripts/reach_gate.py` | `e72a3b11663042659947d15d749f99e0a780ac58c61db1f519159087259bf5e5` |
| `plugins/dvtp/skills/components/references/phase-prerequisite-rules.json` | `fd5259d8035fa3d737618cc934ab16aa70a672cf64f9b482ab5cfde820a4cf88` |
| `plugins/dvtp/skills/components/scripts/components_index.py` | `7d82365f2e673db0b4da4b0a4d5b2907ed8d3580612d090647200967fea5196b` |
| `plugins/dvtp/skills/components/scripts/rules_check.py` | `ed493edc0b9480a9869283c1820daa49898d3d1e82c4d0f65fe401e47457c84a` |
| `plugins/dvtp/skills/process-milestone-phase/SKILL.md` | `1bad9741d3a89e36d1d042b49155024180c8ff02901daa1a3110b1b45a6fbd29` |
| `plugins/dvtp/skills/process-milestone-phase/references/review-tool.md` | `f2e47b9ca0dc2f397316b5166a3fb50c3f009a608c4f556e40332d0c8510abc1` |
| `plugins/dvtp/skills/process-milestone-phase/references/verification-selection.md` | `96093daa5c1c3055e19f74f89435799743d6486c63d51bf21d5df62618e8676e` |
| `plugins/dvtp/skills/process-milestone-phase/scripts/review_tool.py` | `f09aeab02cb0117624a997a9dfc1a054a2f5f830849e7d1d2a9d2758af84cc06` |
| `plugins/dvtp/skills/process-milestone/SKILL.md` | `30a7bd450df5d008a3b7a2ab80bcd318f54b3621f81ce13dd250a7499cd140e9` |
| `plugins/dvtp/skills/process-phase/references/plan.md` | `03405319b3e118d922d2487a56b17be3cfa24b74c00bca93e3e1ec4c25acec2a` |
| `plugins/dvtp/skills/process-phase/references/review-tool.md` | `f2e47b9ca0dc2f397316b5166a3fb50c3f009a608c4f556e40332d0c8510abc1` |
| `plugins/dvtp/skills/process-phase/references/verification-selection.md` | `96093daa5c1c3055e19f74f89435799743d6486c63d51bf21d5df62618e8676e` |
| `plugins/dvtp/skills/process-phase/scripts/milestone_state.py` | `0aac9280db5d661e37237f8466975d21dec9e29101f92b6179ea56a46db331b9` |
| `plugins/dvtp/skills/process-phase/scripts/objective_witness.py` | `c708de0b2aadacd9f3037029f602526c657caaf4c1e614e79aa50aa47df8b415` |
| `plugins/dvtp/skills/process-phase/scripts/phase_tool.py` | `7877f0e01bffddd08c4922b6993dfa8c2198cfab2816e824081e69ee1aef644a` |
| `plugins/dvtp/skills/process-phase/scripts/phase_verification.py` | `e3f4b4db1c3917932f8e9393709b4994beec176932d1a434c54280352e157567` |
| `plugins/dvtp/skills/process-phase/scripts/review_tool.py` | `f09aeab02cb0117624a997a9dfc1a054a2f5f830849e7d1d2a9d2758af84cc06` |
| `plugins/dvtp/skills/process-phase/templates/PLAN.md` | `7b24b0fd961b229a3ddee332e37e42a9ec3795d9f14fba65fbfec18601d1a1ae` |
| `plugins/dvtp/skills/process-roadmap-phase/SKILL.md` | `5015163fc2fe2909424247269fdb3e04f474727017cc1d4aab2db0a227fd1c1e` |
| `plugins/dvtp/skills/process-roadmap-phase/references/plan.md` | `03405319b3e118d922d2487a56b17be3cfa24b74c00bca93e3e1ec4c25acec2a` |
| `plugins/dvtp/skills/process-roadmap-phase/scripts/milestone_state.py` | `0aac9280db5d661e37237f8466975d21dec9e29101f92b6179ea56a46db331b9` |
| `plugins/dvtp/skills/process-roadmap-phase/scripts/objective_witness.py` | `c708de0b2aadacd9f3037029f602526c657caaf4c1e614e79aa50aa47df8b415` |
| `plugins/dvtp/skills/process-roadmap-phase/scripts/phase_tool.py` | `7877f0e01bffddd08c4922b6993dfa8c2198cfab2816e824081e69ee1aef644a` |
| `plugins/dvtp/skills/process-roadmap-phase/scripts/phase_verification.py` | `e3f4b4db1c3917932f8e9393709b4994beec176932d1a434c54280352e157567` |
| `plugins/dvtp/skills/process-roadmap-phase/templates/PLAN.md` | `7b24b0fd961b229a3ddee332e37e42a9ec3795d9f14fba65fbfec18601d1a1ae` |
| `plugins/dvtp/skills/start-milestone/SKILL.md` | `4aa0156e27b3b58fbb9119aacc1ef9f6a05e6eaea813b0fc3e38fdf094be1072` |
| `skills/coders/references/gnd-decisions.json` | `9689b26b9f7c8a4478d38f3a05f44dc17bf361299c675910405ae9da4d5793c9` |
| `skills/coders/scripts/usage_accounting.py` | `8aa920f5117007d17160a83c56fd33bab6717a56468d06cbfff8ce3d6a0d9a7c` |
| `skills/commit-checks/scripts/reach_changes.py` | `5fb1ea1c6b7c336258eb0ce2142fb917c13e381793a645b347a4522ac973ce73` |
| `skills/commit-checks/scripts/reach_evidence.orm.json` | `c08270f10a76903689b575f6912c23c28e13ec9ba8f66b549484e19f1077e5d4` |
| `skills/commit-checks/scripts/reach_evidence.py` | `12caf5810790f096a48f2991d310cf72c391a9aacc641a4fb21d43db7efad74e` |
| `skills/commit-checks/scripts/reach_gate.py` | `e72a3b11663042659947d15d749f99e0a780ac58c61db1f519159087259bf5e5` |
| `skills/components/references/phase-prerequisite-rules.json` | `fd5259d8035fa3d737618cc934ab16aa70a672cf64f9b482ab5cfde820a4cf88` |
| `skills/components/scripts/components_index.py` | `7d82365f2e673db0b4da4b0a4d5b2907ed8d3580612d090647200967fea5196b` |
| `skills/components/scripts/rules_check.py` | `ed493edc0b9480a9869283c1820daa49898d3d1e82c4d0f65fe401e47457c84a` |
| `skills/milestone/process-milestone/SKILL.md` | `235f47179568741b8e53b221e2ee3d9650d2bc8364fdf91aecc5957ea93442a6` |
| `skills/milestone/process-phase/SKILL.md` | `073f0fbf7721fa67ddb60216e29069847de69be15873d556b9cf6506e63ade93` |
| `skills/milestone/process-phase/references/review-tool.md` | `7f71aebd6fd39486d430798ff8481c66e792b39d68787890f0450ec801a89651` |
| `skills/milestone/process-phase/references/verification-selection.md` | `70883c969baf99e9c4bb62bbc48c197f7e218dd3fe28c3be0d235797af201ddd` |
| `skills/milestone/process-phase/scripts/review_tool.py` | `f09aeab02cb0117624a997a9dfc1a054a2f5f830849e7d1d2a9d2758af84cc06` |
| `skills/milestone/start-milestone/SKILL.md` | `a680fee5784f559f07b09024b115a47d69e4f8a0cfcbf5ad21c086aaa6decf07` |
| `skills/phase/process-phase/SKILL.md` | `992aec1539280ba4f439ae35bff6ccdfabd5c49486de6b725bedf8f8710fe74f` |
| `skills/phase/process-phase/references/plan.md` | `7797cc101dfa59a544697225f4ae76bd5f65c8abc03baec94250530eb5868d49` |
| `skills/phase/process-phase/scripts/milestone_state.py` | `0aac9280db5d661e37237f8466975d21dec9e29101f92b6179ea56a46db331b9` |
| `skills/phase/process-phase/scripts/objective_witness.py` | `c708de0b2aadacd9f3037029f602526c657caaf4c1e614e79aa50aa47df8b415` |
| `skills/phase/process-phase/scripts/phase_tool.py` | `7877f0e01bffddd08c4922b6993dfa8c2198cfab2816e824081e69ee1aef644a` |
| `skills/phase/process-phase/scripts/phase_verification.py` | `e3f4b4db1c3917932f8e9393709b4994beec176932d1a434c54280352e157567` |
| `skills/phase/process-phase/scripts/review_tool.py` | `f09aeab02cb0117624a997a9dfc1a054a2f5f830849e7d1d2a9d2758af84cc06` |
| `skills/phase/process-phase/templates/PLAN.md` | `c75c6369026c2afe81187cfa5c3ed5f64d1450a52b87fa9643987d15cf30c320` |
| `tests/fixtures/plugin-parity/cells.json` | `65a712ea71bb56ef556696fb872e0f2df67b4fefbb86024ba55f65b163873d70` |
| `tests/fixtures/plugin-parity/documents.json` | `a109cd7763e943b2dfe5d61ec6f2a3eb5eb5f2ab9622e1c26fb5882a4a4a4c17` |
| `tests/test_auto_close.py` | `faa5031a26a9dd1f51c25861eb70d36f5d999991c039bb730d318dee3456e4c9` |
| `tests/test_auto_close_runner.py` | `fb6612def6dacc554f3c57bc32139800432cfe9e2dcdb9ee20165cb5c34e68b1` |
| `tests/test_ci_local.py` | `48ded6b84c497c01e8ff4b9b0bdd84d9ba835beae43daa19db944f083470cbae` |
| `tests/test_governed_completion.py` | `250e9af20e041dbd1c72fd2a4324bd085fb24d5f3e3004a8aaae368be0f879a1` |
| `tests/test_milestone_permissions_journey.py` | `4816aeb87b9da55c8bff64574f33e4ac6498a4f3cffa296543ec5cb678516925` |
| `tests/test_objective_coverage.py` | `b9fbff178f19beacc06fa4ef16486ddae51fe56c7d5119f2a60d601528a7474f` |
| `tests/test_objective_repairs.py` | `9f0f1012684fe117a1b0976c884647852e957bc2227233808c226ef2564041a6` |
| `tests/test_objective_witness.py` | `8e9e4c182be3bd7c95d0e543b28fddb338aa2c26edcfbf05d98ca5575b1d1a1f` |
| `tests/test_own_index.py` | `2390bf369ca29a1efa2cc7b5735d268eec2d7e2a745cd3bea10f89ed72c4327a` |
| `tests/test_plugins.py` | `f96a41cb8a5ed0ca195df6f20635a0c412ee8a6e8b976b1206dabbe483d664f2` |
| `tests/test_python_safety_workflow.py` | `1cf86ea169a179a992e269469d0fa5b4b83641f194b82d64bd05ac82133a5867` |
| `tests/test_reach_changes.py` | `2171ef0fae16d6b7aca87437dc33260ab8d4823351a12aa71c863fd5104bdcbe` |
| `tests/test_reach_evidence.py` | `a47567e0b828e6bcb7050df310c21df09ab23ce35045555686a02d5bde5eda2c` |
| `tests/test_reach_gate.py` | `ce939e688fc996e2238afc90c70ab30d7d4897eefa934765a16a6c8b1243d222` |
| `tests/test_release_plugins.py` | `a6d7a2e7a20a272b91a037e7c27d80a6ad803b415305252014bb6b5e07c7140b` |
| `tests/test_review_tool.py` | `4edf03929cc51efcade2f4eea4fdbf89d8f6a594dd2ce178355da37406e01ea1` |
| `tests/test_toolchain.py` | `e053837b0bb4be4b7c662cafc1e684da5b2989ddf9896bfbb24af54c783f9148` |
| `tests/test_tools.py` | `fa73a06cda9399d91789475560bf61b65bb3cb5795bc30d1a2a25fe0e7c7fe4b` |
| `tests/test_usage_capture.py` | `2d43cc76d565acdcd0600041987ade720df1e28d72e37280a98ef54348396687` |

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
