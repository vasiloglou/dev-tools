# Close verification for mvp-first-planning

December 14, 2026 · candidate 54d34557420e12f36fd59af3b1d1bd3be89cd74b · branch codex/mvp-first-planning · local 0.2.19

This milestone uses its existing prose records. [001](../../001-plan.md) approves the [revised plan](../mvp-first-planning-plan.md) at 26c77a290de79842bfb445c02e73c7d7f09f9251b2ed12d9b636c02429d30b89. [The delegation](../auto-intake.md) supersedes the draft’s manual execution choice. The owner substituted Gemini 4 Neon for all remaining reviews. The earlier plan review concerned the previous draft alone. This evidence awaits its separate close review and ruling.

## Exit checks on the complete product

Run from the repository root at the candidate. The two selections used disposable checkouts on beast-3 with Python 3.11, pinned GND and pytest-xdist, with 12 and four workers respectively. The coordinator checked exit status as well as output. The three §9 predicates each exited 0.

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py tests/test_review_tool.py -k 'mvp_first or mvp_roadmap or plan_triage or gate_premise or planning_growth'
    315 passed in 170.14s (0:02:50)
    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k estimate_actual
    28 passed in 76.91s (0:01:16)
    $ bash devtools/ci_local.sh parity
    plugin parity: 8 solo, 12 dual, 176 paths, 42 executable pairs, 0 skipped, sha256=2dc8827e4a61ab8fa53929f253ea12719f096227f4f30bfce0c78f1e34556c40

The build, merge-base exports, strict index, changed index, coder and commit range commands each exited 0. The range from f1b498de covered 46 commits and 65 cumulative build obligations with zero missing. The coder gate counted 27 commits. The project-specific rules and optional phase branch checker were skipped as configured. Scope includes focused phase impact and packaging controls. The final packaging selection in 006 counted 305 cases. The full CI matrix runs when a numbered close reaches main.

## Criteria and impact

| Plan | Evidence and decision |
|---|---|
| O1 · C1–C2 · D1–D2 | [002](../../002-phase-1.md) and the [first result](../phase-1/first-result.md). Both milestone clients held back the filter when the command exited 0 with only a.txt. Listing a.txt and b.csv satisfied the locked check. Both the listing and the filter then worked. Unchanged owner-pinned approvals replay. New omissions and changed inputs fail. |
| O1 · C3 | [003](../../003-phase-2.md) and [005](../../005-phase-4.md). Both roadmap clients require complete retained coverage and an observed first result tied to the plan, candidate, lock and case. The gap test below covers the later repair. CSV export remains deferred in the example. |
| O2 · C4–C5 · D3 | [004](../../004-phase-3.md). Reproductions distinguish a complete ledger from a lost finding, authorized changes from silent additions and a retained ruling from missing evidence. Controls include 15 + 13 + 14 for accounting and separate stop examples. A roadmap may have no plan review. A further plan round needs explicit authority even under delegation. |
| O3 · C6 · D4 | [005](../../005-phase-4.md). Both workflows refuse an unmeasured declared dependency, allow a matching authorized observation or independent design and preserve existing controls. Testing a future outcome remains distinct from measuring an existing premise. |
| O4 · C7–C8 · D4 | [006](../../006-phase-5.md). The installed reports reproduced 6,600 → 12,000 words overall and 330 → 1,186 in phase 1. Transferring three distinct obligations to one producer raised a warning. An approved 2,700-line upper estimate against 9,500 fixture additions raised a question. Exactly twice the ceiling and missing estimates did not. |
| O5 · R1–R5 | Both installations were regenerated from shared sources. Production status, compatibility, impact tests, component records and parity have separate evidence. The behavior tests compare actual outcomes and include deliberate one-sided defects. Live-client qualification and publication remain outside this milestone. |

## Questions and plan repairs

| Origin | Decision and evidence |
|---|---|
| 001 · phase 1 decisions and approval instrument | Closed in 002. The separate phase 1 gate bound its corpus and answers before implementation. The owner approved the five-phase plan and delegated the phase rulings. |
| 002 Q1 · fixture cost | Closed in 003. Sharing the sample and wave helpers reduced test additions from 535 to 517. The small saving justified compact ledger fixtures and targeted installed journeys. Phase 3 still needed 723 test lines for approval history and replay. Phases 4 and 5 reused the proof, scanner and small Git histories. |
| 003 Q2 · gaps after admission removal | Reproduced in 004. Closed in 005 and verified at close. test_gate_premise_mvp_roadmap_gap_survivors and test_mvp_roadmap_replay_gap retain the first result across a missing sibling admission. Surviving admission, acceptance or integration bytes prevent changing the prototype. An intact replay and a change to a never-started plan still work in both plugins. |
| 005 Q3 · stable installation comparison | Closed here. The final paired gate exited 0, as did 60 more isolated reads. A change introduced during each disposable spec check was refused with its filename. The check still compares the full snapshot. Background packing was a plausible explanation for the earlier drift. The observation cannot rule out every competing write. |
| 006 · D4 and costs | Closed here. Retain the advisory thresholds. The example that grows from 200 to 251 words without changing scope shows why growth alone is insufficient. Declaring outside scope at 201 words requires the owner. The actual approved plan produced no growth warning. Its nine gate rows include four owner decisions, so a gate count cannot measure command cost. Both plugins preserved the phase 5 approval digest and withheld a ratio for its unstructured estimate. The 1,280 public source additions include 581 source and parity lines, 336 guidance and 363 component lines. Use the original categories in 006. |

D1–D4 stand. No phase requested a plan amendment. The earlier refuted premises concerned implementation, test inputs, assumptions about the review packet or disposable fixture behavior. The plan review ledger binds the original four dispositions to f17fc75b. The five phase records identify the refactors executed. None left a deferred refactor. The 25 supervised turns recorded 1,310 usage observations across the five phases with no missing counts or trace issues.

## Residuals and review coverage

The review helper’s [status at the candidate](review-status.txt) exited 1. It identified 35 files with later edits and no ledger errors. Ten Gemini phase rounds recorded 28 findings. Twenty blocking, four hardening and one completeness finding were fixed. Three hardening premises were rejected after counterchecks. The final changes have regression evidence without an additional opinion. The review helper reported two unsuccessful preliminary phase 3 submissions, documented in 004. Neither is counted as a review. No open phase finding remains. A close review can assess the evidence within its supplied scope.

The declaration conventions only measure what was retained. A growth warning can reflect legitimate detail. Owner judgment remains necessary for scope changes and for the usefulness of an example. The original cost reports were reconstructed as examples. No access to the originating project or live provider qualification is claimed. The plan’s three operational exclusions remain outside the grant.

Release status exited 1 because 0.2.19 is ready locally with 110 changed plugin files since 0.2.14. Publication, a pull request, a merge, a tag, issue changes and a successor remain outside this local close.
