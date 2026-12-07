I'm requesting changes. The pricing arithmetic, rollups, replay and privacy all held up under testing. However, the test file that was committed is not the one the gate approved. And the "generated plugin" claim (C5) is never actually tested.

All 10 files match the SHA-256 values in the brief.

**I did not run `./check-packet`.** This session is in read-only plan mode, and the script creates `plugins/…` and copies files into it. The unit tests also create temporary directories. Instead, I loaded the module in memory and ran the functions and the `report` entry point myself, with file reads patched to stay in memory. The copies already in `plugins/dvtm` and `plugins/dvtp` are byte-identical to the source file (`30fbf078…`).

## 1. Findings

**F1 — High: the committed test file is not the corpus the gate approved.**
- `phase-4-gate.md:12` records the corpus hash as `b901a33e…`.
- The committed `tests/test_usage_reporting.py` hashes to `831aff9b…` (checked with `shasum -a 256`).
- The spec hash and rate-card hash recorded in the gate do match.
- **Consequence:** the expected amounts and coverage cases being enforced are not the ones that were approved, and nothing in the packet shows what changed.

**F2 — Medium: C5 ("one documented entry point in each generated plugin") is not shown.**
- The spec requires "Bump and rebuild both shared plugins", a component index, and installed copies that run "without a developer checkout" (`phase-4-spec.md:12,34`). The diff has no version bump, no build output and no index change.
- The "installed copies" are untracked `cp` copies made by `check-packet:14-17`. The test runs them from inside the repo (`tests/test_usage_reporting.py:519-523`).
- **Consequence:** the test fails if `plugins/` is missing. When it passes, it only proves that identical bytes give identical output. It doesn't test a real build or an install into a separate project.
- The spec also says "displayed pricing arithmetic is generated from the approved synthetic corpus" (`:34`). `docs/coders.html` shows no arithmetic.

**F3 — Low, conditional: replay rejects the whole snapshot if any field isn't in exact canonical form.**
- `usage_accounting.py:200` requires `wanted_time(ts) == ts`. But `merge_capture` (`:409-410`) copies journal timestamps into the snapshot without normalizing them.
- Reproduced: one row with timestamp `2026-12-06T12:00:00Z` → exit 1, `invalid private snapshot or digest`.
- The same all-or-nothing refusal happens for a non-hex `run` ID, phase `phase-2.1`, or a capture issue or status name outside the hard-coded lists.
- It fails safe: no wrong numbers are produced. Whether real capture data ever triggers this depends on the capture script (`usage_capture.py`), which isn't in the packet.

**F4 — Low: the example rate card's Claude model ID doesn't follow the naming seen in real data.**
- The card uses `claude-opus-4.8`, but the holdout's transcript model is `claude-opus-5-5` (hyphens). Price lookup is an exact key match (`:310`).
- Reproduced: model `claude-opus-4-8`, `anthropic/claude-opus-4.8` or `claude-opus-4.8@20261101` → `missing_rate`.
- TTL `60m` against the card's `1h` → `missing_cache_write_rate`.
- These rows show up as unpriced, so nothing is hidden, but real data would rarely get priced with this card.

**F5 — Low: a report with nothing priced shows `"estimated_usd": "0"`** (`:347`).
- For example, with the whole holdout unpriced, the headline figure reads $0 (next to `priced_observations: 0`).
- Unpriced coverage is reported only as row counts by reason, not as token quantities.

**F6 — Style: the fixture's literal `synthetic-v1` is in the production allow-list** (`:181,202`). It only exists so the test rows pass. A snapshot claiming that version replays as if it were real.

**F7 — Style: some contradictory fields are accepted.**
- A row with `scope: "project"` and a phase set is accepted, and so is `provider: "anthropic"` with a `gpt-*` model.
- The rate card doesn't check that a model belongs to its provider.
- Rollups group by the phase field, so totals stay correct.

## 2. Checked and found true
- **Arithmetic:** $0.000429 + $0.0005825 = $0.0010115, recomputed by hand and by running the code.
- **Exact decimal math:** results matched exact fractions with counters up to 60 digits, rates of 999999.99999999, and 198 rows across 2 providers.
- **Reasoning tokens** are not charged a second time, and a missing reasoning count doesn't block pricing.
- **Every unpriced reason can occur:** `unmeasured_model`, `missing_tier`, `missing_rate`, `unknown_tokens`, `missing_cache_write_ttl` and `missing_cache_write_rate`.
- **Rollups add up:** `m/phase-1` and `n/phase-1` stay separate, and milestones plus unassigned equal the project total, both in row counts and in dollars.
- **Replay:** plain `report` output is byte-identical to `serialize(report(snapshot))`, and the canonical-bytes check means `snapshot_sha256` equals the digest of the file.
- **Refusals:** a wrong digest, an uppercase digest, file mode 0644, a non-regular file and non-canonical JSON each give exit 1 with nothing on stdout.
- **Privacy:** no row IDs appear in the output. A 30,000-case fuzz of the snapshot produced no uncaught exceptions from the product code, no stdout on refusal, and no leaked marker in stderr.
- **Importer compatibility:** all 15 issue keys the importer writes are in `SNAPSHOT_ISSUES`.
- **Regular expressions tried** (none of these are findings except as noted in F3 and F4):
  - `PHASE`: `phase-2.1` refused, `phase-04` accepted, `Phase-1` refused.
  - `LABEL`: `résumé` refused.
  - `VERSION`: `1.2.3-RC1` refused.
  - `TTL`: `60m` against `1h`.
  - Timestamps: `Z` and `+02:00` refused, microseconds accepted.
- **Old behaviour, not part of this diff:** `coverage.assigned_by_phase` (`:490`) merges phase labels across milestones. The new rollups group them correctly.

## 3. Could not check
- **`./check-packet` and the unit tests:** not run because of read-only plan mode. I reproduced their assertions in memory instead.
- **Exact replay of the Phase 2 report:** the private snapshot isn't in the packet. The holdout report's structure is consistent with `report()`.
- **Capture script, journal format, build system and plugin manifests:** none are in the packet.
- **Official rates:** checking them needs network access, which would go outside the packet.
- **Earlier review notes:** I did not read `FINDINGS.md`, `review.md` or `review.log` in the review folder, so they didn't influence this answer.

VERDICT: CHANGES_REQUESTED
