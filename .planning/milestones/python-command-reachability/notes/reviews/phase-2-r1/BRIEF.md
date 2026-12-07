# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Can an argv or import binding become stale and then incorrectly exclude a reachable route or cite a handler? Inspect the pinned revision view and witness attribution as well. The driver ran all 205 selected tests and the phase replay. Use focused counterexamples to challenge the claimed behavior.

## The change under review

The work from `d7b1aeb1e4ae7aaef34b26deee242d9b8d73a1e3` to the working tree at `437c8b99c973` with uncommitted changes. Its diff is `.planning/milestones/python-command-reachability/notes/reviews/phase-2-r1/diff.patch`.
- new: .planning/milestones/python-command-reachability/notes/phase-2-reach-report.json (not tracked yet, so not in the diff: read it whole)

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/python-command-reachability/notes/reviews/phase-2-r1/diff.patch` | `98650a8470fdb320e34bf180b0f19c01b627e1c2e71407c102a2c3d58bb774bb` |
| `.devtools/components/COMPONENTS.md` | `49acff7afd6362c161c522ad4ed784759a4a32cfb120b6d7a5b7a28b36441f33` |
| `.devtools/components/decisions/9ba032387d4d4a2e8dbcc60ea1405f41.json` | `bbe6a08dffd50144a05dee50aa433654a7a3fa3a8ec032bb6edc3cb363a037ba` |
| `.devtools/components/decisions/cc9a7ef78698433faaeb9bf184fb4170.json` | `46d0433fc8ede9729f3cc2df3974f122b35ac0cb88afdabb1a075ce9f425c207` |
| `.devtools/components/modules/skills.md` | `efc2904fbdc6f619d3fb84f4170265e4d2932f8a08c02f23566deb10f0001663` |
| `.devtools/components/receipts/89ff4c2bfd0f4f1ca82f57b1fb2ca55c.json` | `ff5532133e1e429aa6ab3d414f4a37e4aaa2daf40c9fa26d300caf37810b7a47` |
| `.devtools/components/receipts/8cfe314aacd54b9f8f76bb170dc7728a.json` | `67572d0e6a6622aaeba135c51f34438ec6a1958569869c10550ad81867555596` |
| `.devtools/components/receipts/c2dcfa5ca81a4ad3ba30f5d12b739cba.json` | `51c71dd2eb542616c1ff023345700a6b071846a067bf18fdd3633ba570c867c1` |
| `.devtools/components/receipts/d70f830cb9ef4936a6277d181a07c2e0.json` | `08b96d36fb3f03a28c21186f6540c1c06858487d1bedc15af0ea931605f3356d` |
| `.devtools/reach-evidence.json` | `e464ccb16685408e4516e2f78f88523e48e6bd9f779a62e1c88359e0a15c300f` |
| `.planning/milestones/python-command-reachability/notes/phase-2-owner-ruling.md` | `d7a38ab84278bc2b0efcb9abc46b33bd64b6fa25e10fe9c976fb3dc858dd7e2d` |
| `.planning/milestones/python-command-reachability/notes/phase-2-reach-start.json` | `16c4f46936ba16dd6f677174b897ce8444ecc15f1ed9a8ebee1669dc48059c6c` |
| `.planning/milestones/python-command-reachability/notes/phase-2-spec.md` | `c6f9564baa2f775466137b1b42a364cdbe3859abfd9d439e90ecd60855e108a0` |
| `devtools/PLUGIN_VERSION` | `ffe4c459f2cc389b2bf1dc1081ac271fee8ee717797a4e22bd39707a3a7adbf7` |
| `docs/adopt.html` | `c622f37dc857d4fa717a71f67bfa5b7250d7f426f30450d579acc07a959d8ffa` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `88b4f5e678ddc99a2a0ddc154e2cccc276370e6a75877e16d63176915812391e` |
| `plugins/dvtm/skills/commit-checks/scripts/reach_evidence.py` | `dfa8f511902cbcb9af9ae316326b908362ffccdc472d1081a9e668f51434358a` |
| `plugins/dvtm/skills/components/references/reach.md` | `0d2aad790cab6c7d8739768289acdb25c118f7182e85895adc87d7a740dc074b` |
| `plugins/dvtm/skills/components/scripts/components_index.py` | `ade2f3ef95a3f2662e87dd7e69599e7342d5028b40da6ca7b0ceb99e17c041f3` |
| `plugins/dvtm/skills/components/scripts/python_reach.py` | `83db264970c6448913c880f5ad7b4999baabfdebeb28c51e57790307a5bb79ce` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `69bfc565571a236938c33f2f993043d95db6a79f19af22392d993f30fe67c643` |
| `plugins/dvtp/skills/commit-checks/scripts/reach_evidence.py` | `dfa8f511902cbcb9af9ae316326b908362ffccdc472d1081a9e668f51434358a` |
| `plugins/dvtp/skills/components/references/reach.md` | `0d2aad790cab6c7d8739768289acdb25c118f7182e85895adc87d7a740dc074b` |
| `plugins/dvtp/skills/components/scripts/components_index.py` | `ade2f3ef95a3f2662e87dd7e69599e7342d5028b40da6ca7b0ceb99e17c041f3` |
| `plugins/dvtp/skills/components/scripts/python_reach.py` | `83db264970c6448913c880f5ad7b4999baabfdebeb28c51e57790307a5bb79ce` |
| `skills/commit-checks/scripts/reach_evidence.py` | `dfa8f511902cbcb9af9ae316326b908362ffccdc472d1081a9e668f51434358a` |
| `skills/components/references/reach.md` | `293c1dd901d0d18c2499d51dd4859df05c0e2e62d56c4f3b8e1ef95325107bb1` |
| `skills/components/scripts/components_index.py` | `ade2f3ef95a3f2662e87dd7e69599e7342d5028b40da6ca7b0ceb99e17c041f3` |
| `skills/components/scripts/python_reach.py` | `83db264970c6448913c880f5ad7b4999baabfdebeb28c51e57790307a5bb79ce` |
| `tests/test_reachability.py` | `15cef4471963bfe313e65f65f76c1f89ff9b9120ee853ed21b2d7c5123932d36` |
| `.planning/milestones/python-command-reachability/notes/phase-2-reach-report.json` | `0805cf179ffd6c149fb33a6dd633156def80614f6e432f02ea4c5de133eac46a` |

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
