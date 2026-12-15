# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Independently review gnd-application-extension phase-1 against the approved plan, in particular Verify the three previous findings against the repaired code and fresh evidence, and any material remaining risks in the original scope. Prior rounds are historical records, read current files for the present claim. Focus on executable counterexamples. Keep your answer concise. E1–E3 and tests T1–T7. Challenge expected versus actual cases, typed provider necessity, effect vs hypothetical state, coverage and zero-write controls. This phase exercises a bounded fixture, with public workflow and installed trials due in phase 2.. The owner selected auto=true and Gemini through close. Inspect the scoped artifacts read-only. Do not edit or run tests. Seek counterexamples and distinguish genuine defects from preferences. Give concrete reproductions and line references for material findings, each starting F1. or F2. etc. If none say No findings. End with a single verdict APPROVE or REQUEST CHANGES.

## The change under review

The work from `cf581af66ceb6ddebc0a1a236ef104db2f304f43` to the working tree at `3f173522836e`. Its diff is `.planning/milestones/gnd-application-extension/notes/reviews/phase-1-r2/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/gnd-application-extension/notes/reviews/phase-1-r2/diff.patch` | `058399f2a6f8be4410b32d5d9e08ad83eb6691802dc71010646ba79e11d03a02` |
| `.planning/milestones/gnd-application-extension/notes/auto-intake.md` | `a12b579d1c38ba1119ddba19e7597b78bf8ce7254bfb6bd343dfb3c894b946af` |
| `.planning/milestones/gnd-application-extension/notes/phase-1-spec.md` | `773d09ee9b7b380597bdd4cee9eece94e4fc5b093159f5382d538fd879009f9c` |
| `.planning/milestones/gnd-application-extension/notes/phase-1/README.md` | `36a34c3a9a5315d423b0517d4bdd6d8672344d437250ba7ac7f0184ce1ec0c20` |
| `.planning/milestones/gnd-application-extension/notes/phase-1/admission.json` | `81c6d6e5c587caa6c9c8d6ac461ad22dbd5792d5e2988fccda7be981ca7f2fe5` |
| `.planning/milestones/gnd-application-extension/notes/phase-1/executed.txt` | `540863ce0a04be57df3dfd16859573110cf72b7615daba4e0572149c2c9f91ed` |
| `.planning/milestones/gnd-application-extension/notes/phase-1/hook.json` | `0f93c58f7997347aa38b3e5cc782127edbd3a5ae31bbd7fd156c349fc6fd4b0f` |
| `.planning/milestones/gnd-application-extension/notes/phase-1/observations.json` | `ddc70fb8502b28dfe8de77a39a416d66d975e492bc1549868a4f019f782d73ec` |
| `.planning/milestones/gnd-application-extension/notes/phase-1/pytest.txt` | `6c7de65432e3e36d8c00e2ed6dc5f86ad0fb6e948d3d478440a04d912d3ec592` |
| `.planning/milestones/gnd-application-extension/notes/phase-1/reach-result.json` | `415ad45a065c47f6422ef2ba8e68936781d84f4c42620cba3684b78f917c1473` |
| `.planning/milestones/gnd-application-extension/notes/phase-1/reach-start.json` | `ad148dfc64b5c7822e30ea9cf4ca548cca6bec2bf8cb388bb5c5a0b874c98a36` |
| `.planning/milestones/gnd-application-extension/notes/phase-1/red.txt` | `f8066de91ba0cdc0489767b69158ebe27a1ed2174dafe27e87dbbd2845225e5d` |
| `.planning/milestones/gnd-application-extension/notes/phase-1/review-controls.md` | `a5e4830855e615ba81e62a31e66e402cc85ec48db6c73933b79c92547f56abe7` |
| `.planning/milestones/gnd-application-extension/notes/phase-1/verification.md` | `172af69117df4de30e7af252f89da3333d51845d65b55bb1d4906d648dc87820` |
| `.planning/milestones/gnd-application-extension/notes/reviews/phase-1-r1/BRIEF.md` | `c1253f8d5a117a1703e736b0c3808b30be14141c232336c07c5cfe3d190ca4be` |
| `.planning/milestones/gnd-application-extension/notes/reviews/phase-1-r1/FINDINGS.md` | `244a0003bd586146a42ee8985ce59e2eac465beeedce4a00672df83ef27180aa` |
| `.planning/milestones/gnd-application-extension/notes/reviews/phase-1-r1/brief.json` | `707532f7e237a1e46265106de050974f33a1cd027e92af6c632b97706356af6f` |
| `.planning/milestones/gnd-application-extension/notes/reviews/phase-1-r1/diff.patch` | `54f6c71d480efaac4600f172a199c92b6a107b54beece1ec7577e5ce289807b1` |
| `.planning/milestones/gnd-application-extension/notes/reviews/phase-1-r1/review.md` | `d28b526d87ce75425bc5faaf4d80828d2e21d8642fbe0f41997f39033cd83a63` |
| `.planning/milestones/gnd-application-extension/notes/reviews/phase-1-r1/run.json` | `8524211c416441311544c5442ec5e35f5d316e69cff27854b222d8707f474237` |
| `tests/fixtures/gnd-existing-applications/extension/roster.py` | `8cf94d01192571694a341f387b51a5df88a36824928b607a565946381a5fe8cc` |
| `tests/test_gnd_existing_applications.py` | `3b1c772a0c4eecb621c81f5b18affc11535abd607e51c7caa56d31bdbb9629eb` |
| `.planning/milestones/gnd-application-extension/notes/gnd-application-extension-plan.md` | `6341e7637c9088703bd0f6f9754013f3fac8b78a941129cf3ad4ccde6c824b9b` |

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
