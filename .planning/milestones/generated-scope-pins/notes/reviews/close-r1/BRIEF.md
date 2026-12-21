# Review brief: the milestone close

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Is generated-scope-pins ready to close? Check that every plan obligation (O1-O6) and dvt-close requirement is discharged or honestly deferred, that the close gates and the question sweep cite real evidence and answer each question, that the plan repairs keep the prior wording and match the refuted premises, and that the residuals (Q5, digest pruning, R-1) and the CI failure explanation are stated accurately.

## The change under review

The work from `34e4d29ae1ee08f69c7cc473b0a11c486c1be51a` to the working tree at `62992790f1ad`. Its diff is `.planning/milestones/generated-scope-pins/notes/reviews/close-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/generated-scope-pins/notes/reviews/close-r1/diff.patch` | `f729bba87d2a59241a633499a03b1358fb6796313797de5712b8a7fe53858d39` |
| `.devtools/components/scope-rulings/generated-dvtm.json` | `48f204610134ca59c6fd5c953731f1fa8660c22307227884662c16c775b46a01` |
| `.devtools/components/scope-rulings/generated-dvtp.json` | `25c72f0d07f2853549f2fe1b3cc4e24f4809f2fe9c8c8b279e9068036b2d146c` |
| `.devtools/components/scope.json` | `773ab97eb2ee483dd695ecd947ac03fdfaa716d3754a1132c62c490afe578b7e` |
| `.devtools/components/verification.json` | `0a59372bbb2454f0ea11eca8967984cd67ef41bbe730697be1cdac3dbb7342ce` |
| `.planning/milestones/generated-scope-pins/004-phase-3.md` | `75183c2f7784337da5822b0a75a9198dc02a951cdd4472c40ab842bc0488d517` |
| `.planning/milestones/generated-scope-pins/evidence/close/verification.md` | `7145c0421ad38d2c17a3c8fa6489ebdee82e663a804b134262ce1e329d66c799` |
| `.planning/milestones/generated-scope-pins/evidence/phase-3/scope-digest.md` | `f19997ef114f0ad5f4e392e79ec0f3fae94ac4e3a034e292518176acfbd3c89e` |
| `.planning/milestones/generated-scope-pins/notes/auto-intake.md` | `ece09023957ecffce909f996c36bd63a568565d39a1dc02bcebadb7c50a54127` |
| `.planning/milestones/generated-scope-pins/notes/generated-scope-pins-plan.md` | `d196b5a8d7da0b0233194727bf88c75b6f3aa6ac9b51f5144b536b2d39b3d1c7` |
| `.planning/milestones/generated-scope-pins/notes/phase-3-owner-waivers.md` | `6d7d48222e95ccd8da38ee731bdc45a238e941f0caf4eb50e5bf32531b001ef8` |
| `.planning/milestones/generated-scope-pins/notes/phase-3-reach-start.json` | `75f18db35afc862462289a3c178ec4a883a36c51dc459d82fd04cbe0e2244e49` |
| `.planning/milestones/generated-scope-pins/notes/phase-3-ruling.md` | `e9e310319078bb2f849bcbc4580750be77f6cbf61b072a10f4bbf822fb4b9c72` |
| `.planning/milestones/generated-scope-pins/notes/phase-3-spec.md` | `a62f210f57f5114e65c815c4321b70e3ea12f62c68958ede4255048d52a2275d` |
| `.planning/milestones/generated-scope-pins/notes/reviews/phase-3-r1/BRIEF.md` | `c57eeed2e36bd9188a993f753af2742800e09ded8ff62a722cc0d86643294e52` |
| `.planning/milestones/generated-scope-pins/notes/reviews/phase-3-r1/FINDINGS.md` | `9b126a23745dc0bda44e950de9e5ca4875ac263363130109d5ad7e33557d64f0` |
| `.planning/milestones/generated-scope-pins/notes/reviews/phase-3-r1/brief.json` | `ccbe82cb0b5e53b3ebefba179fb76b3d7801bcd5bb473fbfbcdcf59b896901f7` |
| `.planning/milestones/generated-scope-pins/notes/reviews/phase-3-r1/diff.patch` | `9ca2db4399f60be132ee6b183045dc78a086b3abcbff05b747cc42b0ea773ea7` |
| `.planning/milestones/generated-scope-pins/notes/reviews/phase-3-r1/review.md` | `184d8dec15ee0c89ac7e73fa0074bbfa48fb0002e0defe213471681073b9e1b4` |
| `.planning/milestones/generated-scope-pins/notes/reviews/phase-3-r1/run.json` | `4319020f6453553afeee7b245ec734c8745ecc28da8cc7eddd6a3d2ffa27c8c1` |
| `CONTRIBUTING.md` | `8d677150640875a371b81579408e27a2b04cb7aee0b689aa72a7965b4580fdbb` |
| `docs/components.html` | `02c08bb729cd8e0bcfbea7d43d71f79a6b953369462928e4ca715587c1a1e7de` |
| `.planning/milestones/generated-scope-pins/001-plan.md` | `75d4f53238e6fed6ef5af62ee5be122e718d196157486f892731719cdc1901fc` |
| `.planning/milestones/generated-scope-pins/002-phase-1.md` | `142d729edf14afc0cffc53d7724e18127f6210b92b67809ca5c65d48817e14e8` |
| `.planning/milestones/generated-scope-pins/003-phase-2.md` | `444578591cefc5aec47149d9b52750f42e481aa016dbcdf33f10398af396ae40` |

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
