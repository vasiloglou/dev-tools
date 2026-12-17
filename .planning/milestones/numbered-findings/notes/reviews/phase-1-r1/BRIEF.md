# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Review the actual phase changes against the approved spec including amendment O4. The packet includes the complete patch, spec, and digests of changed files. Treat archived attempts as earlier evidence only. Identify any concrete correctness defects, with explicit F1. labels for findings and a terminal verdict.

## The change under review

The work from `2b4089132ce69151f7920324f85850d52d02e521` to the working tree at `1f6e92f61daa`. Its diff is `.planning/milestones/numbered-findings/notes/reviews/phase-1-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/numbered-findings/notes/reviews/phase-1-r1/diff.patch` | `fef55b29eab66fbf9300a00aff366a717a60dde28fb952a3719267bdf9ef2a3b` |
| `.devtools/components/COMPONENTS.md` | `78bf378a42d31eb46c979f80b79cbb55011572efbf59423b9e2d303945528339` |
| `.devtools/components/modules/_root.md` | `48018474a97b13d8c201408ae9771a81faecf30205fe1aa42e49577425b7a72e` |
| `.devtools/components/modules/skills.md` | `16e76d04a46b200c2b6b068ae7c2a53cb778c5cf92dbffb04f2f7c59e98029c0` |
| `.devtools/reach-evidence.json` | `a7f16b58c19ba02a46856f31495927163014d3a28594a7c3f7b3a2e92cd7375d` |
| `.planning/milestones/numbered-findings/notes/attempts/kimi-phase-1/phase-1-r1/BRIEF.md` | `c28bcaa9a4b5727c11adeb8e8a7127ef1c2385d92f67c63a41aa5762d04f1520` |
| `.planning/milestones/numbered-findings/notes/attempts/kimi-phase-1/phase-1-r1/FINDINGS.md` | `437956488775f121871775a24faec11853c18ed44b418c1a36fc4b1e465ebd29` |
| `.planning/milestones/numbered-findings/notes/attempts/kimi-phase-1/phase-1-r1/brief.json` | `69cc25d1fc630d6f4868c9b72c9aac13da9be7933b18518c7fec2585abbf0f2e` |
| `.planning/milestones/numbered-findings/notes/attempts/kimi-phase-1/phase-1-r1/diff.patch` | `ccf3527b6fb960fefc08f361e3a715b15ac1e76e6755126a3e364c5a8b43625f` |
| `.planning/milestones/numbered-findings/notes/attempts/kimi-phase-1/phase-1-r1/run.json` | `101e167ee7346c487a1bc859306ba9302d08a85e1cabbad54ef832a7adbab3bc` |
| `.planning/milestones/numbered-findings/notes/attempts/kimi-phase-1/spec-diff-r1/BRIEF.md` | `1a04cb43fddf77a31ece77d7903c5afec36d18e7fe4a25b91ccefbac50c223ae` |
| `.planning/milestones/numbered-findings/notes/attempts/kimi-phase-1/spec-diff-r1/FINDINGS.md` | `cbda01078636d9fdbe07ea02bcdd7d2aa2c6d46e9b4b36d9bfa90e4b5293a47c` |
| `.planning/milestones/numbered-findings/notes/attempts/kimi-phase-1/spec-diff-r1/brief.json` | `577639be9b97a44330c9e1a5135a1111b2a4d2f8cc11e3c99da5d415b2f4edd8` |
| `.planning/milestones/numbered-findings/notes/attempts/kimi-phase-1/spec-diff-r1/review.md` | `de5ef94b545ddc1f4f7a0f34105dda9c4259d8d7fd78358b1f9a2e403e7dbbeb` |
| `.planning/milestones/numbered-findings/notes/attempts/kimi-phase-1/spec-diff-r1/run.json` | `465751ba16c12c759436fc418661e11697b58d3cf8afb18243dee293d5183d0c` |
| `.planning/milestones/numbered-findings/notes/attempts/kimi-phase-1/status.md` | `fca541294d9fa9161c2c0134b64176b4705bcbe50405533dd5506f37091333e0` |
| `.planning/milestones/numbered-findings/notes/auto-intake.md` | `f46a5016200fd1b07c528db2b159fe6ed3e40719d954db515785d786ae482cc1` |
| `.planning/milestones/numbered-findings/notes/phase-1-REACH-START.json` | `bcd0ea3877916ea20d34b8c0c302c17e223253273e020e5cf77f1db68c2af603` |
| `.planning/milestones/numbered-findings/notes/phase-1-approval.json` | `3743760abd65eea1ced67b8d002cc8f05210324bec669134e4aaab88990a67b6` |
| `.planning/milestones/numbered-findings/notes/phase-1-progress.json` | `9e9c990e175cfc942b0b1ce1b813193a8b933e65d05efacc4475187f4bc10f00` |
| `.planning/milestones/numbered-findings/notes/phase-1-ruling.md` | `b168987fd4466b7553f038381ef1f101e5b5b6777108fc284cc5bfb516dadff9` |
| `.planning/milestones/numbered-findings/notes/phase-1-spec.md` | `a504682367cd67810c065016ebaa6fbd5455c1b5410762af83154aed9251907f` |
| `.planning/milestones/numbered-findings/notes/reach-start.json` | `9948498fa7a0973342afdbaaa683af888fe8cdbb59d83728890c53318ad6a54a` |
| `devtools/PLUGIN_VERSION` | `aec795d9db351320a0b415c2b9e13849a1530661b28376ba9cab860b5bb4af33` |
| `devtools/ci_local.sh` | `414ee1d6be444440032a9824bb05bedb88d7e91e25bc5a13edb3002e193675f4` |
| `devtools/plugin_parity.py` | `f1ceecfa7581852b0cb277eb92e8395a87b0574c9f9261157ace1bc9a10bd27a` |
| `devtools/release_plugins.py` | `9822fd78bf13fa096edda54624f43f2706a53b48c1c44d582d86b94ec9df8960` |
| `docs/milestone.html` | `7f81e2261205e0364c58b6ad42d56f210c55488d1321df548bdab0e7112c6136` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `bc53b2d69f7bcdff46a3e8819fc30e8595905e44bae6294f45a6d086e4e96b20` |
| `plugins/dvtm/skills/process-milestone-phase/references/review-tool.md` | `1190631e048ab3ea35e04e74ea125ab1067b87847fe14b38fb7fd46fe9ae2e75` |
| `plugins/dvtm/skills/process-milestone-phase/scripts/review_tool.py` | `16fa2780a2b1b7d241bebf25eac778e1f275c628d6b438e5c36ee6dbb0896d01` |
| `plugins/dvtm/skills/process-phase/references/review-tool.md` | `1190631e048ab3ea35e04e74ea125ab1067b87847fe14b38fb7fd46fe9ae2e75` |
| `plugins/dvtm/skills/process-phase/scripts/phase_verification.py` | `8d824fb572d3b19e84f9cb7994818b6e97cf9eacc15c726c2647fb0018d505ee` |
| `plugins/dvtm/skills/process-phase/scripts/review_tool.py` | `16fa2780a2b1b7d241bebf25eac778e1f275c628d6b438e5c36ee6dbb0896d01` |
| `plugins/dvtm/skills/process-roadmap-phase/scripts/phase_verification.py` | `8d824fb572d3b19e84f9cb7994818b6e97cf9eacc15c726c2647fb0018d505ee` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `53bf189049673c1063cef6c49e245a6b5129a059ef184db1d99c1661183b1ccc` |
| `plugins/dvtp/skills/process-milestone-phase/references/review-tool.md` | `1190631e048ab3ea35e04e74ea125ab1067b87847fe14b38fb7fd46fe9ae2e75` |
| `plugins/dvtp/skills/process-milestone-phase/scripts/review_tool.py` | `16fa2780a2b1b7d241bebf25eac778e1f275c628d6b438e5c36ee6dbb0896d01` |
| `plugins/dvtp/skills/process-phase/references/review-tool.md` | `1190631e048ab3ea35e04e74ea125ab1067b87847fe14b38fb7fd46fe9ae2e75` |
| `plugins/dvtp/skills/process-phase/scripts/phase_verification.py` | `8d824fb572d3b19e84f9cb7994818b6e97cf9eacc15c726c2647fb0018d505ee` |
| `plugins/dvtp/skills/process-phase/scripts/review_tool.py` | `16fa2780a2b1b7d241bebf25eac778e1f275c628d6b438e5c36ee6dbb0896d01` |
| `plugins/dvtp/skills/process-roadmap-phase/scripts/phase_verification.py` | `8d824fb572d3b19e84f9cb7994818b6e97cf9eacc15c726c2647fb0018d505ee` |
| `skills/milestone/process-phase/references/review-tool.md` | `31050f5ba29a6396d2f91f144330cad30110de0efebf03ba2723d456c92fb16d` |
| `skills/milestone/process-phase/scripts/review_tool.py` | `16fa2780a2b1b7d241bebf25eac778e1f275c628d6b438e5c36ee6dbb0896d01` |
| `skills/phase/process-phase/scripts/phase_verification.py` | `8d824fb572d3b19e84f9cb7994818b6e97cf9eacc15c726c2647fb0018d505ee` |
| `tests/fixtures/plugin-parity/cells.json` | `f26256cbfafa5d8b92f8eeccfb80fc3e87f7a5393c7f819ff05b7680b0ceec09` |
| `tests/test_review_tool.py` | `1143fa1091cb6f2b5dd6ce71d18bbbc828281c42b4027ee59b8c3bea9cf4982b` |

For Kimi, send these files in full and the verified path and SHA-256 for every file:
- `.planning/milestones/numbered-findings/notes/phase-1-spec.md`
- `.planning/milestones/numbered-findings/notes/reviews/phase-1-r1/diff.patch`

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

- GND-first. Name the decision owner and the guarded rule. Trace its facts to their
  sources and check coverage. For an external predicate, inspect the unsupported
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
