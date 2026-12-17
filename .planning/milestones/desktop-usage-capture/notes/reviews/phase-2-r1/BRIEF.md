# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Review the actual phase 2 diff for issue #172, starting with diff.patch. Test the qualified hand-off including revocation and a saved 01.1 selection, consent and distinction between native and controller evidence. Existing drive and advance APIs unchanged. The snippet executed against the installed adapters and a synthetic supervisor and peer. Ignore generated repetition. Judge the installed probes, tests and the actual instructions. State observable defects only, with line and realistic case. Each finding MUST start a new line with F1: then F2: etc exactly once per ID. No numbered list. Keep it under 420 words and finish with exactly one VERDICT: APPROVE or VERDICT: CHANGES_REQUESTED.

## The change under review

The work from `2f04b8a2` to the working tree at `f2959b7ae104`. Its diff is `.planning/milestones/desktop-usage-capture/notes/reviews/phase-2-r1/diff.patch`.
- new: .planning/milestones/desktop-usage-capture/evidence/phase-2/capture.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/desktop-usage-capture/evidence/phase-2/cost.json (not tracked yet, so not in the diff: read it whole)

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/desktop-usage-capture/notes/reviews/phase-2-r1/diff.patch` | `031d7a790d355d5069a7a15183e6d5071b96c45f2c4b82c4eaa8b85d89d5f7bb` |
| `.devtools/components/COMPONENTS.md` | `e684c108a97f22cb692717ee464f913e8b9039e18eaaf72dd55a21914e9b2ba6` |
| `devtools/PLUGIN_VERSION` | `55d8e46400836c0d7f6fe082cf9d9429520f459bb9b6488fce79744a61afee33` |
| `devtools/ci_local.sh` | `bf36f72fd30ddf0946f971978e5a04daf8769f34aea240fd8a63e9ae6356592f` |
| `devtools/plugin_parity.py` | `84438f72eede2d558036b41034ddf9b492986385444ed9c2004700286b19ee6b` |
| `devtools/release_plugins.py` | `bfea55299ab9945684ab2b464b0a51445dd999d783628ac18711432bfb6c5efb` |
| `docs/coders.html` | `e270eaba96b7ec3ada22310b7afd40aa5e7009ca997a25bb137779ddc524af4e` |
| `docs/milestone.html` | `72238fc86ae3e5d28ae42576971dc997482a496a2b174ea93ea1c6221e45848a` |
| `docs/phase.html` | `a47f845289beb4297fe9172a99f65a83feb95eedad38a48bc1b1de4c2a11eee9` |
| `docs/token-accounting.html` | `edcf5a0eb5434f59d6543e771e54d9a2747c9082cbfff91a7075a88b29bea8bf` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `a5b9f8f5e407d6ba014f259f90de03d08c7fac46531063adb9566d3f55d03fb4` |
| `plugins/dvtm/skills/coders/SKILL.md` | `15a12934f7597245a69647295daf3de7cb4889a0fc0daa601c768e3df3db61bc` |
| `plugins/dvtm/skills/process-roadmap-phase/SKILL.md` | `b6d66c1985d93bdbb578437d0da943b5b604f3fc58ed1c942e8ee65bd835b0f9` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `77b5c90e9492550ed67ed11429dd67bc447ac49688b5abfc706fefddb33245ad` |
| `plugins/dvtp/skills/coders/SKILL.md` | `821ab1e9be05c8087e717d85311adbaf0d23c00c9d9f0c2ea4cac3c45cc6f4a4` |
| `plugins/dvtp/skills/process-roadmap-phase/SKILL.md` | `bc16bfe5e68682aae1b6de8c5eece2ae2137367f8fcccf408b903c88d39ce754` |
| `skills/coders/SKILL.md` | `44c1bad062b095d0dd3ce360280f133d19395e3fdf4ff0710832606e2b4f87d8` |
| `skills/phase/process-phase/SKILL.md` | `1ed1c4dc2f818ef338f4023f1db53a530304f280a762be2ae6b2b07d0da7a841` |
| `tests/fixtures/plugin-parity/cells.json` | `96ec3a2af7a29d5e11ab293e1e5816389645457b02e47f3082fc49ed6df95282` |
| `tests/test_usage_journey.py` | `c2e363e47b17a9ee59e38db784bf39227135e5ed808be62d111ad186527fcf88` |
| `tests/test_usage_progress.py` | `0231186d810cb87e7cc77c2718424718cd981762242b32e5f2210696d0c69964` |
| `.planning/milestones/desktop-usage-capture/evidence/phase-2/capture.json` | `ad885790f7f28ab6a7945a89216f4dbc2b05cd81c4624477f691668671da7616` |
| `.planning/milestones/desktop-usage-capture/evidence/phase-2/cost.json` | `77a165782d23f857b6140e9e1b9daa77bcdef8954d0457b77ca3f12d18cdaef6` |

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
