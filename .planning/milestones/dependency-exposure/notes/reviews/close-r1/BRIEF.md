# Review brief: the milestone close

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Does the evidence support closing dependency-exposure under the record-based protocol with an offline qualification only? Check the supplied evidence for the phase claims and historical hash checks, all required gates, scoring repairs, opt-in limits and question sweep. Identify material blockers or inaccurate claims with reproducible evidence. Stay read-only, no remote requests or subagents. Separate acceptance from any future trial or publication. Be concise.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. The four phases deliver the advisory roadmap capability and an offline scoring experiment with verified controls and no claim of live benefit. Prospective evaluation stays with the owner. No deployment or tag.

## The change under review

The files below, as they stand at `eff2c082e8f4`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/dependency-exposure/notes/dependency-exposure-plan.md` | `c816323acef77976bf0adc5189303a024f1119fb02e6dcf2b6553a78c2cf7773` |
| `.planning/milestones/dependency-exposure/001-plan.md` | `dbdede83f2c87dbee9b49b18a160199725b69eb0cde7b915b50dedf93542778f` |
| `.planning/milestones/dependency-exposure/002-phase-1.md` | `91de5c6bf7a3d0627a5512d39e3d4221f57506fc7a66bdf5bf9caad4595bc57c` |
| `.planning/milestones/dependency-exposure/003-phase-2.md` | `17fa8c9f39b08b6b5ba7ec993d4e6162e8de4c8b874f486afc3d2a95f6a26bca` |
| `.planning/milestones/dependency-exposure/004-phase-3.md` | `d3c67d98f4ba66522a8dbb40131ba4c4f7c4fc7b065412283c172b2a9e608978` |
| `.planning/milestones/dependency-exposure/005-phase-4.md` | `c7c73060a84b2a827c60f4d47e52ad37851c462440e82fc789c04e668170395e` |
| `.planning/milestones/dependency-exposure/notes/close/verification.json` | `980716bd9ca6039629e378718dc8066140ec095ff4c1a71429ed95203209ecd5` |
| `.planning/milestones/dependency-exposure/notes/close/history.json` | `8f36f2e085940b95c1837dffa4bc6716c8f0b0ae291bf717ccd3da2e7465228a` |
| `.planning/milestones/dependency-exposure/notes/close/sweep.md` | `684bb11e41fb1e901823b68c525eea9af071ee18689d112d4862722a56671391` |
| `.planning/milestones/dependency-exposure/notes/phase-4/decision.md` | `c0d1ab96571d34b0488df6430dafa31b4cbdcd7ac169464b29475d5435fa7251` |
| `.planning/milestones/dependency-exposure/notes/phase-4/reviewer-selection.md` | `78e48c2f6a2ecffa3c0a96d4236545c6fe04159ecc1d76cdade2cac4d0438194` |
| `.planning/milestones/dependency-exposure/notes/phase-4-spec.md` | `06409175a4ef20fb39fbf9fc4f63cba3c2f4d4ecc93006e1a9e2268ae4018739` |
| `.planning/milestones/dependency-exposure/notes/reviews/phase-4-r1/FINDINGS.md` | `df75c12877c6fed2d37c07097f69088e52f523e5adddd348ab131cbb25a1f543` |
| `skills/dependency-exposure/SKILL.md` | `99ed0a755f4fb2b1bb31cd1a6720707234c32cdc26a7e4b0e7c052b4c1639425` |
| `skills/dependency-exposure/references/forecast.md` | `40a0b87bcd45402a0d3bc73ba9e9b479459a9dd5a1f80f28e47bf6044f3ff92d` |
| `skills/dependency-exposure/scripts/partition_forecast.py` | `0b4d682a72d738f022c44b5c6c494b7574efec17b4a4ef8429d909debe69d8c5` |
| `examples/dependency-exposure/README.md` | `bd64651d50cf31896fe7d07bc799a9d3bf43abdf64a0a4b141777afb526fd76c` |
| `examples/dependency-exposure/forecast.py` | `3556b9e5eef3d642f11f368a98b46ff6b667aa7091adc9411355624eeecc1bcd` |
| `examples/dependency-exposure/compare.py` | `db56aec335c4a5dcb0553d53cd9836615a00da523edfcdfd81111b102b2d84e4` |
| `tests/test_partition_forecast.py` | `c6f4986b3b13d5bf16ea4b6d7149edd49bf6a1ddd255635e1d5157641c340fa8` |
| `docs/dependency-exposure.html` | `bf3db11f4dc113722be8e0d3452fc9017cb0a46429e52d97f530cc830de901bd` |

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
