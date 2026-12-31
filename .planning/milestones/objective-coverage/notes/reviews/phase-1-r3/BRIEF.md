# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Read only. Do not execute any code under review, including extracted functions. The owner ruled on F5: require independent source comparison for delegated roadmap approvals and allow explicit owner confirmation for manual approvals. Review the complete corrected phase from the original base. The prior round 3 answer included ambiguous duplicate labels. The three archived rounds in phase-1-attempt-1 retain all answers and repairs including the prior approval at f2e457c6. Its two hardening findings on historical replay and malformed source retention carry into phase 3. This independent replacement review covers all current phase 1 work. Prioritize concrete remaining defects against the acceptance criteria. Do not run checks, tests or builds on this Mac. Review the phase-1 diff against the approved spec, cases and #323 plan. Can weakened or missing evidence gain approval in either workflow or either plugin? Check historical compatibility, GND consumer and parity catalog, and identify concrete refactoring needs. Scope phase 1 to intent and binding. Live evidence and scope changes belong to phases 2 and 3. Never write temporary files. Use unique explicit IDs F1. F2. etc at the start of a line exactly once per current finding. No other lines or bullet items beginning with finding IDs, including references to past rounds. End with one VERDICT line.

## The change under review

The work from `19e410db97ac75fe24cf676fa8a12e15c448d1ae` to the working tree at `3493198f17bf`. Its diff is `.planning/milestones/objective-coverage/notes/reviews/phase-1-r3/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/objective-coverage/notes/reviews/phase-1-r3/diff.patch` | `b1a052741ef52872dd184b0a19e79ca288bb3f30e49ef5bb0e6e2b62a63769b1` |
| `.claude/settings.json` | `c8540b1148f6dd35e18aa1720e53cf7ea434e678caaffa959d509764216a1246` |
| `.devtools/components/COMPONENTS.md` | `612d1064ccfc00b9441704d2e70f8e499f9995d9fac98c40a168762349c3e95a` |
| `.devtools/components/modules/_root.md` | `10ed40f7c3157c90833464225034630a8a1a2da93fd0838d5ba7bd6907e1709e` |
| `.devtools/components/modules/skills.md` | `352dc8312c5f74078b876221984c3676cd18bd41818f4110343e1363b31a40a9` |
| `.devtools/components/verification.json` | `d3586dcee463358c8ef06fa519694b351170453fd2ea7547231c1f6711fdc62d` |
| `.devtools/reach-evidence.json` | `4db589c6b711ba7f83bae123bb3c1cc2b78e54dee7df3e26fee17a5cdda8775f` |
| `.planning/milestones/objective-coverage/evidence/phase-1/verification.json` | `73d37dc32b141650ca5042dea42b5ac8130a9748c3e06b781d72efc00c90d8fa` |
| `.planning/milestones/objective-coverage/notes/phase-1-REACH-START.json` | `932c6798dc275d18adbca1b28d5608eef712024dad54675dbc9bb35d0ce01b15` |
| `.planning/milestones/objective-coverage/notes/phase-1-approval.json` | `7e5fe6fdcb0b8e6f7a52c87abe953b69a55357800aa9a1378a3d316b00da4626` |
| `.planning/milestones/objective-coverage/notes/phase-1-progress.json` | `f48c7b8dd9fdd0bd819647e52d21c86d920cc85e30b24920fd683bea4f55975b` |
| `.planning/milestones/objective-coverage/notes/phase-1-ruling.md` | `1ea5e858039067963389c21d23fb84ff8f7e60edaf3a6acfa79cbe8deb2f7d7f` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-1-attempt-1/README.md` | `fc8d826f52c6712be5822698fdd3e873d2e5a7e68831e2e63116e73429b0d423` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-1-attempt-1/phase-1-r3/BRIEF.md` | `ba5f5a11471f46378388f3fb13e1ac521b9fc255edafa06b906ec90e2d37b5c0` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-1-attempt-1/phase-1-r3/FINDINGS.md` | `5bfc54e3f5110b2708916538224a8dc6c349ab768e91dd3eb5f9e587a871fe72` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-1-attempt-1/phase-1-r3/brief.json` | `70864df1b1092b8cfc419d05e07d445743ef68afc5068e1c98f17fd0a0afc49f` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-1-attempt-1/phase-1-r3/diff.patch` | `7c1b09a21a3ab09928b7c51039c2eecd91dd217e922bc5e1be2110474b5a9a88` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-1-attempt-1/phase-1-r3/review.md` | `a855151d0c93cd6c68c34d832486d9621a2f256a7987a6ddea815682139948e8` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-1-attempt-1/phase-1-r3/run.json` | `19c9b5045704fb9a0f303eb1978b32b651dd0d5693fc515d89fb47e201ecd3f3` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-1-attempt-1/phase-1-r4/BRIEF.md` | `e5c64ab656eb894796a2ed57a510c48e1de3df9ec64fb94ef537fe4b3a66e0ee` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-1-attempt-1/phase-1-r4/FINDINGS.md` | `3e22258531f335394f5d279c88f4236a7c0634d009f0442e48a4fc7a11fd8c71` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-1-attempt-1/phase-1-r4/brief.json` | `78cda9e2655d0f417c35e7452423eff4dd30233401e3e0c9eacb955e1c3fa684` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-1-attempt-1/phase-1-r4/diff.patch` | `a9efbd7347586421fd205b4aea2e74aabcde6136a8ea9f1f3277a843aeefae10` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-1-attempt-1/phase-1-r4/review.md` | `916ebd92dfeaadaea55cb7927ea21b21530d633a7166573e50ae780f9bfd9db3` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-1-attempt-1/phase-1-r4/run.json` | `3ed633c8fa8215423e5ef9419f765826c6a9daed4c3cb8c2a725173d4c480b7d` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-1-attempt-1/phase-1-r5/BRIEF.md` | `8eb874b1f7acd832be49800648769b2617c0bd7c3f617efa0a86d6c4fc0bdf94` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-1-attempt-1/phase-1-r5/FINDINGS.md` | `5a2ad69ece7a60df629fb4c0fb881e292db4645ed51771a20b4b99cc42b546cc` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-1-attempt-1/phase-1-r5/brief.json` | `fc0f40b8d29461a8ecebdb77f7ff44aaf17bd368cc40895117ef0bf2387efab8` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-1-attempt-1/phase-1-r5/diff.patch` | `19aa256af4fb9be09a2f6276856d8da4e4d08285084ffcb05a1176bb37359988` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-1-attempt-1/phase-1-r5/review.md` | `a238b6cb72199eace2f624f5bdd2114be9c7c87ba89db839b26526a8cb72ffb1` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-1-attempt-1/phase-1-r5/run.json` | `28cc95e6a3b9996292b389861545cc84c1b239f8e1bc269017ef4dad9a73d174` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-1-r1/BRIEF.md` | `c78bed3548d69f217f849232e6ca5b2761c8476b7e6046634f2e13e243a398d8` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-1-r1/FINDINGS.md` | `98921afa2fb87128acc49c74a1665605a93c1d41e05871ea25bc0a9e3c88b9a6` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-1-r1/brief.json` | `adcfe47fb844536c4520bb12696f40fa75572fc0e98055fed182d969690d807a` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-1-r1/diff.patch` | `371815e75264d47917e2143e93076649d2350f84fa57e916238e2e835aa5ac86` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-1-r1/review.md` | `bd96e1be9ad7216b0bee5bdcf9def94246fcc67125595f69cef2d2e8290524dd` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-1-r1/run.json` | `d1b0e28838eda520756bcf94679a440390cd0ccfad51be9cdb1eac6790c90060` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-1-r2/BRIEF.md` | `274b768bcefdf509c6ba6e28b0bfd1de37134c0930bd627c55cf94c000c077e8` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-1-r2/FINDINGS.md` | `a0e10a9060c99d487302da556bf5dc06e931a9c75a97a77fa45bec31702521d5` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-1-r2/brief.json` | `2586cfb9d0595c3078f3579057fb986ad7336c3bc509179ce4b9782ef06a008d` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-1-r2/diff.patch` | `e6a832526e43e0a9119b5ff53fe01c62528da8b1dbec057270965dad45bfa9ef` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-1-r2/review.md` | `a15a71c2024078b2b40b953b1b3aa46f59b79abde0fd351a778962b0ccdce02d` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-1-r2/run.json` | `ba56af7d2c31f7a82ba36192136e83d2ef1d3e3a9d10d3def14a6282d4499302` |
| `devtools/PLUGIN_VERSION` | `52f0f7238f6b810629ffd4feb4abfd7c5bc147dbd1372191f8843b2016db5c39` |
| `devtools/plugin_parity.py` | `1c07dc6aab75f0b031092dade4db33f4466a86386534fc33a69759463ce99205` |
| `docs/milestone.html` | `8eea550e5d4a0323f799b4302bb4a962618027a62e5685c828e476972ca5a925` |
| `docs/phase.html` | `3c3392afd41af024f650e5e247c47d8b1dd9b8362cbac4faa6819b553dcd6dab` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `354d4422a4b7a5d8c54a0c341888d9a8a034e8c6b2389ed20b1e3f076eb56fba` |
| `plugins/dvtm/skills/coders/SKILL.md` | `0a348e63a5f9feaff019b1a6104499ab62df3eb4cc03670c464a1e75ae6c9116` |
| `plugins/dvtm/skills/coders/scripts/usage_accounting.py` | `8cf21d7b58be32fefe2d0a3feb445add6a8d5ca22ea21379c38f8e3f45324f14` |
| `plugins/dvtm/skills/coders/scripts/usage_capture.py` | `050fbf6a6a80b54290ce05242d72cbe884cefd46f9ac5651bc909571b58bbb38` |
| `plugins/dvtm/skills/commit-checks/references/phase_tool.sha256` | `21fa6a6c1148850f4dc3cf7272c4616205d2fd464c17a9c25d1a1b63e17cd86f` |
| `plugins/dvtm/skills/commit-checks/scripts/governed.py` | `97a9530b0de10f02db388c9dbb8a6ff751f46916a54f4ed34b6afcbbfb81668a` |
| `plugins/dvtm/skills/components/references/phase-prerequisite-rules.json` | `725c7aecbdc8f3723446e1bfbc142dc4d2f8bfc9d172f88552816689bb19a120` |
| `plugins/dvtm/skills/components/scripts/rules_check.py` | `ab054bc2d74d072afc39777999ab976417f08803e75a2b7fa4851c55ca72081e` |
| `plugins/dvtm/skills/process-milestone-phase/SKILL.md` | `1869a8dd928dd589b586abcc59a7facf135950941da1b70c7dcce3d3a33b3d6d` |
| `plugins/dvtm/skills/process-milestone-phase/references/review-convergence.md` | `3b2714e84c4313a6226bd0015d41992ad4b79443e62cdedcd17df1c3c322e488` |
| `plugins/dvtm/skills/process-milestone-phase/scripts/review_tool.py` | `ec1fe66e3d4b119554c37bbade41f38f92b3eebc934e50a903631080d31ae713` |
| `plugins/dvtm/skills/process-phase/references/plan.md` | `5b10074b4ee0cb787da40cdb6fafe1fa803e0839df18692096456d74b0bcae08` |
| `plugins/dvtm/skills/process-phase/references/review-convergence.md` | `3b2714e84c4313a6226bd0015d41992ad4b79443e62cdedcd17df1c3c322e488` |
| `plugins/dvtm/skills/process-phase/scripts/milestone_state.py` | `bab7745c72b89be4df158f85c4df1fd0abdbbc3828554f18401d364e732827ff` |
| `plugins/dvtm/skills/process-phase/scripts/phase_tool.py` | `b0c54481bf30aeb8a1c274004f2ee85f3c9ae1572eca1abf77d0d26129be6068` |
| `plugins/dvtm/skills/process-phase/scripts/review_tool.py` | `ec1fe66e3d4b119554c37bbade41f38f92b3eebc934e50a903631080d31ae713` |
| `plugins/dvtm/skills/process-phase/templates/CONTEXT.md` | `90fc1948063c39f0f840910bf313239fd999285109ec2e71c9b245b3e659f9b7` |
| `plugins/dvtm/skills/process-phase/templates/DISCUSSION-LOG.md` | `0f1c15bbb790bb295fa337d65e9f3dbf4c9d0b23d65476099cc40a9864e79d73` |
| `plugins/dvtm/skills/process-phase/templates/PLAN.md` | `73cd01097c30abac3ca85af71c56389708234e1a6665d2a784bd1f17da8c97fc` |
| `plugins/dvtm/skills/process-roadmap-phase/SKILL.md` | `9ca34fb95f2c34d31a93221b7958c11c59febeb9f3f2a28398a50e205912d42a` |
| `plugins/dvtm/skills/process-roadmap-phase/references/plan.md` | `5b10074b4ee0cb787da40cdb6fafe1fa803e0839df18692096456d74b0bcae08` |
| `plugins/dvtm/skills/process-roadmap-phase/scripts/milestone_state.py` | `bab7745c72b89be4df158f85c4df1fd0abdbbc3828554f18401d364e732827ff` |
| `plugins/dvtm/skills/process-roadmap-phase/scripts/phase_tool.py` | `b0c54481bf30aeb8a1c274004f2ee85f3c9ae1572eca1abf77d0d26129be6068` |
| `plugins/dvtm/skills/process-roadmap-phase/templates/CONTEXT.md` | `90fc1948063c39f0f840910bf313239fd999285109ec2e71c9b245b3e659f9b7` |
| `plugins/dvtm/skills/process-roadmap-phase/templates/DISCUSSION-LOG.md` | `0f1c15bbb790bb295fa337d65e9f3dbf4c9d0b23d65476099cc40a9864e79d73` |
| `plugins/dvtm/skills/process-roadmap-phase/templates/PLAN.md` | `73cd01097c30abac3ca85af71c56389708234e1a6665d2a784bd1f17da8c97fc` |
| `plugins/dvtm/skills/start-milestone/SKILL.md` | `a55128d921df54c12248f9de7cbb5d982f5377519a0b63d46956a8c299375ec6` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `80af0e0ec52782898e07533c5aaba2c8d41095d7f367ce3fb510af209583e3fa` |
| `plugins/dvtp/skills/coders/SKILL.md` | `234fa205cbcaaa6e395d1b1aaa75823ced8dc231013f7ecbcdc83eaac02bd4b2` |
| `plugins/dvtp/skills/coders/scripts/usage_accounting.py` | `8cf21d7b58be32fefe2d0a3feb445add6a8d5ca22ea21379c38f8e3f45324f14` |
| `plugins/dvtp/skills/coders/scripts/usage_capture.py` | `050fbf6a6a80b54290ce05242d72cbe884cefd46f9ac5651bc909571b58bbb38` |
| `plugins/dvtp/skills/commit-checks/references/phase_tool.sha256` | `21fa6a6c1148850f4dc3cf7272c4616205d2fd464c17a9c25d1a1b63e17cd86f` |
| `plugins/dvtp/skills/commit-checks/scripts/governed.py` | `97a9530b0de10f02db388c9dbb8a6ff751f46916a54f4ed34b6afcbbfb81668a` |
| `plugins/dvtp/skills/components/references/phase-prerequisite-rules.json` | `725c7aecbdc8f3723446e1bfbc142dc4d2f8bfc9d172f88552816689bb19a120` |
| `plugins/dvtp/skills/components/scripts/rules_check.py` | `ab054bc2d74d072afc39777999ab976417f08803e75a2b7fa4851c55ca72081e` |
| `plugins/dvtp/skills/process-milestone-phase/SKILL.md` | `572a323570babc0bc966b4d7c98b0d6dd792732048abad775c1590342f13d457` |
| `plugins/dvtp/skills/process-milestone-phase/references/review-convergence.md` | `3b2714e84c4313a6226bd0015d41992ad4b79443e62cdedcd17df1c3c322e488` |
| `plugins/dvtp/skills/process-milestone-phase/scripts/review_tool.py` | `ec1fe66e3d4b119554c37bbade41f38f92b3eebc934e50a903631080d31ae713` |
| `plugins/dvtp/skills/process-phase/references/plan.md` | `f36c6e535190c11353c73e74f9fe0646c255a1fea18ee0f1b38c74237f4c7b50` |
| `plugins/dvtp/skills/process-phase/references/review-convergence.md` | `3b2714e84c4313a6226bd0015d41992ad4b79443e62cdedcd17df1c3c322e488` |
| `plugins/dvtp/skills/process-phase/scripts/milestone_state.py` | `bab7745c72b89be4df158f85c4df1fd0abdbbc3828554f18401d364e732827ff` |
| `plugins/dvtp/skills/process-phase/scripts/phase_tool.py` | `b0c54481bf30aeb8a1c274004f2ee85f3c9ae1572eca1abf77d0d26129be6068` |
| `plugins/dvtp/skills/process-phase/scripts/review_tool.py` | `ec1fe66e3d4b119554c37bbade41f38f92b3eebc934e50a903631080d31ae713` |
| `plugins/dvtp/skills/process-phase/templates/CONTEXT.md` | `90fc1948063c39f0f840910bf313239fd999285109ec2e71c9b245b3e659f9b7` |
| `plugins/dvtp/skills/process-phase/templates/DISCUSSION-LOG.md` | `0f1c15bbb790bb295fa337d65e9f3dbf4c9d0b23d65476099cc40a9864e79d73` |
| `plugins/dvtp/skills/process-phase/templates/PLAN.md` | `73cd01097c30abac3ca85af71c56389708234e1a6665d2a784bd1f17da8c97fc` |
| `plugins/dvtp/skills/process-roadmap-phase/SKILL.md` | `997af15f992c9ee61f46ccee5c578294fd6e632c271a67c6a593f7d5dab3ee52` |
| `plugins/dvtp/skills/process-roadmap-phase/references/plan.md` | `f36c6e535190c11353c73e74f9fe0646c255a1fea18ee0f1b38c74237f4c7b50` |
| `plugins/dvtp/skills/process-roadmap-phase/scripts/milestone_state.py` | `bab7745c72b89be4df158f85c4df1fd0abdbbc3828554f18401d364e732827ff` |
| `plugins/dvtp/skills/process-roadmap-phase/scripts/phase_tool.py` | `b0c54481bf30aeb8a1c274004f2ee85f3c9ae1572eca1abf77d0d26129be6068` |
| `plugins/dvtp/skills/process-roadmap-phase/templates/CONTEXT.md` | `90fc1948063c39f0f840910bf313239fd999285109ec2e71c9b245b3e659f9b7` |
| `plugins/dvtp/skills/process-roadmap-phase/templates/DISCUSSION-LOG.md` | `0f1c15bbb790bb295fa337d65e9f3dbf4c9d0b23d65476099cc40a9864e79d73` |
| `plugins/dvtp/skills/process-roadmap-phase/templates/PLAN.md` | `73cd01097c30abac3ca85af71c56389708234e1a6665d2a784bd1f17da8c97fc` |
| `plugins/dvtp/skills/start-milestone/SKILL.md` | `b1f7909851df96db8491364dcc5fbcf5f141dba3e89b6c92a4800852976878d4` |
| `skills/coders/SKILL.md` | `4c314762c286e2465016d3d2d7b6aa413149aa95ba2c7065bf5abc7e65fe0119` |
| `skills/coders/references/gnd-decisions.json` | `9232d9bfa48ac9a82092f8b68c2ae59f3444d52a60cfe53aa616dee3e9e30d8a` |
| `skills/coders/scripts/usage_accounting.py` | `8cf21d7b58be32fefe2d0a3feb445add6a8d5ca22ea21379c38f8e3f45324f14` |
| `skills/coders/scripts/usage_capture.py` | `050fbf6a6a80b54290ce05242d72cbe884cefd46f9ac5651bc909571b58bbb38` |
| `skills/commit-checks/scripts/governed.py` | `97a9530b0de10f02db388c9dbb8a6ff751f46916a54f4ed34b6afcbbfb81668a` |
| `skills/components/references/phase-prerequisite-rules.json` | `725c7aecbdc8f3723446e1bfbc142dc4d2f8bfc9d172f88552816689bb19a120` |
| `skills/components/scripts/rules_check.py` | `ab054bc2d74d072afc39777999ab976417f08803e75a2b7fa4851c55ca72081e` |
| `skills/milestone/process-phase/SKILL.md` | `042e1e6bed30e11a5071f09aca740a3b4cfe8f14cb0c0f7c5620324c0fcd098f` |
| `skills/milestone/process-phase/references/review-convergence.md` | `3b2714e84c4313a6226bd0015d41992ad4b79443e62cdedcd17df1c3c322e488` |
| `skills/milestone/process-phase/scripts/review_tool.py` | `ec1fe66e3d4b119554c37bbade41f38f92b3eebc934e50a903631080d31ae713` |
| `skills/milestone/start-milestone/SKILL.md` | `5725b223f910d57c17bc213b8105944ab44a434d03927cc1de364e957cde4e1e` |
| `skills/phase/process-phase/SKILL.md` | `1ae7d7fe6e3db42ed795720a79d5776f2596a6ef0a6973cd6b7deaec7ac98c81` |
| `skills/phase/process-phase/references/plan.md` | `3f44ed82616b57846d3fbf84a3e339e0558bb3302d132c44aabbdec6a7bb3590` |
| `skills/phase/process-phase/scripts/milestone_state.py` | `bab7745c72b89be4df158f85c4df1fd0abdbbc3828554f18401d364e732827ff` |
| `skills/phase/process-phase/scripts/phase_tool.py` | `b0c54481bf30aeb8a1c274004f2ee85f3c9ae1572eca1abf77d0d26129be6068` |
| `skills/phase/process-phase/scripts/review_tool.py` | `ec1fe66e3d4b119554c37bbade41f38f92b3eebc934e50a903631080d31ae713` |
| `skills/phase/process-phase/templates/CONTEXT.md` | `90fc1948063c39f0f840910bf313239fd999285109ec2e71c9b245b3e659f9b7` |
| `skills/phase/process-phase/templates/DISCUSSION-LOG.md` | `0f1c15bbb790bb295fa337d65e9f3dbf4c9d0b23d65476099cc40a9864e79d73` |
| `skills/phase/process-phase/templates/PLAN.md` | `86526ed109a37062c96e06d50a5c54c2e794c494d002ce52c360a9684f75ff3e` |
| `tests/fixtures/plugin-parity/cells.json` | `e513b9a8465103e1b103fa070cbd021000319f899d444488545ba6d8b8944deb` |
| `tests/fixtures/plugin-parity/documents.json` | `6b1e267311c4c6a2404e6ec782f81d05406e34278ad903876c9459dfb227104e` |
| `tests/test_from_gsd.py` | `d530b48d27575ef17335051aed2c054f4e07ca640af0d177eef4c49b2a211c07` |
| `tests/test_governed_completion.py` | `6ec0f516b7c61cf18669ec2cc43bd22cac64d1dabae52fbae968e6e688dd5e33` |
| `tests/test_objective_coverage.py` | `7c0de7bc3c8e9f38c204c4c5595cc710d564155d207d3a07ba063b45185229ac` |
| `tests/test_objective_repairs.py` | `0af8f47b532d209a638d25f51979822715618a5c697495a35a9b4a212a285d6e` |
| `tests/test_tools.py` | `7f63ecfb4ec2f7fd70559ad1ee702cc052b353fb2c0789db2fbbf52db80e7b42` |
| `tests/test_usage_capture.py` | `084c05b324ee048ba0bda201575d108f4a65027548d916d72b0bd84e9429031e` |
| `tests/test_wave_index_proof.py` | `151195b865eacaf33f83aced38bc9845a16661423d120776aa1282bc86c60ac7` |
| `.planning/milestones/objective-coverage/notes/phase-1-spec.md` | `c75279560fb808364713e997e4fc5ff35347600bbe7b66bd7e1b4963877d2bb2` |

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
