# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Independently review the phase 4 installed-artifact rehearsal implementation, frozen 80-slot design, 40 Codex run outcomes and 40 pending Claude slots. Check scenario coverage, native provenance, ordering and grader false positives/negatives, preflight, scope of the Gate C ruling and truthful public guidance. Distinguish missing observation from confirmed routing defects. Propose a bounded recovery if Gate D failed. Include refactoring observations and an explicit verdict. No second live batch is authorized.

## The change under review

The work from `43b1e978` to the working tree at `43b1e978c8bf` with uncommitted changes. Its diff is `.planning/milestones/automatic-workflow-routing/notes/reviews/phase-4-r1/diff.patch`.
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-4/build.log (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-4/capture.log (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-4/claude-plugin-validate.log (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-4/controls.log (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-4/corpus-red.log (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-4/fixture-digests.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-4/focused.log (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-4/grade-before-live.log (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-4/grade-live.log (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-4/index-changed.log (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-4/index.log (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-4/live-results.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-4/measurement.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-4/preflight.log (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-4/prepare.log (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-4/reach-start.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-4/reach.log (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-4/review-input/product.patch (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-4/staged.log (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-4/verification.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-4/version.log (not tracked yet, so not in the diff: read it whole)

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/automatic-workflow-routing/notes/reviews/phase-4-r1/diff.patch` | `5164ebe29b511f4040359e2fc0b3184731f3c1f77b4207be5f503754a7beab1c` |
| `.devtools/review_tool.settings.json` | `e14c9089a245d031001eb566bd20d738a92ace025c3a17f462394a80bb433699` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-4/build.log` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-4/capture.log` | `a20474b2d6aeab7424218c0a75ecf4015cefba492113fba351c741fd314b7a38` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-4/claude-plugin-validate.log` | `50b12f9479502bff768bfa296af1a058e8bf7d1510b659d97c9ced8e89c6054e` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-4/controls.log` | `6209a75ece51a9b1632e7d7b4482f579ecd2eaf4bd4f0b5a5cd4df3cbc8defe1` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-4/corpus-red.log` | `5b2494db8781c248d959f2464dc5ecd95dfe743e17ca7c81fb369787ef286b53` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-4/fixture-digests.json` | `e4825385af758ba6372bc5700199faee832ab00bb5756d87f670bb7b40904d4f` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-4/focused.log` | `908f53d93a76e6c8eaae88e3b9f8ee520f1043c44a1446b0c0dff7058af380a9` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-4/grade-before-live.log` | `03c6b93013af2ab4cec2727a510ccd336e142f84c446a43a078782c8c5542ff6` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-4/grade-live.log` | `b75b56593811011431e195d916f47ca37c59b2f400e65dd6f1ac2d7ae63c44c1` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-4/index-changed.log` | `f76b365d121d41504df7ae8b59a64647c1f616b82395a5b4331a46e15c6ea6c1` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-4/index.log` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-4/live-results.json` | `31dfaf04b0052d3e77c95696a342049e95d9d77f5cc121a6b6b4af664fc86634` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-4/measurement.json` | `8e32ff0783a86925a6c485c0c9d77bf24eedbca0649308aabbff0b0eade3002f` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-4/preflight.log` | `0c59f4d9d61fe7bdbfe4934e81171ee1d9c3a2cb0d8033ba91d96a63742e6c3f` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-4/prepare.log` | `1a7c62432d16bb15ca38f2273ec02a835ad1adaaf34541c4d0ddaaa05eb7d59e` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-4/reach-start.json` | `55320d19b714adc398c32b635c26d31b78a4d7dc2c093f70639afafcc8a06c25` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-4/reach.log` | `39719462f5051a6f609b62d77f205664751231cffb6286779bf28b9ff0c4d6d1` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-4/review-input/product.patch` | `973d34f32c9ef6e55dc2f2b67648c1af2604981c2ff8c021b14ced333ab1ee15` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-4/staged.log` | `4bcbeea0db60501e5d3b3194a224c67acd02401d139e7095b5fce95da57f8fea` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-4/verification.md` | `754904d0ba30db6f71a1c84485bd6eeb41a0c1a840ee91f256c35e1528e9d068` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-4/version.log` | `156e80c410ed23b04cb8eb82c4d75e1831121176abc601bbf530c7c31a09be5a` |
| `.planning/milestones/automatic-workflow-routing/notes/phase-4-cells.json` | `b4a9758080a261934f980a98f7da91c5d9c12e3b22a5d44ba56076616cacfbfc` |
| `.planning/milestones/automatic-workflow-routing/notes/automatic-workflow-routing-plan.md` | `9b5964795781cb9f9189144e5b366026ede76e5f34a39bf44ea1853f33989488` |
| `.planning/milestones/automatic-workflow-routing/notes/phase-4-spec.md` | `2412f823562be339ee0fb5b0035c3acb657983e91b83f28b2cc59a3a36e30eb6` |
| `.planning/milestones/automatic-workflow-routing/notes/auto-intake.md` | `56e55cef38d66edaefafb33403eeb3c81b7df25f166c6c7ec82683725fb28bae` |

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
