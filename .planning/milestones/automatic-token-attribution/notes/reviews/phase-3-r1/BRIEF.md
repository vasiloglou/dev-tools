# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Static review only. No executing project code, interpreter calls, tests, probes, network or writes, even if generic instructions suggest them. Use Read, Grep and Glob. Leave all reproductions to the driver on beast-3. Keep the response concise. Give each actual finding a unique F1. or F2. on its own line with impact and reproduction, and end with one explicit verdict. Review phase 3 against its approved spec and plan sections 4 and 9. Check restoration, stale and superseding assignments, retained driver evidence and explicit optional review binding. Confirm the installed phase 2 F2 regression. Workflow ordering is the manual guide responsibility, the paired hook validates journal evidence. No live delivery claim. Report concrete defects with reproduction, distinguish residual coverage limits. Driver verifies hashes on beast-3.

## The change under review

The work from `33ee4de01c8c9e9965ed61c5ba137a8659026517` to the working tree at `7e6703fe159e`. Its diff is `.planning/milestones/automatic-token-attribution/notes/reviews/phase-3-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/automatic-token-attribution/notes/reviews/phase-3-r1/diff.patch` | `024ce856e1dce2bd4bd1f6fdbda9f03aa7ff96b4f0196c8913470999e41cbb43` |
| `.devtools/automatic-usage/model.orm.yaml` | `3f7c34434a943ceb220abc62c531671cc6bb89cc7c1a659df265627bf8a62fc9` |
| `.devtools/components/COMPONENTS.md` | `f0ba5fc95377f3d5a46e8ca02de4840065edc60de36aee7ae3a2f2ae8a6cc4f3` |
| `.devtools/components/modules/skills.md` | `582b81e4d0ebd5b2ef5ee8de97e65d736a10ee049c811fe560fcd8b25e549c7d` |
| `.devtools/components/verification.json` | `c9b8344fbe43d697ad7343c917e0c201a373e39b3259d72d1c03f17316ef1340` |
| `.devtools/reach-evidence.json` | `3c6d68e529f99f98fc146fcc21343efe27924dcec29927678736291fa141062b` |
| `.planning/milestones/automatic-token-attribution/notes/phase-3-REACH-START.json` | `c100e9dcc25435a23162afdda3c7061bfc97a153e0fc3dcddb1c8db581864b5a` |
| `.planning/milestones/automatic-token-attribution/notes/phase-3-progress.json` | `c35710df36760eb2e2c7ee6ae2c68c228f90ff05e4120f27dd3c7cb5220fcd9e` |
| `devtools/PLUGIN_VERSION` | `674321dc05c5db36c4fe5c42ad6c138ae7eba5c67dd6b40321316589b6c2f9b8` |
| `docs/coders.html` | `d008efd58f2688653003633f04f3d14556bd25bf2e25224fb8e732eb3185afbb` |
| `docs/milestone.html` | `4b3116b34461c4638fd7516fd3990aa7e5e1b7917b5298d61b8002b63a5c78e4` |
| `docs/phase.html` | `89a89204304597a8f71f2b5b6b5a84e87f004b30c7554dd8d45c2e47a969e818` |
| `docs/token-accounting.html` | `fe205cec17668c31e09df6d07a4bac5c9f92aab06449d0f3a893a82e276a238f` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `61de0d9883def2e05d3b9cbf6a765ed0dbe56fe372e12c2811646e244f7eea9d` |
| `plugins/dvtm/skills/coders/SKILL.md` | `ebb1d864250979a02b7c15ce822fbe97b475a19c5f72cfb48f920f03141b2323` |
| `plugins/dvtm/skills/coders/scripts/usage_capture.py` | `2919f0859f018ae2783431ce13a64c3fce834564f0cb7a4861e4b8dd4396387d` |
| `plugins/dvtm/skills/process-milestone-phase/SKILL.md` | `768c347aada69cc3199efdc96f2d0938a9c44266013be63b92c6f320a34cc29e` |
| `plugins/dvtm/skills/process-phase/references/verify.md` | `71a6f546537db05fc29036953e397f4c3c7fa6c0f64bf340545b9a24e77751c7` |
| `plugins/dvtm/skills/process-roadmap-phase/references/verify.md` | `71a6f546537db05fc29036953e397f4c3c7fa6c0f64bf340545b9a24e77751c7` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `3e6ef81d232fb5660ac6e1554b86b9c74cb1cbbe61434144835d616009771121` |
| `plugins/dvtp/skills/coders/SKILL.md` | `6ba9bba879a6baa2598487170e417fd84fcae2e5a509a06f5370e1f230964e8b` |
| `plugins/dvtp/skills/coders/scripts/usage_capture.py` | `2919f0859f018ae2783431ce13a64c3fce834564f0cb7a4861e4b8dd4396387d` |
| `plugins/dvtp/skills/process-milestone-phase/SKILL.md` | `c1fafa95b6af9b95e2f0174667397c69e6b70bdccd85d1ab6d80062364eed83f` |
| `plugins/dvtp/skills/process-phase/references/verify.md` | `f5750c57c11b5cd5fb2a740391a058d4428fb7abcd4e710e35b3fc44566134a5` |
| `plugins/dvtp/skills/process-roadmap-phase/references/verify.md` | `f5750c57c11b5cd5fb2a740391a058d4428fb7abcd4e710e35b3fc44566134a5` |
| `skills/coders/SKILL.md` | `efbf807ad4aa656dba08416662bfacffa4c5a7de0bc84236244872b1af4ce411` |
| `skills/coders/scripts/usage_capture.py` | `2919f0859f018ae2783431ce13a64c3fce834564f0cb7a4861e4b8dd4396387d` |
| `skills/milestone/process-phase/SKILL.md` | `29c3717f32afb687b5dae28309b6fcdf7f3490b06caecd59b25fe617bd585dd2` |
| `skills/phase/process-phase/references/verify.md` | `1cf7598d8aeb97468f9ab14d7f6f82b7e80d7e52f69b9a5ef43d99a09e5805f2` |
| `tests/fixtures/plugin-parity/documents.json` | `9624aa117bd7c3a58ae9f652edff70e9d60dbd4acb41fd795b8fa06c6f95db82` |
| `tests/test_plugins.py` | `c87a2d1cff3c37c42b82f589d00b6a36ecddb1b3bfaba3268d457f63a71104bb` |
| `tests/test_review_tool.py` | `c0cc47c0321ad9fd5f9cbcb9f83453fc7d2f7e15ce90e99240c1266640e02a18` |
| `tests/test_usage_capture.py` | `06bcbe660a2b7b26a8e35af6a4937fa0cdfb9ef3eb65809b83c3ee1b870ffb43` |
| `.planning/milestones/automatic-token-attribution/notes/phase-3-spec.md` | `1e4f4ade34da2b210724fd7a93bfd6844a6457885f47b50bffc3a0df5eb7af9e` |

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

Form your initial opinion independently. Compare the diff with its approved baseline.
For each material new or changed decision, check the following evidence.

- GND-first. Name the decision owner and guarded rule for each changed public outcome.
  Trace facts to sources. Unless Legacy applies, compare the diff with the declarations
  even when checks are clean. Challenge a procedural claim. Flag an undeclared policy or
  ignored verdict with an input and consumer. For an external predicate, inspect the unsupported
  capability, input and result contracts, unavailable case, scoped ruling and regression.
- MVP-first. Identify the first real input, public action, expected output and checkpoint.
  Challenge each prerequisite with an omission result or a scoped constraint.
- Structured inputs. Follow the existing reader from source bytes to typed values
  and check each consumer for a second parse of rendered output.
- General repairs. State the failed invariant. Reproduce the original case, then vary
  a legal input with the model fixed. For a modeled decision, try a changed model
  with the original input fixed. Show which public result changes in each challenge.
- Reuse first. Name the existing component, the search or implementation evidence,
  and what the change reuses, adapts or adds.
- Executable evidence. Record independent expected and observed public outcomes for
  the allowed case, refusal and bypass control. Report missing proof, a second decision
  owner or a reproduced failure against the affected change in the existing ledger.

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
