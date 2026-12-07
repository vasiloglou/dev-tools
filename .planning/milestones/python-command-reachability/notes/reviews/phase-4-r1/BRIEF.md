# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Do the actual context and GND limits report only supported evidence, and can the join misattribute runtime or static results to an incompatible invocation? Check a neighboring counterexample, the incomplete-engine path, and preservation of the typed legacy verifier contract.

## The change under review

The work from `b477376bca99317aabebae86ab4f3833274fd24f` to the working tree at `abcf14cd19a0` with uncommitted changes. Its diff is `.planning/milestones/python-command-reachability/notes/reviews/phase-4-r1/diff.patch`.
- new: .planning/milestones/python-command-reachability/notes/phase-4-reach-report.json (not tracked yet, so not in the diff: read it whole)

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/python-command-reachability/notes/reviews/phase-4-r1/diff.patch` | `2ea9312201dfb26bb9f14f404db34230f47ae09c4c934e622030616fb4c8a59d` |
| `.devtools/components/COMPONENTS.md` | `de870dac8e2916aa9237b866820b11f471d6252153b4cc29605baa9b379c0150` |
| `.devtools/components/decisions/c7992c6dfe364e5b958e8ad2ca873048.json` | `4d21a5cb3f16bd5620cb4cd761e0e5f083f5970ec146f28b0792905d849ff70a` |
| `.devtools/components/modules/skills.md` | `c3ec398b45f59054a0b7e05410b29c69f60b4e0fe9b8fca891c2832e4bd7057a` |
| `.devtools/components/receipts/941235ab850a4650810efb7e119929de.json` | `7771aee349d977e4f1c778cdacb16adf86e98f6e03375a378609138bdcba3623` |
| `.devtools/components/receipts/daeb841fa9a74d1ab4b87a8390af2167.json` | `e847fefb824f8c564245fcdcbc593e7a8063b317c1e4216d8fea9cab35584755` |
| `.devtools/reach-evidence.json` | `1d8f96d1f0a71ab08b65dc1f0745058d6349c31fc0fbdc4f5f68d03b81ceba63` |
| `.planning/milestones/python-command-reachability/notes/command-corpus/answers.json` | `8e9fbbba2d7b9bd50288dbd5e414115b1fe27af96420f7d6d54b75c37e4ed2ac` |
| `.planning/milestones/python-command-reachability/notes/command-corpus/project/src/paper/cli.py` | `67e915ccd2feab727611e5fcd87746e0b3e9ba8f5a0ba8c8d25429724a2747b5` |
| `.planning/milestones/python-command-reachability/notes/command-corpus/project/src/paper/mixed.py` | `acccfe9426c74a56b2236c12a22753843485b29b273cc41a588881a523983eb7` |
| `.planning/milestones/python-command-reachability/notes/command-corpus/scenarios/mixed.json` | `818413ed2fdca2c5c06bb8a0bb3e5a8abc04df74467448f5d27ab24d9ac4bfec` |
| `.planning/milestones/python-command-reachability/notes/phase-4-owner-ruling.md` | `2dae6946768f1ed53d84a1e3add2b2ddfa6adbbd31e35717e685d2aa27197488` |
| `.planning/milestones/python-command-reachability/notes/phase-4-reach-start.json` | `050048c570b61fd2745d357429a6bf3037aa784d6c6acc0f5c5ff5f4388ccd82` |
| `.planning/milestones/python-command-reachability/notes/phase-4-spec.md` | `5b8078ac5d3aa252755324e448a43b17a6fe0d2d13084e67a08b20a8ce236eb3` |
| `devtools/PLUGIN_VERSION` | `5672c133cd7ac65929e3ab42718933f17039e499352f0b533f9977747fd851fe` |
| `docs/adopt.html` | `cd2ae8dd4561164892a50d6b8f46a5d03d7b52672a5ce5c8aa187bf05a617d9d` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `7d360070d7a4b6470b91f411a55285fd88e02c013a60f18d9340c0c6606ab2e7` |
| `plugins/dvtm/skills/commit-checks/scripts/reach_evidence.py` | `c17aec7ce23809a8165851db011b00475489a9a5602cc4898e63879786215a8f` |
| `plugins/dvtm/skills/components/references/reach.md` | `2b66d3801f3112f8f3cb3838c72bd6b1913cbb22472de8dab2560fd761b51f3e` |
| `plugins/dvtm/skills/components/scripts/components_index.py` | `088742cbced4235fa2d3eb325c4d63c9f10d2e07c44e98936701a224219f796a` |
| `plugins/dvtm/skills/components/scripts/python_reach.py` | `d71428732a480ecc559d10addc12d1c0417ac6c4ef7056cd28e0c7e200920d01` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `1085502cd644482eff9408b50623e79748f7817b42bec5c15dc099529e38b5a7` |
| `plugins/dvtp/skills/commit-checks/scripts/reach_evidence.py` | `c17aec7ce23809a8165851db011b00475489a9a5602cc4898e63879786215a8f` |
| `plugins/dvtp/skills/components/references/reach.md` | `2b66d3801f3112f8f3cb3838c72bd6b1913cbb22472de8dab2560fd761b51f3e` |
| `plugins/dvtp/skills/components/scripts/components_index.py` | `088742cbced4235fa2d3eb325c4d63c9f10d2e07c44e98936701a224219f796a` |
| `plugins/dvtp/skills/components/scripts/python_reach.py` | `d71428732a480ecc559d10addc12d1c0417ac6c4ef7056cd28e0c7e200920d01` |
| `skills/commit-checks/scripts/reach_evidence.py` | `c17aec7ce23809a8165851db011b00475489a9a5602cc4898e63879786215a8f` |
| `skills/components/references/reach.md` | `8dd657b8d181228f3c64a876c32aa2ddc7a2be32fd9656cd8e946b56819c1650` |
| `skills/components/scripts/components_index.py` | `088742cbced4235fa2d3eb325c4d63c9f10d2e07c44e98936701a224219f796a` |
| `skills/components/scripts/python_reach.py` | `d71428732a480ecc559d10addc12d1c0417ac6c4ef7056cd28e0c7e200920d01` |
| `tests/test_reach_evidence.py` | `e60e3ab6f6649ffd23fb93cbd97138b570ef12010caead919c98ab463ff83047` |
| `tests/test_reachability.py` | `d12447b85b3db5c889c5af776570dd957c2a062548f3b87a2d9f6ef70803b5ea` |
| `.planning/milestones/python-command-reachability/notes/phase-4-reach-report.json` | `3ab04ea5ce74c0afb6567a7b3d3f7e8bf18790210f4df0d18960281be9cd3959` |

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
