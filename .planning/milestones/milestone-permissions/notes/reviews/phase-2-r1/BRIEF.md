# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Try to refute grant authenticity, scope, single-store rollback, revocation, identity and privacy for the supported POSIX operator in phase 2. Check legal interactions, test independence, alternate entry paths and whether a checkout can widen a decision. Separate unqualified claims from later dispatch, upgrade and intake work.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. The helper requires authenticated finite terms, a fresh owner signature and exact enrolled tree, branch, provider and client. A repository cannot establish its own authority.
- C2. Expired, denied, altered, stale and interrupted states refuse reuse. Recovery preserves restrictions and conservative balances. Inspection and revocation can work without a live checkout.
- C3. Both installations and both canonical and stable paths enforce the missing-proof check. No action is dispatched.

## The change under review

The work from `e3b53e11660ce959e589f1cf924bba264e32da0a` to the working tree at `a7a760371ef4`. Its diff is `.planning/milestones/milestone-permissions/notes/reviews/phase-2-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/milestone-permissions/notes/reviews/phase-2-r1/diff.patch` | `16fcb3597beb621a96690134ca53d282e1cc52f6142f453a6114ceead2c8220b` |
| `.devtools/components/COMPONENTS.md` | `dde3629513f1d029a8711c170be40d58e1e5c508a94c4d94cf959495f5f2999a` |
| `.devtools/components/decisions/6914d91b4f3141c29dfc1e23c2d2a073.json` | `b39f0b61e01e6516186f87e92b75a1ace09f7351b221c18815c186ae0a978f07` |
| `.devtools/components/decisions/ad7cff41fd1e44d595adf6e3a197b698.json` | `75864d743e1432ac68396665dbb41067f318748b6f90938a53ddcf506fe34eb2` |
| `.devtools/components/graph.md` | `46cc4cf9c4c72d89a89a75dc38897c40fde5fe8d1b0d67416fdc4141ad2adddb` |
| `.devtools/components/modules/_root.md` | `ccd8644d3a86214ba8f411b60be04b7bfad8cb8f2a44d30c1ad291aa7723da28` |
| `.devtools/components/modules/skills.md` | `23f54491aa57633e49b6924500da8c193fef18b42336850848ea4ef2ae938881` |
| `.devtools/components/receipts/39988931b32f4a3fa6c52699d1570de3.json` | `d433c9d03ce30d8635afd9a68e24c0c9c95a1cf84cbaa5a3ff42ecf9ea1c8dab` |
| `.devtools/components/receipts/47c8d152d1694204af643c0009566f36.json` | `5e5a5735aebc5723a2a97cdf7a507242dbc545038af514ecc8f01d86d43ecc91` |
| `.devtools/components/receipts/77179c5c26f24e809c386960d5610a88.json` | `2ae0852dbcf142ea0b90d7b873ac0b80fec3bcb0c62aa8285f00268a8ae402ef` |
| `.devtools/components/receipts/86ca91c898084412bceebfda658c7606.json` | `9290f3c35ab25bcdfb641735fa4dec8d187c489417923a459020fd857e9e561c` |
| `.devtools/components/receipts/8806c488dd684c0397cd71c0695db012.json` | `2d3f7efabdb4b6cb7b45823ac4bf411a2a5bbe9a6b1a8ef63fc3bd521ed31c2c` |
| `.devtools/components/receipts/8af91a8be6cc4a64860927638480512e.json` | `dc2b49bb0fe7e0474421afc9a8c67c493dfe2b5284e0f0026affbe798f2065a8` |
| `.devtools/components/receipts/e6c74d0c62854dd4941ec679a3f872a2.json` | `4771e3f6765b27332887920f608801e42413e47ea34721b0329e45a578675464` |
| `.devtools/components/receipts/f9f57f9381574e76b988e6bb13fbc30b.json` | `b51deb6d27e4f0241cef4826eb551ab3a9c4449ea6568a835de04a0d17ec5b6d` |
| `.devtools/reach-evidence.json` | `6a34e1533d031d4289993805e20c7e9442a63e51f6ae872c42d1d30ca8944f17` |
| `.planning/milestones/milestone-permissions/evidence/phase-2-reach-initial.json` | `ca170568fe9ae00a1dd6595083e2314266c70ff4a8b1d1c5d40d5e1ed52b7813` |
| `.planning/milestones/milestone-permissions/evidence/phase-2-reach-replay.json` | `1a41513fa9c61f4f02e51dd10bcfca3c73650d3d2a7e0dc7b4d34bf31d754e05` |
| `.planning/milestones/milestone-permissions/notes/phase-2-answers.md` | `ebda2c168419e946bc09c6b7897a07bb34a9b0d3e05dd100cbcbccb7fdcc7092` |
| `.planning/milestones/milestone-permissions/notes/phase-2-corpus.md` | `4a2174850650928865a8b5f1d4a1547e0991063eb0e67175fbf4b0f5763feb87` |
| `.planning/milestones/milestone-permissions/notes/phase-2-reach-start.json` | `8b2e67dd4fdd0fd95f0c837bd1da3a3f44fdba6d76cfad0ce30e89a5b99e583d` |
| `.planning/milestones/milestone-permissions/notes/phase-2-readiness.json` | `e01f66d1b0f66dca7ffc4a23ac7e65d9c80b3fb040d5b9cf282ecefc3af68b37` |
| `.planning/milestones/milestone-permissions/notes/phase-2-ruling.md` | `a8d7154356af11b1950c9b741fa7dfabc68d125c225b6fdb2cf93c55f601c255` |
| `.planning/milestones/milestone-permissions/notes/phase-2-spec.md` | `f2fb74d7af519c569d17ea76c9f48a57c6bd7a6bb335da8d08646f18a52a7ac5` |
| `devtools/PLUGIN_VERSION` | `40c43ab8e7ce30cc40918279add8264f655245245092136cf31362f990100836` |
| `devtools/ci_local.sh` | `e0a30f49c294b0f370ff22c3135b8863b701f115d8d0c843096823a3dfca556c` |
| `devtools/plugin_inventory.json` | `14a3076e75392405d0004e49594a644a777429f3e594d8fd0750cde37d6a65fc` |
| `devtools/plugin_parity.py` | `f9dd181df5b57098ba8e4586f3a8f02293c1f1682e0c5a2a5389c1e7af6f7e4a` |
| `devtools/release_plugins.py` | `bd63e18946b2e28a249ca1fe2bc79f29633e5821d947295ee1c0fa79ad7437cd` |
| `docs/milestone.html` | `29ced60260fef0a20eb1f26f53c49dbfdd8efb40c1f80ceb22f180c3757f7ba1` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `19e59db9954b5111cbb02818a971412446a97e6b5434a3d9c38ee66eed846a79` |
| `plugins/dvtm/skills/process-milestone-phase/scripts/milestone_grants.py` | `3a7b30be8e0177c5636107a04d0d1c4a54ae67ae37ce95752ba6720efb60d514` |
| `plugins/dvtm/skills/process-phase/scripts/milestone_grants.py` | `3a7b30be8e0177c5636107a04d0d1c4a54ae67ae37ce95752ba6720efb60d514` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `9ce17f085a30cdfc8580a4d963b424d751907cf7c2a83703956a22e396452f94` |
| `plugins/dvtp/skills/process-milestone-phase/scripts/milestone_grants.py` | `3a7b30be8e0177c5636107a04d0d1c4a54ae67ae37ce95752ba6720efb60d514` |
| `plugins/dvtp/skills/process-phase/scripts/milestone_grants.py` | `3a7b30be8e0177c5636107a04d0d1c4a54ae67ae37ce95752ba6720efb60d514` |
| `skills/milestone/process-phase/scripts/milestone_grants.py` | `3a7b30be8e0177c5636107a04d0d1c4a54ae67ae37ce95752ba6720efb60d514` |
| `tests/fixtures/plugin-parity/cells.json` | `671cff21cfe61449ca33d4f02695c1cd4548ece6c5b2a2fc95d358982d813de6` |
| `tests/test_milestone_grants.py` | `032675892d70d8f0b847e7a5bb5191e6df40dae3285126c816f2c35b69b2fa88` |
| `tests/test_own_index.py` | `741a6c1946eafd64f440947cce0c63f4b9817f9df80eb9c8e2cc79d548124597` |
| `tests/test_plugin_parity.py` | `b505a947fce802c3a944e408911008b744bd0bbb676e7941c0cd07f15514d7aa` |
| `tests/test_plugins.py` | `f6e23598c883025e12f405a4ff45d279e8ddbcaeafec67a03867860eacefda31` |
| `tests/test_release_plugins.py` | `8913082af9cb3c52d534d2a673462d181651161ff79157b5c2f494f4b5f7bbdc` |
| `tests/test_toolchain.py` | `d7c3d10c9907cb05cef56c62c1b4170aef0b1b1d6aa8f4b2703e5ed365860726` |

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
