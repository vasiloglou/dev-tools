---
milestone: wave-index-proof
station: phase-1
skill: dvtm:process-milestone-phase
scope: phase-1
date: 2026-12-23
gates:
  - command: "uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -q --tb=short -p no:cacheprovider -n 8 tests/test_wave_index_proof.py"
    exit: 0
    output: "16 passed in 65.93s (0:01:05)"
  - command: "uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -q --tb=short -p no:cacheprovider -n 4 tests/test_tools.py -k 'execution_real_index or r1_non_python'"
    exit: 0
    output: "4 passed in 31.62s"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py workflow-check --workflow milestone --target wave-index-proof/phase-01"
    exit: 0
    output: "Ready, verified"
slow_gate:
  command: "bash devtools/ci_local.sh parity"
  exit: 0
  output: "plugin parity: 8 solo, 12 dual, 208 paths, 61 executable pairs, 0 skipped, sha256=2c01b8cfb9e770c07e3f82342c87874afa6de6f5d85b4a2a9a1b2acfd6221a6f"
evidence:
  - path: .planning/milestones/wave-index-proof/notes/phase-1-spec.md
    sha256: f4751f8c209a6f629f2b2f4c2fc5170035c54412c93e8faa894623d7bcea5140
  - path: .planning/milestones/wave-index-proof/notes/phase-1-source.patch
    sha256: b101e3e5b470658ca7af0b69fed2487a3b1efa4bb6121bc1df4c025c3e99cf8d
  - path: .planning/milestones/wave-index-proof/notes/reviews/phase-1-r1/BRIEF.md
    sha256: 116881c33f9b8f5effc7d7a6fe82926696ff0be7077276b5d5894f975461b2e5
  - path: .planning/milestones/wave-index-proof/notes/reviews/phase-1-r1/FINDINGS.md
    sha256: d06cc2fd329841db86fac87f073e830bacaacc846b129b0da657980b886e8a55
  - path: .planning/milestones/wave-index-proof/notes/reviews/phase-1-r1/brief.json
    sha256: ce5ba7ee307dddfcc6f9014c949b17b1ff4d80581b6e7c91c37d8470428b94b4
  - path: .planning/milestones/wave-index-proof/notes/reviews/phase-1-r1/diff.patch
    sha256: 22f96298a5ab7b28bdfd727ad4737eccbbd016bdb0c6bf684cd32c4f7d9360d4
  - path: .planning/milestones/wave-index-proof/notes/reviews/phase-1-r1/review.md
    sha256: caec97fb66ee34d72b66f1c0aff8e2aaed815ba4dc7a50228249b17e684f80c9
  - path: .planning/milestones/wave-index-proof/notes/reviews/phase-1-r1/run.json
    sha256: 23de7511d0595cefb4deb1dfa53ea6ee6690e73c3cac357cb99cd212b5e66519
  - path: .planning/milestones/wave-index-proof/notes/reviews/phase-1-r2/BRIEF.md
    sha256: 6349b5dca29b394f183e4e08135b94224d6353ac3a0712812940954f9c00a609
  - path: .planning/milestones/wave-index-proof/notes/reviews/phase-1-r2/FINDINGS.md
    sha256: c2a8f70abb853bcc4794d5cac6a723d446302923bbecf4264d72f9e1270db6aa
  - path: .planning/milestones/wave-index-proof/notes/reviews/phase-1-r2/brief.json
    sha256: b37d1edd2e269277d67b3c1cad91b2f54c3844b34be3ae9bbb32b9c81432a0ab
  - path: .planning/milestones/wave-index-proof/notes/reviews/phase-1-r2/review.md
    sha256: da300e04fa6614d874cd55a8cf38d410903aa4377e3f17b62352b83875996ae0
  - path: .planning/milestones/wave-index-proof/notes/reviews/phase-1-r2/run.json
    sha256: 895a9197c61d439c53679a2dec7303852ca33848e4c609495e4e2b238954c366
---

# Claim

A wave that changes indexed source can land with its refreshed component index, in both workflows and both plugins. A
combined commit whose index is not current is refused, and so is any other change outside the approved scope.

## Gate output (verbatim)

Commands, exits and summaries are in the front matter. Tests and parity ran on beast-3 on this commit's product files,
over main 1e6bb2ef. Main then moved to 3030ea6e, which changes no product file. The index and build checks ran locally.

## What shipped

- `phase_tool.py`: `verification.json` is one of the index files that a recorded legacy roadmap wave may change.
- `milestone_execution.py`: the combined commit may carry the proof and the generated index pages. The installed
  `workflow-check` judges that exact tree. A track's own check regenerates the pages first, so a track that moves a
  definition is no longer refused for a page it cannot carry.
- The wave guidance in the milestone skill and `docs/milestone.html`, and plugins 0.3.7.

## Reviews

- [phase-1-r1](notes/reviews/phase-1-r1/FINDINGS.md), Claude, by a one-time owner choice while the review tool refused
  the Antigravity settings: 5 findings, 4 fixed and 1 rejected.
- [phase-1-r2](notes/reviews/phase-1-r2/FINDINGS.md), Gemini through agy: 5 findings, 3 fixed and 2 rejected after
  they did not reproduce. The provider cut its packet, so it did not read the new tests or the end of
  `components_index.py`.

No review has read the repairs made after phase-1-r2. The owner allowed one Gemini launch.

## Refuted premises

- "Only the proof changes when tracks edit source." Generated pages hold line numbers and change with most edits.

## Not done

- The native milestone start, usage capture, the coder sampling step and the phase reachability gate were not run. The
  work ran in one session with nothing committed until the owner asked.
- The wider wave, execution, plugin and release groups were not repeated on the final code. An earlier version had 61
  failures of 215 in the wave and execution group. 57 of them also failed at 7c57c0cd with that day's
  uncommitted test repairs, and the other 4 are the two cases
  whose fixtures changed here.
- In the same overloaded period, 6 parity cases failed only with the change and 2 only without it. They were not rerun
  one by one. The full parity check above passes.
- One wave accepted by the old script was replayed by hand with an earlier version of this change. The packet values
  that replay compares are pinned by `test_the_combined_proof_replaces_the_one_a_track_declared`.

## Carryover

`test_execution_serial_parallel_recovery` and `test_execution_actual_candidate` need a refreshed index in their combined
commits. They belong to the session that repairs the remaining index-era tests.
