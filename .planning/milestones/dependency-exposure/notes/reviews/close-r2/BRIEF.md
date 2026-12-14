# Review brief: the milestone close

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Is this evidence sufficient to close dependency-exposure locally under D6, for an offline qualification only? Inspect the phase gates, scoring repairs, opt-in limits, historical check results and question sweep. The first packet was cut during phase 3. Confirm the final visibility code, phase 4 experiment count and both sweep questions, or report truncation. Judge recorded evidence, distinguish gaps from defects, and identify any material blocker with a reproducer. Do not assume access to Git or independently rerun hashes, gates or earlier reviews. The numbered close and separate ruling follow review. Stay read-only. No tools, network or delegation.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. The four phases deliver an advisory roadmap capability and an offline experiment. Live benefit is unproven. No trial, publication or inherited approval of changes is claimed.

## The change under review

The files below, as they stand at `eff2c082e8f4`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/dependency-exposure/notes/close/verification.json` | `980716bd9ca6039629e378718dc8066140ec095ff4c1a71429ed95203209ecd5` |
| `.planning/milestones/dependency-exposure/notes/close/sweep.md` | `684bb11e41fb1e901823b68c525eea9af071ee18689d112d4862722a56671391` |
| `.planning/milestones/dependency-exposure/notes/close/review-extract.txt` | `b6aa0b8d53d84a017d754674883dfe15c791e5e32161b28b44a6f65583a381c0` |
| `.planning/milestones/dependency-exposure/notes/phase-4/decision.md` | `c0d1ab96571d34b0488df6430dafa31b4cbdcd7ac169464b29475d5435fa7251` |
| `.planning/milestones/dependency-exposure/notes/phase-4/reviewer-selection.md` | `78e48c2f6a2ecffa3c0a96d4236545c6fe04159ecc1d76cdade2cac4d0438194` |
| `skills/dependency-exposure/scripts/partition_forecast.py` | `0b4d682a72d738f022c44b5c6c494b7574efec17b4a4ef8429d909debe69d8c5` |
| `.planning/milestones/dependency-exposure/notes/reviews/phase-1-r1/review.md` | `54417e2289557b840c74a0918958a07ad4c08ecb89213e5ecc6be79e11458d95` |
| `.planning/milestones/dependency-exposure/notes/reviews/phase-2-r1/review.md` | `4d063d2a365701f4c8d378bee47bb87a11ec83522a73a042d485ff5e9d79ee56` |
| `.planning/milestones/dependency-exposure/notes/reviews/phase-3-r1/review.md` | `b006e14daa9ff402a15774339fead4f7b9f8442b7b38656a713252b7b0df8280` |
| `.planning/milestones/dependency-exposure/notes/reviews/phase-4-r1/review.md` | `b33299a911fb6788a240b5d9e5f64eb2a40ac45cabd8b88f14610cad836913c1` |
| `.planning/milestones/dependency-exposure/notes/reviews/phase-1-r1/FINDINGS.md` | `8b8dd34d0c70f80fab3b0d36cc326ebcec49e131359dbda1a2201f00233e25e5` |
| `.planning/milestones/dependency-exposure/notes/reviews/phase-2-r1/FINDINGS.md` | `32f37949fad7f836c87801e49ede82c543838b039e4709560babfb9045cfb842` |
| `.planning/milestones/dependency-exposure/notes/reviews/phase-3-r1/FINDINGS.md` | `d4e1443c10eb24540ef911635bb3fdc47ed18cd3a19d70df784cdc8ff66d216f` |
| `.planning/milestones/dependency-exposure/notes/reviews/phase-4-r1/FINDINGS.md` | `df75c12877c6fed2d37c07097f69088e52f523e5adddd348ab131cbb25a1f543` |
| `.planning/milestones/dependency-exposure/notes/close/packet-end.txt` | `b62a4e5f2e04d4980c0c2d73912ed86c815a1c13af336ca9ab11532ba8d5d8cd` |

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
