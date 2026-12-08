**Review of the panel scheduler and synthesis diff**

I reviewed this from the diff alone and ran nothing. Four blockers follow; the first two are derivable from the diff itself, and the last two depend on code or files I was not shown.

## Blockers

**1. A slow seat in a late wave makes the whole round ineligible.**
- **Sequence:** With the light profile (60 s per seat, 150 s round), one first-wave seat times out at 60 s and a second-wave seat takes 40 s. The seventh seat is submitted at about t=100 with `timeout_seconds=min(60, remaining)`, about 50 s, and it hangs. Its transport timeout and the scheduler's `wait(..., timeout=deadline-now)` expire at the same instant. The worker still needs its closing transaction, so the scheduler always wins, sets `interrupted`, and runs `finalize_panel_round(recover=True)`.
- **Consequence:** The round is reported as `interrupted` with five completed answers. `panel_synthesis` then refuses any clusters and reports `insufficient`. The same hang in the first wave would be a per-seat `provider_error` and the round could still be eligible, so eligibility depends on dispatch order.
- **Related:** There is no floor on `remaining`, so a seat can be dispatched with a fraction of a second. The packet leaves the machine and the result is certain to be discarded.
- **Correction:** Clamp the seat timeout to `remaining - margin`, have the scheduler wait until the deadline plus that margin, and refuse to dispatch below a minimum budget. Add a test where a last-wave seat times out and the round still finalizes on its completed seats.

**2. `panel-synthesis` accepts an unauthenticated report, and the citation hash is self-referential.**
- **Sequence:** Edit `report.json` to set `"eligibility": "eligible"` and `"purpose": "project_panel"`, and write three invented `answer` strings. Cite them with `panel_digest` of those same strings.
- **Consequence:** The output shows `coverage: sufficient` and `agreed` findings, each with a `sha256`. That hash only shows the citation matches the file it sits next to, not what the coordinator retained. `packet_sha256` is copied from `report.get("packet")` with no validation, so it can be `null` on a "sufficient" result.
- **Correction:** Take a round ID, re-derive the report from the coordinator, and compare it to the supplied one (or check a stored report digest). Require `packet` to be 64 hex characters. If the command is meant to be purely structural, drop the claim of "retained" answers from the help text and docstring.

**3. Nothing shows the synthesizer accepts the scheduler's real report.**
- **Sequence:** The synthesis test uses a hand-built dictionary with `purpose`, `packet` and `attempts[seat].answer`. No test passes a `run_panel_round` or `finalize_panel_round` result into `panel_synthesis`. The refused branch of `run_panel_round` returns a different shape (`eligibility`, `profile`, and attempts built from `row._asdict()` keyed by `row.reviewer`).
- **Consequence:** If the real report lacks `purpose`, every round is treated as ineligible. If completed attempts lack `answer`, every round fails with `answer_invalid`.
- **Correction:** Pipe the report from the concurrency test through `panel_synthesis` and the CLI, and assert on the result. Add a test for the refused branch too.

**4. The `review-panel` skill source is not in the artifact (conditional).**
- **Sequence:** `build_plugins.py` now maps `skills/milestone/review-panel` into two plugins, but the diff adds no such directory. The first plugin takes `process-phase` from `skills/phase/process-phase`, while this diff only patches `skills/milestone/process-phase/scripts/review_tool.py`.
- **Consequence:** If the directory is absent, the build breaks or ships an empty skill. If the skill calls `panel-synthesis` through the sibling `process-phase` script, the first plugin may get an "invalid choice" error. The skill's instructions, where the read-only and authorization rules would live, cannot be reviewed.
- **Correction:** Include the skill directory in the change. Add a build test that both plugins resolve `panel-synthesis`.

## Evidence needed before merge

- **Thread safety:** `review_frozen_packet` and `coordinator.transaction()` now run on three workers plus the main thread. I need to see that the production coordinator tolerates this, for example its SQLite connection handling and file locking, and that no adapter uses `signal`.
- **Early return in `review_frozen_packet`:** It skips the rest of the closing transaction. Confirm that no usage accounting or lease release lives there.
- **Late incident:** The early return still calls `coordinator.incident` on an already-recovered round. Only late success is tested, so a late control failure could break the `finalize == report` guarantee.
- **Partial preflight:** This raises `authorization_invalid` without finalizing. Confirm the round is not left `pending` with live admissions.
- **Refusal paths:** None of the `authorization_invalid` branches in `run_panel_round` has a test (partial preflight, packet or profile mismatch, wrong gate seat, bad deadline). The CLI refusal exit path is also untested.

## Non-blocking

- A one-character quote passes the substring check, so a minimum length would help.
- If the recovery `finalize_panel_round` call in `finally` raises, it masks the original error and skips `executor.shutdown`.
- Worker threads are non-daemon, so the process cannot exit until in-flight calls return. The deadline test's fake `send` ignores its timeout and shows this.

## Fixture proof versus live proof

- **Shown by the fixtures (if the tests pass):** concurrency of at most three, gate seat in the first wave, payload identical to the frozen packet, no new dispatch after the deadline, an idempotent report, and label derivation on a synthetic report.
- **Not shown:** anything against a real provider. That includes timeouts being honoured, read-only invocation of provider CLIs, three concurrent real sessions, and the production coordinator under threads.

VERDICT: CHANGES_REQUESTED
