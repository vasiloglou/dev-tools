# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Review the disposition diff for C3 against the threshold decision. The trial runner existed at 0c699968 and is assessed separately. This scope is the actual pilot removal, restored full-history behavior, docs, tests, and whether the evidence warrants that disposition on these two fixtures. Identify consequential defects with reproductions and distinguish inspection limits. Include refactoring. APPROVE when warranted. Keep concise.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. Full hand-off is restored, the trial missed the predeclared 15 percent threshold, no new supported path or release is claimed.

## The change under review

The work from `bbf6f43a9a87eb276e14041c41d9bc595b44e915` to the working tree at `740fdde5d709` with uncommitted changes. Its diff is `.planning/milestones/agent-context-selection/notes/reviews/phase-3-r2/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/agent-context-selection/notes/reviews/phase-3-r2/diff.patch` | `9d48a2f8331d1087e4882be22b7c1bd59f098f018ad6218bb9b924af58d7b7db` |
| `.devtools/components/COMPONENTS.md` | `76f2b8908a20c4be0610980c72c1c744ceec1b46e0f9b90a5d1d52fe6168c988` |
| `.devtools/components/decisions/826d2e74d73e47e2b5a9684530764b8e.json` | `fed2e624d9e9e4c3cc53c957a1d5b98c651001b2629120eab56cc8bfbeaf3a87` |
| `.devtools/components/modules/skills.md` | `e88501eb5e0a2e1b12508f2e9f254e47b670faeba91a6d262e3ab0a8a13d50ba` |
| `.devtools/components/receipts/0d5454bfcea1483b96f21c7d74c8a6ba.json` | `4dfcc0813139eabea67671a46f3d6c90d8a954cf5091ecdcf46b26fc809c35e0` |
| `.devtools/components/receipts/2580c0386b03445299cf734ab4f320cb.json` | `120649c2b718e87e81410e3b512ac4683fa24cd33875476578fe3d177784db0a` |
| `.devtools/components/receipts/44be065fb9b44def9798d03accc64f88.json` | `7168190d6ebd342b552f0a9fb1da3ec6c162c692db277f3287a292b386b83620` |
| `.devtools/components/receipts/e019144f49de4f05a937473dd740a5f5.json` | `732b8a099142d029d30668451fe0b1bb9f7a5eb0b0bec2589d46bb3f695c23ee` |
| `.devtools/components/receipts/f898707e3fb6490bafc4ea179e4ac9a6.json` | `33c88340252e790b211b07540aadec8f73e1c28b4f3f218f04e3d936546526eb` |
| `.devtools/ontology/mappings.json` | `001997f79cab1b4ee84fbfa00263374dba4cad82b65da3f0de9863cdaa2aaea0` |
| `.devtools/ontology/reviews/handoff.notes.json` | `c51e331515cb2561ea9221e98408a2ab3bd511f47b2fa4e090dc99f3f7d25f7a` |
| `.devtools/reach-evidence.json` | `bd211843820b14bed290e00c03926311f11d8035da477c7d549eadaf0c06e7dd` |
| `.planning/milestones/agent-context-selection/004-plan.md` | `280893388a2603157a23c67a2e2f20a8c2291983cd60fb6919417024b0a00c15` |
| `.planning/milestones/agent-context-selection/notes/agent-context-selection-plan.md` | `7377e1ab3a6ee347915c73d85979549f1b378edc5914571532226e40acb8ce4b` |
| `.planning/milestones/agent-context-selection/notes/auto-intake.md` | `c1cd03db161d8e80b24c50fe2f9fd33e4e87e006b11da3106d13f98e9975210e` |
| `.planning/milestones/agent-context-selection/notes/history/plan-before-neon.md` | `89ca6f03bda9be0832c5ddc3970eb8441ed53292c702794e45dd34a6c1839e3d` |
| `.planning/milestones/agent-context-selection/notes/phase-3-gate.md` | `3522e386c3a9386ef82d69f7f0716c0c5dcfa25155716ec84caf0edf8c72b9b8` |
| `.planning/milestones/agent-context-selection/notes/phase-3-spec.md` | `37a92e606d5cf8ba953d2aba8000f94fee4046ab27995022fe014f1156b74d0a` |
| `.planning/milestones/agent-context-selection/notes/phase-3/admission.json` | `bd8b973673d07f74df08c6e12a6ae2d4f2f03366a814852bf7858043176b37ee` |
| `.planning/milestones/agent-context-selection/notes/phase-3/amendment.md` | `304fecda63febbc3018d067c900818e04215a10d80f9f23e5dfbb94935bb52c5` |
| `.planning/milestones/agent-context-selection/notes/phase-3/capture.md` | `48483b6d81b1d9d1ff85d0595c3eaf893a9b0f5f84168d5bf9e915cde67d999c` |
| `.planning/milestones/agent-context-selection/notes/phase-3/pending.json` | `f3a89f08bf5568dedddc0c2cee0df7f5aaa79e91dfb646d164776dfa3147d6f0` |
| `.planning/milestones/agent-context-selection/notes/phase-3/preflight.md` | `64246201447341f650da51052b6dad341dc77b039c4f1087794bc6ab9b8f6cc1` |
| `.planning/milestones/agent-context-selection/notes/phase-3/reach-report.json` | `5594e486ef355027882e113bcc81f1a683a3a3f9b6fd0570792259a1d3a9df03` |
| `.planning/milestones/agent-context-selection/notes/phase-3/reach-start.json` | `5fc1f26a8869e544035321cb34e9d314a11d705344d284c2a6e0d64432c5417a` |
| `.planning/milestones/agent-context-selection/notes/phase-3/readiness.json` | `69b2bbcb1a14c62d629a96fff4120c839d9a434d56f784bedfd47a9f3eecc7e2` |
| `.planning/milestones/agent-context-selection/notes/trial/bindings.json` | `fe6119c2e4e21b47c76c28ebc2ac966061e6ed3a4fdc050fec66abd67da2d710` |
| `.planning/milestones/agent-context-selection/notes/trial/decision.md` | `d365b060eb75c8b93df735bb220c4ea414f77eac5d42fb118a5bdc470177bb6e` |
| `.planning/milestones/agent-context-selection/notes/trial/freeze.md` | `d125a6b8afb7e485cc49c27a0e82921f24023b4d012497e3fb63d5ede06a819c` |
| `.planning/milestones/agent-context-selection/notes/trial/results.json` | `4bbf9bb44d0624b8b990a785f75b6643dc092f4bbbc70ad9bbaf02e92a6769ba` |
| `devtools/PLUGIN_VERSION` | `152248a59faff71c8ca6c2e1dd771c803c821dcfafb176d3f6f93b1f5a100193` |
| `docs/handoff.html` | `22582da0fc4fb95c3196b63deb27461def945c94539abdd0195bcd6cf6219b4c` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `d92dffbecaa3b776e7d459e2e3c1d2b6a21a809e053c412b6e64f46cd7719fde` |
| `plugins/dvtm/skills/dev-handoff/SKILL.md` | `c1f49cf45ba3484c867fd8b970c3a29856094e804d33a47b2e37f92f5733c250` |
| `plugins/dvtm/skills/dev-handoff/references/handoff.md` | `e597956e05f1e64f22586427d66445251919ed29ed7eec02bf9a8cc92f37a381` |
| `plugins/dvtm/skills/dev-handoff/scripts/handoff.py` | `df6c6be018060fdbfd64bd537ab3600b21468c692ac8426ee87d6f2577cda27f` |
| `plugins/dvtm/skills/dev-takeover/SKILL.md` | `f5b9c7bfd7e80a16ceaacea116bd23a281b887d9109e8c03a523f43c7e0c5452` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `92fdcf723c4f85549922743a7779173a57a72fa0a5d65cf833c848442a49cf0d` |
| `plugins/dvtp/skills/dev-handoff/SKILL.md` | `238334c3014d1a0161e4ed800e585b9a2810c42d19268e116e8739c94d85b941` |
| `plugins/dvtp/skills/dev-handoff/references/handoff.md` | `e597956e05f1e64f22586427d66445251919ed29ed7eec02bf9a8cc92f37a381` |
| `plugins/dvtp/skills/dev-handoff/scripts/handoff.py` | `df6c6be018060fdbfd64bd537ab3600b21468c692ac8426ee87d6f2577cda27f` |
| `plugins/dvtp/skills/dev-takeover/SKILL.md` | `b89781382f75856666b5855cab2a4a005d35cd928dac0ec2973c6a6350c09c1b` |
| `skills/dev-handoff/SKILL.md` | `f3bc6153a9bfb8ebae5fd0dd784b6ef5f48f48550416497b0ae44af8a723686e` |
| `skills/dev-handoff/references/handoff.md` | `d2d61dc87428c1db9e0db24235a58985ec2373283ff6d15856d4ac5643899048` |
| `skills/dev-handoff/scripts/handoff.py` | `df6c6be018060fdbfd64bd537ab3600b21468c692ac8426ee87d6f2577cda27f` |
| `skills/dev-takeover/SKILL.md` | `77b0e091f067d4d3a572c2c8d006e634256e8ef72605a8ef5aea2f2607f3ed04` |
| `tests/test_agent_context.py` | `beb0ad7797e9c4d0080ed05e7abf1a1b3705c29ea59b29b5000fcebf5d4bf765` |
| `tests/test_handoff.py` | `7da452031163889ffbbad670088bc8adfe5120d276283724e415ce4403038818` |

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
