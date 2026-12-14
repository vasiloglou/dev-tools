# Review brief: the milestone close

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Perform the one follow-up on the three evidence findings in close-r1. Evaluate the final local observation, changed-script digest reconciliation, explicit review residuals, verdict versus helper status, transient failure and deferred CI. The original evidence packet is preserved at 0d72d69a, evidence repairs at 60fbe877, product fixed at 9206455e. No independent phase opinions are inferred. Use only these files. No tools, external checks or launch requests. State numbered outstanding findings with exact user impact or no findings, limitations and a supported terminal verdict.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. The final local installed observation and explicit review residuals resolve both blocking evidence findings within the approved offline scope.
- C2. CI at merge, the transient test result and live boundaries are reconciled.

## The change under review

The files below, as they stand at `60fbe8774ebd`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/milestone-permissions/notes/reviews/close-r1/review.md` | `f1b33d196aa920e165d69dc71e8239dfd73f6b40bec2545ee46ae0f87e20c999` |
| `.planning/milestones/milestone-permissions/notes/reviews/close-r1/FINDINGS.md` | `a158e7495a08333125e8b2899fffb30e01ce84e82636cf0485ce86044efb268a` |
| `.planning/milestones/milestone-permissions/notes/close-local-result.md` | `854c856feafb84a8cc97a5da23cd684edae631b05d0cc3e2e462074e2d1de2e6` |
| `.planning/milestones/milestone-permissions/notes/close-question-sweep.md` | `ab289ed0ffc7f01a992c20e0f7afe67325d23762f784242958ddac80fce1dc8d` |
| `.planning/milestones/milestone-permissions/notes/close-evidence.md` | `8331cf91690f040913c66d3c7235966ede9d89043ec84aba1b9446209f873c6a` |
| `.planning/milestones/milestone-permissions/notes/phase-4-local-result.md` | `e2e6ea15be581283758c186861efa62f70d99441c9037cc5c4f1375141b69b56` |
| `.planning/milestones/milestone-permissions/notes/phase-4-launch-ceiling.md` | `571277a753d9d906f5828f2c28c7d569a59061bfa4a1ee2c1c4fe0ff6d4f1406` |
| `.planning/milestones/milestone-permissions/notes/milestone-permissions-plan.md` | `e8e910ee0b36137e3ddc96b8ee866629fec6a1173a8f22ffce4c2efac5fd4513` |
| `.planning/milestones/milestone-permissions/notes/reviews/phase-2-r2/FINDINGS.md` | `9812400b0dcf5d4237c21129002e87473e415163ca2519e75b36f727e88f641e` |
| `.planning/milestones/milestone-permissions/notes/reviews/phase-3-r3/FINDINGS.md` | `6349e216b3aa1ebd349bc3a36d02eb2e479a16c1314439779ad504cfd93e03a9` |
| `.planning/milestones/milestone-permissions/notes/reviews/phase-5-r2/FINDINGS.md` | `2e06623ee82325d7111caebae48bbc579b38a570b2ead0f29b27dc275566a015` |
| `.planning/milestones/milestone-permissions/notes/reviewer-change.md` | `c8232185e3cf4cd203803b1999a8997ca8e1b1e3c296681d717de4b8ef925c0f` |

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
