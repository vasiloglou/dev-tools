# Review brief: the milestone close

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Independently review the integrated close for dev-tools #172. Use the approved plan, phase records, committed verification and scoped cumulative source diff. Check whether the approved outcomes and hand-off, privacy and restart behavior are earned. Review open questions and residuals. The separately selected slow macOS suite runs in parallel, Linux jobs await post-merge CI, and there is no claim of native Desktop delivery. Distinguish genuine unmet requirements from optional extensions. Report concrete findings only, each on its own new line prefixed F1: then F2: etc, one unique ID per finding without a numbered list. State what you could and could not check. Keep under 420 words. Finish with exactly one VERDICT: APPROVE or VERDICT: CHANGES_REQUESTED.

## The change under review

The files below, as they stand at `b57b1988330b`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/desktop-usage-capture/notes/desktop-usage-capture-plan.md` | `941546569572ac8ee6031695579b45843a94e78b5b58f8dc3411c0267fcfb932` |
| `.planning/milestones/desktop-usage-capture/001-plan.md` | `a61d302eb03f4245ac5076a0290079e05781f088b3dffa1580975299e256efd0` |
| `.planning/milestones/desktop-usage-capture/002-phase-1.md` | `3425182679d77c2417555bcdc3f6e0b8ac98bfa49338009d7110dd9e90ad52e2` |
| `.planning/milestones/desktop-usage-capture/003-phase-2.md` | `9cc43f2f46331fedb766e1996ad7cc2642258a0e9f75d01b3c096b9fae9653d9` |
| `.planning/milestones/desktop-usage-capture/004-phase-3.md` | `7634c7307cbcabfdf81564530f8c724969facd9d9e0f06dbe350c1343e8f2036` |
| `.planning/milestones/desktop-usage-capture/evidence/close/verification.json` | `bb8b15d93652cda0f6d25ff849887facdc508e148212494f4797f1085cc0de2a` |
| `.planning/milestones/desktop-usage-capture/notes/close-source.diff` | `0fdac8319ee0bb93cc2448276ad27d07005ff2ab7f28e005e1269cfae48794c4` |
| `.planning/milestones/desktop-usage-capture/notes/reviews/phase-1-r1/FINDINGS.md` | `e5a50e223bfbb12a4668a446b2fb888903ca1944f87b57afc7588eee010a0f85` |
| `.planning/milestones/desktop-usage-capture/notes/reviews/phase-2-r1/FINDINGS.md` | `4240a3587618768026debc6e9ce50f15d1df780f26c041495b4e2c4ffd3071d2` |
| `.planning/milestones/desktop-usage-capture/evidence/phase-2/capture.json` | `d80d75ed33b060520e6bf27586332a9ea687c6166a788bdf62c5d6516895cd53` |
| `.planning/milestones/desktop-usage-capture/evidence/phase-2/cost.json` | `48721ba41f93f864a3650ec1a99c88aa8c1b849433ff0313daf048bdd119ee92` |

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
