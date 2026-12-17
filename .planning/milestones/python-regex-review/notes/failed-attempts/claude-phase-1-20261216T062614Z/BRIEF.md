# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Try to refute C1 against the phase 1 spec, approved corpus and the actual diff from the named base. Look for code fitted to its examples. Give the smallest legal counterexample missing from tests for each finding with expected and actual outcomes, file and line, impact and reproduction. Check the real installed paths, trust boundary, inventory history, supported Python binding and argument forms, cumulative and staged results and exit composition. Stay read-only. No test execution on this Mac, other agents, network, or reading private files. List findings as F1. etc., state what you challenged and any residual limits, and finish with VERDICT: APPROVE or VERDICT: CHANGES_REQUESTED.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. A same-change inventory edit cannot authorize new Python regex calls. Only the independent target can approve the exact literal and count. The proposal cannot select its own runner.
- C2. The selected-index and cumulative comparisons enforce the approved decisions, history and result priority. Both plugin providers, sync and upgrade deliver and check the same behavior.

## The change under review

The work from `a3e35e04ca09ddc5e83d0a2255cafbc094016f10` to the working tree at `bf3c23c6b232`. Its diff is `.planning/milestones/python-regex-review/notes/reviews/phase-1-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/python-regex-review/notes/reviews/phase-1-r1/diff.patch` | `d6affa93049771b81ee3eb9fcddb1e6558cd1627a164da16b27b3d5506e47a9e` |
| `.devtools/components/COMPONENTS.md` | `cb318a3416d9356e9928cee3ff495608c93fccc2d2252bf428ddac80011811bc` |
| `.devtools/components/decisions/41d0e2250f3141f68a0e15696ad75d2d.json` | `9049e3dc1b5fed318bdf05284c19ff18f772e204bc9c4371290a032af3c53668` |
| `.devtools/components/decisions/6d9a3bd182fa46d98950bf8e4c0cf87d.json` | `e1f88720e139ffcff2d553f98e01448af700f74c57a384b12ab8036367b3474f` |
| `.devtools/components/decisions/e0ac6d50f58744afa99953291b02a5f9.json` | `0aa688319044d46ade1f2d6f06cf3c961b7417034aac91f3546d24939d471e65` |
| `.devtools/components/decisions/f3e328d0f4244f6e8d673b610a21f91b.json` | `f08aeddccc373aa93593be629ce96a5562636f72527bd99d550926c8c0203da0` |
| `.devtools/components/graph.md` | `32f5196d27669f54f49a70718da244014275ca153b027668027dc6ee03470a92` |
| `.devtools/components/modules/_root.md` | `6ce8cb67ca9699005fda9186084ddc6dd918bc2139342e332863eaa63d429e10` |
| `.devtools/components/modules/skills.md` | `e0616af79fd73daa232dc46812a1b22f2364bdff96797bddd4111216d0733c38` |
| `.devtools/components/receipts/1510873bddbb409592f21a672bf57bd4.json` | `1893d34096ec758c10304f2781edf501003641d51d1bcbaad14404db4f7775c0` |
| `.devtools/components/receipts/2905efdd2589460ab71871baaf22607f.json` | `6475c6c67a69b6b51828038850d8976aab1621abbfe26efabbc3b255b75a5606` |
| `.devtools/components/receipts/4ab9c576bd3e49bdb4db89d5c7f0531b.json` | `7345903c3ff5c3ead4ac5f35a62176e9778fefa21af8259fa90d81c593965657` |
| `.devtools/components/receipts/a8e4a89936b843828259de4a0374e085.json` | `a909ea2836c7f8723d0a6305a063edf7241d44118d456fc305fc5cf29c1a86de` |
| `.devtools/components/receipts/b4138d307b8d400cb879beb084b4b567.json` | `e9a7c9268477bf3132b0bca34c74f65af143f4aff51cf4eb62402a1d6ec3cebc` |
| `.devtools/components/receipts/c8828002640b4ec0bc32974bffe1e731.json` | `2ea67a51cffa292d0772edd3b187b7b0ac82d320700d5719d4cb2c6a72401e43` |
| `.devtools/components/receipts/cca03201939a45b8b172ce46281c4366.json` | `f9565eaabcbe5a765c69737f71fa8704b06ce6f218363b37f3b3f795474a1528` |
| `.devtools/components/receipts/f92c9fa2b3a947908ed80248246e10aa.json` | `2de868fe50adce8546a12c654f24a3ec3b3dc2f4edf25dfd726712d66ff62a37` |
| `.devtools/reach-evidence.json` | `6a3f8c75783c3cf17bbd3798e550b00e4d1f37bf90e18ab13fdf361fc6762c42` |
| `.planning/milestones/python-regex-review/evidence/phase-1/mvp.md` | `e82991b34e638242c9692479359fac98d6ce4775b0a223583376043e9973722e` |
| `.planning/milestones/python-regex-review/notes/auto-intake.md` | `a4c07d770d455ea931f349b5b38a6b8d44014631d4c40268f65e16830e8887a5` |
| `.planning/milestones/python-regex-review/notes/phase-1-REACH-START.json` | `7a573c7067b65bea757c4e96e702e00456b93816b39e1aab7e0d95c818ac1887` |
| `.planning/milestones/python-regex-review/notes/phase-1-approval.json` | `b5c72c32713b6c80a68cbdf7d7004282881593eff8ca907eeacc4ab184a45e4e` |
| `.planning/milestones/python-regex-review/notes/phase-1-progress.json` | `931a9d28678660d728717a1e638e6aae40ad23d3d63b8929df3a40d9c0471c5e` |
| `.planning/milestones/python-regex-review/notes/phase-1-ruling.md` | `1ce8bef6cc36b057d75dd3a3eedc4e3cef1b99d46e076f18856f3a6a43b65665` |
| `.planning/milestones/python-regex-review/notes/phase-1-spec.md` | `adb90d062fa0de6799cf868ba3edb5a25476676f6ed8a59dbc95254d66200d38` |
| `devtools/PLUGIN_VERSION` | `4d10f78def1356585ecaae965e823e499cb0fc11ffe03aa5cb54c9ac41c8a0a5` |
| `devtools/ci_local.sh` | `07060a557b3e28f4c14b15e087e74abe4a619b21c1bc04e71ee553f646d3f3f9` |
| `devtools/plugin_inventory.json` | `11d4bba8ec525fa690b7e95afbd5a84fbdc39004e4417b007b3954090dbf18c0` |
| `devtools/plugin_parity.py` | `8e3c9f230b6a6e164855783cbe607bb79bd3df8da7f86babf931302593da1e6e` |
| `devtools/release_plugins.py` | `e61fded9f34e2ed5536e282dd195e3253eb3d9b5473df87cd9770d40a849d898` |
| `docs/adopt.html` | `5994a2ea2970e715473df45336d8362395a5fba2b5ed110941a2bbd78591ab8e` |
| `docs/rules.html` | `d7c83ce1640c73eaaaa3c70f98c978fb701ba2d33a415149b642ae4a0125f4f5` |
| `examples/components-check.yml` | `c0489971665ba47eb98f49305f48cf8c0a27697dd990aecbb6d53342b7b6c8e8` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `9498065970c42d3283073e783bcc93a2fb67dba4afa5c716dc3019a68e8e86d8` |
| `plugins/dvtm/skills/commit-checks/SKILL.md` | `19350facdb697d006628d03490a6386eb5de49bc87b2bfee21b4b684702c0f5c` |
| `plugins/dvtm/skills/commit-checks/references/components-check.yml` | `c0489971665ba47eb98f49305f48cf8c0a27697dd990aecbb6d53342b7b6c8e8` |
| `plugins/dvtm/skills/commit-checks/references/upgrade-prior.json` | `36d496674c8e37a09e206aa08f3d7cee24aa482b4ae90130771e6a2ef1f79fc6` |
| `plugins/dvtm/skills/commit-checks/scripts/check.py` | `3c2fd6c27750a21c9b276df4471ef73a6e6416c925d45c02317e6cbc27481cf4` |
| `plugins/dvtm/skills/commit-checks/scripts/install.py` | `6f65aaac88f0c210e907c6664b027591e35c42a2f1035fa3b123f978e66d93ca` |
| `plugins/dvtm/skills/commit-checks/scripts/regex_review.py` | `7912b3651b6c510deef5a3539c0a6ef55b702a4901f41dc608b4597e0eb5c3c3` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `3344dd54e73fe380ddfc9fc0cdaa0cea3ecf4ae85b989fe697db6f2e13bd3173` |
| `plugins/dvtp/skills/commit-checks/SKILL.md` | `1badb718edb530b4f51d4162039db36a9bf27d99e60f72460e583d1d198e7b00` |
| `plugins/dvtp/skills/commit-checks/references/components-check.yml` | `c0489971665ba47eb98f49305f48cf8c0a27697dd990aecbb6d53342b7b6c8e8` |
| `plugins/dvtp/skills/commit-checks/references/upgrade-prior.json` | `36d496674c8e37a09e206aa08f3d7cee24aa482b4ae90130771e6a2ef1f79fc6` |
| `plugins/dvtp/skills/commit-checks/scripts/check.py` | `3c2fd6c27750a21c9b276df4471ef73a6e6416c925d45c02317e6cbc27481cf4` |
| `plugins/dvtp/skills/commit-checks/scripts/install.py` | `6f65aaac88f0c210e907c6664b027591e35c42a2f1035fa3b123f978e66d93ca` |
| `plugins/dvtp/skills/commit-checks/scripts/regex_review.py` | `7912b3651b6c510deef5a3539c0a6ef55b702a4901f41dc608b4597e0eb5c3c3` |
| `skills/commit-checks/SKILL.md` | `73258b630ff22443067da134414191e1e50ad95d7ab05259ace0acb6a2173b1f` |
| `skills/commit-checks/references/components-check.yml` | `c0489971665ba47eb98f49305f48cf8c0a27697dd990aecbb6d53342b7b6c8e8` |
| `skills/commit-checks/references/upgrade-prior.json` | `36d496674c8e37a09e206aa08f3d7cee24aa482b4ae90130771e6a2ef1f79fc6` |
| `skills/commit-checks/scripts/check.py` | `3c2fd6c27750a21c9b276df4471ef73a6e6416c925d45c02317e6cbc27481cf4` |
| `skills/commit-checks/scripts/install.py` | `6f65aaac88f0c210e907c6664b027591e35c42a2f1035fa3b123f978e66d93ca` |
| `skills/commit-checks/scripts/regex_review.py` | `7912b3651b6c510deef5a3539c0a6ef55b702a4901f41dc608b4597e0eb5c3c3` |
| `tests/fixtures/plugin-parity/cells.json` | `5462d9ad60616f605c72b47449ff9f5b12ebc2f28b3ca057d905609bc5062125` |
| `tests/test_commit_checks.py` | `eebee492d7da38cabf7666f4d4bbb3fc48067f6e7174967966a090bcc88f79de` |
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
