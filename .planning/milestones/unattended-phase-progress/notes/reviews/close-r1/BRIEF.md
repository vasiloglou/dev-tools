# Review brief: the milestone close

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Independent close review of unattended-phase-progress for issue 145 across dvtm and dvtp. Do the four records, exit evidence and answers support the bounded predicates A1 to A4? Check the live counts, scope, review limitations, recovery and negative controls against the approved plan. The owner changed the reviewer to Gemini 4 Neon and approved 36 total driver attempts. No tools or launches. Report any findings as F1. etc. on separate lines or explicitly No findings. State missing evidence and end with a terminal verdict.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. The four mandatory records and three public exit gates cover the plan and sweep. Live Codex results are for a trusted supervisor and explicit installation only. No implicit routing, other live driver, release, full local matrix, or independent inspection of private data is claimed.
- C2. The supervised trials recorded two successful milestone walks, eight independent demonstration reviews, four phase records, two measured roadmap phases and zero launches of the following phase. Each earlier refusal remains a separate charged attempt. Previous opinions apply only to the bytes each reviewer saw.

## The change under review

The files below, as they stand at `8812a300bc53`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/unattended-phase-progress/notes/unattended-phase-progress-plan.md` | `bc83a15fa300bef494bc3bb1456b34fcc16ce750ab68b84e171b02b9fa21c234` |
| `.planning/milestones/unattended-phase-progress/evidence/close/verification.json` | `edb07d768a31d5d6adde5601ac44034146c80e376852254934f0e89c4387f563` |
| `.planning/milestones/unattended-phase-progress/001-plan.md` | `a251633a53ea360c4c08bd88794344f3feb4bacabc6917453714b10bdd0a0d43` |
| `.planning/milestones/unattended-phase-progress/002-phase-1.md` | `fd3b97a2996cfd79bcf1d45141a45f1ba5f8183357b1f79b63dd944424b03ef1` |
| `.planning/milestones/unattended-phase-progress/003-phase-2.md` | `0fd150858ee5898d9ee1899d30183aed493398097b85c0cef4bcff2f5dfbc876` |
| `.planning/milestones/unattended-phase-progress/004-phase-3.md` | `f24fd484fa1d504aab80a71cc460e4596bf8c7a5cfe6e0321e42d70f6ee74b68` |
| `.planning/milestones/unattended-phase-progress/005-phase-4.md` | `1ef16c78ae8080e3e85f3e592fabe9e2794998825769d7e05d0eae46419fd2fd` |
| `.planning/milestones/unattended-phase-progress/evidence/phase-4/dvtm.json` | `c2eda15363f92c3e1437a05be4935a51a0cf1438bd5c84eaeae01f00842e3c73` |
| `.planning/milestones/unattended-phase-progress/evidence/phase-4/dvtp.json` | `a027d4e6e4ccbc187848258adf0ffa4fc527d5d15ccdf59fdf75f3a4988a9c3e` |
| `.planning/milestones/unattended-phase-progress/evidence/phase-4/authority-denials.json` | `ead216c232615aef527ca135704475b0dbdef328c022f06bd6d04d7920550ce8` |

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
