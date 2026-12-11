# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Independently review phase 2 implementation in product.patch against the attached spec and plan. Verify setup and upgrade safety, trusted hook activation, bounded prompt handling, fixture isolation, test coverage, and refactoring opportunities. Assess Gate B using host-smoke Codex native events and claude-native-submit ordered hook responses before provider rejection. Distinguish pre-model routing evidence from successful inference. Return verdict and reproducible, prioritized findings.

## The change under review

The work from `7ba6026f` to the working tree at `7ba6026f5e2b`. Its diff is `.planning/milestones/automatic-workflow-routing/notes/reviews/phase-2-r1/diff.patch`.
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-2/build-check.log (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-2/claude-native-submit.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-2/claude-transport.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-2/focused-phase1.log (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-2/focused.log (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-2/host-smoke/codex-opted-in.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-2/host-smoke/codex-unrelated.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-2/index-changed.log (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-2/index-check.log (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-2/offline-green.log (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-2/offline-red.log (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-2/reach-check.log (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-2/reach-diagnostic.log (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-2/reach-start.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-2/review-input/product.patch (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-2/smoke-claude.log (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-2/smoke-codex.log (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-2/smoke-initial/claude-opted-in.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-2/smoke-initial/claude-unrelated.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-2/smoke-initial/codex-opted-in.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-2/smoke-initial/codex-unrelated.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-2/smoke/claude-opted-in.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-2/smoke/claude-unrelated.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-2/smoke/codex-opted-in.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-2/smoke/codex-unrelated.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-2/staged-check-initial.log (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-2/staged-check.log (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-2/verification.md (not tracked yet, so not in the diff: read it whole)

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/automatic-workflow-routing/notes/reviews/phase-2-r1/diff.patch` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-2/build-check.log` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-2/claude-native-submit.json` | `0a81bacfb57af1649a52c8c6f355f5849d5aa12be0a4b716090be2ed9c3da58a` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-2/claude-transport.md` | `c3671da37682d1a5cc1d8bfea7bbc8474968999360e2aac26a15a7417f868e8c` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-2/focused-phase1.log` | `8e62bb25806a08ac9b72cbb7e158b958654eb8e878dd87b9d8be58082db9e6c8` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-2/focused.log` | `837fade7747af93077334661ad047abc5e818f69a4c08f87f1bc29d21657ad44` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-2/host-smoke/codex-opted-in.json` | `53d595ea5c371b2e5d9c30a75bad7dbd6346751aeabbe0f473619d5415ab5087` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-2/host-smoke/codex-unrelated.json` | `bf83d35e882b36f55aad1ff27f512212627a4124287e0fa77a3e435262a43afc` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-2/index-changed.log` | `1b9924cfbfbed6cdb802d439d0b205087724d831561abf89cbf697c99c9eb343` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-2/index-check.log` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-2/offline-green.log` | `f869fbd23b2e39245d9475bd22bf0b3e0f8a14526290c59296180ab84f836005` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-2/offline-red.log` | `506a7b8353c306466519711e3de995f572a11590bb1a4d811fdd72598a02323b` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-2/reach-check.log` | `993cace4489a831ee833cb42ec01ebea36d274fb7f6083d7a77d4a72c735e958` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-2/reach-diagnostic.log` | `964a2124e50fc928da4fd1a581d34fba6ddb59da897f0ef5048cb776b7414470` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-2/reach-start.json` | `094bef394675dee0ab0d78cb82b8f3fe022c49062a37d2557adb301727bcbc0f` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-2/review-input/product.patch` | `6d9c7edf342c9bbcc822e6b46abae75285d02d198e9b6ffbaaf69f0e85273e13` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-2/smoke-claude.log` | `c600dc8c1a6c7e17203993c3c5c5749b624f86f64ca2fc0e2728598e9c915882` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-2/smoke-codex.log` | `37dc8c34665847a0b8df6f833ef383a333d94afc2322904e8b3fd412ff49d0cf` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-2/smoke-initial/claude-opted-in.json` | `d2deaa8fb01f6a431a26d159a690748c278353671722012437dc922a5dd2251d` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-2/smoke-initial/claude-unrelated.json` | `6af6958c1160fc1ea615cdcbbd531cd0628e0d1f96eaaca62dce42b987d1e8b7` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-2/smoke-initial/codex-opted-in.json` | `6a34f64445e5911b5ac590804f35973d1499fe2bc92a1b53ebdad83ca0845945` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-2/smoke-initial/codex-unrelated.json` | `40544a573c1259bb1fc07b2ba302a427c91df2c12d398fa029be2886b9db753e` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-2/smoke/claude-opted-in.json` | `bfedba62505e8f195475e1d9213960c1d219843de95aa9f056a57b921ff907d5` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-2/smoke/claude-unrelated.json` | `383f5f10c30e02a2651fe66d3648f3c8ebdb24ff28ea2f0513dd01e062663054` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-2/smoke/codex-opted-in.json` | `8b15f06f5b114df82d7d004c93718d109a59468131c5e7e501bb253bae43ab56` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-2/smoke/codex-unrelated.json` | `28a59aa4333ee6526c108267c4c8d156eb073c93d6b7a51a62fc6d3aa310de9e` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-2/staged-check-initial.log` | `553ea3f0de59d2ecf3ec1d6997d73a913b291a509b49bdeba702a09d85fb2381` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-2/staged-check.log` | `dcd1a117c8848737c8d890e905de68ea7daa677e50a2c3ea962f50c2af24c2ba` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-2/verification.md` | `21201b4e8fa71029e3710748fa5154473df0214281fb78952bd92ddf25b125af` |
| `.planning/milestones/automatic-workflow-routing/notes/automatic-workflow-routing-plan.md` | `9b5964795781cb9f9189144e5b366026ede76e5f34a39bf44ea1853f33989488` |
| `.planning/milestones/automatic-workflow-routing/notes/phase-2-spec.md` | `0352662cc96427fd1dfe4ba6cc8a1cd9578f91ff13acd25ad99284c9f512b568` |
| `.planning/milestones/automatic-workflow-routing/notes/auto-intake.md` | `106812278b935ed6d3d098baedecc41d309def23fc8e87550d97ea82e140a939` |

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
