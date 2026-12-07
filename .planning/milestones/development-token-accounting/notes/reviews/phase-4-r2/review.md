I'm requesting changes. One reproducible defect breaks the exact-replay part of C4 (claim C1): every snapshot built with `import --journal` is refused by `report`. The pricing arithmetic, rollups and all seven round 1 fixes held up under test.

All 27 files match their SHA-256 values in the brief. `diff.patch` is byte-identical to `git diff 6d4653b HEAD`, and the plugin copies of `usage_accounting.py` are identical to the source.

## 1. Findings

**F1 — Blocking: replay refuses any snapshot built from a capture journal.**
- **Cause:**
  - `usage_capture.py:126-138` (`measure_trace`) returns the issue counter that `usage_accounting.py`'s own `read_file` and `select_evidence` fill in.
  - `select_evidence` always adds the key `conflicting_identity`, even when the count is 0 (`usage_accounting.py:357`).
  - `merge_capture` (`:433`) copies that key into `snapshot["capture"]["issues"]`.
  - `read_snapshot` then checks those keys against `CAPTURE_ISSUES` (`:538-542`, `:666`), which doesn't list it.
  - Other keys `read_file` can write are missing from that list too, such as `unsupported_source`, `malformed_rows`, `duplicate_rows` and `invalid_usage`. I found those by reading, not by running.
- **Consequence:**
  1. Arm a phase, send one Codex prompt and Stop, run `import --journal`, then run `report --snapshot FILE --sha256 <correct digest>`.
  2. Result: exit 1, empty stdout, `usage accounting: invalid private snapshot or digest`.
  3. The import itself reported `coverage.capture.issues = {"conflicting_identity": 0}`, and its `snapshot_sha256` matched the file.
  4. The spec's contract is that replay reproduces capture output (`phase-4-spec.md:15`). For any snapshot that includes capture, it can't.
- **Why the tests miss it:** `tests/test_usage_reporting.py:56-58` and `:144` build snapshots by hand. No test feeds an `import --journal` snapshot to `report`. The recorded historical replay (`phase-4-report-evidence.json`, 905 rows) has no capture block.
- **Reproduce:** subclass `tests/test_usage_capture.CaptureTest` from a temporary directory, then run `arm phase-1`, `hook UserPromptSubmit`, `codex_trace`, `hook Stop`, `import --journal` and `report --sha256`. An import without a journal replays fine (exit 0).
- **Suggested fix:** accept the union of `SNAPSHOT_ISSUES` and `CAPTURE_ISSUES` for capture issues, or normalize them in `measure_trace`. Add a test that runs `import --journal` and then `report`.

**F2 — Packet completeness: `./check-packet` fails.**
- `test_synthetic_review_launch_preserves_text_and_captures_usage` (`tests/test_usage_capture.py:268`) calls `skills/milestone/process-phase/scripts/review_tool.py`. That file isn't in the packet, yet `brief.json` has `left_out: []`.
- Result: 9 of 10 capture tests pass and 1 fails. All 7 reporting tests pass.
- `check-packet` itself doesn't stop on the failure: its last command, the capture test run, fails, so the script exits non-zero.

**F3 — Completeness: no code path can produce a priceable row.**
- No producer writes `tier` or `cache_write_ttl`, or sets `provider: "anthropic"`. Claude imports and review rows set provider to null.
- Codex rows use model bases (`sampling_or_configured`, `declared`) that pricing rejects (`usage_accounting.py:719`).
- So `--prices` can only price hand-written snapshots. The estimate stays unavailable, which matches the spec's "remain unpriced".
- But `docs/coders.html` says historical imports "usually" lack the evidence needed; with the current importer and capture they always do. I found this by reading, and the evidence file agrees (905 of 905 rows are `unmeasured_model`).

**F4 — Style:**
- `direct_model` (`:670-675`) treats `claude-opus-4-8:0` and `claude-opus-4-8@20261101` (vendor-qualified forms) as direct Anthropic models when it validates a rate card. With the shipped card they still come out unpriced (`missing_rate`), so nothing observable changes. I found this by reading only.
- The pricing figures in `docs/coders.html` are written by hand, not generated from the corpus as the spec says (`phase-4-spec.md:34`). They do match the corpus today.

## 2. Checked and found true

**Round 1 findings, now fixed:**
- **F1:** the amendment pins the corpus at `5e8064…` and the rate example at `b5e545…`, which match the current files.
- **F2:**
  - Both plugin copies are present and byte-identical to the source.
  - The version is 0.1.57 in `devtools/PLUGIN_VERSION` and both `plugin.json` files.
  - The component index is updated.
  - The installed-copy test runs the copies from a temporary directory.
- **F3:** timestamps with `Z`, `+02:00`, and an offset that crosses midnight (`2026-12-07T01:00:00+02:00`) are all accepted.
- **F4:** the card uses `claude-opus-4-8`, and `60m` is priced the same as `1h`, giving $0.00112. I checked the arithmetic by hand.
- **F5:** a scope with nothing priced shows a null estimate, and unpriced token subtotals are reported.
- **F6:** `synthetic-v1` is gone. The only special version strings left are the two real review stream versions.
- **F7:** a project scope with a phase is refused, and `anthropic` with a `gpt-*` model is reported as `unmeasured_model`.

**Rollups and pricing:**
- I fuzzed 300 random snapshots in memory: rows up to 30 per snapshot, counters up to 10⁴⁰, mixed providers, scopes, TTLs, tiers and missing counters.
- Project totals equal milestones plus unassigned. Each milestone equals its phases plus its unassigned rows.
- The estimated USD matches an independent exact-fraction calculation and adds up correctly across scopes. There were 0 failures.
- The synthetic control gives $0.000429 + $0.0005825 = $0.0010115.

**Dated pricing:** a card's `effective_as_of` can't be later than its `scenario_date`. The report includes the scenario date, the card's digest and each rate's source URL and date.

**Matchers I tried:**

| Matcher | Input | Result |
|---|---|---|
| `TTL` | `60m` vs `1h`, `720m` vs `12h`, `10m` | Equivalent durations match; `10m` reports a missing rate |
| `PHASE` and `LABEL` | Labels as used in `usage_capture.py` | Identical to the capture script's patterns |
| `AMOUNT` | Rate strings | States the full grammar of the rate format; fine |
| `VERSION` | `0.174.0-alpha.17` | Accepted |
| `direct_model` | `:0` and `@date` suffixes | See F4 |
| Timestamps | Offsets above | Parsed with `fromisoformat`, not a pattern |

## 3. What I couldn't check
- **The exact Phase 2 replay:** the private snapshot isn't in the packet.
- **Two figures in the docs:** 77,729 known output tokens and 285 rows with unknown output don't appear in any packet file.
- **The original corpus at `daa2c82`:** that commit isn't in this repository, so I couldn't confirm that "original amounts unchanged".
- **The plugin copies of `usage_capture.py` and `coders_tool.py`:** they aren't in the packet, though the plugin `SKILL.md` files document them.
- **The official rates:** checking them needs network access.
- I didn't read the existing `review.md`, `FINDINGS.md`, `review.log` or `run.json` in the `phase-4-r2/` folder.

Running `check-packet` created untracked `skills/coders/scripts/__pycache__/` and `tests/__pycache__/`, even with bytecode writing turned off. I didn't remove them because this session is read-only. Delete them if you want a clean tree.

VERDICT: CHANGES_REQUESTED
