### Packet Completeness Confirmation

The packet was received in full with no truncation:

- **Final visibility code:** `7fb8c3` (`.planning/milestones/dependency-exposure/notes/close/packet-end.txt`:1)
- **Phase 4 experiment test count:** `31 passed` for `tests/test_partition_forecast.py` (`.planning/milestones/dependency-exposure/notes/close/verification.json`:17-23, `31 passed in 10.70s`; `.planning/milestones/dependency-exposure/notes/close/review-extract.txt` under `005-phase-4.md`, `31 passed in 11.46s`)
- **Sweep questions addressed:**
  1. `"Does forecasting add verified repair warnings beyond the deterministic union?"`
  2. `"Who owns any authorized prospective evaluation?"`
  (`.planning/milestones/dependency-exposure/notes/close/verification.json`:89-92; `.planning/milestones/dependency-exposure/notes/close/sweep.md`:7-8)

---

### Findings (Defects vs. Gaps)

No material blockers and no code defects were found in the supplied evidence. The two items below are minor documentation/metadata gaps (non-blocking) to keep accurate when writing the numbered close record:

1. **Gap (non-blocking) — `range` commit check stops one commit before `eff2c082`, and the extract phrasing is slightly imprecise.**
   - `.planning/milestones/dependency-exposure/notes/close/verification.json`:3,80-87 records the top-level close `revision` as `eff2c082e8f45e878d9d2f1be7a4c1cd164f3b30` (`005-phase-4.md`), while the `range` gate (`check.py --range origin/main..HEAD`, exit 0) records `"revision": "2c5ec5b3b36386a5cef166afe3354ceac7411f26"` (the preceding phase-4 repair/dispositions commit).
   - `.planning/milestones/dependency-exposure/notes/close/review-extract.txt`:31 describes this as separating "the check on the product branch from the recheck on the phase 4 record," which could be read as implying a second `range` run at `eff2c082` when only the other gates (`example`, `experiment`, `parity`, `distribution`, `compare`, `demo`, `release`, `index`, `coders`, `reach`) ran at `eff2c082`.
   - Not a blocker under D6: the three mandatory `dvt-close` gates plus `coders` and `reach` exited 0 at `eff2c082`, and `verification.json` transparently pins `range` to `2c5ec5b3`.

2. **Gap (non-blocking) — pre-rerun close-review budget remains in `verification.json` and `reviewer-selection.md`.**
   - `.planning/milestones/dependency-exposure/notes/close/verification.json`:144 still shows `"close_reviews": 1`, and `.planning/milestones/dependency-exposure/notes/phase-4/reviewer-selection.md`:3 states "The fifth review remains a single independent read-only assessment."
   - `.planning/milestones/dependency-exposure/notes/close/review-extract.txt`:3 explicitly documents the owner's 2026-12-14 approval increasing the close allowance from one to two after the first close review was truncated in phase 3. The final numbered close record should carry that updated count (two close attempts: one truncated, one complete).

---

### What Was Verified

1. **Phase gates and D6 close criteria**
   - `verification.json`:2 matches the plan SHA-256 (`c816323a…7773`) cited in `review-extract.txt`.
   - All three mandatory `dvt-close` checks from Plan §8 exited 0 at `eff2c082` (`verification.json`:10-30): `example` (`152 passed`), `experiment` (`31 passed`), and `parity` (`8 solo, 12 dual, 180 paths, 43 executable pairs, 0 skipped`, matching phase 4's parity digest `5d2da97a…03cc3`). The slow full-matrix test remains deferred to `numbered close merged into main` per D6 (`verification.json`:4-8).
   - Supporting gates (`distribution`, `compare`, `demo`, `index`, `coders`, `reach`, `range`) exited 0 (`verification.json`:31-87). The informational `release` gate exited 1 because `0.2.17` differs from released `0.2.14` (`verification.json`:52-58), which is expected for an unreleased bumped branch and consistently explained in `sweep.md` and `review-extract.txt`.
   - All recorded phase gates across `002-phase-1.md` (16 gates), `003-phase-2.md` (20 gates), `004-phase-3.md` (20 gates), and `005-phase-4.md` (21 gates) exited 0 (`review-extract.txt`), covering Plan §9's `T`, `P`, focused `test_tools.py`, navigation, strict component index, and dual-turn usage capture checks.

2. **Phase 4 scoring repairs (`skills/dependency-exposure/scripts/partition_forecast.py` and test excerpts)**
   - **F1 (three-field event identity & duplicate-triplet rejection):** `identity()` (`partition_forecast.py`:145-151) validates optional `pair` separately and returns `(interface, role, mechanism)`; `adjudicate()` (`partition_forecast.py`:238-243) rejects duplicate triplets or duplicate evidence digests; `score()` (`partition_forecast.py`:299-315) deduplicates per-call event votes via `set(guesses) & verified` while preserving per-statement ledger counts (`partition_forecast.py`:303-305). Verified against `test_forecast_event_identity_excludes_pair` and `test_forecast_duplicate_triplet_different_evidence` (`review-extract.txt`, `test_partition_forecast.py` L307-333).
   - **F2 (repeat wave detection & canonical phase spelling):** `validate_snapshot()` (`partition_forecast.py`:97-99) enforces canonical preview phase spelling; `decision()` (`partition_forecast.py`:361-366) checks overlap across `("input", input_id)`, `("repository", repository, (phase, wave))`, and `("project", project.casefold(), (phase, wave))`. Verified against `test_forecast_repeated_wave` and `test_forecast_preview_phase_and_distinct_projects` (`review-extract.txt`, `test_partition_forecast.py` L432-464).
   - **F3 (live promotion boundary & cutoffs):** `decision()` (`partition_forecast.py`:382-386) enforces Plan §4's exact cutoffs (`2 * flagged <= possible`, `rule_events > 0`, `incremental_events >= 2`, `statements > 0`, `3 * verified_statements >= statements`) and emits `seek_owner_review` only when `retain and consider and source == "live"`. Verified against `test_forecast_exact_cutoffs` and `test_forecast_live_label_on_synthetic_inputs` (`review-extract.txt`, `test_partition_forecast.py` L402-429).
   - **F5 (free-text handling):** `free_text()` (`partition_forecast.py`:64-66, used at `:166-167`) permits `\r`, `\n`, `\t` in non-whitespace-only `reason`/`partition` while rejecting control characters and keeping `interface`/`role`/`mechanism` on strict `text()` (`:59-61`). Verified against `test_forecast_free_text_is_sealed_but_never_scored_or_echoed` (`review-extract.txt`, `test_partition_forecast.py` L198-216).
   - **F6 (incomplete-call null consistency):** When `calls_ok` is false, `score()` sets `forecast_vote`, `forecast_and_union`, individual call event counts, `forecast_events`, and `incremental_events` to `None` (`partition_forecast.py`:307-309,326-337), and `decision()` marks `"inconclusive"` with `"incomplete"` (`:371-377`). Verified against `test_forecast_incomplete_votes` (`review-extract.txt`, `test_partition_forecast.py` L467-480).

3. **Opt-in limits and claim boundaries**
   - `partition_forecast.py` (410 lines) imports only `collections.Counter`, `hashlib.sha256`, `json`, `re`, and `sys` (`:6-10`), performs pure stdin/stdout JSON evaluation with no network, subprocess, or filesystem I/O, and never promotes synthetic samples (`:385-386`).
   - `decision.md`, `sweep.md`, and `review-extract.txt` consistently bound the milestone to a local D6 close for an advisory roadmap skill and offline qualification: live benefit is unproven, prospective authorization and spend are zero, no publication/tag/merge is claimed, and no opinion from earlier phase diff reviews is transferred to post-repair bytes (`verification.json`:149-188 lists all 35 historically changed paths with `review_status.exit: 1`).

4. **Historical check results and review ledgers**
   - `verification.json`:93-141 reconciles cleanly: `verified` artifact hashes sum to `3 + 21 + 67 + 52 + 73 = 216`, `observations` sum to `84 + 195 + 188 + 193 = 660` (8 measured driver turns), and the four `review` SHA-256 hashes match the packet metadata digests of `phase-{1..4}-r1/review.md`.
   - All 23 findings across `phase-1-r1` through `phase-4-r1` (6 + 7 + 4 + 6) are reproduced and recorded as `fixed` with commit IDs in their respective `FINDINGS.md` ledgers.

5. **Question sweep**
   - `sweep.md`:7-12 resolves both mandatory `dvt-close` questions and the open questions from records `002`–`005`, explicitly distinguishing the scripted offline exercise (1 incremental missing-reader repair on the solo wave, 0 on wave 1) from the accepted residual that real-world development effectiveness remains unmeasured and prospective evaluation stays with the project owner.

---

### What Could Not Be Checked

By packet scope and read-only review constraints (not packet defects):

- **Source bytes outside `partition_forecast.py` and the three `test_partition_forecast.py` excerpts:** repaired implementations for Phase 4 F4 (`devtools/build_plugins.py`), Phases 2–3 (`skills/phase/process-phase/scripts/phase_tool.py`), Phase 1 (`examples/dependency-exposure/round_trip.py`, `docs/dependency-exposure.html`), skill docs (`SKILL.md`, `references/forecast.md`), and `tests/test_dependency_exposure.py` were not included in this bounded packet; reliance for those paths rests on the recorded phase records, ledgers, and exit-0 gates.
- **Unincluded supporting records:** `notes/close/history.json`, full `001-plan.md`–`005-phase-4.md` texts (including the raw pass count for Phase 3 command #7, where `review-extract.txt` records `7=0` and the log SHA-256), and browser layout notes (`notes/phase-{1..4}/layout.md`).
- **Private/redacted outputs and live execution:** `reach` and `range` gate outputs (`private_output: true`), redacted usage-capture journals, Git history/hashes, and independent reruns of pytest, parity, or build checks.

VERDICT: APPROVE
