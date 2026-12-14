# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Which legal inputs or installed mutations would refute 1A–C? Inspect validation order, privacy, ties and exhaustion, both plugins, pins and test independence. Distinguish present comparisons from future authority.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. The pure bounded comparator validates every row and returns only the agreed labels, with no effects.
- C2. Nearest complete alternatives preserve correlations and deterministic order across all five actions.
- C3. Each provider and each entry path is exercised. A pair of permissive installations cannot evade the parity gate.

## The change under review

The work from `ab3a259ab5d5940510f351c4982ada16ea2a0d4e` to the working tree at `355cf23883db`. Its diff is `.planning/milestones/milestone-permissions/notes/reviews/phase-1-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/milestone-permissions/notes/reviews/phase-1-r1/diff.patch` | `fbb6e78893ca81061a0c60b68cd2a96cf76d561f3b7c13d59108efb4603f91c8` |
| `.devtools/components/COMPONENTS.md` | `84327de7bd6e4b9f6bd35b88887915de27c93d67a23a382ea72c9b21672dece8` |
| `.devtools/components/decisions/2226a2bcb01b482291ad4355ca16a2cc.json` | `8a15093bbb5b2455cbf96b4b105f927658a3d958333f29aeedc2f2900886cf8e` |
| `.devtools/components/decisions/b0f2c53a747040f99de476ff50759e0a.json` | `e2cfdd979f952de392958cb2627dcd9c3d64e8bc3a8998c07e4dba2e9882ee84` |
| `.devtools/components/graph.md` | `ce198740c68500a1668e454f3acaed7e97746f49a0155a0f4e706997006f167a` |
| `.devtools/components/modules/_root.md` | `4f2441ba1aa5048b5ca2172e901e5684a6594f91db8e18e59daa966c6430a5c8` |
| `.devtools/components/modules/skills.md` | `4ef6a9804aa753fd8b3a8ddde182f6fb7a8ddfc0ae1ef9e4157d3ba4049f61c2` |
| `.devtools/components/receipts/04a371f1f65f42cab27cf72490671e36.json` | `25e4846b7227ad5b1ebac03ef8738fd65d17f901caaf25aad95d578773aba9c5` |
| `.devtools/components/receipts/1d6a4ae2fd4a4fe48a529f0482896c51.json` | `653262bfb25909017ed2fd3f8292041d7d1e0ea399bb9188c9fbb317112f3c92` |
| `.devtools/components/receipts/1fa46674c4df4b298c9c8baf7a77bd44.json` | `fc4878242c06295b01e8aa05744bde982405796f6d5b041ba85fc0fb0d803ad3` |
| `.devtools/components/receipts/3f10a57a4d7b4c04888ea84b597e501a.json` | `967093f8ff10154d9b738b4c241ff80b7f617f40e6f8bb06a0649395fc12c79d` |
| `.devtools/components/receipts/578a310346ee427ebeb0df8ca112915a.json` | `0c4e71ed3f416563ea5ab0823e541e652609b004902a391306a1bfc51bf961d5` |
| `.devtools/components/receipts/8506c78bd8964cecb45e1409aad3c526.json` | `9908daf31b95201ead67c7bd45789e7dc60cb59c2205072c1e6b61c00deaacd3` |
| `.planning/milestones/milestone-permissions/README.md` | `cbd7ca9fbb12e2505dca25d1c950bca1d6cf6e6a8619812ddd0a8e094c2f0637` |
| `.planning/milestones/milestone-permissions/notes/phase-1-reach-start.json` | `aa7614865160deee008f176dd3f3fb5203a820bebc88c409c35fee30d1937162` |
| `.planning/milestones/milestone-permissions/notes/phase-1-readiness.json` | `e01f66d1b0f66dca7ffc4a23ac7e65d9c80b3fb040d5b9cf282ecefc3af68b37` |
| `.planning/milestones/milestone-permissions/notes/phase-1-ruling.md` | `2b6e9fc39f527fa26a99e29e53cd93959c4d56863036445d016f79b957ba519e` |
| `.planning/milestones/milestone-permissions/notes/phase-1-spec.md` | `b1adf99c51fc26bdfb5be41a0978fc0756a88e6d1547cdfd4522860f548d7ff7` |
| `.planning/milestones/milestone-permissions/notes/reviews/plan-r1/FINDINGS.md` | `c679a486dfd21f1991e77d310a00fb7aacd935dbc2857988c9d78c4db6806f5c` |
| `devtools/PLUGIN_VERSION` | `83d303e6b26d4650921ff1388729c76bb1397419877ffcf30cb403e2a5501421` |
| `devtools/ci_local.sh` | `06fbf016c0e7994cb67c3be4effa37483e36a0501ef332d71ee2f5d635094df4` |
| `devtools/plugin_inventory.json` | `5f7a389915d79336a09bb8707076fa6191407b0774b86b2f50811f91b0a666e9` |
| `devtools/plugin_parity.py` | `dafa0b25151d9a62933e3bc7c8b81d6e772ac3775a6cdf8e05a296121c2c0420` |
| `devtools/release_plugins.py` | `708abb799345b547a3a6253506af0cd1c8b0034f02aa5384c6bbf142c2f8f362` |
| `docs/milestone.html` | `d4114824e93460e5f386743c4833134334ec9ab2523ef6af56a01c5bb977f64b` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `4e8a37bbc2fd85777e8646e8b0ab8aa37268e5650f72f599c1d468ef9187a3d3` |
| `plugins/dvtm/skills/process-milestone-phase/scripts/milestone_permissions.py` | `db45398235a413165e6adb7c1b478f14f193c5f911cd43dc958f541656dcbe1d` |
| `plugins/dvtm/skills/process-phase/scripts/milestone_permissions.py` | `db45398235a413165e6adb7c1b478f14f193c5f911cd43dc958f541656dcbe1d` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `668475d9b7a14394c63b087b0095f1b432d536008f47d68e6933704455549c14` |
| `plugins/dvtp/skills/process-milestone-phase/scripts/milestone_permissions.py` | `db45398235a413165e6adb7c1b478f14f193c5f911cd43dc958f541656dcbe1d` |
| `plugins/dvtp/skills/process-phase/scripts/milestone_permissions.py` | `db45398235a413165e6adb7c1b478f14f193c5f911cd43dc958f541656dcbe1d` |
| `skills/milestone/process-phase/scripts/milestone_permissions.py` | `db45398235a413165e6adb7c1b478f14f193c5f911cd43dc958f541656dcbe1d` |
| `tests/fixtures/plugin-parity/cells.json` | `c86e1fa257b4c575f29b03bcec97d6e5d0d9671cb1cf7ee63e49075c2cb79959` |
| `tests/test_milestone_permissions.py` | `157a51f66228ee35464255f431e782e1fe8cc04ea4811617d92aea0f8e501692` |
| `tests/test_own_index.py` | `896d918ddcc40b15701833b675793ad4ac789d6e452316a1336d76ffb1e40af2` |
| `tests/test_plugin_parity.py` | `ed7c92fc45b6916283bfc43ecb9900341fceb34e517c730ffce34486b72e5fe5` |
| `tests/test_plugins.py` | `17a8ba34f49020262735e1ae7062b1fe2a24b86fcf3bd55e25c53c7a6403d749` |
| `tests/test_release_plugins.py` | `64eee8201a11ae52701e48d5e79b3786d4112753c98c13782522b149c79c24ae` |
| `tests/test_toolchain.py` | `f69c2681ea5fc2d08d5bfb54e410ff3df3bed28834a9e0cd4c67779733b0c72d` |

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
