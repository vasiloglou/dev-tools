# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Review phase 3 against the approved spec and P3.1–P3.12. Inspect the three Git views, GND baseline and override judgments, receipt semantics, plan lookup and coder-brief delivery for correctness and regressions. Use source inspection and benign data; do not develop or reproduce exploits.

## The change under review

The work from `7ade622` to the working tree at `820d0a940f82` with uncommitted changes. Its diff is `.planning/milestones/held-by-checks/notes/reviews/phase-3-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/held-by-checks/notes/reviews/phase-3-r1/diff.patch` | `908c8988b4114bf9dec878bbddb95db52a081d4285ced70e6d6fa81bd6235581` |
| `.devtools/components/COMPONENTS.md` | `df2f07b88782da0a085d236748f2d22a298e7131dabce42c98ca3ffb4eb6d475` |
| `.devtools/components/graph.md` | `308a4b9f32eea89bffefe66dd5061f270015a689a0b2fd4b141a92de4d049420` |
| `.devtools/components/modules/skills.md` | `ed1ad441c4963fde5b602387f0ec88b6065cd54b53708b4945ae4dfeb65779fc` |
| `.devtools/project.md` | `e1554bb72cdd8418689674d0c161ecab9d1f75de3de6fcea2fcb0090133c4dbe` |
| `.github/workflows/gates.yml` | `4bee3cc38fc1b725aa964c998f033c970b95c27e685856e78e9af1c3cdbb24f4` |
| `.planning/milestones/held-by-checks/README.md` | `8347d8f7e543ae876e127378fd4c237c0bc7c9a9c110f8e36eacaa886be90bd4` |
| `.planning/milestones/held-by-checks/notes/phase-3-corpus/check.py` | `5bdb1d2eb2367dbc9f7cbb28ea068361112fe690aa274f19966fc2ad632d457c` |
| `.planning/milestones/held-by-checks/notes/phase-3-spec-gate.md` | `febf044bbe3892418047b7ea639bad5330636edfcaed89dc013fe04e8f64dbc0` |
| `.planning/milestones/held-by-checks/notes/phase-3-spec.md` | `12db09e72517d2a767774952bd5bfe3259fe806c699ae7cd56d785ae61422333` |
| `README.md` | `e67bded8d16d8c66d42bc457aea4052a2ca5c90396f91abd4df3a4756b6c644e` |
| `devtools/PLUGIN_VERSION` | `0a6c8dc4148eed841498d2c2be544947a62f8f50c381b2e64bcd7ce40461cf34` |
| `devtools/ci_local.sh` | `f202e1a53bc2d15c4775873d91fb05420ad0f4e864041b751562bfcf6fe3fb62` |
| `docs/components.html` | `94c58b91933b4319b719fd5675e54485a55e5ec12dd9a2054c264e837316111c` |
| `docs/rules.html` | `86002acae15489371286e7caaf242ddde3cfb3a9c6bf41e33e332d9aa0f23249` |
| `examples/components-check.yml` | `6dd53e488aedf724e819d019f90002464674d751d1f47cd7b17e0459670911fc` |
| `examples/phase-project.devtools.toml` | `012aecff00570eda62cb13b099c1492cadc2fe84c29a6bff717fe5d7b37279a8` |
| `examples/rules-check.yml` | `18edada29b99ff3c22b8cecb437b1705527a01c0f977d751fd544d188f8f3943` |
| `plugins/dvt-milestone/.claude-plugin/plugin.json` | `aa1f6bff76841382b5a07d04225beae43661add14b5a0c1db3a9a0f81200dd74` |
| `plugins/dvt-milestone/skills/components/SKILL.md` | `be1cb8d7a6a3f7b37b14de3eb44150357907d06c693982e804a87acf3bb5dd4a` |
| `plugins/dvt-milestone/skills/components/references/rules.md` | `b027478e714a0bd1e8803a3d752e91d34b31bed53130d5b6c01f946548edef57` |
| `plugins/dvt-milestone/skills/components/references/search-rules.json` | `9e4d91223300d7042ea5e095cff90979b220d05f12855faa5d36057bf3bf3505` |
| `plugins/dvt-milestone/skills/components/scripts/components_index.py` | `f7ad2345ebe383aa924fb7106336a5825f95ee55b7f55dc0f614ce481f3af2ed` |
| `plugins/dvt-milestone/skills/components/scripts/rules_check.py` | `94a905b0596b655e848e52d8deeb20280196ee1b1754143026e3edd8f9891f3e` |
| `plugins/dvt-milestone/skills/process-phase/references/agent-delegation.md` | `820a8f256d3b5f3b9b10eae7482752b2f96620fae3802a027204c8266da65164` |
| `plugins/dvt-milestone/skills/process-phase/references/spec-note-contract.md` | `e356e3d61c9e6910e1641fe97d486ddf4b78686282ed8494d768c7023026a156` |
| `plugins/dvt-phase/.claude-plugin/plugin.json` | `1221d6c216fe0f18410acf8919f1c4be2ec3b3de790ea151dbcd32176f85dae5` |
| `plugins/dvt-phase/skills/components/SKILL.md` | `b38bdf5dd990e93fbbf6d1ddac2c081a98e12437e01ca469d61cf6bed5b090a9` |
| `plugins/dvt-phase/skills/components/references/rules.md` | `b027478e714a0bd1e8803a3d752e91d34b31bed53130d5b6c01f946548edef57` |
| `plugins/dvt-phase/skills/components/references/search-rules.json` | `9e4d91223300d7042ea5e095cff90979b220d05f12855faa5d36057bf3bf3505` |
| `plugins/dvt-phase/skills/components/scripts/components_index.py` | `f7ad2345ebe383aa924fb7106336a5825f95ee55b7f55dc0f614ce481f3af2ed` |
| `plugins/dvt-phase/skills/components/scripts/rules_check.py` | `94a905b0596b655e848e52d8deeb20280196ee1b1754143026e3edd8f9891f3e` |
| `plugins/dvt-phase/skills/process-phase/references/implement.md` | `ba1b25672d6838f25844ed0b929a9b940fa328dcc15f870afee128f7343de365` |
| `plugins/dvt-phase/skills/process-phase/references/plan.md` | `1590f7b0814152080bd4bf5d3fb74a0756e2806ad02b4d83ef85bfb569b41900` |
| `plugins/dvt-phase/skills/process-phase/scripts/phase_tool.py` | `1263d977f145a6f39f2e2d967d03d35b4631fcb9e54b67b034da76b65361ffb6` |
| `skills/components/SKILL.md` | `55c33be62e2bb8861a7ede86a32ff2482bd8d32edb181a44bc6687082285d363` |
| `skills/components/references/rules.md` | `93bb0875fdeb76d5873fddce28333cb22d9f3875957921bc2f41f4dec095df91` |
| `skills/components/references/search-rules.json` | `9e4d91223300d7042ea5e095cff90979b220d05f12855faa5d36057bf3bf3505` |
| `skills/components/scripts/components_index.py` | `f7ad2345ebe383aa924fb7106336a5825f95ee55b7f55dc0f614ce481f3af2ed` |
| `skills/components/scripts/rules_check.py` | `94a905b0596b655e848e52d8deeb20280196ee1b1754143026e3edd8f9891f3e` |
| `skills/milestone/process-phase/references/agent-delegation.md` | `820a8f256d3b5f3b9b10eae7482752b2f96620fae3802a027204c8266da65164` |
| `skills/milestone/process-phase/references/spec-note-contract.md` | `04cc2505ec39fcfbe6ec8a089d6269aa413b75225dc03ec4979b9454a8cfa76c` |
| `skills/phase/process-phase/references/implement.md` | `88804aaf3e20b53748fd4d8678f8e049d86644895cd854eb2daafb6258e20eab` |
| `skills/phase/process-phase/references/plan.md` | `544b1c5d47aac58b623fa0643cd32cfca9a145e50d97559ce82353b961137078` |
| `skills/phase/process-phase/scripts/phase_tool.py` | `1263d977f145a6f39f2e2d967d03d35b4631fcb9e54b67b034da76b65361ffb6` |
| `tests/test_ci_local.py` | `016cae7dcca07863d37d0758a8afc71ed431cb20ba2e4b92e3e8fd2a6be2806a` |
| `tests/test_own_index.py` | `8ce7a78a60e074ed9b2be99edc81523090f2cb5e157a05ea6c11a0bc6e5d5c62` |
| `tests/test_search_requirement.py` | `5a080fa209ebb2070a66e065c1b2cf8f43f9eff7d46a1767b4fd66e0ccc32d25` |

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
