# Review brief: the milestone close

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Does the integrated milestone at ccb0fd3 meet its owner-approved exit predicates? Check the phase-3 round-two repairs, joint phase and PR evidence, the three real adoption outcomes and the question sweep. Identify any reproducible blocker separately from residuals. Local full suite and main-only CI are independently verified by the driver.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. An enabled phase and a standalone PR independently require revision-bound evidence. A committed forged start after rename cannot drop local obligations. Inconclusive and candidate findings alone never discharge a row.

## The change under review

The files below, as they stand at `ccb0fd33d3c1`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/reachability-evidence/notes/reachability-evidence-plan.md` | `0c756abb4a368ef1f999eaafb21f3d75402abe0153c18a80c0ab835f34d2dabf` |
| `.planning/milestones/reachability-evidence/001-plan.md` | `15a85a1803712925ae2b774fcc946b8173f15537e9a957758ead1226d39159ec` |
| `.planning/milestones/reachability-evidence/002-phase-1.md` | `2c67bbbf9063f542f131aeb2cb058783e6cd32f5e8fec4ad1311f4925bda70d4` |
| `.planning/milestones/reachability-evidence/003-phase-2.md` | `af8308c3a9f210e1fb2fbd66fe99f44213ee5a62bac161aa2981366e096578ff` |
| `.planning/milestones/reachability-evidence/004-phase-3.md` | `22b10cb091a14f1eeefe2797839f4ba05dade260a73ab0175aae899d5c510584` |
| `.planning/milestones/reachability-evidence/notes/close-sweep.md` | `b3a027e40901a95072aeda8f22c3a36e0bd6e3ca42006e22ab5e4953de3b3138` |
| `.planning/milestones/reachability-evidence/notes/phase-3-adoption.json` | `e3296151db318aaad5de4765070df893753ee59bf4a0f5081e53781ad4bd7f2f` |
| `.planning/milestones/reachability-evidence/notes/reviews/phase-3-r2/FINDINGS.md` | `e5211c1bd25955fc838c8d753772052c590bf9c10843852631484aa9cfda878e` |
| `skills/commit-checks/scripts/reach_changes.py` | `ddf4280e5106e709e051b3119ee51c35600d78d630c41f66b0d6bd22d075aec9` |
| `skills/commit-checks/scripts/reach_evidence.py` | `02d86bfeb2535b737a74371ddd9a97373b9471aaa1cefd7c4ea2d085eafaf975` |
| `skills/commit-checks/scripts/reach_evidence.orm.json` | `864ff776cbd6bf5fa2bc392300213652ac9dccf0e7f73ac637be87214c2f41a3` |
| `skills/commit-checks/scripts/reach_probe.py` | `e31d3505563e06d13c7652390aec6da4a493abfef4dd92c28f2a348453160fe5` |
| `skills/commit-checks/scripts/reach_gate.py` | `f597549789234be867a970ec66a516a7a0ef6e519ceddd9fc4c379b1a5fb71b6` |
| `skills/phase/process-phase/scripts/phase_tool.py` | `78d203e6ae6752717a5403cc746254e7fab1c1fdd186dfee2836484aa50220ee` |
| `tests/test_reach_gate.py` | `a9c117bd2a2a0bf57214853a55a9fb1dc18e091913f8648f509830053a303b22` |
| `tests/test_reach_changes.py` | `1b2d210a2d3ddf7d8433e6aca8187fd34acb76fa6ad36c6a17ade5c2129c711e` |
| `tests/test_reach_evidence.py` | `84e163949561c748575b4beed099bc2b4477cd7dcd8aac3578eca3b59b819153` |
| `.github/workflows/gates.yml` | `bd60a4f3dfbd939a6520a37998a71c79b52eb87efbaa947b8015545c39313672` |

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
