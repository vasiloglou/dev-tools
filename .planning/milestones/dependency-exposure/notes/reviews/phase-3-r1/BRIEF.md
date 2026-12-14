# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Does the phase 3 diff meet the current spec and plan without breaking its consumers? Prioritize reproducible material failures. Inspect the scoped feature, test and documentation paths. Use read-only checks only. No other agents, no live services. Return a concise review.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. The two snapshots, track identities, candidate attribution and import witnesses are verifiable and exclude retroactive credit. Preview and admission behavior remain intact.

## The change under review

The work from `d840b9a43e20af88accaa7899a2023784f7c567f` to the working tree at `dce2d4773fe6`. Its diff is `.planning/milestones/dependency-exposure/notes/reviews/phase-3-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/dependency-exposure/notes/reviews/phase-3-r1/diff.patch` | `b4265bc605a771111e57e423ea407ff722d8777850933ca4a14372ad2a11513c` |
| `.devtools/components/COMPONENTS.md` | `8a1596701328654302599c395392035d8c9938439ec1a3d0e1848ed9c7a0249e` |
| `.devtools/components/modules/_root.md` | `b9b54c0bdf1f040f399b8d55e88fd9b44fcb9763c3853dc00968db51b51f04b1` |
| `.devtools/components/modules/skills.md` | `d3fc50146bc3eb796a4051a5b7e26929b8f27e1c776f5ada8ef348605302e48f` |
| `devtools/PLUGIN_VERSION` | `40c43ab8e7ce30cc40918279add8264f655245245092136cf31362f990100836` |
| `devtools/ci_local.sh` | `083f8eb8a622413175132e3db55d54851520324d1f74a551e5be050afb22a947` |
| `devtools/plugin_parity.py` | `e48ebd97164a3295d55be8f6de0de0bef9fc854297cb753d5d53cd1f9eba43ed` |
| `devtools/release_plugins.py` | `eca852e20cd00eb47204a131034011cb509b6259751064632277f51556b48f98` |
| `docs/dependency-exposure.html` | `d585949e8bf8b02d30de2a935f3751ca69b6e3b39fb07f8939e6f34e2ab32c0c` |
| `docs/milestone.html` | `93bb698efc85424f4abec70a45553aa6ee67726313c5b3bfccb989d4a1126776` |
| `docs/phase.html` | `8603aea0aca85ab27c126405a974ccfc5052d6725dae2875bb90be27b62bfb39` |
| `examples/dependency-exposure/README.md` | `189c160756defb199904be67caa70438d89dfdbd2387e97ff037770baab0cd9b` |
| `examples/dependency-exposure/compare.py` | `db56aec335c4a5dcb0553d53cd9836615a00da523edfcdfd81111b102b2d84e4` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `19e59db9954b5111cbb02818a971412446a97e6b5434a3d9c38ee66eed846a79` |
| `plugins/dvtm/skills/commit-checks/references/phase_tool.sha256` | `c35d40344327a2e1eb721312dccc0161b7247f844d569e83c8dc68ad83a33749` |
| `plugins/dvtm/skills/dependency-exposure/SKILL.md` | `1178b3fc0e17ef7715e05f2be0ed69aa1eadf9ba15df352997d745c2634ec315` |
| `plugins/dvtm/skills/process-phase/references/implement.md` | `b5f71a900650210765e7390802cc13bd1d20fd7b49916a077bfcb26ce697e1a3` |
| `plugins/dvtm/skills/process-phase/scripts/phase_tool.py` | `8cabc6db08acfff605068a2440b786fbdf37a9855188dcbf1a6d9a92757dc361` |
| `plugins/dvtm/skills/process-roadmap-phase/SKILL.md` | `f642aac95e1c057a8f497ef44a6b1e2686405a8eac393ebae507897968056267` |
| `plugins/dvtm/skills/process-roadmap-phase/references/implement.md` | `b5f71a900650210765e7390802cc13bd1d20fd7b49916a077bfcb26ce697e1a3` |
| `plugins/dvtm/skills/process-roadmap-phase/scripts/phase_tool.py` | `8cabc6db08acfff605068a2440b786fbdf37a9855188dcbf1a6d9a92757dc361` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `9ce17f085a30cdfc8580a4d963b424d751907cf7c2a83703956a22e396452f94` |
| `plugins/dvtp/skills/commit-checks/references/phase_tool.sha256` | `c35d40344327a2e1eb721312dccc0161b7247f844d569e83c8dc68ad83a33749` |
| `plugins/dvtp/skills/dependency-exposure/SKILL.md` | `0e8322dea547e4e2a1c2f454147d9b9db8e89c3d07f4896475b8e42868870325` |
| `plugins/dvtp/skills/process-phase/references/implement.md` | `318de8d397074fcf8b3a442a52de26f4b4c116cf5a0523d5923018f8faeafcff` |
| `plugins/dvtp/skills/process-phase/scripts/phase_tool.py` | `8cabc6db08acfff605068a2440b786fbdf37a9855188dcbf1a6d9a92757dc361` |
| `plugins/dvtp/skills/process-roadmap-phase/SKILL.md` | `2e582cd216f1fa2af3012557a20c39051a1cd18e056586770b7adb7b39b4aded` |
| `plugins/dvtp/skills/process-roadmap-phase/references/implement.md` | `318de8d397074fcf8b3a442a52de26f4b4c116cf5a0523d5923018f8faeafcff` |
| `plugins/dvtp/skills/process-roadmap-phase/scripts/phase_tool.py` | `8cabc6db08acfff605068a2440b786fbdf37a9855188dcbf1a6d9a92757dc361` |
| `skills/dependency-exposure/SKILL.md` | `5a6c6f80880b0cf56e741bf728334b4af2e3c214b2987f0c060ea295079f8ffd` |
| `skills/phase/process-phase/SKILL.md` | `ab7390da3d5c890793bd9ab659c90b53dc261b3fb89c98c402b46504dc46e7c4` |
| `skills/phase/process-phase/references/implement.md` | `976e7068735b7949c55db77fd5db1f3ec0e0823aa824bb266cc99ff57d66e8b6` |
| `skills/phase/process-phase/scripts/phase_tool.py` | `8cabc6db08acfff605068a2440b786fbdf37a9855188dcbf1a6d9a92757dc361` |
| `tests/fixtures/plugin-parity/cells.json` | `577bc61187701a748403fc2894a4d1820ba7f86c78dd62745292746c3423c25f` |
| `tests/test_dependency_exposure.py` | `af33d8001f588a0b2cb2a03bb3dc851d2364f394c52e0fa9c0eeda6835fc6b8e` |
| `tests/test_plugin_parity.py` | `3bd9ef2adc5eb0a271ff73cb25a901d8f9b539177c6e06a8afac46b91ba2e8e8` |
| `.planning/milestones/dependency-exposure/notes/phase-3-spec.md` | `802c506b9aa5b88ad7620daa4e35a79f2e5b3dfca298f751f20184a87df66f1c` |
| `.planning/milestones/dependency-exposure/notes/dependency-exposure-plan.md` | `c816323acef77976bf0adc5189303a024f1119fb02e6dcf2b6553a78c2cf7773` |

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
