# Review brief: the milestone close

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Independently assess milestone close against the amended plan. Check all six record bodies, the question sweep, parity and index evidence, and specifically compare frozen public rows and final reconciliation, exclusions and unknowns. Confirm visibility with the final inspector version and per-pair availability counts. Report concrete outstanding blockers separately from evidence limits or hardening. State a verdict.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. Procedural dvtm close only, no native progress adoption. The owner explicitly amended G5 and carried live qualification as a residual. Historical failed calls are disclosed and have separate substantive rounds. Full CI runs only after merge into main. The claim is bounded local completion, with no native activation, consumer enforcement, merge, approval of new spending or release claim.

## The change under review

The files below, as they stand at `8075f8e6f512` with uncommitted changes.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/consumer-readiness/notes/consumer-readiness-plan.md` | `f85d1d6245edc70f8f6d9c8370cafb889f9de6ae5b7189493da29bdb92e4831a` |
| `.planning/milestones/consumer-readiness/notes/phase-5-amendment.md` | `855a5a476aca89a499aeb6ebf9ad68eab44ea5eb892b60874925a3f08a9498fa` |
| `.planning/milestones/consumer-readiness/notes/close-question-sweep.md` | `bbdc3bcc9ccb163877bd9ff053181b0e6cf6aa22c99e3b81db7e546680495e5f` |
| `.planning/milestones/consumer-readiness/evidence/close/verification.json` | `266e51e8cb1f4085c07d091b35d892525b9d44d71f881fbfc256a7de019f0ff2` |
| `.planning/milestones/consumer-readiness/evidence/close/record-verification.txt` | `30efc1a76ae4b9f39029b8f997d9f5c029a0e7de3647cfe1d4c9d5809a5d877f` |
| `.planning/milestones/consumer-readiness/evidence/close/review-status.txt` | `5b389c373132e45cf178f03da1f63875b8fdcccab9c903c8dd1d218d5c1e37d5` |
| `.planning/milestones/consumer-readiness/evidence/close/replay.txt` | `6db83488cc10e23c7f3e617a62b4061e88302259bf340d63da89d86d043a77ca` |
| `.planning/milestones/consumer-readiness/evidence/close/record-bodies.md` | `74072096bd8bb5f110b9ca2e74dc555156af7d8344f4a02c9d202a55fe041773` |
| `.planning/milestones/consumer-readiness/evidence/phase-2/public.json` | `dd275d35870a6ab5314a02249ee01291bc6985914a53133f936be8f3ad989984` |
| `.planning/milestones/consumer-readiness/evidence/phase-6/example.json` | `67afe5b193b8a9478e4a3ca578f81fd7f787308a3b295b19fd99faa0878c3190` |
| `.planning/milestones/consumer-readiness/evidence/close/reconciliation.json` | `8d36a25be008af08e5858bafa96677cdabcc8cfa33b9a1a5431e2985c6b71856` |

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
