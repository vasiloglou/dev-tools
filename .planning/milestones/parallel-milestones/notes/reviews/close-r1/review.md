### Material gaps

1. **Sweep cites pre-repair trace instead of final closure trace** (`notes/close-question-sweep.md:3,11-12` vs `evidence/close/verification.json:2,4,29`, `evidence/close/journey.txt:2-48`). The sweep links `evidence/phase-4/journey.txt` and cites its pre-`phase-4-r1` Mac commits (`ba0458d3`/`327b9aa0`, `69d510c7`/`746827b2`, `de91dd01`/`b848fe28`, `6ef6c3ea`/`8ed662c1`; `005-phase-4.md:11-22,74-76`). Final candidate `c173d2ad` was verified on `beast-3` in `evidence/close/journey.txt` (`37bc67a1...`) with different commits (`ad46ae97`/`7a7b3ee0`, `6f1ea237`/`e7f42900`, `3fb88e7a`/`654c56da`, `6c05969e`/`ac44e77a`), which the sweep never cites.
2. **No evidence for A6 runnable example or walkthrough/docs** (`notes/parallel-milestones-plan.md:16,140,148`). Across `002-phase-1.md`–`005-phase-4.md`, `evidence/close/verification.json`, and `notes/close-question-sweep.md`, no record, gate, or omission entry accounts for shipping or checking the A6 runnable example, usage walkthrough, or `docs/milestone.html`, `docs/coders.html`, and `README.md` updates.
3. **Unproven flakiness and inherited #145 carryovers omitted from sweep** (`evidence/phase-2/r1-verification.md:13-15,18`; `003-phase-2.md:96`; `notes/parallel-milestones-plan.md:160,190`; `notes/close-question-sweep.md:21-23`). Phase 2's post-repair run saw 10/229 failures (nine timeout/barrier, one Git timestamp) and 3/10 sequential retry failures whose cause "remains unproven," yet `close-question-sweep.md` drops both this residual and #145's inherited review-packet/Codex-drift items.
4. **Unrecorded post-repair gaps on `c173d2ad`** (`evidence/close/verification.json:16-27`; `005-phase-4.md:11-22`). Closure re-ran 8 tests (`early_duckdb_preview`, `refresh_unique_successor`, `resume_commit_before`, `resume_journey`), leaving A2/A3 dispatch/authority cases un-rerun since Phase 2 (`e7d19add`) and `resume_before_launch`, `resume_independent_clone` (F7), and `resume_cache_loss` (G4) un-rerun after `c173d2ad`, without listing those omissions in `verification.json`.

### Accepted coverage limits

Under the owner's minimal focused CI amendments on `beast-3` (`notes/auto-intake.md:9-17`), omitting the full suite, `ci_local.sh parity`, broad compatibility (`test_usage_progress.py`, `test_sync.py`, `test_plugins.py`, `test_handoff.py`), reach replay, live qualification, and hosted CI is accepted and recorded (`evidence/close/verification.json:21-27`; `notes/close-question-sweep.md:13,23`).

### Verified

- Plan SHA-256 `90c7db93...` matches across `001-plan.md`–`005-phase-4.md` and `evidence/close/verification.json`; `evidence/close/journey.txt` matches `journey_sha256` (`37bc67a1...`).
- Both `journey.txt` files agree on all 48 `dvtp`/`dvtm` events (3-way launch, PyRel failure, DuckDB close releasing 31 phases 1–2, Soufflé + PyRel resume releasing 31 phase 3 and close).
- All 002–005 phase open questions appear in `notes/close-question-sweep.md`; `auto-intake.md` budgets (10/40 Codex, 1/8 qualifications, 2 prior Gemini calls) stay within limits.

### Could not check

- Unprovided product code, docs, test files, private usage journals, `final-cost.json`, and `phase-*-r*` review packets.
- Actual `beast-3` execution or live provider/client runs.

Receipt (final six words of `notes/close-question-sweep.md`): "execution or distributed lock is claimed."

VERDICT: CHANGES_REQUESTED
