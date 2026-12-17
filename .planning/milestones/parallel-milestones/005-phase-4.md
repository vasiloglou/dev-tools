---
milestone: parallel-milestones
station: phase-4
skill: "n/a -- repository development"
scope: phase-4
date: 2026-12-17
gates:
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_process_roadmap.py --tb=short -q -k resume_standalone -x"
    exit: 1
    output: "1 failed, 291 deselected in 0.74s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_process_roadmap.py --tb=short -q -k \"resume_standalone or resume_journey or resume_before_launch or resume_lost_launch or resume_commit_before or resume_independent_clone or resume_cache_loss\""
    exit: 1
    output: "1 failed, 9 passed, 282 deselected in 231.97s (0:03:51)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_process_roadmap.py --tb=short -q -k resume_commit_before"
    exit: 0
    output: "2 passed, 290 deselected in 42.82s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_process_roadmap.py --tb=short -q -k \"resume_r1 or (resume_ambiguous and (lost-attachment or no-exclusion or dirty or no-saved-run))\""
    exit: 1
    output: "7 failed, 4 passed, 288 deselected in 20.06s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_process_roadmap.py --tb=short -q -k \"resume_r1 or resume_ambiguous or resume_lost_launch or resume_standalone\""
    exit: 0
    output: "27 passed, 272 deselected in 58.09s"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
slow_cadence:
  command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests -q"
  trigger: "CI when the numbered milestone close record reaches main"
  reason: "Focused tests and parity cover each increment."
evidence:
  - path: .planning/milestones/parallel-milestones/evidence/phase-4/entry.md
    sha256: aeabbce93fb382d01815b749d4106977d94ab17b4d73ed28b8eab14af09d594c
  - path: .planning/milestones/parallel-milestones/evidence/phase-4/final-cost.json
    sha256: eead727dc9a59f211155ade8b7caeabf1dd8a20cfe7f499a0172001b1a9e4ef9
  - path: .planning/milestones/parallel-milestones/evidence/phase-4/journey.txt
    sha256: c3abe343e5194a3aafa2fe1db3ed35defecc268360f43ea2fcb07550413ca40b
  - path: .planning/milestones/parallel-milestones/evidence/phase-4/reach-start.json
    sha256: 2a0f120bb0d31ecad465785782614e2678a215f3474c32bb22a9729f63049539
  - path: .planning/milestones/parallel-milestones/evidence/phase-4/readiness.json
    sha256: d9578b733e93050a8e319e66780492602649cb36a9bf438a85f792462b8e14a6
  - path: .planning/milestones/parallel-milestones/notes/auto-intake.md
    sha256: 4322394d425b9ec7bcb185c39c7c212b6371e61f8f2b81098d203fefb54180d3
  - path: .planning/milestones/parallel-milestones/notes/parallel-milestones-plan.md
    sha256: 90c7db935b365558ba15f147d73f696660a46c49bd14641bbb7234432bbd5973
  - path: .planning/milestones/parallel-milestones/notes/phase-4-answers/README.md
    sha256: 30e3114efe3b947b2631c08474d6ff4710ad41e4218cb30fc9216d27e0ee7329
  - path: .planning/milestones/parallel-milestones/notes/phase-4-corpus/README.md
    sha256: 297f70d974b55ca49b2033912c321d62e6abc193b52d7d8c8648c2d13d285bdf
  - path: .planning/milestones/parallel-milestones/notes/phase-4-gate.md
    sha256: abeb090e12c00566c0d70c62bdb66b9e83bb5377eccd98292705f5e44e590fda
  - path: .planning/milestones/parallel-milestones/notes/phase-4-spec.md
    sha256: 5e9c532958e21cc11cc151e84225ffdf82ad8ae886be4b7caf53b907045c2a23
  - path: .planning/milestones/parallel-milestones/notes/reviews/phase-4-r1/BRIEF.md
    sha256: 57253ef939cbe0bf2fa0e1798d15dd125480b3815011bf3005b733d46d081535
  - path: .planning/milestones/parallel-milestones/notes/reviews/phase-4-r1/FINDINGS.md
    sha256: 58507a2209a9615445c9ba21ea287388f4e3b86b8ffcf0933b4402878ee8a8e8
  - path: .planning/milestones/parallel-milestones/notes/reviews/phase-4-r1/brief.json
    sha256: ce9fc961bfaddaf39258cd2cf69abdf02f0b1a55f4c654e95c72910b7dbc13d3
  - path: .planning/milestones/parallel-milestones/notes/reviews/phase-4-r1/diff.patch
    sha256: b10120a3a0907b572357d5bb91b77b5dd5947ba273643b19986923784ed32de2
  - path: .planning/milestones/parallel-milestones/notes/reviews/phase-4-r1/review.md
    sha256: 7fb29e893930152418b8e4508650f72a94ccbb8939555ef6ff514e98342aa089
  - path: .planning/milestones/parallel-milestones/notes/reviews/phase-4-r1/run.json
    sha256: 3fe67b56e5962ea803582f515dc2e00c5212ff73b040db6ffe1450a44a073ada
---

# Claim

The focused G4 recovery and paired journey checks for O7 and O8 exited 0 across the corrected selections. Both isolated plugin installations completed the six-milestone example. See journey.txt for the 48 public events.

## What shipped

The delegated ruling at 1f43bb60 preceded failing fixtures at 14c991f4. At 28bb9a23 status reads the current evidence without launching work. Resume checks the authenticated selection and outstanding operations, reattaches to live workers and reconciles committed results. Stop and settlement precede retry. Missing hand-off exclusion blocked the second clone. The cache-loss fixture replays verified history through 28 before releasing 31.

The first three selections ran on this Mac by owner instruction. The first run rejected status. Both journeys finished before a separate checkpoint assertion failed. The controller verifies the plan on a fresh close-only entry. The corrected expectation requires precisely that additional check and preserves equality of receipts, spending and all other effects.

Gemini phase-4-r1 covered 65cea952 through 28bb9a23. The driver ran review regressions on beast-3 after the updated location instruction. F1 dropped a handle during a phase-to-close exchange. F2 reached host lookup before invocation validation. F3 accepted any ambiguity exit. All three are fixed at c173d2ad. Status exited 0 with three findings and no problems. One reviewer is one reviewer. No independent diff opinion covers the repair.

Five measured implementation attempts this phase. Private usage checks exited 0 with 21, 32, 11, 6 and 25 observations. Since intake ten attempts including one qualification and two Gemini calls through this phase. The supervisor applied the measured edits, generated copies and index, updated catalog pins and retained the redacted trace. The remote regression tree omitted only the intervening review and intake commit. Both trees matched after synchronization to c173d2ad.

## Gate output (verbatim)

~~~text
2 passed, 290 deselected in 42.82s
7 failed, 4 passed, 288 deselected in 20.06s
27 passed, 272 deselected in 58.09s
~~~

## Refactoring review

Extracted receipt_writers for the original acceptance path and recovery while preserving the ordinary clean-tree requirement. Reused the coordinator for run and resume. Keep host attachment outside the reservation lock. No further refactor needed.

## Boundary -- what this result did NOT establish

The host supplies durable private operation and grant evidence, process isolation and exclusive takeover. No live unattended deployment, distributed lock, production backend run, full parity, reach replay or full suite. Original and applicable approval 5e9c532958e21cc11cc151e84225ffdf82ad8ae886be4b7caf53b907045c2a23 from 1f43bb60 through c173d2ad yielded source 572/3200 (0.179), tests 492/1350 (0.364), fixtures 3/200 (0.015) and generated 404/2500 (0.162). The estimates and paths are in final-cost.json. No additional product phase planned.

## Refuted premises

The controller validates the plan even for a close-only restart. A live worker may advance during attachment. A cached reservation snapshot cannot justify releasing the slot or discarding the handle.

## Open questions

- Close · Which event released milestone 31 and what held phase 3?
- Close · Which revisions, workers and effects were reconciled after interruption?
- Close · Which provider and client combinations have live evidence and which have offline evidence only?
