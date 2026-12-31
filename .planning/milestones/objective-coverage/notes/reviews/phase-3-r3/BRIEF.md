# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Independent phase 3 diff and refactoring review for #323. Read the approved phase 3 spec, five cases, plan and amendment. Check phase-3-r2 repairs 44ed264 against the full original diff and affected callers. Focus on demonstrated blockers for the approved contract. The disposable offline adapter uses a real installed grant dispatch with the controlled response mapped to peer fixture metadata as required to avoid paid clients. Consider whether recovery distinguishes lost evidence from invalid attempts without progress. Read only. No tests, commands executing reviewed code or builds on this Mac. Never write temporary files. Use unique explicit IDs F1. F2. etc at the start of a line exactly once per current finding. No other lines or bullet items beginning with finding IDs, including references to past rounds. End with one VERDICT line.

## The change under review

The work from `3a1c0da0ab584ffc8234613f13400b7bd1c6825a` to the working tree at `7bfe9fb97b9b`. Its diff is `.planning/milestones/objective-coverage/notes/reviews/phase-3-r3/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/objective-coverage/notes/reviews/phase-3-r3/diff.patch` | `7fe65b87ed7e1a862f6eb93da8e39aa27c13a7832c6b4676747b46414743481e` |
| `.devtools/components/COMPONENTS.md` | `7a12418cfa21307d3fa2579ac8d3cff8d7c08b74327f519633e9f7227668b447` |
| `.devtools/components/decisions/b99554120716463ba1e3da8569803f4a.json` | `3e12f8e9bb6958aca9f76d5725380bf7216d24fb489e710c9e20b1f6b6ae6211` |
| `.devtools/components/modules/_root.md` | `0b7052a0313b175c67823549b116b09f864fde32b0aa79fcb505fb5de4afa3bc` |
| `.devtools/components/modules/skills.md` | `1bc5d97b01d72cc7e4602a04cc4fa2ca66da7499757e8165b400e51afd469ef0` |
| `.devtools/components/scope-rulings/ci-local.json` | `cd8b23700ffdbc11e870a79116bbad59cb49295259028b81f33cb52428c17410` |
| `.devtools/components/scope.json` | `e2b7ffdc9f0a230bd9aa0d6765dc02ca4911942e2e7f62f871626e4d379cf695` |
| `.devtools/components/verification.json` | `e23973bbc67c52783ba4a96a7b3311f8eb5cdade2db03faf96eb2970c982fd50` |
| `.devtools/reach-evidence.json` | `7626e556d38d5d59fa8e5a117c6abad93b2b55c75d33811993a5c5ed7ff24829` |
| `.github/workflows/gates.yml` | `1858b226687163940f6621fff89eb06982ac9f8cca0a9331c60d3324cead1e54` |
| `.planning/milestones/objective-coverage/notes/phase-3-REACH-START.json` | `cbcf25440498e5e3d23f67c06192c4af9d0088592fae400a1544697181ac2410` |
| `.planning/milestones/objective-coverage/notes/phase-3-approval.json` | `d56531bd3b117070415de78198dccb671f93df8a0e5d2e58419d3688f34dffa6` |
| `.planning/milestones/objective-coverage/notes/phase-3-progress.json` | `c7ed3593f278e63897e67412f567da7e4b1e530679f493c76fd895863a37cb00` |
| `.planning/milestones/objective-coverage/notes/phase-3-ruling.md` | `a79fd52fecd44a83b9478ea6a9ca1d3c6e729b6f42a0264202411d33d989ca1a` |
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
| `devtools/PLUGIN_VERSION` | `092bd4c954bd9486477420210a98cd52b38a0689528f3debfcfe6a62f685a923` |
| `devtools/auto_close.py` | `85ddaa75125a923ba3e022a3d08312d30f4c1b48297c0f5b4a42d87d801e58d1` |
| `devtools/ci_local.sh` | `baabc051d63a665a295f45a709695cb2f558c54279c8f782c5cc9637e5e1f976` |
| `devtools/plugin_parity.py` | `92d9e685f939620be080e0a72bdc4ef9172f32102f87736f3bb0e1462a326c64` |
| `devtools/release_plugins.py` | `c5ee6623c735fa3117a12d64c87d5242fefb71a34c8c9d87e355d836f03c30da` |
| `docs/adopt.html` | `8139eb983cbfacc8736b1f6a258302fc6c551f782c4539824152172631695bf1` |
| `docs/milestone.html` | `a9f9f4661759a9fec770169be00121e82672945987dbf6e7f00442ea9288492b` |
| `docs/phase.html` | `bd5dea352d99c87e18b1ac97a77fd718ceec7a5a57f07ff3ac2bc050be3ae101` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `dab5598270b39c40fb0428b3d2cc0cb062467cc0342d211b07328b57b3b9c54c` |
| `plugins/dvtm/skills/coders/scripts/usage_accounting.py` | `8aa920f5117007d17160a83c56fd33bab6717a56468d06cbfff8ce3d6a0d9a7c` |
| `plugins/dvtm/skills/commit-checks/references/phase_tool.sha256` | `7f73a5994dcfc6f74fbdeeb1be0200abfee16958c053c65f856b0e9ecbe5ba7a` |
| `plugins/dvtm/skills/commit-checks/scripts/reach_changes.py` | `089bffe91c2e418a38d618508c0a1c668ee9af1a460b4c16eb9154dec1ea4cc5` |
| `plugins/dvtm/skills/commit-checks/scripts/reach_gate.py` | `2bab589e8ca38d53049ab8872564fa8ce33f049f1db2d4a4ceefc25678604536` |
| `plugins/dvtm/skills/components/references/phase-prerequisite-rules.json` | `fd5259d8035fa3d737618cc934ab16aa70a672cf64f9b482ab5cfde820a4cf88` |
| `plugins/dvtm/skills/components/scripts/rules_check.py` | `ed493edc0b9480a9869283c1820daa49898d3d1e82c4d0f65fe401e47457c84a` |
| `plugins/dvtm/skills/process-milestone-phase/SKILL.md` | `b7f0605b36cc40224afd45f61887149569eac265d125f8ebec5de1e454b96028` |
| `plugins/dvtm/skills/process-milestone-phase/references/review-tool.md` | `f2e47b9ca0dc2f397316b5166a3fb50c3f009a608c4f556e40332d0c8510abc1` |
| `plugins/dvtm/skills/process-milestone-phase/references/verification-selection.md` | `96093daa5c1c3055e19f74f89435799743d6486c63d51bf21d5df62618e8676e` |
| `plugins/dvtm/skills/process-milestone-phase/scripts/review_tool.py` | `ecbc685e04de271a43c3b966fdadf617a5d38daeb626f0c587a3ee08eb98df3e` |
| `plugins/dvtm/skills/process-milestone/SKILL.md` | `db6f1839b2062b6a42ebad32e3cbe350cd8df4f0fa7b860a427580a006948a5c` |
| `plugins/dvtm/skills/process-phase/references/review-tool.md` | `f2e47b9ca0dc2f397316b5166a3fb50c3f009a608c4f556e40332d0c8510abc1` |
| `plugins/dvtm/skills/process-phase/references/verification-selection.md` | `96093daa5c1c3055e19f74f89435799743d6486c63d51bf21d5df62618e8676e` |
| `plugins/dvtm/skills/process-phase/scripts/milestone_state.py` | `1068812c52b0ee37482fe7d8c40b61a6343a8173fcd13d5c3e8709761ed99319` |
| `plugins/dvtm/skills/process-phase/scripts/phase_tool.py` | `c91fa8b63beb70a9a003ca1b988c7a574d08e9aae64ece1c9f36afbf8deb9c13` |
| `plugins/dvtm/skills/process-phase/scripts/phase_verification.py` | `e3f4b4db1c3917932f8e9393709b4994beec176932d1a434c54280352e157567` |
| `plugins/dvtm/skills/process-phase/scripts/review_tool.py` | `ecbc685e04de271a43c3b966fdadf617a5d38daeb626f0c587a3ee08eb98df3e` |
| `plugins/dvtm/skills/process-roadmap-phase/SKILL.md` | `22ebd25a6099cfee93185dfdf613286c42d50bfc1e1899af840990c45d3d60bf` |
| `plugins/dvtm/skills/process-roadmap-phase/scripts/milestone_state.py` | `1068812c52b0ee37482fe7d8c40b61a6343a8173fcd13d5c3e8709761ed99319` |
| `plugins/dvtm/skills/process-roadmap-phase/scripts/phase_tool.py` | `c91fa8b63beb70a9a003ca1b988c7a574d08e9aae64ece1c9f36afbf8deb9c13` |
| `plugins/dvtm/skills/process-roadmap-phase/scripts/phase_verification.py` | `e3f4b4db1c3917932f8e9393709b4994beec176932d1a434c54280352e157567` |
| `plugins/dvtm/skills/start-milestone/SKILL.md` | `244f53959dc06a9165948ffcf45f1fa494295435398be68adb116fce11917068` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `e8d9a89e6b0129c25e5084f2ae5cc60e5c218e657029871b84f8cfa3f577b1ee` |
| `plugins/dvtp/skills/coders/scripts/usage_accounting.py` | `8aa920f5117007d17160a83c56fd33bab6717a56468d06cbfff8ce3d6a0d9a7c` |
| `plugins/dvtp/skills/commit-checks/references/phase_tool.sha256` | `7f73a5994dcfc6f74fbdeeb1be0200abfee16958c053c65f856b0e9ecbe5ba7a` |
| `plugins/dvtp/skills/commit-checks/scripts/reach_changes.py` | `089bffe91c2e418a38d618508c0a1c668ee9af1a460b4c16eb9154dec1ea4cc5` |
| `plugins/dvtp/skills/commit-checks/scripts/reach_gate.py` | `2bab589e8ca38d53049ab8872564fa8ce33f049f1db2d4a4ceefc25678604536` |
| `plugins/dvtp/skills/components/references/phase-prerequisite-rules.json` | `fd5259d8035fa3d737618cc934ab16aa70a672cf64f9b482ab5cfde820a4cf88` |
| `plugins/dvtp/skills/components/scripts/rules_check.py` | `ed493edc0b9480a9869283c1820daa49898d3d1e82c4d0f65fe401e47457c84a` |
| `plugins/dvtp/skills/process-milestone-phase/SKILL.md` | `048997baaf730de68b446695a9c315480ea402ce0ec163542c2c2d31625d54c5` |
| `plugins/dvtp/skills/process-milestone-phase/references/review-tool.md` | `f2e47b9ca0dc2f397316b5166a3fb50c3f009a608c4f556e40332d0c8510abc1` |
| `plugins/dvtp/skills/process-milestone-phase/references/verification-selection.md` | `96093daa5c1c3055e19f74f89435799743d6486c63d51bf21d5df62618e8676e` |
| `plugins/dvtp/skills/process-milestone-phase/scripts/review_tool.py` | `ecbc685e04de271a43c3b966fdadf617a5d38daeb626f0c587a3ee08eb98df3e` |
| `plugins/dvtp/skills/process-milestone/SKILL.md` | `6f43edbc280d31a8a0f485993d0eb7e4e6f02bf5785642a3249e39d3d32207e2` |
| `plugins/dvtp/skills/process-phase/references/review-tool.md` | `f2e47b9ca0dc2f397316b5166a3fb50c3f009a608c4f556e40332d0c8510abc1` |
| `plugins/dvtp/skills/process-phase/references/verification-selection.md` | `96093daa5c1c3055e19f74f89435799743d6486c63d51bf21d5df62618e8676e` |
| `plugins/dvtp/skills/process-phase/scripts/milestone_state.py` | `1068812c52b0ee37482fe7d8c40b61a6343a8173fcd13d5c3e8709761ed99319` |
| `plugins/dvtp/skills/process-phase/scripts/phase_tool.py` | `c91fa8b63beb70a9a003ca1b988c7a574d08e9aae64ece1c9f36afbf8deb9c13` |
| `plugins/dvtp/skills/process-phase/scripts/phase_verification.py` | `e3f4b4db1c3917932f8e9393709b4994beec176932d1a434c54280352e157567` |
| `plugins/dvtp/skills/process-phase/scripts/review_tool.py` | `ecbc685e04de271a43c3b966fdadf617a5d38daeb626f0c587a3ee08eb98df3e` |
| `plugins/dvtp/skills/process-roadmap-phase/SKILL.md` | `c813d5efa279535ce729f0d5fa92738be3afa054aa8f88cdcc1f7f39f29e870f` |
| `plugins/dvtp/skills/process-roadmap-phase/scripts/milestone_state.py` | `1068812c52b0ee37482fe7d8c40b61a6343a8173fcd13d5c3e8709761ed99319` |
| `plugins/dvtp/skills/process-roadmap-phase/scripts/phase_tool.py` | `c91fa8b63beb70a9a003ca1b988c7a574d08e9aae64ece1c9f36afbf8deb9c13` |
| `plugins/dvtp/skills/process-roadmap-phase/scripts/phase_verification.py` | `e3f4b4db1c3917932f8e9393709b4994beec176932d1a434c54280352e157567` |
| `plugins/dvtp/skills/start-milestone/SKILL.md` | `99fc6bcbfaa6f2482f37fad80a29790e70b2300ec50f6d6c2fe17e7980ab23f1` |
| `skills/coders/references/gnd-decisions.json` | `9689b26b9f7c8a4478d38f3a05f44dc17bf361299c675910405ae9da4d5793c9` |
| `skills/coders/scripts/usage_accounting.py` | `8aa920f5117007d17160a83c56fd33bab6717a56468d06cbfff8ce3d6a0d9a7c` |
| `skills/commit-checks/scripts/reach_changes.py` | `089bffe91c2e418a38d618508c0a1c668ee9af1a460b4c16eb9154dec1ea4cc5` |
| `skills/commit-checks/scripts/reach_gate.py` | `2bab589e8ca38d53049ab8872564fa8ce33f049f1db2d4a4ceefc25678604536` |
| `skills/components/references/phase-prerequisite-rules.json` | `fd5259d8035fa3d737618cc934ab16aa70a672cf64f9b482ab5cfde820a4cf88` |
| `skills/components/scripts/rules_check.py` | `ed493edc0b9480a9869283c1820daa49898d3d1e82c4d0f65fe401e47457c84a` |
| `skills/milestone/process-milestone/SKILL.md` | `259c88b2111c94fd12a549531069174bd3d1fa8e0492f082173c87a5ef1302d6` |
| `skills/milestone/process-phase/SKILL.md` | `1d56e5d758290a9b6abbfcc1f57bd8bd97b0de7d5665bb67792755ebcdf1bfff` |
| `skills/milestone/process-phase/references/review-tool.md` | `7f71aebd6fd39486d430798ff8481c66e792b39d68787890f0450ec801a89651` |
| `skills/milestone/process-phase/references/verification-selection.md` | `70883c969baf99e9c4bb62bbc48c197f7e218dd3fe28c3be0d235797af201ddd` |
| `skills/milestone/process-phase/scripts/review_tool.py` | `ecbc685e04de271a43c3b966fdadf617a5d38daeb626f0c587a3ee08eb98df3e` |
| `skills/milestone/start-milestone/SKILL.md` | `b426611482e1cf87d45e4e9c653806492d08dc419a7838448bb60764e07fd6a3` |
| `skills/phase/process-phase/SKILL.md` | `4b0ee5ec8be88a604419cdf2c0b9666f9f90b300f975ed73b5272fc1ef3ca001` |
| `skills/phase/process-phase/scripts/milestone_state.py` | `1068812c52b0ee37482fe7d8c40b61a6343a8173fcd13d5c3e8709761ed99319` |
| `skills/phase/process-phase/scripts/phase_tool.py` | `c91fa8b63beb70a9a003ca1b988c7a574d08e9aae64ece1c9f36afbf8deb9c13` |
| `skills/phase/process-phase/scripts/phase_verification.py` | `e3f4b4db1c3917932f8e9393709b4994beec176932d1a434c54280352e157567` |
| `skills/phase/process-phase/scripts/review_tool.py` | `ecbc685e04de271a43c3b966fdadf617a5d38daeb626f0c587a3ee08eb98df3e` |
| `tests/fixtures/plugin-parity/cells.json` | `8f51f10b1f0f67760e6d68270cd1f4b29c1f340db3b384c39a3fbd887d98e0b7` |
| `tests/fixtures/plugin-parity/documents.json` | `3a9c260d2b87318ba258a7586df7d551c84591a02debc90a6f1fe4997271ebb4` |
| `tests/test_auto_close.py` | `70aebd7a31e262339fbb9eae3ced48a730944d4ddd8f8d117afbacac410cc532` |
| `tests/test_auto_close_runner.py` | `fb6612def6dacc554f3c57bc32139800432cfe9e2dcdb9ee20165cb5c34e68b1` |
| `tests/test_ci_local.py` | `48ded6b84c497c01e8ff4b9b0bdd84d9ba835beae43daa19db944f083470cbae` |
| `tests/test_milestone_permissions_journey.py` | `4816aeb87b9da55c8bff64574f33e4ac6498a4f3cffa296543ec5cb678516925` |
| `tests/test_objective_coverage.py` | `59be4c8b1a0aa30a35a2d6bb8fc5c478a71cd0aeb20d3f6947357c662a375490` |
| `tests/test_plugins.py` | `1ed957ff03562e3ca7ec8cf1a77cf6e288a67a1c25c451a20344f1f648d80b3e` |
| `tests/test_reach_changes.py` | `2171ef0fae16d6b7aca87437dc33260ab8d4823351a12aa71c863fd5104bdcbe` |
| `tests/test_reach_gate.py` | `13cb74f2b720a6207a4783f2dd60a349dbdbdc858f9e33314aa23511f0edd1c6` |
| `tests/test_release_plugins.py` | `14eb8ebafc87a2a36f0e31560e0bb2a7b246ebb17a6fd6d38187ac8c9c0a1a83` |
| `tests/test_review_tool.py` | `90d775553d2c9b6213687b6805095447820a28b8f4e31a1ee02774a2ba649cb5` |
| `tests/test_tools.py` | `56144629d0e451689a47689a22987ae2e3d897faf72d7f43e125908625970c9e` |
| `.planning/milestones/objective-coverage/notes/phase-3-spec.md` | `96d44ee55c6a4e1dccde8c177cd9ccbd0a6b009b307008f1bf4a3bb160913020` |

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
