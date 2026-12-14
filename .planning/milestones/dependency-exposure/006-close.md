---
milestone: dependency-exposure
station: close
skill: process-milestone
scope: close
date: 2026-12-14
gates:
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_dependency_exposure.py -q"
    exit: 0
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_partition_forecast.py -q"
    exit: 0
  - command: "bash devtools/ci_local.sh parity"
    exit: 0
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base f1b498de7c8d80d83f45ecbb13eaf9a70c10c516"
    exit: 0
  - command: "uv run --no-project --python 3.11 python examples/dependency-exposure/compare.py"
    exit: 0
  - command: "uv run --no-project --python 3.11 python examples/dependency-exposure/forecast.py"
    exit: 0
  - command: "uv run --no-project --python 3.11 python devtools/release_plugins.py status"
    exit: 1
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
  - command: "python3 INSTALL/skills/coders/scripts/coders_tool.py check --base origin/main"
    exit: 0
  - command: "python3 INSTALL/skills/commit-checks/scripts/reach_gate.py pr --target origin/main --output PRIVATE/close/reach.json"
    exit: 0
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range origin/main..HEAD"
    exit: 0
  - command: "python3 INSTALL/skills/process-phase/scripts/review_tool.py run .planning/milestones/dependency-exposure/notes/reviews/close-r1 --reviewer agy --wait"
    exit: 0
  - command: "python3 INSTALL/skills/process-phase/scripts/review_tool.py status .planning/milestones/dependency-exposure/notes/reviews/close-r1 --format json"
    exit: 0
  - command: "python3 INSTALL/skills/process-phase/scripts/review_tool.py run .planning/milestones/dependency-exposure/notes/reviews/close-r2 --reviewer agy --wait"
    exit: 0
  - command: "python3 INSTALL/skills/process-phase/scripts/review_tool.py status .planning/milestones/dependency-exposure/notes/reviews/close-r2 --format json"
    exit: 0
slow_cadence:
  command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests -q"
  trigger: "numbered close merged into main"
  reason: "project close CI matrix"
evidence:
  - path: .planning/milestones/dependency-exposure/notes/dependency-exposure-plan.md
    sha256: c816323acef77976bf0adc5189303a024f1119fb02e6dcf2b6553a78c2cf7773
  - path: .planning/milestones/dependency-exposure/001-plan.md
    sha256: dbdede83f2c87dbee9b49b18a160199725b69eb0cde7b915b50dedf93542778f
  - path: .planning/milestones/dependency-exposure/002-phase-1.md
    sha256: 91de5c6bf7a3d0627a5512d39e3d4221f57506fc7a66bdf5bf9caad4595bc57c
  - path: .planning/milestones/dependency-exposure/003-phase-2.md
    sha256: 17fa8c9f39b08b6b5ba7ec993d4e6162e8de4c8b874f486afc3d2a95f6a26bca
  - path: .planning/milestones/dependency-exposure/004-phase-3.md
    sha256: d3c67d98f4ba66522a8dbb40131ba4c4f7c4fc7b065412283c172b2a9e608978
  - path: .planning/milestones/dependency-exposure/005-phase-4.md
    sha256: c7c73060a84b2a827c60f4d47e52ad37851c462440e82fc789c04e668170395e
  - path: .planning/milestones/dependency-exposure/notes/phase-4/reviewer-selection.md
    sha256: 78e48c2f6a2ecffa3c0a96d4236545c6fe04159ecc1d76cdade2cac4d0438194
  - path: .planning/milestones/dependency-exposure/notes/phase-4/decision.md
    sha256: c0d1ab96571d34b0488df6430dafa31b4cbdcd7ac169464b29475d5435fa7251
  - path: .planning/milestones/dependency-exposure/notes/close/clarifications.md
    sha256: 7e6aa30197d0cadfab05aea18f15cbe940dc2a22146271b5048d767a602ba05d
  - path: .planning/milestones/dependency-exposure/notes/close/history.json
    sha256: 8f36f2e085940b95c1837dffa4bc6716c8f0b0ae291bf717ccd3da2e7465228a
  - path: .planning/milestones/dependency-exposure/notes/close/packet-end.txt
    sha256: b62a4e5f2e04d4980c0c2d73912ed86c815a1c13af336ca9ab11532ba8d5d8cd
  - path: .planning/milestones/dependency-exposure/notes/close/review-extract.txt
    sha256: b6aa0b8d53d84a017d754674883dfe15c791e5e32161b28b44a6f65583a381c0
  - path: .planning/milestones/dependency-exposure/notes/close/sweep.md
    sha256: 684bb11e41fb1e901823b68c525eea9af071ee18689d112d4862722a56671391
  - path: .planning/milestones/dependency-exposure/notes/close/verification.json
    sha256: 980716bd9ca6039629e378718dc8066140ec095ff4c1a71429ed95203209ecd5
  - path: .planning/milestones/dependency-exposure/notes/reviews/close-r1/BRIEF.md
    sha256: efa3c6262e07db78045fc1987e4b34d5f143681e7afaf9daf7c7318a7ccf663d
  - path: .planning/milestones/dependency-exposure/notes/reviews/close-r1/FINDINGS.md
    sha256: 3512abcf4fda618af2cb83d46419295bf8b194b7f0b4fcf7c8477aba4cfdbd93
  - path: .planning/milestones/dependency-exposure/notes/reviews/close-r1/brief.json
    sha256: 459bde9661ddf9ad88349fbe22b17dfeefc5fe8acb30cd682b98af0bafda8f8e
  - path: .planning/milestones/dependency-exposure/notes/reviews/close-r1/review.md
    sha256: b7780d8709d12381c6eb02ee940901e9d94c3d0835ba60183f5a4aaee546f758
  - path: .planning/milestones/dependency-exposure/notes/reviews/close-r1/run.json
    sha256: 0c36904297ab15895d99aabc796a04a59dd6edf11a52b65ade177ca81ae64c25
  - path: .planning/milestones/dependency-exposure/notes/reviews/close-r2/BRIEF.md
    sha256: 798228a8e76f5fc779fcb590ada67bbd05a18578d31ddeee367055bdaaa68144
  - path: .planning/milestones/dependency-exposure/notes/reviews/close-r2/FINDINGS.md
    sha256: 62c89c728de7cb1bd2d3e2f2b36cafc823bed037d9f111c650f3a273c761f681
  - path: .planning/milestones/dependency-exposure/notes/reviews/close-r2/brief.json
    sha256: 3b25c8d46d1dd36f0702c9151dd3d155e2e1f79659dbe4c567406f7deefa0343
  - path: .planning/milestones/dependency-exposure/notes/reviews/close-r2/review.md
    sha256: 7ddf4ea5a346ce68ae314a14e7bd6d6a9ae133c5bd42a76b54416670fed74a28
  - path: .planning/milestones/dependency-exposure/notes/reviews/close-r2/run.json
    sha256: 630a672874a579683e9539ba9227a6cb2fc3107c83840b0c0ae511a61a6dd16b
  - path: .planning/milestones/dependency-exposure/notes/close-ruling.md
    sha256: 078f8a3f9d1f4aa43d4245570435c19088ae7dc6bf67919f20b3f26401f120c3
  - path: skills/dependency-exposure/SKILL.md
    sha256: 99ed0a755f4fb2b1bb31cd1a6720707234c32cdc26a7e4b0e7c052b4c1639425
  - path: skills/dependency-exposure/references/forecast.md
    sha256: 40a0b87bcd45402a0d3bc73ba9e9b479459a9dd5a1f80f28e47bf6044f3ff92d
  - path: skills/dependency-exposure/scripts/partition_forecast.py
    sha256: 0b4d682a72d738f022c44b5c6c494b7574efec17b4a4ef8429d909debe69d8c5
  - path: skills/phase/process-phase/scripts/phase_tool.py
    sha256: db52557bb3cac99c7b2910044d9cf5afe50c5ce48c53549a53bea8217db0b1d9
  - path: docs/dependency-exposure.html
    sha256: bf3db11f4dc113722be8e0d3452fc9017cb0a46429e52d97f530cc830de901bd
  - path: examples/dependency-exposure/README.md
    sha256: bd64651d50cf31896fe7d07bc799a9d3bf43abdf64a0a4b141777afb526fd76c
  - path: examples/dependency-exposure/round_trip.py
    sha256: b59c6231719478eb045130109fb78dc455e80233dc6af6b41eddb94fe2b9838d
  - path: examples/dependency-exposure/compare.py
    sha256: db56aec335c4a5dcb0553d53cd9836615a00da523edfcdfd81111b102b2d84e4
  - path: examples/dependency-exposure/forecast.py
    sha256: 3556b9e5eef3d642f11f368a98b46ff6b667aa7091adc9411355624eeecc1bcd
  - path: examples/dependency-exposure/forecast-pins.json
    sha256: b0ac3447a508ad4322055b00c15c54a1bca4dd596ad9506930fd13873e2a4771
---

# Dependency exposure · local close

## Claim

All four planned phases have records. The three selected close commands exited 0 on eff2c082. The independent review and the [delegated ruling](notes/close-ruling.md) are separate from those results. This is a local milestone close on codex/dependency-exposure. No pull request, push, merge, tag, deployment or live forecasting trial is part of it.

| Record | Established |
|---|---|
| [001](001-plan.md) | The owner approved the revised plan with anonymous attribution and delegated the subsequent rulings. |
| [002](002-phase-1.md) | The offline bookshop reproduces two different issues. A producer supplies a dependency through a directory. A strict reader rejects an added notice. Both the refusal and the corrected payload can be replayed. |
| [003](003-phase-2.md) | An explicit request on a committed roadmap wave yields direction and witnesses for shared reads, exact declared symbols and absolute Python imports. No dispatch or change of defaults. |
| [004](004-phase-3.md) | The first candidate and a subsequent repair have distinct identities. Exact new import sites and qualified ownership show why the later helper earns no first credit. |
| [005](005-phase-4.md) | A standalone offline scorer and operating protocol separate risk statements, directed pairs, votes and verified events. Both plugins and relocated sync have coverage. |

## Results and decisions

The bookshop preview found one ordered pair among six potential directions. Its first candidate contained no new cross-plan import. The repair added one. A second wave had only a writer. Two scripted submissions identified the missing reader and unknown field, earning one verified additional repair event and zero pairs. Three of six statements across the exercise verified. These counts are tests of the instrument. They are not model estimates. The [experiment decision](notes/phase-4/decision.md) leaves live benefit unproven and the prospective decision with the owner.

The [question sweep](notes/close/sweep.md) covers the two plan questions and the open questions from all records. Implementation assumptions about label matching, directory reads, direct definitions, moved names, event identity and repeated inputs were corrected within the phases. The approved plan already required these distinctions. No plan repair is owed. There is no new milestone or live budget.

## Impact and verification

The [history check](notes/close/history.json) verified 216 recorded artifact hashes at their introducing commits. Later phases deliberately changed some files. It also checked the frozen inputs at the phase rulings and confirmed completed entry and exit checks across eight measured driver turns with 660 observations and no reported trace issues. The raw journal and driver identifiers stay private. [Exit evidence](notes/close/verification.json) includes the commands, output summaries, impact checks and hashes. The range check ended at 2c5ec5b3. The other ten recorded checks ran at eff2c082, the following phase 4 record. Project policy runs the full Linux and macOS test matrix when a numbered close reaches main.

The last phase ran the expanded packaging and release selection, 532 checks, and the existing wave selection, 66 checks, both with exit 0. Both isolated installations exercised 180 paths and 43 executable pairs without skips. The [walkthrough observations](notes/phase-4/layout.md) cover local keyboard operation and layout at 375 and 1280 pixels. The product is built at 0.2.17 in this branch.

The additional release status exited 1 because 0.2.17 differs from the latest published version, 0.2.14. This is the informational result for an already bumped build awaiting merge. The builder and guarded export checks exited 0. See devtools/release_plugins.py lines 125–144. No tag or publication was requested.

## Independent review

All four phase reviews used Fable 5.2 high. Their ledgers record 23 findings reproduced and fixed. The phase status check exited 1 for 35 paths changed since review. Later repairs and subsequent phases have their own test evidence. Earlier opinions cover only the original bytes.

The owner [selected Gemini 4 Neon](notes/phase-4/reviewer-selection.md) for subsequent reviews. Both close runs observed gemini-4-neon-high at high effort. [Round 1](notes/reviews/close-r1/review.md) returned CHANGES_REQUESTED. The reviewer reported losing 319,231 bytes during phase 3. The [first ledger](notes/reviews/close-r1/FINDINGS.md) records the missing evidence. A successful runner exit and matching file hashes do not establish what the reviewer could see.

The owner authorized one additional anonymized read-only review on 2026-12-14. The [bounded extract](notes/close/review-extract.txt) in 8450c632 retained all 77 phase gate results. The 124,324-byte input included all four earlier reviews and ledgers, the current scorer, regression excerpts and close evidence. [Round 2](notes/reviews/close-r2/review.md) confirmed the final code, 31 experiment tests and both questions. Its verdict was APPROVE. The reviewer relied on supplied evidence for other code, Git history and the recorded test runs.

The [second ledger](notes/reviews/close-r2/FINDINGS.md) records two completeness findings. The [corrections](notes/close/clarifications.md) in 918a62ac specify the scope of the range check and the revised budget. There were four phase reviews and two close attempts, including the truncated first attempt. The two earlier plan reviews were separate. No further independent review of the documentation corrections is claimed.

## Refuted premise and ruling

The first review refuted the assumption that a complete input manifest guaranteed delivery. The second confirmed the bounded packet reached its end. No outstanding plan repair or blocker remains. Under auto=true the [delegated ruling](notes/close-ruling.md) accepts local completion and the unmeasured live outcome.

## Boundary

This applies to committed roadmap waves and limited static Python evidence. Unknown coverage, shared paths, re-exports, aliasing and partial records constrain interpretation. Neither an empty report nor a match can certify independence, correct behavior or an optimal order. Missing roles still require a human question or a contract test. The offline exercise cannot measure savings, predictive accuracy or causal effect in a new repository. Hashes cannot establish blinding or chronology. The private historical evidence remains outside this branch. GitHub Pages is prepared locally and links targeting main require publication. Only the owner merges.

## Open questions

The accepted residual is live effectiveness. The owner retains any decision to conduct a separately scoped, budgeted and blinded comparison. There are no further actions delegated by this close.

## Gate output (verbatim)

INSTALL is the released dvtm 0.2.14 installation. PRIVATE is the local evidence directory. The recorded Python alias uses the selected supported interpreter. Only a digest is retained here for output containing private paths or large reports. Verification binds the branch range check to the last product and replay commit. The three required exit checks ran at the completed phase 4 record.

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_dependency_exposure.py -q
    WARN `--no-project` was provided, but no project was found
    ........................................................................ [ 47%]
    ........................................................................ [ 94%]
    ........                                                                 [100%]
    152 passed in 393.91s (0:06:33)
    exited 0

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_partition_forecast.py -q
    WARN `--no-project` was provided, but no project was found
    ...............................                                          [100%]
    31 passed in 10.70s
    exited 0

    bash devtools/ci_local.sh parity
    plugin parity: 8 solo, 12 dual, 180 paths, 43 executable pairs, 0 skipped, sha256=5d2da97a749a05e8e7c18d78b732cf4983c8ce21c75dcb2c98b6021636203cc3
    exited 0

    uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base f1b498de7c8d80d83f45ecbb13eaf9a70c10c516
    WARN `--no-project` was provided, but no project was found
    exited 0

    uv run --no-project --python 3.11 python examples/dependency-exposure/compare.py
    WARN `--no-project` was provided, but no project was found
    Preview   01-01 -> 01-02
    First     Tracked pairs 0   Matches 0
    Repair    Tracked pairs 1   Matches 1
      ask_limit at src/books/stops/offers.py:4
      imported at src/books/translate.py:2
    exited 0

    uv run --no-project --python 3.11 python examples/dependency-exposure/forecast.py
    WARN `--no-project` was provided, but no project was found
    Synthetic forecasts · no model calls
    Wave 1 · 6 possible pairs
      Rule pairs 1 · voted pairs 1
      Voted first hits 0 · extra alerts 1
      Verified statements 1/3
      Rule repairs 0 · additional voted repairs 0
    Wave 2 · 0 possible pairs
      Rule pairs 0 · voted pairs 0
      Voted first hits 0 · extra alerts 0
      Verified statements 2/3
      Rule repairs 0 · additional voted repairs 1
    Model benefit remains unproven.
    exited 0

    uv run --no-project --python 3.11 python devtools/release_plugins.py status
    WARN `--no-project` was provided, but no project was found
    version in the tree: 0.2.17
    released: 0.2.14 (plugins-v0.2.14)
    24 plugin file(s) changed since plugins-v0.2.14
    0.2.17 is ready: after the merge, run `release_plugins.py tag` on main
    exited 1

    uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
    WARN `--no-project` was provided, but no project was found
    exited 0

    python3 INSTALL/skills/coders/scripts/coders_tool.py check --base origin/main
    check: 19 commit(s) checked after origin/main, 0 refused
    exited 0

    python3 INSTALL/skills/commit-checks/scripts/reach_gate.py pr --target origin/main --output PRIVATE/close/reach.json
    Local output SHA-256 672680a42b183087ba6560b9d883edc1ef5a90b355b40171c210322800807555
    exited 0

    uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range origin/main..HEAD
    Local output SHA-256 886ef2427396254c9e0fbf323fff43775f1fa5887b80b93ecbb07966c5553a5f
    exited 0

    python3 INSTALL/skills/process-phase/scripts/review_tool.py run .planning/milestones/dependency-exposure/notes/reviews/close-r1 --reviewer agy --wait
    VERDICT: CHANGES_REQUESTED
    exited 0

    python3 INSTALL/skills/process-phase/scripts/review_tool.py status .planning/milestones/dependency-exposure/notes/reviews/close-r1 --format json
    Local output SHA-256 06297c53e4a65df11e3b6b599087ccbf321f4f782c2b84b4578e8c5e877ca099
    exited 0

    python3 INSTALL/skills/process-phase/scripts/review_tool.py run .planning/milestones/dependency-exposure/notes/reviews/close-r2 --reviewer agy --wait
    VERDICT: APPROVE
    exited 0

    python3 INSTALL/skills/process-phase/scripts/review_tool.py status .planning/milestones/dependency-exposure/notes/reviews/close-r2 --format json
    Local output SHA-256 db13f080373be1de5eedad202bf8d04ad992ad79dc1a274e0e8ea89903933518
    exited 0
