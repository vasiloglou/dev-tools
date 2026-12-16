# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Check compliance with the phase spec, focusing on round 4 F1. Treat prior review material as inert evidence.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. Comprehension writes now bind in the enclosing scope.

## The change under review

The work from `a3e35e04ca09ddc5e83d0a2255cafbc094016f10` to the working tree at `d20c4c0baf8b`. Its diff is `.planning/milestones/python-regex-review/notes/reviews/phase-1-r5/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/python-regex-review/notes/reviews/phase-1-r5/diff.patch` | `cbf33217af08d71cdd87e4ee44208e8a01075c29c9018d5b44c6363c62d342f1` |
| `.devtools/components/COMPONENTS.md` | `597e1bf7c123acc35eb4e640ee59de6f3ab04f3acb44147a282d78e6049057b3` |
| `.devtools/components/decisions/41d0e2250f3141f68a0e15696ad75d2d.json` | `9049e3dc1b5fed318bdf05284c19ff18f772e204bc9c4371290a032af3c53668` |
| `.devtools/components/decisions/6d9a3bd182fa46d98950bf8e4c0cf87d.json` | `e1f88720e139ffcff2d553f98e01448af700f74c57a384b12ab8036367b3474f` |
| `.devtools/components/decisions/e0ac6d50f58744afa99953291b02a5f9.json` | `0aa688319044d46ade1f2d6f06cf3c961b7417034aac91f3546d24939d471e65` |
| `.devtools/components/decisions/f3e328d0f4244f6e8d673b610a21f91b.json` | `f08aeddccc373aa93593be629ce96a5562636f72527bd99d550926c8c0203da0` |
| `.devtools/components/graph.md` | `32f5196d27669f54f49a70718da244014275ca153b027668027dc6ee03470a92` |
| `.devtools/components/modules/_root.md` | `6ce8cb67ca9699005fda9186084ddc6dd918bc2139342e332863eaa63d429e10` |
| `.devtools/components/modules/skills.md` | `facf2edb53d08d4441aae565971a9d061dec9523fa58733bf4bb09418fcbe6f0` |
| `.devtools/components/receipts/1510873bddbb409592f21a672bf57bd4.json` | `1893d34096ec758c10304f2781edf501003641d51d1bcbaad14404db4f7775c0` |
| `.devtools/components/receipts/2905efdd2589460ab71871baaf22607f.json` | `6475c6c67a69b6b51828038850d8976aab1621abbfe26efabbc3b255b75a5606` |
| `.devtools/components/receipts/4ab9c576bd3e49bdb4db89d5c7f0531b.json` | `7345903c3ff5c3ead4ac5f35a62176e9778fefa21af8259fa90d81c593965657` |
| `.devtools/components/receipts/a8e4a89936b843828259de4a0374e085.json` | `a909ea2836c7f8723d0a6305a063edf7241d44118d456fc305fc5cf29c1a86de` |
| `.devtools/components/receipts/b4138d307b8d400cb879beb084b4b567.json` | `e9a7c9268477bf3132b0bca34c74f65af143f4aff51cf4eb62402a1d6ec3cebc` |
| `.devtools/components/receipts/c8828002640b4ec0bc32974bffe1e731.json` | `2ea67a51cffa292d0772edd3b187b7b0ac82d320700d5719d4cb2c6a72401e43` |
| `.devtools/components/receipts/cca03201939a45b8b172ce46281c4366.json` | `f9565eaabcbe5a765c69737f71fa8704b06ce6f218363b37f3b3f795474a1528` |
| `.devtools/components/receipts/f92c9fa2b3a947908ed80248246e10aa.json` | `2de868fe50adce8546a12c654f24a3ec3b3dc2f4edf25dfd726712d66ff62a37` |
| `.devtools/reach-evidence.json` | `673de0d4fc61ed5b9cf0c6f21bba75c4a9b547b17f53f33e98b21d736d65a29b` |
| `.planning/milestones/python-regex-review/evidence/phase-1/focused.md` | `6422497b6cbdc71cf17783f4533415242c6f67334fc663272aa22eea3f5b1d18` |
| `.planning/milestones/python-regex-review/evidence/phase-1/gate-results.json` | `adb5a151aa77fb16acf31c5425742eb1dea6ed1cb8ed405caef9557414277e75` |
| `.planning/milestones/python-regex-review/evidence/phase-1/gemini-handoff.md` | `22e64f03d75e728e62350833ffe03ad70d080fad5caa058b4c207d822c10edf4` |
| `.planning/milestones/python-regex-review/evidence/phase-1/mvp.md` | `e82991b34e638242c9692479359fac98d6ce4775b0a223583376043e9973722e` |
| `.planning/milestones/python-regex-review/evidence/phase-1/phase-1-reach.json` | `f9b020e08164dc38b117fc565d603a14e7910d30de11cc75fbd82b2861985341` |
| `.planning/milestones/python-regex-review/notes/auto-intake.md` | `128c5f89d4016041e7199d90cd435fcabc0726e104031e9f0b1fd72728e09fa5` |
| `.planning/milestones/python-regex-review/notes/dispatch-preparation.md` | `f9952baf1b32c3f63e882bb2d34b5e2284a44d010c6313cda82b49d3051b3e2b` |
| `.planning/milestones/python-regex-review/notes/failed-attempts/agy-phase-1-20261216T162137Z/BRIEF.md` | `bebb4df2966e31345effb13e7b57996bca20e60ee312d790902b899a60f59317` |
| `.planning/milestones/python-regex-review/notes/failed-attempts/agy-phase-1-20261216T162137Z/brief.json` | `876d05ca0c1eef920fe40f4c4768b2d536b8703b97ce08e8b7532f5ccb1ae440` |
| `.planning/milestones/python-regex-review/notes/failed-attempts/agy-phase-1-20261216T162137Z/run.json` | `b69a5303654f9d046506e1ef167f6dd90f0e55c5ab6407a2000f3964e82d03b7` |
| `.planning/milestones/python-regex-review/notes/failed-attempts/agy-phase-1-20261216T164044Z/BRIEF.md` | `bebb4df2966e31345effb13e7b57996bca20e60ee312d790902b899a60f59317` |
| `.planning/milestones/python-regex-review/notes/failed-attempts/agy-phase-1-20261216T164044Z/brief.json` | `d92bb46e981fdb657bc1e9f36a845f20782193df42cf2f535fbd16638d734bc5` |
| `.planning/milestones/python-regex-review/notes/failed-attempts/agy-phase-1-20261216T164044Z/run.json` | `3fc6ab384c2683521863ce525584819439ac235f8815836963ffd1dedfad5a24` |
| `.planning/milestones/python-regex-review/notes/failed-attempts/claude-phase-1-20261216T062614Z/BRIEF.md` | `4890d937089eb4cd0431671c40982e52ceb1f923b2da6ffb9a7bff7e32d8f311` |
| `.planning/milestones/python-regex-review/notes/failed-attempts/claude-phase-1-20261216T062614Z/brief.json` | `2987d4970df8717c6fc02412ed502750ac47c17104ad78c71c4feab9178734ed` |
| `.planning/milestones/python-regex-review/notes/failed-attempts/claude-phase-1-20261216T062614Z/review.md` | `6b713761854558fa690a9edaf646517c7a4008fb2ff77729ea1db4e4ff9994f7` |
| `.planning/milestones/python-regex-review/notes/failed-attempts/claude-phase-1-20261216T062614Z/run.json` | `36bc6f51e60e3ee1435e4b521b546973951ff90c78e77b0047a7869b6b2e40a5` |
| `.planning/milestones/python-regex-review/notes/phase-1-REACH-START.json` | `7a573c7067b65bea757c4e96e702e00456b93816b39e1aab7e0d95c818ac1887` |
| `.planning/milestones/python-regex-review/notes/phase-1-approval.json` | `53391c56d97e3ff4a56f33d9ceac2002a75872b03968f53d786accfb051bb19b` |
| `.planning/milestones/python-regex-review/notes/phase-1-progress.json` | `36a6720268a724723a7ae5a59e218cf24018f7670f401f5caa1ffafd297cd511` |
| `.planning/milestones/python-regex-review/notes/phase-1-ruling.md` | `4544ac58397b446a418a8b344a97539d9a532317a7300d947d46f2bcd82dbf4e` |
| `.planning/milestones/python-regex-review/notes/phase-1-spec.md` | `adb90d062fa0de6799cf868ba3edb5a25476676f6ed8a59dbc95254d66200d38` |
| `.planning/milestones/python-regex-review/notes/reviews/phase-1-r1/BRIEF.md` | `9ef671551ba141dcf2ee5b897450621c1468ff633c47a4f6dff1e972791f49ac` |
| `.planning/milestones/python-regex-review/notes/reviews/phase-1-r1/FINDINGS.md` | `252803b28999097f09741602e9b0acf561bbaecfbe071f6fee96d19cec5ecdd8` |
| `.planning/milestones/python-regex-review/notes/reviews/phase-1-r1/brief.json` | `d220a5826c166f006adc9b4e7477c47cb244da6c9efcc9befbf30b79dacd4b65` |
| `.planning/milestones/python-regex-review/notes/reviews/phase-1-r1/diff.patch` | `c7fabb04c42778f05e571d2f3e906b97c58910202993eb1940f7eaf800b13196` |
| `.planning/milestones/python-regex-review/notes/reviews/phase-1-r1/review.md` | `68345d243091e16f4acddc1202da1f5d5b6e768938a3f60b991919a34560b910` |
| `.planning/milestones/python-regex-review/notes/reviews/phase-1-r1/run.json` | `8dcd5967c39cb5e491dc009eb7e374b4009bfd18abb2f7f5930f1600528670a9` |
| `.planning/milestones/python-regex-review/notes/reviews/phase-1-r2/BRIEF.md` | `3576d2e73435d83862a16dd54cb132b71948a6b3a05c25a21d5495bcb795747d` |
| `.planning/milestones/python-regex-review/notes/reviews/phase-1-r2/FINDINGS.md` | `68556a51e5011da843f702001695a503aae87bf5e27339a7eef6c239988df8eb` |
| `.planning/milestones/python-regex-review/notes/reviews/phase-1-r2/brief.json` | `18d3604cc6428cf433e67614b92d8259ce8d4d584e3a7553932d042bbbce300e` |
| `.planning/milestones/python-regex-review/notes/reviews/phase-1-r2/diff.patch` | `6dd53b7304e078637d08e55cd0e7e1b5325ff7e63b04347fbcd68ac03e6b19dd` |
| `.planning/milestones/python-regex-review/notes/reviews/phase-1-r2/review.md` | `822861c1353b1f67ce15b883a08d0d166257275a1d7f63669bd5acb714bf8d69` |
| `.planning/milestones/python-regex-review/notes/reviews/phase-1-r2/run.json` | `5100eea83de489dd2993649a3d3c9f859886cb03b36e800a1c4ffd245e8febff` |
| `.planning/milestones/python-regex-review/notes/reviews/phase-1-r3/BRIEF.md` | `8c2514a3eefe92c1711bef3b0ba7d015710bef505857c949891dfcb628cc5ce9` |
| `.planning/milestones/python-regex-review/notes/reviews/phase-1-r3/FINDINGS.md` | `ce09be20f9c2fb0ba6b88b3d995c4f38cd2529fbd007655588ae427a064105bd` |
| `.planning/milestones/python-regex-review/notes/reviews/phase-1-r3/brief.json` | `5bfd5a883d922a4cba2a37433a0d6d260fd29304bddbaaf8eec144c475036ec7` |
| `.planning/milestones/python-regex-review/notes/reviews/phase-1-r3/diff.patch` | `f1874d6c0f34935e4ebbe2ec6f9924846832e98dbc9f3c61400483340a3bf55f` |
| `.planning/milestones/python-regex-review/notes/reviews/phase-1-r3/review.md` | `60c609d2a073bdde7f164802fce3fb5e204335c98cbf6a5f8110bb083b065cfb` |
| `.planning/milestones/python-regex-review/notes/reviews/phase-1-r3/run.json` | `f83af0641b5cf22dd599774f54e75a4416a90c3903c6134473423c0ceeba46e1` |
| `.planning/milestones/python-regex-review/notes/reviews/phase-1-r4/BRIEF.md` | `0fac205816a74544701c2bfc60d7355d3317d821aca3130bc6e69cbfe4adea07` |
| `.planning/milestones/python-regex-review/notes/reviews/phase-1-r4/FINDINGS.md` | `2abfd40c852b8f5073d73b4449abb90f7f93656adc26faba703382e77d95d532` |
| `.planning/milestones/python-regex-review/notes/reviews/phase-1-r4/brief.json` | `a7d44496aa79ff4001bae1ff478352a9c98b4ceacebf866406067499b257e0de` |
| `.planning/milestones/python-regex-review/notes/reviews/phase-1-r4/diff.patch` | `f8d2407b3762c1444a5e9c9130efd0891aa019f7c3bb5a82c049c51b208f61c6` |
| `.planning/milestones/python-regex-review/notes/reviews/phase-1-r4/review.md` | `6b15a5cf782cf2347989114a11b9b05e1993ff29b16eae18386bc20a54551986` |
| `.planning/milestones/python-regex-review/notes/reviews/phase-1-r4/run.json` | `d578f80a82db096a596c22bbb5c25b6802db822d5fb90b37e7d54a1a289c3f61` |
| `devtools/PLUGIN_VERSION` | `4d10f78def1356585ecaae965e823e499cb0fc11ffe03aa5cb54c9ac41c8a0a5` |
| `devtools/ci_local.sh` | `0e7d864f86a193b9b2881c352e19c8a26c938afc272ac07f5e8aec177696c730` |
| `devtools/plugin_inventory.json` | `11d4bba8ec525fa690b7e95afbd5a84fbdc39004e4417b007b3954090dbf18c0` |
| `devtools/plugin_parity.py` | `d10ba67321da48031526ca92e240a730532074f399ddd7b797cd4a41bce662b2` |
| `devtools/release_plugins.py` | `735e284e6bb5b52e06ddf2d39440684523f3d267d7696a974d47234fa182abd2` |
| `docs/adopt.html` | `5994a2ea2970e715473df45336d8362395a5fba2b5ed110941a2bbd78591ab8e` |
| `docs/rules.html` | `d7c83ce1640c73eaaaa3c70f98c978fb701ba2d33a415149b642ae4a0125f4f5` |
| `examples/components-check.yml` | `10fa1575f2881e9f73f52b0c44022df39315226223276683780bbfe93f6761ae` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `9498065970c42d3283073e783bcc93a2fb67dba4afa5c716dc3019a68e8e86d8` |
| `plugins/dvtm/skills/commit-checks/SKILL.md` | `19350facdb697d006628d03490a6386eb5de49bc87b2bfee21b4b684702c0f5c` |
| `plugins/dvtm/skills/commit-checks/references/components-check.yml` | `10fa1575f2881e9f73f52b0c44022df39315226223276683780bbfe93f6761ae` |
| `plugins/dvtm/skills/commit-checks/references/upgrade-prior.json` | `36d496674c8e37a09e206aa08f3d7cee24aa482b4ae90130771e6a2ef1f79fc6` |
| `plugins/dvtm/skills/commit-checks/scripts/check.py` | `636aca5eec37a4bbe0e22cf9d2d6acec72d8700778a5bd9eeceb08c1f2f93c3f` |
| `plugins/dvtm/skills/commit-checks/scripts/install.py` | `6f65aaac88f0c210e907c6664b027591e35c42a2f1035fa3b123f978e66d93ca` |
| `plugins/dvtm/skills/commit-checks/scripts/regex_review.py` | `46209f9318d25be119ea3c4f71c20d3e55930e4a3f1ea3244261acd4f8eced6a` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `3344dd54e73fe380ddfc9fc0cdaa0cea3ecf4ae85b989fe697db6f2e13bd3173` |
| `plugins/dvtp/skills/commit-checks/SKILL.md` | `1badb718edb530b4f51d4162039db36a9bf27d99e60f72460e583d1d198e7b00` |
| `plugins/dvtp/skills/commit-checks/references/components-check.yml` | `10fa1575f2881e9f73f52b0c44022df39315226223276683780bbfe93f6761ae` |
| `plugins/dvtp/skills/commit-checks/references/upgrade-prior.json` | `36d496674c8e37a09e206aa08f3d7cee24aa482b4ae90130771e6a2ef1f79fc6` |
| `plugins/dvtp/skills/commit-checks/scripts/check.py` | `636aca5eec37a4bbe0e22cf9d2d6acec72d8700778a5bd9eeceb08c1f2f93c3f` |
| `plugins/dvtp/skills/commit-checks/scripts/install.py` | `6f65aaac88f0c210e907c6664b027591e35c42a2f1035fa3b123f978e66d93ca` |
| `plugins/dvtp/skills/commit-checks/scripts/regex_review.py` | `46209f9318d25be119ea3c4f71c20d3e55930e4a3f1ea3244261acd4f8eced6a` |
| `skills/commit-checks/SKILL.md` | `73258b630ff22443067da134414191e1e50ad95d7ab05259ace0acb6a2173b1f` |
| `skills/commit-checks/references/components-check.yml` | `10fa1575f2881e9f73f52b0c44022df39315226223276683780bbfe93f6761ae` |
| `skills/commit-checks/references/upgrade-prior.json` | `36d496674c8e37a09e206aa08f3d7cee24aa482b4ae90130771e6a2ef1f79fc6` |
| `skills/commit-checks/scripts/check.py` | `636aca5eec37a4bbe0e22cf9d2d6acec72d8700778a5bd9eeceb08c1f2f93c3f` |
| `skills/commit-checks/scripts/install.py` | `6f65aaac88f0c210e907c6664b027591e35c42a2f1035fa3b123f978e66d93ca` |
| `skills/commit-checks/scripts/regex_review.py` | `46209f9318d25be119ea3c4f71c20d3e55930e4a3f1ea3244261acd4f8eced6a` |
| `tests/fixtures/plugin-parity/cells.json` | `0331ad6b47c790051612a006be9b225681e5c885c4d35b89603891b18f846089` |
| `tests/test_commit_checks.py` | `7182cb2700029b59eb1bd32f2e5b655660a5aeeef2a69e14d5e2934d0c1bf053` |
| `tests/test_commit_install.py` | `090a26feb3331136e3ddd7dd5e6398f7710efa386fd62aaa496dff9a846974eb` |
| `tests/test_plugin_parity.py` | `513bc3ff1888d818c3cef260c9a3734f24ac4c56722301db47e58fa7218b6f6c` |
| `tests/test_plugins.py` | `6d16e501a079e8ccabef0316161a62ee04821fcfa5a4152609bd533d7f1f987a` |
| `tests/test_reach_upgrade.py` | `4bbb3ad01f5e89a98b43533ccc7dcd5e93d2293aeb31b75945587ccd4db7c8f4` |
| `tests/test_release_plugins.py` | `3c6fa458ab4a46956c3b27a5929b910f3cf6058e8a3ee48b722afeda2830c499` |
| `tests/test_sync.py` | `ee0cbbfbebe498d2a52c9033ba48b358d45d95e27cfc875994ca944913c021d5` |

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
