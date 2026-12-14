# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Does phase 4 meet the approved 4A, 4B and 4C criteria for both plugins? Review the actual diff, consistency checker, support wording and trial evidence. Read only the supplied packet. No commands or live launches. State what you could check and whether any part is missing. Report findings as F1. etc. on separate lines or explicitly No findings. Give a terminal verdict.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. Both candidate installations independently exercised a two-phase milestone, gap recovery and one selected roadmap phase. The original dvtp refusal remains charged. The owner approved a 36 attempt ceiling for recovery. There were no owner messages inside either successful demonstration.
- C2. The tested route requires a trusted host, Codex App Server and a linked checkout. Offline behavior covers both clients. The public replay checks consistency only. Raw private evidence is outside the review.
- C3. The two packages and support pages preserve manual options, provider isolation, original exports and paired gates. Assess changed fixtures, pins, call sites and negative controls.

## The change under review

The work from `8669bcc37bca7fff7d428915c0fbd899218e034e` to the working tree at `a55ce9dd3c0e`. Its diff is `.planning/milestones/unattended-phase-progress/notes/reviews/phase-4-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/unattended-phase-progress/notes/reviews/phase-4-r1/diff.patch` | `805fa4709de5bee038b90f34f25572a2a06a26f4e7d2bbc49271374cf30fa4f7` |
| `.devtools/components/COMPONENTS.md` | `413252aced47555940d60d751fcd20b9e531f826ce457102574154ec685ce8d4` |
| `.devtools/components/decisions/0f5011ffbfde4404af81374a2d39f4d4.json` | `af40af613d0735debb79a8447c46d6bd4c2eb1b2feb4fe79b999bedadff86592` |
| `.devtools/components/decisions/22374a0c35d747ce91281709b2d8561e.json` | `0306188de4d231b6ae3632cd927e734b4dad6141113ee591621224a20869b332` |
| `.devtools/components/decisions/292f1a16e0c6414db97904e209093b81.json` | `0405a3657cffc99646fee040a46c0922b0137dbcd3946b15bdffc6c9d4fc440e` |
| `.devtools/components/decisions/b2968fcc9b514b13a4494c93e517670b.json` | `4d993255f7525ac275d6d590b531ba781c03dafb831c4df132e67b89274fa0a7` |
| `.devtools/components/receipts/03313c8282ea40c0819a7ce33620019e.json` | `f4149fd0f72cbdbc7d01070db0e94bffc874e5cc99add4ab975ea6d17b548048` |
| `.devtools/components/receipts/28114dd28ca74a129f5d23591a9d0f84.json` | `f54fd98562c91da2bd03682b52a0f6009161742db37fab4f3321d445b3808b61` |
| `.devtools/components/receipts/2abc7f7ac15a4f6b90a27d66f15bdd11.json` | `2996b7849c86b22281594795910d68cb026326d24a6fb2bf8cba63a6ba972eb6` |
| `.devtools/components/receipts/571c6c10403c4aabba3b24881b21f6f0.json` | `ba12c785e3e9a35c635e41584c16af44e14b2395dffaa8263c2db12adc2d6ad9` |
| `.devtools/components/receipts/68b8b08cb024414481b6479d00215bd6.json` | `1155e48c4b3fd1f522ed91766ffcb19dd01dbb7e461766174ec43029999001fe` |
| `.devtools/components/receipts/88b70f2a21fe4c3c8919fd20aa79f247.json` | `bb6bad5d5976911ad6c49cd6a2afdf46115f4490ae60602bab01325f2afe6a09` |
| `.devtools/components/receipts/8fcc5aabf0e9401283b94da78c2eca91.json` | `9d3b57fb683e43b4896762742f50c0b6e23134d118c0291dadf962f69d82ee6c` |
| `.devtools/components/receipts/d5fb1c9bc63b4134a76e464346929fb7.json` | `4b7f64025b356e5ed824048e851c707641f47110b335bfca456609992dc4fd6a` |
| `.devtools/reach-evidence.json` | `7ea3c9200b34ba4e0e6528dc6f9b514f080fe72c6798a22cb5b0a26d952a3418` |
| `.planning/milestones/unattended-phase-progress/README.md` | `cb22166594671ae7ca888276e5380d5e93bf4585bdf52b5ba48cb0b004ca2942` |
| `.planning/milestones/unattended-phase-progress/evidence/phase-4/admission.json` | `7f0f3e75af53e758aaa6dc26d0ced94e27c53249e94ee5b4340a7f5af457417f` |
| `.planning/milestones/unattended-phase-progress/evidence/phase-4/dvtm-events.jsonl` | `5b431ee87c178ef1c2e5b41fdafa1159bcd2d09248355753105d9bcb5d51424f` |
| `.planning/milestones/unattended-phase-progress/evidence/phase-4/dvtm.json` | `c2eda15363f92c3e1437a05be4935a51a0cf1438bd5c84eaeae01f00842e3c73` |
| `.planning/milestones/unattended-phase-progress/evidence/phase-4/dvtp-events.jsonl` | `509e134c7ee5f5aa1d3eea20e2c24805877dcc216a8e8695b25bf0ad7b3ea253` |
| `.planning/milestones/unattended-phase-progress/evidence/phase-4/dvtp-initial-refusal.json` | `bb953b2e66225eda83ec000d56a96dec1006ba6709489f430beffdc30fb8f0c0` |
| `.planning/milestones/unattended-phase-progress/evidence/phase-4/dvtp-plan-events.jsonl` | `ea4fa7d4c85d34207b605f4bd9c4be072c8304932dcf40a870adacd182547fd3` |
| `.planning/milestones/unattended-phase-progress/evidence/phase-4/dvtp-pre-edit-refusal.json` | `6964a5d52ded2802f245668ea206cba3cc8cd7d1a00c20586a46f435f3ee453a` |
| `.planning/milestones/unattended-phase-progress/evidence/phase-4/dvtp.json` | `a027d4e6e4ccbc187848258adf0ffa4fc527d5d15ccdf59fdf75f3a4988a9c3e` |
| `.planning/milestones/unattended-phase-progress/evidence/phase-4/gates.md` | `d31d1cefa00038bb075aaf2262503187d175715df7616d2aa10807bc79e2bef4` |
| `.planning/milestones/unattended-phase-progress/evidence/phase-4/initial-trials.md` | `77fbb7e1d0880db0494887d155cb5e659e6c781537543ea1dd136c9a3674e20b` |
| `.planning/milestones/unattended-phase-progress/evidence/phase-4/live-gates.md` | `86e870f0e2025da5664a5c22450757f66e46b833df350e9fdf324eaab7d7853c` |
| `.planning/milestones/unattended-phase-progress/evidence/phase-4/reach-initial.json` | `f9fc6dec9f30321a5b4590c76f493d66d21090bdd8f213f4cc83a4793d8b4f80` |
| `.planning/milestones/unattended-phase-progress/evidence/phase-4/reach.json` | `82f6328de6539a2bd3144d071ccd9be4cdaa21b9027693df97616304ebc0cf0f` |
| `.planning/milestones/unattended-phase-progress/evidence/phase-4/readiness.json` | `e01f66d1b0f66dca7ffc4a23ac7e65d9c80b3fb040d5b9cf282ecefc3af68b37` |
| `.planning/milestones/unattended-phase-progress/evidence/phase-4/recovery.md` | `bec90bd771f64d4624c6d8a3e62a781fda45e703a4c6ae138837ef081f7b1370` |
| `.planning/milestones/unattended-phase-progress/evidence/phase-4/reuse.json` | `30759acad305a052a37e096533b9fbf3d8d9e9417bd2e463618374b5db470a22` |
| `.planning/milestones/unattended-phase-progress/evidence/phase-4/turns.md` | `5449f1a233ea6c82fe381608b1e6e20381b6a754ed54615ba9f191351f692a97` |
| `.planning/milestones/unattended-phase-progress/notes/auto-intake.md` | `bad383ae35fdacbbc18c464daaca428cbb781b4eba5aaf6e47d58cab96a51210` |
| `.planning/milestones/unattended-phase-progress/notes/phase-4-REACH-START.json` | `1a0cfdc4be9cfdc94d50867a71ac5ab261a6af487ebc5b03a03c8bcb7e54ae37` |
| `.planning/milestones/unattended-phase-progress/notes/phase-4-corpus/README.md` | `151257e82cc25306621c4e9c181f873e2c2ea0ee2c6f5497a072b2f0b0cfd914` |
| `.planning/milestones/unattended-phase-progress/notes/phase-4-corpus/replay.py` | `3a3141bc1dd3071b5ac0d84f5f6be1c29de17d83177e6b9525e8db024930ce2b` |
| `.planning/milestones/unattended-phase-progress/notes/phase-4-ruling.md` | `59de6652b21f909bb37028c597c86241acd24d2d5d65a4e7917929d7a01db697` |
| `.planning/milestones/unattended-phase-progress/notes/phase-4-spec.md` | `6e9ea76afc6942620afe6eaca7f17cc2a65a5b1be1bf805688d88fc9a1c8d0d4` |
| `.planning/milestones/unattended-phase-progress/notes/recovery-authorization.md` | `09803f7f48ad8beac0c65edb1b847bff4bcef0110b2d6217700db8fba562a325` |
| `devtools/PLUGIN_VERSION` | `d612e32bad3e982c0bff1240bd4d9f08fced471fe070dc54d15a669eb636909e` |
| `devtools/ci_local.sh` | `214fc0f64eae2b0284a51df2320ff51e316afb93bc9326031302550288103360` |
| `devtools/plugin_parity.py` | `28b95861dce243777afcd2718a5597fc85bc4ac2ece23586af6222e62eda6ec6` |
| `devtools/release_plugins.py` | `3f08e97bd53b9c0a754f41ae082ad5cc80c0ac0c1cb14e2c6ca36ac72abf7efc` |
| `docs/coders.html` | `9e4e5e55b54fc11ada46f7338324a2234b4cfe04b7d6a1142ae01c5fbdbdb394` |
| `docs/milestone.html` | `fcb7205442164235875098566eb1ecf1e8e57313088a61090565b0bd035a7662` |
| `docs/phase.html` | `6e21a8d5fb37c638c5e4f956d16cd50697c0455d0a3f2bfc5e93886f9f4cdbd2` |
| `docs/token-accounting.html` | `5669d7d4a998e5c855f29ebe638a45556db266833e4dbc8ecd925a3eff4b8c1a` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `44b5ec1e39758bb0ac7b3df503ed68767465a6806443f368ce8a83e78ec95e8c` |
| `plugins/dvtm/skills/coders/SKILL.md` | `1b57b75c98f7fbaba3120e1ec4d7138f3125bbf7443f952127b906d0a289d1f1` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `c898fa5bd7d4a28b054b096b9787afe1337230bc586dc4ca9f96436adb68de0d` |
| `plugins/dvtp/skills/coders/SKILL.md` | `aee534e46f8e33c148d8d033ac8375a75d5af616a603833e255758a167051bef` |
| `skills/coders/SKILL.md` | `84c31367c9ba0903b2a4235e14d5ec9cfff1b80b344cb4e25fe688ea07621b80` |
| `tests/fixtures/plugin-parity/cells.json` | `f22422a6d62f385feaa57bdaccae2d9d8abf161841bdf5e4da79d880d7bb6e1b` |
| `tests/test_usage_journey.py` | `edfff93d7a981698b17091ca451f2eff08d759406f01b0a4bc6f9b0ff522c185` |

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
