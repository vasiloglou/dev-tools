# Phase 1 first replay

The first implementation turn began 2026-12-28 07:49:45 UTC on beast-3. The first run started at 07:53:33 UTC after 3 minutes 48 seconds. The approved deadline was 60 minutes. The controller verified entry and observed completion. The GND 0.8.0 model validated and generated code conformed before the hook was assembled. Conformance alone cannot establish that the installed script consumes the verdict.

With the immutable notes/inputs/turn.json, branch topic had an unrelated reader/phase-1 approval. The request /dvtp:process-milestone-phase 2 other named an open phase with a spec. Both packages replayed a single observation solely under other/phase-2, zero driver observations. The spec expected 30 fresh input, 10 cached input and 5 output for each client.

```sh
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_capture.py::test_automatic_turn_routing
```

Exit 1. Final summary from the first run

```
FAILED tests/test_usage_capture.py::test_automatic_turn_routing[claude-dvtm]
FAILED tests/test_usage_capture.py::test_automatic_turn_routing[claude-dvtp]
2 failed, 2 passed in 1.56s
```

A second synthetic submit, stop, import and digest replay inspected the individual counters in each report.

| Package | Client | Fresh | Cached | Known output | Unknown output rows |
|---|---|---:|---:|---:|---:|
| dvtm | Codex | 30 | 10 | 5 | 0 |
| dvtp | Codex | 30 | 10 | 5 | 0 |
| dvtm | Claude Code | 30 | 10 | 0 | 1 |
| dvtp | Claude Code | 30 | 10 | 0 | 1 |

## Refuted premise

The Claude transcript reader would include a supplied output counter. In skills/coders/scripts/usage_accounting.py, claude_observation explicitly preserves unknown output and reasoning. See docs/token-accounting.html on transcript output. The independent accounting regression exited 0 on beast-3.

```sh
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_accounting.py::HistoricalUsageTest::test_disjoint_totals_duplicates_and_idempotent_private_replay
```

## Open questions

Resolve the phase 1 expectation before expanding implementation. Preserve each exact routing and driver assertion. At close reconcile the client-specific counter evidence with the first result and the plan §2 rule for unknown usage. Remaining commitments include the branch, planning, model and guidance proofs, compatibility, restoration, reviews and close. The first two controller launches included qualification. No independent execution review has run. No extra budget requested.
