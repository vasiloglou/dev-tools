# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Review Phase 4's installed phase, standalone PR and takeover routes. Prioritize reproducing a false green from missing phase history, expired waiver, forged checkpoint, untrusted candidate runner, or asymmetric cumulative obligations. Judge only this integration and use focused fixtures.

## The change under review

The work from `850bd4a` to the working tree at `850bd4a9e010` with uncommitted changes. Its diff is `.planning/milestones/python-safety-contracts/notes/reviews/phase-4-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/python-safety-contracts/notes/reviews/phase-4-r1/diff.patch` | `b709a8994c5b0a27ca84e282482a3f9b08a9d261eb95004f9b5e0c00d55be03a` |
| `.devtools/components/COMPONENTS.md` | `565af466f5f4053800a0158b9cefd77968062c578387207b77b4ed1830c07a5e` |
| `.devtools/components/modules/skills.md` | `8548eb9bf687a4681bdc5d781e70cff5994f65ee2a5d6abf44d12fdcf0a67c0d` |
| `.github/workflows/gates.yml` | `8ccae95ff74b85d5f6e23fbe51233c7f931577753b561020bd804e4d22ce0a38` |
| `devtools/PLUGIN_VERSION` | `75656623888449f8704e532ea43ff9b999b8b6b6be2751817885d4b833fa0a09` |
| `docs/handoff.html` | `fe456ab75988beabb656d1e3eee7b2a992fd7e5ca1e819df265b7d7e64b3441f` |
| `examples/components-check.yml` | `eab5651c247116768448210b75ceda6502afa587d7f88a3bd1d8446688d8ce85` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `4f09d7b1ed0cfc2136434b3b419555227d1be3ce9f4f59b712cd8b1151da692c` |
| `plugins/dvtm/skills/commit-checks/SKILL.md` | `0e04d9b2c92dd040dd1d894b4f6e43968f1f057c91fc9f3bdaadae93b92bc21d` |
| `plugins/dvtm/skills/commit-checks/references/components-check.yml` | `eab5651c247116768448210b75ceda6502afa587d7f88a3bd1d8446688d8ce85` |
| `plugins/dvtm/skills/commit-checks/references/phase_tool.sha256` | `a6e610c596b1557afb5287ae9b5d0e7fb2a401e8c864c70a7b4775c5defba6dc` |
| `plugins/dvtm/skills/commit-checks/scripts/check.py` | `dd595a58e2a300efc5d5c1cb0cb9b009c973ea7e7fd6fdaaf8a3dd93ad7b40df` |
| `plugins/dvtm/skills/commit-checks/scripts/python_contracts.py` | `282dab24eb0663d6ebda5f698cea041a21999315508ecdcb1dd1e32fe00516f2` |
| `plugins/dvtm/skills/dev-handoff/scripts/handoff.py` | `032e89c0e0ea110f90ca4fc53ecee327533add04cd0025d83e5e1cb67a2d52a9` |
| `plugins/dvtm/skills/dev-takeover/SKILL.md` | `480300e137213fb421ced8650e5bafe2fe9b1ef18237710655576fa7fc9ffaea` |
| `plugins/dvtm/skills/process-phase/SKILL.md` | `6f1c3aafe8eacfd7fec6f4fcaa05101950480e8bd4ef53c833a6a395f07a8618` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `9b5a38795a2a09e5e756193417e400f8c32428aaf3d8c8698d2a2a1a0d6ddeb6` |
| `plugins/dvtp/skills/commit-checks/SKILL.md` | `d49abd36a17554e52b490f8f5d3317f37b91bb59b45449a53aead5aa62e9c710` |
| `plugins/dvtp/skills/commit-checks/references/components-check.yml` | `eab5651c247116768448210b75ceda6502afa587d7f88a3bd1d8446688d8ce85` |
| `plugins/dvtp/skills/commit-checks/references/phase_tool.sha256` | `a6e610c596b1557afb5287ae9b5d0e7fb2a401e8c864c70a7b4775c5defba6dc` |
| `plugins/dvtp/skills/commit-checks/scripts/check.py` | `dd595a58e2a300efc5d5c1cb0cb9b009c973ea7e7fd6fdaaf8a3dd93ad7b40df` |
| `plugins/dvtp/skills/commit-checks/scripts/python_contracts.py` | `282dab24eb0663d6ebda5f698cea041a21999315508ecdcb1dd1e32fe00516f2` |
| `plugins/dvtp/skills/dev-handoff/scripts/handoff.py` | `032e89c0e0ea110f90ca4fc53ecee327533add04cd0025d83e5e1cb67a2d52a9` |
| `plugins/dvtp/skills/dev-takeover/SKILL.md` | `41d300855d242606e115158db8b713a24d49bdb1cdbee4c84cc156c995573421` |
| `plugins/dvtp/skills/process-phase/scripts/phase_tool.py` | `0e8b9d6df8183c6b5b8d4f7bc72da2d0aeecc59cfbbbb2d5236fcd1df2518100` |
| `skills/commit-checks/SKILL.md` | `6b5df3fb4807f604ca32ac5d055ea831217dce13f3b84ed40c646e28e2574002` |
| `skills/commit-checks/references/components-check.yml` | `eab5651c247116768448210b75ceda6502afa587d7f88a3bd1d8446688d8ce85` |
| `skills/commit-checks/scripts/check.py` | `dd595a58e2a300efc5d5c1cb0cb9b009c973ea7e7fd6fdaaf8a3dd93ad7b40df` |
| `skills/commit-checks/scripts/python_contracts.py` | `282dab24eb0663d6ebda5f698cea041a21999315508ecdcb1dd1e32fe00516f2` |
| `skills/dev-handoff/scripts/handoff.py` | `032e89c0e0ea110f90ca4fc53ecee327533add04cd0025d83e5e1cb67a2d52a9` |
| `skills/dev-takeover/SKILL.md` | `9d758c9d515a728a5886e9de97063feabf4a3760d1f58d151039e48fadb79dc8` |
| `skills/milestone/process-phase/SKILL.md` | `8241264cad144365fc2b4ccc80f0447ec37213395ced810542df8b66bf675761` |
| `skills/phase/process-phase/scripts/phase_tool.py` | `0e8b9d6df8183c6b5b8d4f7bc72da2d0aeecc59cfbbbb2d5236fcd1df2518100` |
| `.planning/milestones/python-safety-contracts/notes/phase-4-spec.md` | `ee2fcf5a938bad6ce81396e3ccad8153ed0b9f12943698f54dfc8d04b81f2fd9` |
| `tests/test_python_safety_workflow.py` | `ac0dc91e5ca1288e9192c290916db8376f0fe23fbee59ab63e14ac152e127179` |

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
