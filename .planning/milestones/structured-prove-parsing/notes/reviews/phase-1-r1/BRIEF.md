# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Try to refute the phase 1 spec on the clean dev-tools diff. Inspect shared phase_tool.py configuration tokens, validation, document reuse, pin attribution and command integration. Check trial paths, wrong allow, unsupported syntax, compatibility, test coverage and parity. Identify concrete file and line, reproducible input, expected versus actual impact. Assess refactoring and state exactly what was visible and any truncation. Markdown blocks and remaining evidence validators belong to phases 2 and 3.

## The change under review

The work from `2a2b0681780d537b6d8469f2ae1f72d27576fbc0` to the working tree at `247aa6214fc8`. Its diff is `.planning/milestones/structured-prove-parsing/notes/reviews/phase-1-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/structured-prove-parsing/notes/reviews/phase-1-r1/diff.patch` | `6e30485415f625e67ceda30c20314136bc576a1ef2c6cc8df9e2240eb3901478` |
| `.devtools/components/COMPONENTS.md` | `dc8e860c4db74ad8f84e41aaeea25d820055401a25bc16a96aafdd46f2090c61` |
| `.devtools/components/modules/_root.md` | `aebaf01456bcfd97597c8ea903a4939fa04ae376bdc95892f0e40ce3fea641f0` |
| `.devtools/components/modules/skills.md` | `269087a5f31ec40cbebaf4035d54c68595a2a8144f1781d5a14fa044bbdc1b2b` |
| `.devtools/reach-evidence.json` | `7b13ff2ecd92ad7d5706a4f7805f57aeabc732167dfc50b5511760a9ad311285` |
| `.planning/milestones/structured-prove-parsing/notes/phase-1-REACH-START.json` | `1836db2998946cdaf3c932014a890d8768aa7e47133a0d026c9431444fe67663` |
| `.planning/milestones/structured-prove-parsing/notes/phase-1-progress.json` | `97879175aa596737d62567e67c5543c95dbe679936a0900d459fcff278118d68` |
| `devtools/PLUGIN_VERSION` | `4729b6e0d7cf6b0e128f941a328d761e7412082977d2971b601c6535753e783a` |
| `devtools/ci_local.sh` | `883110915fd0d3e87eff6d8e6902354068177532ca0dc1150a4d358a3a46b016` |
| `devtools/plugin_parity.py` | `3b1900d7481d4d6f704c40c7697819ed16b0ff6c95e8dfd29fee87e1f3f4c8bf` |
| `devtools/release_plugins.py` | `d76501d89cc26110587b2720d3e72184569b5e3cfbb34dab434e9a3ca7db251a` |
| `docs/phase.html` | `1d978133055901890d96e1c0f7e6e0ee50d7368f53b389c9c7cb822c0c27fd86` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `e6fa5118d1c1317153b15912c6603330b071b69e92dc53c66d0a7782ed407cc3` |
| `plugins/dvtm/skills/commit-checks/references/phase_tool.sha256` | `d5664b4afff8ba5e0e7cbb48f39b45cd513772ec5f7406b7ccb25263aaf6c0da` |
| `plugins/dvtm/skills/process-phase/references/trials.md` | `5e2920ca31955e44069a7a88b4b349ed1ee4cf86a3bb0d466b872469b33bf89c` |
| `plugins/dvtm/skills/process-phase/scripts/phase_tool.py` | `2aaf4d5969c3f5bc8eda2aba7a4c2cb82d5afa3522bd2e10226a8b2aa0f77ccb` |
| `plugins/dvtm/skills/process-roadmap-phase/references/trials.md` | `5e2920ca31955e44069a7a88b4b349ed1ee4cf86a3bb0d466b872469b33bf89c` |
| `plugins/dvtm/skills/process-roadmap-phase/scripts/phase_tool.py` | `2aaf4d5969c3f5bc8eda2aba7a4c2cb82d5afa3522bd2e10226a8b2aa0f77ccb` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `3a66bd2586110e020c54bd95f9fc9a2b60b3964c7954dea8921fde3a732433c1` |
| `plugins/dvtp/skills/commit-checks/references/phase_tool.sha256` | `d5664b4afff8ba5e0e7cbb48f39b45cd513772ec5f7406b7ccb25263aaf6c0da` |
| `plugins/dvtp/skills/process-phase/references/trials.md` | `5e2920ca31955e44069a7a88b4b349ed1ee4cf86a3bb0d466b872469b33bf89c` |
| `plugins/dvtp/skills/process-phase/scripts/phase_tool.py` | `2aaf4d5969c3f5bc8eda2aba7a4c2cb82d5afa3522bd2e10226a8b2aa0f77ccb` |
| `plugins/dvtp/skills/process-roadmap-phase/references/trials.md` | `5e2920ca31955e44069a7a88b4b349ed1ee4cf86a3bb0d466b872469b33bf89c` |
| `plugins/dvtp/skills/process-roadmap-phase/scripts/phase_tool.py` | `2aaf4d5969c3f5bc8eda2aba7a4c2cb82d5afa3522bd2e10226a8b2aa0f77ccb` |
| `skills/phase/process-phase/references/trials.md` | `7e931331557c5b1ad4e52cbf04f70d23410e8bd6f226a8c30efd057e4df6838b` |
| `skills/phase/process-phase/scripts/phase_tool.py` | `2aaf4d5969c3f5bc8eda2aba7a4c2cb82d5afa3522bd2e10226a8b2aa0f77ccb` |
| `tests/fixtures/plugin-parity/cells.json` | `618f3aeb13b5b73fb3a7149acbb103cc2a686bb4750618b2bac480d8944d692c` |
| `tests/test_phase_trials.py` | `ae41d0e19326426f70ef9b7578f1613a44b7fc753fc0e830d28e089f7b42ae4c` |
| `.planning/milestones/structured-prove-parsing/notes/phase-1-spec.md` | `892bac873e0ed85acdd278d1608f2daeb1bbbe0d3070cff88d1bac6cbd331dd7` |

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
