### Method & Packet Integrity
- **Analysis type:** Static analysis only. No tests, scripts, or Git commands were executed.
- **Truncation check:** None of the seven supplied packet files appear truncated (`derivation-backends.json` 80 lines, `preview.md` 153 lines, `tests/test_process_roadmap.py` 2,330 lines matching its `@@ -0,0 +1,2330 @@` hunk header, `dispatch.md` complete).
- **Last supplied line** (`skills/milestone/process-roadmap/references/dispatch.md`):
  > `to the application.`

---

### Actionable Findings (Prioritized)

#### F1 — `status`/`preview` live-observer schema cannot represent held/failed reservations, and `test_resume_journey` hides the resulting false `eligible` state on `pyrel-derivations`
- **Location:** `skills/milestone/process-roadmap/references/preview.md:125-135`, `tests/test_process_roadmap.py:1878-1887`
- **Input:** During `test_resume_journey`, `pyrel-derivations` fails its `phase-1` gate (`operation("stage", "gates", P1)` returns `False`), exits `"held"`, keeps its reservation and 1 of 3 account slots locked, and leaves uncommitted work in its checkout while its topic ref and `h.verify` remain unchanged (approved). After `duckdb-derivations` closes and releases its slot and `rule-backends` finishes `phase-1`/`phase-2`, `souffle-derivations` is live (`free=1`). The test invokes `main(["derivation-backends", "status", "--harness", "codex"], observer=observer)` with `live={"status": "current", "active": ["souffle-derivations"], "paths": [".gnd-planning/milestones/souffle-derivations/"], "free": 1}`.
- **Actual behavior:** `preview.md:127` defines `live` with only `status`, `free`, `active`, and `paths`—there is no field for held/reconciliation-pending reservations. Putting `pyrel` in `active` would falsely claim an exited worker is running; putting its write scope in `paths` would misreport `wait-path`; omitting it (as `test_resume_journey:1878-1879` does) leaves `pyrel-derivations` selected, with approved gates in `h.verify`, verified `contract,corpus`, `free=1`, and no path overlap—so `status` reports `pyrel-derivations` as `eligible` instead of held/blocked. `test_resume_journey:1884-1887` checks only `rule-backends` and `souffle-derivations`, never asserting `row(out.decode(), s, 3)`.
- **Expected behavior:** To satisfy #171 AC5 ("Show progress and blockers per milestone"), the live observation contract in `preview.md` and `status` output should represent held/failed reservations distinctly from `active` and `eligible`, and `test_resume_journey` should assert that `pyrel-derivations`'s `status` row reports its held blocker rather than `eligible`.

#### F2 — `test_pr190_exchange_sources` contradicts the documented `host.steer` acknowledgement contract, and `dispatch.md` leaves it unspecified
- **Location:** `tests/test_process_roadmap.py:2266-2282` (versus `RefreshHost` comment above `RefreshHost.steer` in `tests/test_process_roadmap.py`), `skills/milestone/process-roadmap/references/dispatch.md:142-145`
- **Input:** A supervisor whose `host.steer(attempt, message)` returns a falsy value (`None` or `False`, signifying missed delivery per `RefreshHost`'s contract: "`True` only acknowledges delivery. `False` or `OSError` means missed delivery") across two `api.steer_changed(ctx, active, sent)` calls for the same proof transition (`old` to `new`).
- **Actual behavior:** `test_pr190_exchange_sources:2275` uses `steer=lambda *args: messages.append(args)` (which returns `None`) and lines `2280-2282` call `steer_changed` twice while asserting `len(messages) == 1`. This locks in deduplication into `sent` even on falsy return, suppressing retries when a host reports missed delivery via `False`, while `dispatch.md:142-145` documents `host.steer(attempt, message)` without specifying its return type or retry behavior.
- **Expected behavior:** Align `dispatch.md`, `RefreshHost`, and `test_pr190_exchange_sources`: either treat only `True` as acknowledged (so `False` retries and `test_pr190_exchange_sources` returns `True` for its deduplication case and tests retry on `False`), or document explicitly in `dispatch.md` and `RefreshHost` that `steer` is best-effort/no-retry on `False`.

#### F3 — Regression suite reads the six-milestone manifest from historical `.planning` notes instead of the shipped product example
- **Location:** `tests/test_process_roadmap.py:36-38`, `skills/milestone/process-roadmap/examples/derivation-backends.json:1-80`
- **Input:** Any modification or regression introduced into `skills/milestone/process-roadmap/examples/derivation-backends.json` (or archival/removal of `.planning/milestones/parallel-milestones/notes/`).
- **Actual behavior:** `Story` loads `RAW = (NOTES / f"phase-1-corpus/{NAME}.json").read_bytes()`, and no test in `tests/test_process_roadmap.py` (including `test_resume_journey`, which installs the plugins via `refresh_install`) reads or compares `skills/milestone/process-roadmap/examples/derivation-backends.json` or its installed plugin copies.
- **Expected behavior:** Load `skills/milestone/process-roadmap/examples/derivation-backends.json` (and the installed plugin example in installed-plugin journey tests) directly in `tests/test_process_roadmap.py`, or assert byte equality with it so shipped-example drift cannot silently pass the suite.

---

### What This Packet Actually Proves (by Static Inspection)
- **Six-milestone graph & example (`derivation-backends.json`, `example-status.txt`, `journey.txt`):** Valid v1 manifest modeling #171's six milestones, with `rule-backends` `phase-1` unblocked by `duckdb` (`qualified`) and `phase-3` gated on `pyrel` and `souffle` (`decision`, artifact copies). `test_selection_and_gates(renamed)` guards against hardcoding slug names, output IDs, or `.gnd-planning`.
- **Overlap:** Proves only manifest validation of artifact destination collisions/case-folded aliases (`test_invalid_graph`), preview `wait-path` on caller-supplied `live["paths"]` (`test_observations`), single-milestone recovery restoring `accepted["registry.json"]` (`test_resume_commit_before_checkpoint_matches_uninterrupted_effects`), and direct unit-level `dispatch_api.refresh` pin upgrade/rejection (`test_pr190_successor_writer`). Because `derivation-backends.json` has **zero overlapping write scopes across milestones**, `test_resume_journey` and `journey.txt` prove nothing about shared-file contention.
- **Interruption & recovery (`resume`):** Proves post-exit recovery from a failed gate with preserved usage/charges and idempotent re-resume (`test_resume_journey`); pre-launch interruption requiring `settled=True` (`test_resume_before_launch_only_after_private_settlement`); 19 ambiguity/tampering faults holding reservations (`test_resume_ambiguous_reservation_keeps_charge`); cross-machine clone rejection without `exclusive=True` (`test_resume_independent_clone_needs_exclusive_transfer`); single-worker live attach racing unit exchange (`test_resume_r1_live_worker_advances_during_attach`) and after `checkpoint_exchange` (`test_pr190_resume_after_child_exchange`); crash after commit/attestation before `Worker.accept()` matching uninterrupted baseline effects/costs (`test_resume_commit_before_checkpoint_matches_uninterrupted_effects`); empty-book/cache-loss refusal and transitive replay (`test_resume_empty_book_never_authorizes_dispatch`, `test_resume_cache_loss_replays_transitive_inputs`); and mocked unit-level isolation across two owners (`test_pr190_isolate_recovery`).
- **Refresh:** Proves unique successor chain replay across `dvtp`/`dvtm` (`test_refresh_unique_successor_replays_history`), 18 invalid-successor faults (`test_refresh_rejects_unsupported_successor`), strict first-marker and native-approval refusal, parallel-close `followup=True` requirement (`test_refresh_r1_close_ancestry`), in-place rewrite rejection (`test_refresh_r1_rewrite_after_late_approval`), live steering + post-attestation receipt race (`test_refresh_installed_workers_steering_and_receipt_race`), final-lock recheck race (`test_refresh_final_receipt_lock_rechecks_observed_successor`), stale admission rejection (`test_refresh_stale_admission_snapshot_never_launches`), base vs. artifact vs. byte-identical-output transitive invalidation (`test_refresh_base_copy_and_equal_output_descendant`), and amended-plan ruling + renewed-grant + preserved-charges handling (`test_refresh_amended_plan_requires_ruling_and_grant_keeps_charges`).

---

### Uncovered Cases (Separate from Code Failures)
- **Overlap:** No multi-milestone contention or shared-writer-pin recovery test is visible in this packet (`test_dispatch_contention` and `test_dispatch_successor` are imported from `test_process_roadmap_dispatch.py`, outside this packet); no combined overlap + interruption/recovery or overlap + contract-refresh test appears in `tests/test_process_roadmap.py`.
- **Interruption & recovery:**
  - No end-to-end multi-worker live-attach recovery (both real live-attach tests run 1 milestone with `workers=1`; `test_pr190_isolate_recovery` mocks `recover_owner`, `observe`, `locked`, and `binding`).
  - No double-interruption (crash during `resume` after partial reconciliation/release).
  - No live-attached worker receiving a contract refresh/steering notice after attach.
  - No `common_sha256` mismatch case in `test_resume_ambiguous_reservation_keeps_charge` (and `test_resume_independent_clone_needs_exclusive_transfer` sets `exclusive=False`, so a clone with `exclusive=True` and mismatched `common_sha256` is untested here).
  - No empty `selected=[]` or non-positive/boolean `workers` (`0`, `-1`, `True`) in `test_resume_r1_incomplete_grant`.
- **Refresh & legal unseen inputs:**
  - `preview.md:91-101` rules not exercised in `test_refresh_rejects_unsupported_successor`: lower- or equal-numbered successor path with a valid `supersedes` block; `check`/`ruling`/refreshed `inputs` outside `evidence/<unit>/` or outside declared writes; `ruling` with `"decision":"rejected"` or extra keys in `check`/`ruling`.
  - Plan amendment *after* a milestone already has an accepted phase receipt (`test_refresh_amended_plan_requires_ruling_and_grant_keeps_charges` only amends before `phase-1` has a receipt).
  - A `"refused"` backend decision flowing through `test_resume_journey` (only tested in read-only preview via `test_decisions`).
  - `test_pr190_successor_writer:2298-2301` reuses the stale `ev` from before the unverified edit rather than re-observing `ev` and never tests a second milestone sharing the path or a multi-hop successor chain `A -> B -> C`.

---

### What Could Not Be Checked
- **Omitted code & tests:** Product implementation (`roadmap.py`, `dispatch.py`, `worker.py`, `SKILL.md`), `tests/test_process_roadmap_dispatch.py`, `test_tools.py`, `test_release_plugins.py`, `devtools/plugin_parity.py`, and generated plugin copies (`plugins/dvtm`, `plugins/dvtp`).
- **Omitted fixtures:** `.planning/milestones/parallel-milestones/notes/phase-1-corpus/derivation-backends.json` and `phase-1-answers/*` golden outputs.
- **Execution & freshness of recorded evidence:** No tests were run against `c6700e2620d05b807fd83a8dfc8e67b774286329`. Note that `delivery.md` records hashes from an earlier commit (`c173d2ad`)—its recorded `dispatch.md` SHA-256 (`20f2b8b7...`) no longer matches the packet's `dispatch.md` SHA-256 (`d770a4ce...`).

VERDICT: CHANGES_REQUESTED
