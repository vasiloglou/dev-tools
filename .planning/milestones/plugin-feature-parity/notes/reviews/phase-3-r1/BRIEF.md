# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Try to falsify provider ownership and workflow preservation for setup, opt-out, repeated apply, doctor, intake and callback execution, including mixed and interrupted delivery. Identify any path to an unauthorized write or silently lost guard.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. 3A Both isolated plugins can configure both workflows through both clients with qualified continuations.
- C2. 3B Invalid roots, conflicting deliveries and wrong providers cannot write.
- C3. 3C Roadmap intake is read only and callbacks honor the saved workflow and current opt-in.
- C4. 3D When both plugins are enabled only the bound provider can configure the project.

## The change under review

The work from `1d41164f` to the working tree at `9086d6b5905a`. Its diff is `.planning/milestones/plugin-feature-parity/notes/reviews/phase-3-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/plugin-feature-parity/notes/reviews/phase-3-r1/diff.patch` | `45a774e323394049b239ef067c90b6bdec3c4b8b4c8d419ee88488363d6c5929` |
| `.devtools/components/COMPONENTS.md` | `c3b5822094026cacbf45b29b3ce0821ac0b10c5c95f7d27b73c1b49d610987fa` |
| `.devtools/components/decisions/171582ad32934de4b1060d4fdcd00339.json` | `4ae283a4d21947e3406b89b7467ff58ef291ccaee675551df8c7b3f41663b31c` |
| `.devtools/components/decisions/6cc7528d550946adaa10ddda03e3952e.json` | `b798a12f85ad13ea25b564cd15c39765ac7613bb045069e3981292cb4e1573d0` |
| `.devtools/components/decisions/d47c2dcc8da84263940426694b2b0d6a.json` | `e8d24fc697c28001dc4997a4bd823ee81c7541b6b4d83960fbeb8f3712e1b25f` |
| `.devtools/components/decisions/d6cfdaf403864f9c837ca3da5d9cc2d2.json` | `0e344a9c6d3f10f68dcf028f940ed4d92d8c9c39b3e447825d87c133a52b4f2f` |
| `.devtools/components/graph.md` | `0e3c8c55530243d5be4c0f1f388c41da6fd6257d9e0978ec859dadaad7398935` |
| `.devtools/components/modules/_root.md` | `4715a7ebde31732c227e5666e9a481fec01185af6a6bd51c81f5e7faf55becfc` |
| `.devtools/components/modules/skills.md` | `b35cb01321cbec1993adff6523bcd11b7de78f38f09c6b49263c6a4a60651418` |
| `.devtools/components/receipts/32f4b5a185914091ab0531530163e090.json` | `ef33c00614777df5c6e89b271e1dc08598e4fba20723816fd5c450c653940529` |
| `.devtools/components/receipts/33696fd3f1f148fbb267558f7860431b.json` | `7f551ea5eb3244abdac04439f2b28eb34a5d6e7c85a369ebcfcfd95d628d703b` |
| `.devtools/components/receipts/33c6278a0a1f487888037860ea2c24a9.json` | `c742eafa834405cd0540a72c80f64c5b012760ad79324f44b253f8cc986c635a` |
| `.devtools/components/receipts/5fbed31f2943478a8a6843300aab41ad.json` | `df59b20e8df6e14cbaaac471e8f5393183ab937a7100a3910f2cd9533abf3a81` |
| `.devtools/components/receipts/68d498d243b5493cbdf57726ddc19ef7.json` | `901fa7c0b4c5b4cc12063688780ff69fe51e55b7bd5fdd7699dd62b34ba454c3` |
| `.devtools/components/receipts/70843c6088774846b8d6073bf47e1594.json` | `5b086be4a41de373a0db6d14821ddb33b17bfc2997fcb37f1cc8773ce6b4b73c` |
| `.devtools/components/receipts/9c5256caf2514ceb8e58911ced4390c5.json` | `c4dc4b2351c889e7ccbf828f1ccae403e7a5cd3a42864d0f8f14297e420a34ba` |
| `.devtools/components/receipts/f9f503aefb1741d0a5ad3e3d77a43851.json` | `6e7d34bad06014d7747a146822a15bf6dfd11450992e61f44ff28a84e45f5127` |
| `.devtools/reach-evidence.json` | `c950888ff2b1d77950c653efb1e95e36dda19e605953ff82363509703cf15d46` |
| `.planning/milestones/plugin-feature-parity/README.md` | `15e1f79ca5670e2767837f03fb2118e7a066e47797e4076e03152f16c1d9b57c` |
| `.planning/milestones/plugin-feature-parity/notes/phase-3-ruling.md` | `c2780f9bb0c9aa34e379da56aa1167f520ef920cfe9f8b5c8fa880925afa2f8d` |
| `.planning/milestones/plugin-feature-parity/notes/phase-3-spec.md` | `63eba257971ce9328c40e31daeeb6cdc55de24139957fb0b75f679c12fb3afb3` |
| `.planning/milestones/plugin-feature-parity/notes/phase-3/component-review.md` | `da54729240fd36695d2c94fceb416e7043cacd808c9ccb518beeeecdde079146` |
| `.planning/milestones/plugin-feature-parity/notes/phase-3/initial-tests.md` | `2e6f9346fd2041055bc4fdd08904c7b8966c74e2cf1335270147b80ba850585e` |
| `.planning/milestones/plugin-feature-parity/notes/phase-3/reach-start.json` | `3ce27bde4533df0cbd6fafb4f558e9f489d18a208ff37779fb2c19f6e9a0b56f` |
| `.planning/milestones/plugin-feature-parity/notes/phase-3/readiness-initial.json` | `dde302ebaa9776d6a2ac8426d2111b17f7ae2701c524ae15e5085496d4a0768b` |
| `README.md` | `1f45eddb40eda37c6adf480061c700484ee8837d9fa4d230143036b28af027c2` |
| `devtools/PLUGIN_VERSION` | `3ab94c04d24986f3af288ba1cda2c0bbddbc5a89dff097182805f54578e1ea75` |
| `devtools/plugin_parity.py` | `aeced594de0156c71f82217a2c6c86593c365a62f7b588665e81d7ecc285028c` |
| `docs/adopt.html` | `a36bda7487a23bb4b034b58a1a629be16a6691e1c9cd7b6b331991e16852986e` |
| `docs/index.html` | `032f8a26e9f6071d3c5b8b12b1b04a13677f0177c67f149c15c7bcf64275bbb5` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `8540e489edeec8ed3211a10b9dfa5de72535589489715ab316e30c3293047b52` |
| `plugins/dvtm/skills/route-roadmap-phase/SKILL.md` | `2e6885f407c059def7d30086df3fe7902d56dba677a8e89e6282a86fa1f3e365` |
| `plugins/dvtm/skills/workflow-routing/SKILL.md` | `96ea3f9f7c8fe660c8366af0ac5e971fb5ddc8d5a140b4fc99b6a91910ad505a` |
| `plugins/dvtm/skills/workflow-routing/scripts/hook_setup.py` | `e13ddba65d721afd0caf61c00def919dab6072aae6fcd1743f4aaf62ec2debc8` |
| `plugins/dvtm/skills/workflow-routing/scripts/prompt.py` | `21cb16846b97ebad0ad6236f65c4428657095f85ccfb481bc021c166db6ab2ce` |
| `plugins/dvtm/skills/workflow-routing/scripts/setup.py` | `5c5a6abd712abd430fdd997f96550602a02eab9c36d0f05c65f8c70ccbf6720d` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `0d2d5581ae00aa44b3447d20799fed6d7bf40d0eb1a8d03f3d1341a1653259ac` |
| `plugins/dvtp/skills/route-roadmap-phase/SKILL.md` | `cc70650ceafad153cd89a68b1fd170ffc197510d4d0d6714704e080177f7cb1c` |
| `plugins/dvtp/skills/workflow-routing/SKILL.md` | `c8c364a2eb40d3a66a5e8a32976cdc8023d35d7472e948b5c113ae5f23e10e17` |
| `plugins/dvtp/skills/workflow-routing/scripts/hook_setup.py` | `e13ddba65d721afd0caf61c00def919dab6072aae6fcd1743f4aaf62ec2debc8` |
| `plugins/dvtp/skills/workflow-routing/scripts/prompt.py` | `21cb16846b97ebad0ad6236f65c4428657095f85ccfb481bc021c166db6ab2ce` |
| `plugins/dvtp/skills/workflow-routing/scripts/setup.py` | `5c5a6abd712abd430fdd997f96550602a02eab9c36d0f05c65f8c70ccbf6720d` |
| `skills/route-roadmap-phase/SKILL.md` | `a8cca91d1ec24c2da71fe2cb553322f97976c95e25e8204293028c37600acdb7` |
| `skills/workflow-routing/SKILL.md` | `b3ccfd67917ecccb2ffdadcd70d7eaa73546141607558126fc3b1edb7d76abda` |
| `skills/workflow-routing/scripts/hook_setup.py` | `e13ddba65d721afd0caf61c00def919dab6072aae6fcd1743f4aaf62ec2debc8` |
| `skills/workflow-routing/scripts/prompt.py` | `21cb16846b97ebad0ad6236f65c4428657095f85ccfb481bc021c166db6ab2ce` |
| `skills/workflow-routing/scripts/setup.py` | `5c5a6abd712abd430fdd997f96550602a02eab9c36d0f05c65f8c70ccbf6720d` |
| `tests/test_own_index.py` | `b500fc33ee41505cb39cb5899700bac7da202a799c38594f59b184b7f77d3b7e` |
| `tests/test_workflow_routing_guard.py` | `3073132c665c1e3fae430d4310b019ce2fbb70de39ac54d8847afb7f0acd45a5` |
| `tests/test_workflow_routing_hooks.py` | `6dfab915a96ad15a9e1eace97a729867f8f5f1446506446a2fc04944c78dd479` |
| `tests/test_workflow_routing_setup.py` | `1bf1ffe5b69438e583556c212b258ac1d774ed6b3c4a0df80b09106397b80712` |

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
