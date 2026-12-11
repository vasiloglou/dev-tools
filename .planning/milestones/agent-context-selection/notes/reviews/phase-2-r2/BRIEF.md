# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Try to refute the C2 criteria and identify consequential defects in the new optional takeover. Give concrete counterexamples with lines, distinguish established defects from speculation, include a separate refactoring review and state inspection limits. Report only verifiable defects with an observable effect on a supported use case. APPROVE with no findings if warranted. Keep the response concise.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. Both histories retain mandatory information, only checked redundant progress is omitted, UTF-8 budget and lookup enforce bindings, malformed inputs are refused, ordinary takeover is unchanged.

## The change under review

The work from `88f97e9f7585c7c1470ea7254ff2fc61b1f3853c` to the working tree at `88f97e9f7585` with uncommitted changes. Its diff is `.planning/milestones/agent-context-selection/notes/reviews/phase-2-r2/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/agent-context-selection/notes/reviews/phase-2-r2/diff.patch` | `ef39d3fd7d00e6b6847e3f6e60bf775fd5270da73e62e36a73665765ff3dc03c` |
| `.devtools/components/COMPONENTS.md` | `f26a6581df73c27fbd8e3f87ea6a88375ffe06a97f5f0e3b3637b5c1b7b21cf5` |
| `.devtools/components/decisions/9d52d692b5ac4887814533e1a1ea49c6.json` | `ee87de9aa4f8075baaf523030f947e226a630e89f0b91d29cb2e3e8f5d345245` |
| `.devtools/components/modules/skills.md` | `6a639266e329f5a207f2cdbdd77d9478a5bb83d9630aeb0b5bf401d1f12cdbc5` |
| `.devtools/components/receipts/1d750023a2c4494c8432926e00dc0358.json` | `aea0e6b5b06b6a05bc3a378c24488a552dcd94ce4c00eb0e79ceb1186b8e8b0d` |
| `.devtools/components/receipts/5cd2e349060c414986dfab8baee0f7b9.json` | `a0ab6ecd64a0b57b460340687c920f1f86d06816ac0415e58258ca5e07e32d85` |
| `.devtools/components/receipts/9439002806424d29b39d662c457d4635.json` | `24b2a54c6327a6e442b603ab4869d8f948cc390aae9111f87a1594a3e5658fe5` |
| `.devtools/components/receipts/c19dd26953ba489dbb6ad8ad8d364e73.json` | `16f16cbb0cdc424b19c97b6b8bbaf7927a902ee73d6f28220304424ee1f721c3` |
| `.devtools/components/receipts/cb280e68ccde47dc867eb067cfae58b3.json` | `526a82b83f570d4a172397a34f9f1592e27f4c8c114f08704f57f4b78d22df9b` |
| `.devtools/components/receipts/d9c1c83ca19c499d80036c1cff5419a4.json` | `704712668943e3c7bb32a32ba81608a9b202a3043740e3e1305525ff61db2ce2` |
| `.devtools/reach-evidence.json` | `ca1be414b0707b99191ca42645aa100f4fc6ae0e7c8fe06e4a15ca88fc84460d` |
| `.planning/milestones/agent-context-selection/notes/phase-2-gate.md` | `d9b85ad16cdea6dcacd25945db62a736bf9e21b24fcfcb8f3b69aaa32a221cbe` |
| `.planning/milestones/agent-context-selection/notes/phase-2-spec.md` | `14c04bfd8c7af942baacd60fc4f31d4e12bf92caf517429c9f1b7a644b79600c` |
| `.planning/milestones/agent-context-selection/notes/phase-2/admission.json` | `c9498af13185f960cf4701c1f6d8372b607351f4102b127b34783116d8d5d09b` |
| `.planning/milestones/agent-context-selection/notes/phase-2/reach-start.json` | `2d9f50bac466a38bb77cd371981bda3d290ecebe44fc86fd07c739d03c7f0d1c` |
| `.planning/milestones/agent-context-selection/notes/phase-2/readiness.json` | `69b2bbcb1a14c62d629a96fff4120c839d9a434d56f784bedfd47a9f3eecc7e2` |
| `devtools/PLUGIN_VERSION` | `462383ac1c1174e713ad78130cb5538502299bda38a07f05089a4e3a08b4f0e5` |
| `docs/handoff.html` | `7ae99eb9d71a3ce48746cf4f221b839e3c29a775ca7b144da452ef618f885a82` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `19ad20de1b2b3c3b4c186de25fdfad0bb209a7aacd98ef2bee01c96fb8acc6c4` |
| `plugins/dvtm/skills/dev-handoff/SKILL.md` | `b3049d5a80a8a69cb8ec910e80df43c245da849b03a37d19223411b702742f97` |
| `plugins/dvtm/skills/dev-handoff/references/handoff.md` | `fc588ca0bd873cc1fcac440b710b4c6b1b1b1a664a479c888156995c67033136` |
| `plugins/dvtm/skills/dev-handoff/scripts/handoff.py` | `06924281b0c117007757c73ccefec2d8c847947e7ea2403ccf1e10c42610ceaa` |
| `plugins/dvtm/skills/dev-takeover/SKILL.md` | `d25c2d2a36a378dcebd019b074cb171934820a728b6c0df378322f922d96f6fd` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `b7b3170d5b15202952fea277252b384640d57bac6219935671d74453ea83c593` |
| `plugins/dvtp/skills/dev-handoff/SKILL.md` | `56a8f1f82dd03feb607b86736f5bff1b7d2fdd5deba85979455f713b64520ee2` |
| `plugins/dvtp/skills/dev-handoff/references/handoff.md` | `fc588ca0bd873cc1fcac440b710b4c6b1b1b1a664a479c888156995c67033136` |
| `plugins/dvtp/skills/dev-handoff/scripts/handoff.py` | `06924281b0c117007757c73ccefec2d8c847947e7ea2403ccf1e10c42610ceaa` |
| `plugins/dvtp/skills/dev-takeover/SKILL.md` | `4d79dab37506af0b87cdd6299831d0cb3c9ff0f53aa6829e3caa9aa674a5f035` |
| `skills/dev-handoff/SKILL.md` | `5124355c70013612261e5735089c932096e25c9920399174bb1e40f7767d1bd9` |
| `skills/dev-handoff/references/handoff.md` | `286b7e00d0e08ce304c522dfc41b9447e9199bc468ec686f90c0fff0bb6ebbff` |
| `skills/dev-handoff/scripts/handoff.py` | `06924281b0c117007757c73ccefec2d8c847947e7ea2403ccf1e10c42610ceaa` |
| `skills/dev-takeover/SKILL.md` | `ba601b4c9cdbb6e472f8ea45f6c83e1c3dbed8f9c2897215ba0ef0aff59263f6` |
| `tests/test_agent_context.py` | `5b5bfb3f5aaee9c048489a91db3e18af0957a312ca6c1a24938d792e2395e80c` |
| `tests/test_handoff.py` | `d6e11e467188a311899bd6792fcbed3e31a2d1ca437e90b3180c0048a7be9530` |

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
