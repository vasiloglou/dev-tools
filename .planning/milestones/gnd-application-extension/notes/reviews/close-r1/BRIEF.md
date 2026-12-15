# Review brief: the milestone close

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Independently review gnd-application-extension close against the approved plan, in particular Challenge each exit criterion, planned case and open question. Check the phase records and SHA-256 coverage, review outcomes, trial and close gate results, unanswered questions and claimed boundaries. Distinguish a limit of your verification from a missing acceptance gate. Source and runtime review were prior gates. This is the milestone close review of evidence and scope. The owner selected auto=true and Gemini through close. Inspect the scoped artifacts read-only. Do not edit or run tests. Seek counterexamples and distinguish genuine defects from preferences. Give concrete reproductions and line references for material findings, each starting F1. or F2. etc. If none say No findings. End with a single verdict APPROVE or REQUEST CHANGES.

## The change under review

The files below, as they stand at `6e9173095488`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/gnd-application-extension/notes/gnd-application-extension-plan.md` | `6341e7637c9088703bd0f6f9754013f3fac8b78a941129cf3ad4ccde6c824b9b` |
| `.planning/milestones/gnd-application-extension/001-plan.md` | `a40d9f6999fd04be887f21394b6c59c225e973e61c9e730bb5dc3449bd4622ef` |
| `.planning/milestones/gnd-application-extension/002-phase-1.md` | `d670d78f4f621cf66af0172f890e858d5a9fc5c228681a25cbb408236dae67e9` |
| `.planning/milestones/gnd-application-extension/003-phase-2.md` | `25f25656df9b458fec10f2ceb8c0c18e077e17e19062be2f677c6a059a4fcbec` |
| `.planning/milestones/gnd-application-extension/notes/close/verification.md` | `dcfd41e310a71e879536f46b4481be5ad4feb2bd1a716585afa7403c2f3126ed` |
| `skills/gnd-existing-applications/SKILL.md` | `807cf164a18b64e647e038f7e47aefc944e8dd18534e6e58a43db87cf7c650c9` |
| `.planning/milestones/gnd-application-extension/notes/phase-2/trials.md` | `e51401cddbd3f4898e31e8bca045036cf89c89f72d3db86843bda18690b7b091` |
| `.planning/milestones/gnd-application-extension/notes/phase-2-spec.md` | `6241ab65ac42f6b82f3ad335b5c12ddc819bfc8e7aa50a8528124520371e5b02` |
| `.planning/milestones/gnd-application-extension/notes/auto-intake.md` | `7514e8d0f1868c86c6490dbebb270a978785dd1281ce4a3ee96af15630465b5a` |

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
