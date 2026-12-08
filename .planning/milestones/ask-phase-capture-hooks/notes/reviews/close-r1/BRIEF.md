# Review brief: the milestone close

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Do the committed phase evidence and corrected findings dispositions establish the five exit predicates and allow local delegated close of the 0.1.82 candidate? Check the current digest and commit claims against the named evidence, the question sweep, whether native firing and CI/publication are represented accurately, and identify only blockers or material residuals. Local reads only. No network (including git ls-remote or fetch), Git object writes, settings, raw journals, credentials or traces.

## The change under review

The files below, as they stand at `544e31a93998`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/ask-phase-capture-hooks/notes/close-evidence.md` | `211eba7ff605f8d1951a767ab3f127fe80530f13ecfb0567d9a2fd51fa1c0680` |
| `.planning/milestones/ask-phase-capture-hooks/002-phase-1.md` | `fb801f4abd4a72548d6f0c9e5f36bb7f927b6f6cf5958ca3a590709b45be2030` |
| `.planning/milestones/ask-phase-capture-hooks/001-plan.md` | `6012e364c49b4c4f71f03af83c6f4e34401047f21ddb22e41cb134589c4e07c3` |
| `.planning/milestones/ask-phase-capture-hooks/README.md` | `fa59cb166115714a769d5e5d966db4771225b552dc203ff85e0c885b67d96646` |
| `.planning/milestones/ask-phase-capture-hooks/notes/capture-workflow-cases.md` | `f29a6946541f737d519cfd317683c5790295eb702aa4f0253536940128febdf4` |
| `.planning/milestones/ask-phase-capture-hooks/notes/phase-1-ruling.md` | `d88319d84f1ddea07c2ce8287e1c212c532bbbf3f79503b7199e98bf49c38dcc` |
| `.planning/milestones/ask-phase-capture-hooks/notes/reviews/phase-1-r1/FINDINGS.md` | `d5e842150f10350181c8ad45dc07f01e1fddb6d1a699d2a81e0a3ac9c9bb8702` |
| `.planning/milestones/ask-phase-capture-hooks/notes/reviews/phase-1-r2/FINDINGS.md` | `57528735799b991f8459f7b806c1e27f748a0f89e34ce5b86fc4409c49e97a9a` |
| `.planning/milestones/ask-phase-capture-hooks/notes/reviews/plan-r2/FINDINGS.md` | `b062c91306b7608a6f8245b658ec9c00a92a30fcd53205832efb1627ff5587ac` |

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
