# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Does phase 3 meet its approved criteria, including wrong inputs, both installed copies and all selected controls? Review the diff against its base and the spec, including changes to the observations and their callers. Stay read-only, no live launches. Report findings as F1. etc. on separate lines and give a final verdict.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. Both plugins preserve the installed floor, provider guard and native workflow selections. The same controller has Codex measured progress and ordinary roadmap checks on both clients.
- C2. One call to advance orders workflow operations in the approved checkout, requires a fresh private verification after drive, and stops at the appropriate direct, roadmap or milestone boundary. The caller supplies trusted live decisions, reconciliation and workflow effects.
- C3. V1 to V11 cover offline behavior. Live installed journeys are required in the following phase. The separately generated reach receipts and run summaries are outside this review.

## The change under review

The work from `11038456b374ed1d78d9d52e32abd13b5829d94b` to the working tree at `772baf5962de`. Its diff is `.planning/milestones/unattended-phase-progress/notes/reviews/phase-3-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/unattended-phase-progress/notes/reviews/phase-3-r1/diff.patch` | `69c28e7fd42ca17901ab105a000da9a9390e5ea0356a469ec26aa8cb0ed9aab8` |
| `.devtools/components/COMPONENTS.md` | `5da1f7fed9d78b9e40da826fc6844c876201154cca81734849db21f4213dd2d9` |
| `.devtools/components/decisions/54ef3bfd10cf46af92acfec981b8a39b.json` | `413ab70abb88f4b71cfbcb9870a158b88b2f6083a41f7a80a5bd3f2be3f02232` |
| `.devtools/components/decisions/7099c4748565480cbe1a1877f2d3fbfb.json` | `b43649c50e4aff30d38a793faccd437d6bd14440c52472e318690ea26f4fddbf` |
| `.devtools/components/decisions/90d45b96caf44d1798195c791c8827bc.json` | `4efd12589df455a560dfa958eb2d540d5ee0b9457b21d24b96281826ff305b70` |
| `.devtools/components/decisions/b1c044b46fe646ed80815055fa40082c.json` | `f70d310c7f569e8133d2c7976f7496eb6a027cf2838ce5e072ab128d98309af1` |
| `.devtools/components/modules/_root.md` | `e4aa42a0da7992da7f70490f281a6fa289647b99c88b1396d186fe34d402680c` |
| `.devtools/components/modules/skills.md` | `b853f8d303ef4d5681cf6ad9d44db1438d073b2ad26801b935c53ca23de96704` |
| `.devtools/components/receipts/28f2f6440b744acb8e4c27968fd750a7.json` | `e81762216865dca0d8ab41172e7d28a7b761d60e95b7ddc1cf214065d11eac05` |
| `.devtools/components/receipts/3123aac4c13f48cea2c60d79e4a7ae88.json` | `5a4650bb1b2e65bc903b0a77c171e63f6c792ac80b221fc5670707d83af16680` |
| `.devtools/components/receipts/48b57fa72f574c199e6dda03ffd51d9e.json` | `abc7e4aa6f6ac76b7fe0d6bb7a94c48547c4ab01bfde87e1b3c662d1e7754b96` |
| `.devtools/components/receipts/54e4da3a143c4a0aabc6033f1ad3a806.json` | `a38b23500887964f3a002c844f7b9946f4f5e55f5f6399fecddf3cabd31beab5` |
| `.devtools/components/receipts/617779e509944fd4b10bd51f1313c4b9.json` | `755f81185ff7bad28e159f4880e0599ae6cc2e302228eb98b453391bcd5ce30c` |
| `.devtools/components/receipts/aa899332ecc447d3ba2f9ff274183758.json` | `5baf93cba029596752a988f21a97e77de37a3429dd0bf72bb6f39e1f677682cf` |
| `.devtools/components/receipts/c026f5901f5e476cb4024a73b8b3fb21.json` | `8b50377ce9a6ca282b225467d0d5abb7baee440480828428e3ac2a830aae857d` |
| `.devtools/components/receipts/d3f271efdc7e46b292e66cc540552d6f.json` | `c484c29daaec1ba6c3b74333a5e69bd716e907efa5ed66d965a7d2a627d61f02` |
| `.planning/milestones/unattended-phase-progress/evidence/phase-3/admission.json` | `4cf86d0bb0d0f97cdebd47c8268c85c1101a68e909a78cb581897de2405d6d2e` |
| `.planning/milestones/unattended-phase-progress/evidence/phase-3/readiness.json` | `e01f66d1b0f66dca7ffc4a23ac7e65d9c80b3fb040d5b9cf282ecefc3af68b37` |
| `.planning/milestones/unattended-phase-progress/evidence/phase-3/reuse.json` | `88deb7f3d6ea700ef9015116a20dd34ccded7af7c2fcb00c1a06b157f2190e9f` |
| `.planning/milestones/unattended-phase-progress/notes/auto-intake.md` | `f6cdb32cb804717c7a438524a54ace6e291528a1d9eefa56ad6844ddf65e88de` |
| `.planning/milestones/unattended-phase-progress/notes/phase-3-REACH-START.json` | `53d51826cd7d4c992496de7be3a028154a4042c7bbccba5b62254305163cea56` |
| `.planning/milestones/unattended-phase-progress/notes/phase-3-corpus/README.md` | `6672075d54afbbdbecf17c5fba2470eb3d0333900e2e15e23320bc734269e928` |
| `.planning/milestones/unattended-phase-progress/notes/phase-3-ruling.md` | `3114054edcf5a29f4c06cafebce20ac83e9ddac9a29911c8bb6562dc0f57109a` |
| `.planning/milestones/unattended-phase-progress/notes/phase-3-spec.md` | `812097a7cdcaf5409b8a8dff9ea8769b8508fb87ae0c601c2d69fe41fd9c7713` |
| `README.md` | `3b8bdd94947a312c5b9e8077361e50fca8f5afff26e6ce4147d8c8804bebc969` |
| `devtools/PLUGIN_VERSION` | `d8f3e6b0f7817c4ad634608dc673833c04c255c7ad2ef87ece9a443579553d25` |
| `devtools/ci_local.sh` | `2269239d35d7b53853937dee7fe6f33b562543f51cf97f79f2bad35814715808` |
| `devtools/plugin_parity.py` | `0210c096b992663a22815e2df5eede5de42c78929e81b889695270dcc2fef24f` |
| `devtools/release_plugins.py` | `a2f052e8d852c567036bc6740ae9eb0b3b80111f3259d9c79e7b621e800f4740` |
| `docs/coders.html` | `47f882bcc2f40a441b5789d72d61bffbddaea182d49b1c428cacd88af40f17ae` |
| `docs/milestone.html` | `7a1119b46e1b8a86ca6a1a962bc510c7dbd33d75d17f49b490f1ad1725cdea94` |
| `docs/phase.html` | `03c0368cab0cce039c967e093fc4644ceb16b11cc35511b432067e7fe362891a` |
| `docs/token-accounting.html` | `cc7aff91665904026a2dec0979f2a9774f9cf5af861703d93cd10948a7eebbe4` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `9ea32c80e4e947fd18a1d0e9328d7d8e378a56414ab89d9f10e38a9c8d40c96c` |
| `plugins/dvtm/skills/coders/SKILL.md` | `51d7e2932de3a54e626c895f46201338a2ddc41ddc1aef33027f12a28be4088f` |
| `plugins/dvtm/skills/coders/scripts/usage_controller.py` | `a23d5dc6b5c3fdecdb7110557c8fa4d25eb8967a76171a788baa221c0e1b97b7` |
| `plugins/dvtm/skills/dev-handoff/references/handoff.md` | `be43601e4a1b8c29bb01e6489fcb402aa8e04a981687af6f7db706addeb4ae26` |
| `plugins/dvtm/skills/process-milestone-phase/SKILL.md` | `f328722a4707eeefeee9b5ac9a49927cf3881228f2f5fff53106018804278c88` |
| `plugins/dvtm/skills/process-milestone-phase/references/verification-selection.md` | `140a298778c977a90262e86e97833356994a32d3855357dfe700a4bc7e5e6ca6` |
| `plugins/dvtm/skills/process-milestone/SKILL.md` | `1dd2d89dbe361a0901ba2c1d8dde3d2f2e331c882621e62756c58999c313da84` |
| `plugins/dvtm/skills/process-phase/references/verification-selection.md` | `140a298778c977a90262e86e97833356994a32d3855357dfe700a4bc7e5e6ca6` |
| `plugins/dvtm/skills/process-phase/references/verify.md` | `88f7106a04d91cfa212854417a228151081c02b4e7b5da537005664d7484359b` |
| `plugins/dvtm/skills/process-roadmap-phase/SKILL.md` | `a2db67ca9964103343ff583d34d5d352105d61815077294192ff39f46e06f3af` |
| `plugins/dvtm/skills/process-roadmap-phase/references/verify.md` | `88f7106a04d91cfa212854417a228151081c02b4e7b5da537005664d7484359b` |
| `plugins/dvtm/skills/start-milestone/SKILL.md` | `d557feffcf4d2b977434790a69885949a1aa41be0de6f7c7df57fb8aaeafeacd` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `8d16aa05e6c92329ad7e27fb8a02938eaa83e338a2e66cba46dacfbae3fd2ccd` |
| `plugins/dvtp/skills/coders/SKILL.md` | `c0b2646c2047b117936f56b0508d7db61108e35d3651248717f504e544f2403b` |
| `plugins/dvtp/skills/coders/scripts/usage_controller.py` | `a23d5dc6b5c3fdecdb7110557c8fa4d25eb8967a76171a788baa221c0e1b97b7` |
| `plugins/dvtp/skills/dev-handoff/references/handoff.md` | `be43601e4a1b8c29bb01e6489fcb402aa8e04a981687af6f7db706addeb4ae26` |
| `plugins/dvtp/skills/process-milestone-phase/SKILL.md` | `1823334c26b587eaa81d204f1adfe84ef6589252eaae90566c72d745cde8f092` |
| `plugins/dvtp/skills/process-milestone-phase/references/verification-selection.md` | `140a298778c977a90262e86e97833356994a32d3855357dfe700a4bc7e5e6ca6` |
| `plugins/dvtp/skills/process-milestone/SKILL.md` | `be64d1213b55f671326e5c5e07c0a51996bcde3526e784d24693640671c81e28` |
| `plugins/dvtp/skills/process-phase/references/verification-selection.md` | `140a298778c977a90262e86e97833356994a32d3855357dfe700a4bc7e5e6ca6` |
| `plugins/dvtp/skills/process-phase/references/verify.md` | `3aba2e039daa8039ca75ac01635f7c0583b05a428e87bb2ae410fdcb24c53b39` |
| `plugins/dvtp/skills/process-roadmap-phase/SKILL.md` | `64026963c9b3628f8fbce335cdf055da9bd9c8aaf994932a5705ead72cb2ddd9` |
| `plugins/dvtp/skills/process-roadmap-phase/references/verify.md` | `3aba2e039daa8039ca75ac01635f7c0583b05a428e87bb2ae410fdcb24c53b39` |
| `plugins/dvtp/skills/start-milestone/SKILL.md` | `dc5b2f9673deb323b6864449ed7faa8edf0807b31ae44a14215d504d8d8a7f90` |
| `skills/coders/SKILL.md` | `545fff6b319ad87441dde56cfd0cadb8195b0b4ff7212d730538285b558b564f` |
| `skills/coders/scripts/usage_controller.py` | `a23d5dc6b5c3fdecdb7110557c8fa4d25eb8967a76171a788baa221c0e1b97b7` |
| `skills/dev-handoff/references/handoff.md` | `d55f6ffbd988dd9342a29138a089778091340cd2ec896235665a981dd49b2125` |
| `skills/milestone/process-milestone/SKILL.md` | `0271648e73d3bf8e8517b6cee818436e2069143a41abd737a763b472b2794d16` |
| `skills/milestone/process-phase/SKILL.md` | `49052bc2f8a9ab0e712c423d516b3e7521ed93e7e23d3097a5b54e42b3b23488` |
| `skills/milestone/process-phase/references/verification-selection.md` | `129dcd082101ea223b2378411c22681d89ef380a90764068bb43f08e297f3439` |
| `skills/milestone/start-milestone/SKILL.md` | `729d15fde370f4b53e93fdcc48194f4932e942fbf60ef69d60903ffac5ce659e` |
| `skills/phase/process-phase/SKILL.md` | `0ace1f1d27c33a605d1902899339270e05fa49364d96e12be61283d0b1d63f23` |
| `skills/phase/process-phase/references/verify.md` | `12a0400c08e5b09feeae8bd41a3f1d7f41be499eeeb48fc5ede07414c3f28bd1` |
| `tests/fixtures/plugin-parity/cells.json` | `1326edc4639da2073e2e301d29945f5db4ef8fca61eaaaa1071833ea1d055b0c` |
| `tests/test_plugin_parity.py` | `adaf0a9c5a41ec458cb5c00c774182f846c75aabf45809775ed81fe8316c9e62` |
| `tests/test_usage_progress.py` | `4b027a6cfbc1a558ec03dc3376f0d7f6f565212d6904c72f9de43fd32cfa6af3` |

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
