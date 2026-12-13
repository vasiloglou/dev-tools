# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Try to refute provider replacement, partial upgrade recovery, old release ownership and mixed delivery preservation. Inspect dangerous misbinding, path and authority drift, conflicts and legitimate inputs. Use only read-only local evidence.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. 8A Each pinned baseline can advance into each compatible client, workflow and provider cell.
- C2. 8B Rebinding preserves unrelated user files, native records, pending work, approvals and settings.
- C3. 8C Mixed takeover still works, conflicts refuse before writes and an interrupted update is recoverable.

## The change under review

The work from `1997b87f` to the working tree at `3ace0a6969ba`. Its diff is `.planning/milestones/plugin-feature-parity/notes/reviews/phase-8-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/plugin-feature-parity/notes/reviews/phase-8-r1/diff.patch` | `eb7bfb47ff187996e7eac15f2a3c8d606957b76c535b89a20b7da10fa76428eb` |
| `.devtools/components/COMPONENTS.md` | `693618aa8095e2dac2f5acf041ad8b95cd1849a1536e7d311d4189d18163e1a1` |
| `.devtools/components/decisions/60c3b2d73af3481bac2c45ffb65e69cb.json` | `1a37c43649a72907ec1ed2fd1829be5831bbb75045ed276d11b598b0f129fe71` |
| `.devtools/components/decisions/8bb16ac25c8f465bb55ec2df33d92024.json` | `357767fb3c577fdbcfb858c778cf65b6b03007daa992def0311c3af9fe0264e3` |
| `.devtools/components/decisions/91af5c5d7d5a40ed9cc7192337803408.json` | `694efa535a0157f4a56cadf84d558f4ed4ac23f884f215f2d1db94ac6bf5a35a` |
| `.devtools/components/decisions/d78cbde37c18419ea7e5fa6136b55bbd.json` | `1321770b6fd7697c05f9ceebb1bbebb2108c534a8dff26c49ad395f49b271a2a` |
| `.devtools/components/modules/skills.md` | `17f9f1c26a717ffc644f0ef63ffaefb4f2baef4e487238ee200951bfc66cbf2c` |
| `.devtools/components/receipts/157df1b9459a4da7b86d744e8014d691.json` | `710f5ab7f7257e70dd544c172404157db0dcd66f47db1c21b617f4c10f3d4fc9` |
| `.devtools/components/receipts/31e3b0520ee54aa2a4441d3fc9076b00.json` | `c3c5590b2d69131c0a910789a82ac8ddf0e063bf52f816210d91dd25803077d1` |
| `.devtools/components/receipts/3b78d2ecd5304edbbfc5dce9ee761229.json` | `26a3b20c5ff4ffccb1952a2f033791af5a9a3570ed722c4df260cf5ad582d65b` |
| `.devtools/components/receipts/5b96280094584fafb09b5d5234a45239.json` | `1e7fb8f81514edcecddaf9d1e26a9293524d05c323bec1ee2e784df62636a43c` |
| `.devtools/components/receipts/657ea3a773a04e6e8b6b4ad1fe988c33.json` | `a28196035a19799f718c0b0a07ca037b9fa63e5ad9c0f9f95bc124685211f8ee` |
| `.devtools/components/receipts/67749a0081664021bf03cbbf673845d7.json` | `01aaaadc435cb9e01ae02e2e02470227553f3e24e950501b2369ef85c9b390e4` |
| `.devtools/components/receipts/6a4be5aa44a74b69a51c3dcb0fafca03.json` | `865278fd7771585335600922582d2b9ee91bed2dc3f30a249451ffa37deafe5b` |
| `.devtools/components/receipts/7b9866f9cd6e45b9baf8a9e395773d37.json` | `bef6d88d7e39b6e7e090a9ea6656509160de2dcfb9fecf7aa06aa8fb7e4ccdda` |
| `.devtools/reach-evidence.json` | `d5bf9644f2838d8b913bf8f6a692277fce4493ee503315af84e4ec078ff0d199` |
| `.planning/milestones/plugin-feature-parity/README.md` | `7a6647aae856a5a1cc7bd3b35e56b7fdc8c4f64469dd77f51e99058d717ea093` |
| `.planning/milestones/plugin-feature-parity/notes/phase-8-ruling.md` | `9b77fddbd2bd198cc322e8c91af9bc217d8087d9ef944e2201b87c720cbf6683` |
| `.planning/milestones/plugin-feature-parity/notes/phase-8-spec.md` | `3c845a56db6dcc8796bf419dca3d6862e29211f100dcef3d2341eb6a7b107b49` |
| `.planning/milestones/plugin-feature-parity/notes/phase-8/component-review.md` | `eb51819b8e8bd6c0df7cb8a4de442a3cc277ec0b617a768862ff6a52ec724143` |
| `.planning/milestones/plugin-feature-parity/notes/phase-8/initial-tests.md` | `8614cb02f5fb1f01d301ea7c832db7351d05be26f9f241c187a325c4e3ee9365` |
| `.planning/milestones/plugin-feature-parity/notes/phase-8/reach-start.json` | `ab627611b6c6c668052690215a200183ac8320f59d15f0327b03d898d05e12ec` |
| `.planning/milestones/plugin-feature-parity/notes/phase-8/readiness-initial.json` | `dde302ebaa9776d6a2ac8426d2111b17f7ae2701c524ae15e5085496d4a0768b` |
| `README.md` | `8805d4050c238894eec55b16f8ac4b9031a61cb5f350830366d8f31fcfbafdd0` |
| `devtools/PLUGIN_VERSION` | `a2360447b0685602375f211322ff397b0eb8be1d291f4c95173fccb189d19175` |
| `docs/adopt.html` | `b6c19667c1d5955cfbf1b261113363f1d66674f09d046922ff4a401aa307c00b` |
| `docs/handoff.html` | `a5a98cb3461d05d275fe21a177262d027000afa8828b4618bba41f7ceb683b94` |
| `examples/milestone-project.devtools.toml` | `bdfe703700b90e15bf24bb218ec7e14a727f22b75b1023fe7f7fbd22745a0347` |
| `examples/phase-project.devtools.toml` | `ff5d4841110ef3c4aa1cf878f73c7cec360cb2ab6020b0592d6237b97af9ba20` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `3a16a618571b6fff60fbfd8e57390546b3f1e05d8f2261a4dccf48ef81206b32` |
| `plugins/dvtm/skills/commit-checks/SKILL.md` | `8fbd593603c34637db9da855610718e173e22a523078e7b267b16ca8560d8ac2` |
| `plugins/dvtm/skills/commit-checks/references/upgrade-prior.json` | `c6dd79725e3fdebb3e91b3feb11fe8e6c967558d4720abcdd0777a7845692a6b` |
| `plugins/dvtm/skills/commit-checks/scripts/reach_adopt.py` | `6486e8be13a8b1bf5152d87582f48728383eebddc4660d5c50b8469b18502efe` |
| `plugins/dvtm/skills/workflow-routing/SKILL.md` | `a76df55b43f11b972361b3b9ab7db65158b357456f0e9cc45cffa575d7787f08` |
| `plugins/dvtm/skills/workflow-routing/scripts/setup.py` | `dd07b5bb52a98737f5c066eb4e88265cb4ea8f347ddd6c295bca140078d43bf4` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `94f0696fffe49fcc5f90d98cf6745fb3ceb8c1f778b4dce5f12d933a9d43ec74` |
| `plugins/dvtp/skills/commit-checks/SKILL.md` | `dceb2920e5421015eb966412df7bef86ff12040189b4cd2115ace4d75171211f` |
| `plugins/dvtp/skills/commit-checks/references/upgrade-prior.json` | `c6dd79725e3fdebb3e91b3feb11fe8e6c967558d4720abcdd0777a7845692a6b` |
| `plugins/dvtp/skills/commit-checks/scripts/reach_adopt.py` | `6486e8be13a8b1bf5152d87582f48728383eebddc4660d5c50b8469b18502efe` |
| `plugins/dvtp/skills/workflow-routing/SKILL.md` | `ad3a0fc068d294699b5bd7a6d5a9ccbcc2cac6693bbe37951f6cf2899b7aaf3a` |
| `plugins/dvtp/skills/workflow-routing/scripts/setup.py` | `dd07b5bb52a98737f5c066eb4e88265cb4ea8f347ddd6c295bca140078d43bf4` |
| `skills/commit-checks/SKILL.md` | `9cedf256135c67dc497a946e51a33fe33d49cdcbede5546a4a865961831fb262` |
| `skills/commit-checks/references/upgrade-prior.json` | `c6dd79725e3fdebb3e91b3feb11fe8e6c967558d4720abcdd0777a7845692a6b` |
| `skills/commit-checks/scripts/reach_adopt.py` | `6486e8be13a8b1bf5152d87582f48728383eebddc4660d5c50b8469b18502efe` |
| `skills/workflow-routing/SKILL.md` | `ac975add8710453f9dc41f8772f67a44fef0c89b734ebc2be981769457d63b5c` |
| `skills/workflow-routing/scripts/setup.py` | `dd07b5bb52a98737f5c066eb4e88265cb4ea8f347ddd6c295bca140078d43bf4` |
| `tests/test_handoff.py` | `c65baca17f03d97a29d42ef8ae295f76f69a29137205bd0c699c3e8471ace9db` |
| `tests/test_reach_upgrade.py` | `a84680a905d5a5d52dab512707df2e121014b0e3ef6297da84ef0e424c75abc7` |
| `tests/test_sync.py` | `2c4198fb6abd2074886ea5f346cb4e7e5ebe6eef4f85450e9a6b69181bac8ffa` |
| `tests/test_workflow_routing_setup.py` | `5acae6ed7303f97dd35e6dfc7006adc6b6750a2f1f8c4a6e2912b9e43654f12a` |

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
