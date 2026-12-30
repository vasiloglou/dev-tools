# Review brief: the milestone close

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Independent close review for the objective-coverage milestone of #323. Judge whether the evidence supports closing it locally. The first close review requested changes. It is kept in notes/reviews/close-attempt-1 because its brief carried a 115 MB patch that the close check refuses, and its dispositions are in 008-phase-4.md. Check them, above all F1 and F2. The six outcomes were read by hand from one real run and no released tool judged them. The records and the sweep must say so and claim no more. The three close gates ran once, at the same time, at the revision in evidence/close/verification.json. Logs are /tmp/obj323-test_*.log on beast-3. Check each exit criterion, each question answer and each deferral, and look for required outcomes that were dropped, claims without evidence and contradictions between records. Nothing is published, and the owner decides delivery, reviewer independence and the follow-ups. Say what blocks a local close and what does not. Start each finding with a unique label in the form F1: description. If there are none say No findings.

## The change under review

The files below, as they stand at `2eb705a85632`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/objective-coverage/notes/objective-coverage-plan.md` | `591f2170a86b97533ab8c70b2c72c0945bc0913cecbd181ab40136129596dfe9` |
| `.planning/milestones/objective-coverage/001-plan.md` | `2a0a97b1760c53f455b0a9f651e8c8c7503699ddd470d29051d542212b67a7a4` |
| `.planning/milestones/objective-coverage/002-plan.md` | `80fccc1a894c696ffca4edabd59b508d8cd92e8342ccb0dc8f0362810464b6a3` |
| `.planning/milestones/objective-coverage/003-phase-1.md` | `8de4e1bcec63ae3d0c17f534e7f0b5f3f61f111f9bbb6b6f5c371744529448dc` |
| `.planning/milestones/objective-coverage/004-phase-2.md` | `623cd42b25e98e63fddc0e4bd0b34da2db95a853c39f07ac8a8e1e3d72f26b72` |
| `.planning/milestones/objective-coverage/005-plan.md` | `bc58a539e81df9a6d6efc854ac0e4e58172c7cb25c9549f1813c741f13e22475` |
| `.planning/milestones/objective-coverage/006-phase-3.md` | `922f02c78090f333d0b4221daf50cf939ebc59af2317c9e602d4ae0595dce71e` |
| `.planning/milestones/objective-coverage/007-plan.md` | `75847ce691cc53c617f264bcf44b33d980eff017ba8fb1b5a6201bc4e5aa44d5` |
| `.planning/milestones/objective-coverage/008-phase-4.md` | `a587f3c8d86c2d7ed220b4647ff9128b0cfe90ed78e273860674be868f7c2b92` |
| `.planning/milestones/objective-coverage/evidence/close/verification.json` | `1474efadedc0f4cc3ede16e10a9ec5dac4b1660fa5e34057bd7dcf4dfde75fa8` |

You may read anything else in the repository that helps you answer.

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
