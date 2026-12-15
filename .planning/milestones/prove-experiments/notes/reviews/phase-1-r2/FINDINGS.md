# Phase 1 review round 2

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | Literal comment openers swallowed subsequent evidence and closing lines promoted hidden headings | yes | blocking | fixed | f649e09f063b9cef120f41dfb56697d7bf0a466a | Four test_claim_controls_markdown cases for literal spans, a short comment and a prefixed heading failed before repair and now exit as expected. |
| F2 | Indented examples earned credit or caused duplicate tables | yes | blocking | fixed | f649e09f063b9cef120f41dfb56697d7bf0a466a | Three test_claim_controls_markdown cases for space and tab indentation and an example beside a real table failed before repair and now exit as expected. |

One reviewer is one reviewer. Gemini 4 Neon High requested changes on 0a316d6c48dd2575206d7052447d3323675b5710. The second packet put the spec, relevant source and tests first. The reviewer reported truncation in the historical diff. Installed parity checked the generated copies separately. Both findings concerned the first repair. The count grew from 1 to 2 and the ratio was 2/2, above one half. Stop at the declared two-round limit. The final repair has executable regression evidence and no independent approval. The released native verifier requires Claude when Codex drives. Neither round establishes native acceptance.

## Repair verification

The verification file describes the reviewed revision. These separate results cover the repair at f649e09f063b9cef120f41dfb56697d7bf0a466a on tree cd2de300d4f1986a1ec00ce6b250a6bfb26e0fbd. The trial facts remain the sole source of kept-close status. Retain the isolated Markdown filter for selected claims because changing the shared table reader would also affect legacy phases. The reader supports the tested block conventions and single-line inline spans. It does not implement a complete Markdown renderer or establish authorship or execution order.

The remote host ran the approved focused gates with Python 3.11 and the pinned GND. The build and strict index commands exited 0 without output. The staged checks, changed index against the phase start, export check against the merge base and two parity mutations exited 0. Cumulative and phase reachability both reported zero missing obligations. The release status command exited 1 indicating that 0.2.23 is ready for a later release. No release was made.

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_phase_trials.py tests/test_phase_trial_rules.py -q
    ........................................................................ [ 82%]
    ...............                                                          [100%]
    87 passed in 79.27s (0:01:19)
    exit 0

    bash devtools/ci_local.sh parity
    plugin parity: 8 solo, 12 dual, 181 paths, 44 executable pairs, 0 skipped, sha256=7bf601cb35aeff6b6156772ce07a98cbaea203d1027f19bc0803f4c6ab58410d
    exit 0

## Earlier attempts

The baseline focused selection exited 0 with 27 tests. The new cases and mutations initially exited 1 with 40 failures. The first implementation exited 1 for a missing home without GND. The probe also lost the error context on a multiline result until the failing command was identified on one line. Empty verdict and duplicate method cases both failed before the required-mode check. The first reviewed revision exited 0 with 75 focused tests. Round 1 added five failing cases, then the repair exited 0 with 80. Round 2 added seven failing cases to the same selection. No broad historical suites ran.

## Reuse and refactoring

Adapt the fence convention from plan_reuse_fields and same-width literal pairing from claude_imports. Keep the phase reader self-contained for sync delivery. Reject the component suggestions to use handoff_rules or ignored_inventory. They judge hand-off facts and classify ignored files respectively. Neither validates trial controls or pins a release runner. No change to the rule judge or phase status. No further refactoring needed for the selected check.
