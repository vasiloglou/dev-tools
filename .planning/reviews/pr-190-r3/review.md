### What the Six-Milestone Demonstration Establishes (and Simulations vs. Live Behavior)

Across `tests/test_process_roadmap.py::test_resume_journey` (lines 1848–1940), `.planning/milestones/parallel-milestones/evidence/close/journey.txt`, `.planning/milestones/parallel-milestones/evidence/close/delivery.md`, and `.planning/milestones/parallel-milestones/evidence/close/example-status.txt`, the demonstration establishes the following:

1. **Early entry (`rule-backends` / 31 before 29 and 30 finish)**:
   - Both `dvtp` and `dvtm` installed plugins dispatch `duckdb-derivations` (28), `pyrel-derivations` (29), and `souffle-derivations` (30) concurrently (`workers=3`, `h.account.peak == 3`) against the verified `derivation-backends` (27) close revision.
   - After 28 closes and its stop is confirmed (`h.confirm(duck)`), `rule-backends` (31) launches at 28's exact close revision (`ad46ae97...` for `dvtp`, `7a7b3ee0...` for `dvtm`) and completes phases 1 and 2 while 30 is still a live OS subprocess (`live.poll() is None`) and 29 is failed/held.
   - `rule-backends` phase 3 does not begin (`before-prepare`) until after both 29 and 30 have closed, and then launches from its phase 2 receipt revision (`3fb88e7a...` / `654c56da...`).
2. **Failure**:
   - In `test_resume_journey`, `pyrel-derivations` fails via an injected host gate refusal (`ResumeHost.operation` returning `False` on `stage("gates", "phase-1")`). The worker exits as `"held"` with no receipt, preserves its recorded usage/charges, and retains its active account slot so capacity stays bounded while 28, 30, and 31 (phases 1–2) proceed; run 1 exits `1`.
   - Separate, smaller tests cover other failure modes: pre-launch interruption (`test_resume_before_launch_only_after_private_settlement`), commit-before-checkpoint ack loss (`test_resume_commit_before_checkpoint_matches_uninterrupted_effects`), mid-run contract supersession and steering/receipt races (`test_refresh_installed_workers_steering_and_receipt_race`), and ambiguous/dirty/forked state holds (`test_resume_ambiguous_reservation_keeps_charge`, `test_resume_cache_loss_replays_transitive_inputs`).
3. **Restart (`resume`)**:
   - Within `test_resume_journey` itself, `resume` is called only **after** run 1 has already exited cleanly with code `1`, with **zero live workers remaining**, and only after the test manually archives `pyrel`'s dirty worktree files, clears `h.failure`, and marks the stopped operation `settled=True`. It establishes that `resume` reconciles and releases a settled stopped reservation, retries `pyrel`, completes `rule-backends` phase 3 and close, and is idempotent on a subsequent `resume` call over a completed run.
   - Live-worker attachment across a coordinator interruption (`KeyboardInterrupt` in `wait()`) is established only in a separate single-milestone test (`test_resume_r1_live_worker_advances_during_attach`), not in the six-milestone journey.
   - Milestones 26 (`prepared-derivations`) and 27 (`derivation-backends`) are pre-seeded by `refresh_seed()` before `ResumeHost` starts; the journey verifies they are consumed as unselected verified proofs rather than dispatched end-to-end.

#### Live behavior vs. simulation

| Layer | Live local behavior exercised | Simulated / synthetic in tests |
|---|---|---|
| Git & worktrees | Real `git init`, commits, branches, linked worktrees, object DB, `dvt-roadmap-record` + `inputs.json` replay, read-only audit hook + `core.fsmonitor` check (`checked()`). | None for local Git mechanics; no remote/multi-host Git transport. |
| Installed plugins | Real `dvtp`/`dvtm` plugin installs (`refresh_install`, `delivery.md` shell probe running `$home/bin/dvt-python ... roadmap.py derivation-backends status` on disposable repos). | `delivery.md` probe has no branches/supervisor and only exercises the all-wait `status` output (`example-status.txt`). |
| Worker processes | Real child OS subprocesses (`poll() is None`, real PIDs) executing installed worker code in separate linked checkouts. | Worker coding turns, usage/cost/charge ledgers, gate failures, and scheduling order (`paused` barriers, `stop_pending`) are scripted by `ResumeHost`/`RefreshHost`. No real Codex/Claude LLM execution or real code reviews. |
| Supervisor & authority | Real protocol checks inside installed `roadmap.py`/`dispatch.py`/`worker.py` against callbacks. | `run_grant`, `binding`, `saved_run`, `exclusive`, `verify` (`s.by_tip`), `reserve`/`release`, `attach`, and `steer` are in-process test doubles (`Story`, `ResumeHost`, `RefreshHost`). Native (non-`verify`) approval is tested only in 2-milestone tests (`test_installed_native_completion`, `test_refresh_native_approval_history_refuses_ordinary_followup`), not in the 6-milestone journey. |
| Trace (`journey.txt`) | `launch` and `receipt` revisions match real Git commits verified by `refresh_evidence()`. | `resume pyrel-derivations phase-1 ...` is logged directly by the test (`h.log("resume", ...)` at line 1899), not emitted by production code. |

---

### Findings

#### F1 — `test_resume_journey` feeds a hand-crafted, self-contradictory `observer["live"]` to `status`, masking `pyrel`'s held failure
- **File & lines**: `tests/test_process_roadmap.py:1873-1882`
- **Concrete input**: Mid-journey, after `pyrel-derivations` has failed at `stage("gates", "phase-1")` and still holds an active account slot (`failed in h.account.active.values()`), `duckdb-derivations` has closed and been confirmed, `rule-backends` has finished phase 2, and `souffle-derivations` is paused at phase 1 (`len(h.account.active) == 2`, `h.workers == 3`). The test builds `observer = dict(verify=h.verify, live=dict(status="current", active=[souffle], paths=s.items[4]["writes"][P1], free=h.workers-len(h.account.active)))` and runs `main([NAME, "status", "--harness", "codex"], observer=observer)`.
- **Observable consequence**:
  1. The injected snapshot claims `active=[souffle]` (1 worker) while `free=1` out of `workers=3`, silently omitting `pyrel`'s still-held reservation and occupied write paths.
  2. Asserting `row(out.decode(), s, 4)["worker"] == "active"` only echoes back the hardcoded `active=[souffle]` passed by the test, and `pyrel`'s row is never checked. Because `status` reuses preview's `live` schema (`status`/`free`/`active`/`paths`), it cannot surface `pyrel`'s `held` failure blocker during a live run (with this observer, `pyrel` appears idle/eligible despite its held reservation and dirty checkout), leaving Issue #171's progress-and-blockers reporting unverified for a failed/held worker.

#### F2 — Cross-machine takeover and `common_sha256` grant matching are not verified; the clone test mints a local saved grant instead of carrying machine 1's grant
- **File & lines**: `tests/test_process_roadmap.py:1988-1990`, `tests/test_process_roadmap.py:2036-2055`, `skills/milestone/process-roadmap/references/dispatch.md:94`, `skills/milestone/process-roadmap/references/dispatch.md:158`, `skills/milestone/process-roadmap/references/dispatch.md:163`
- **Concrete input**:
  1. In `test_resume_independent_clone_needs_exclusive_transfer`, `old` holds an interrupted reservation in `s.root`, a second clone is created at `second-machine/observer`, and `new = ResumeHost(s, (3,), 1)` is constructed with `new.exclusive = False`. Because `ResumeHost.__init__` builds `self.saved` from `self.run_grant()`, `new.saved.read()` contains `new`'s own `common_sha256` rather than `old.saved.read()`.
  2. In `test_resume_ambiguous_reservation_keeps_charge`, `changes` mutates `selected`, `workers`, `project`, `provider`, and `manifest_sha256`, omitting `common_sha256`.
- **Observable consequence**: `test_resume_independent_clone_needs_exclusive_transfer` only re-tests `exclusive=False` with an empty book; it neither tests rejection when `old.saved` (with machine 1's `common_sha256` and unreleased `operations`) is presented on machine 2, nor demonstrates a positive cross-machine takeover (`exclusive=True` on a second clone). This leaves an unverified contradiction in `dispatch.md`, which both requires matching `original_grant` (binding `common_sha256`, the canonical Git common directory digest) to fresh `run_grant()` and states that cross-machine takeover works with verified transfer and exclusion.

#### F3 — `tests/test_process_roadmap.py` reads the `.planning/` note copy of the manifest instead of the shipped example `skills/milestone/process-roadmap/examples/derivation-backends.json`
- **File & lines**: `tests/test_process_roadmap.py:36-38`, `skills/milestone/process-roadmap/examples/derivation-backends.json:1-80`
- **Concrete input**: Introduce a syntax error, wrong output ID, or missing phase-3 input into `skills/milestone/process-roadmap/examples/derivation-backends.json` while leaving `.planning/milestones/parallel-milestones/notes/phase-1-corpus/derivation-backends.json` unchanged, then run `pytest tests/test_process_roadmap.py`.
- **Observable consequence**: Every test in `tests/test_process_roadmap.py`—including `test_early_duckdb_preview` and `test_resume_journey`—still passes because `RAW` is loaded from `NOTES / "phase-1-corpus/derivation-backends.json"` and no test in this file loads or compares `skills/milestone/process-roadmap/examples/derivation-backends.json` (or its installed plugin copy).

#### F4 — `test_resume_empty_book_never_authorizes_dispatch` does not assert the exit code for `changed-limit` or `changed-selection`
- **File & lines**: `tests/test_process_roadmap.py:2144-2170`, `skills/milestone/process-roadmap/references/dispatch.md:174-175`
- **Concrete input**: Run `test_resume_empty_book_never_authorizes_dispatch` with `fault="changed-limit"` or `fault="changed-selection"` (book unlinked, no unreleased operations, fresh `run_grant()` disagrees with `saved_run()["grant"]` on `workers` or `selected`).
- **Observable consequence**: Line 2165 accepts `"error"`, `"held"`, or `"wait"` in the report, and lines 2166–2169 only assert `code` for `private-operation-only` (`1`) and `no-saved-grant` (`2`). If `resume` exits `0` with a `"wait"` message on a mismatched `workers`/`selected` grant after book loss, the test still passes, masking a failure to return a held/error exit status (`1` or `2`).

#### F5 — `dispatch.md` does not specify the `wait(handles)` event schema or how external contract changes wake the coordinator to call `host.steer()`
- **File & lines**: `skills/milestone/process-roadmap/references/dispatch.md:99`, `skills/milestone/process-roadmap/references/dispatch.md:140-143`, `tests/test_process_roadmap.py:1255-1275` (`RefreshHost.wait`, `RefreshHost.observe_hint`), `tests/test_process_roadmap.py:1300-1315`
- **Concrete input**: A host implements `wait(handles)` per `dispatch.md:99` ("Wait on active handles and report an event carrying its attempt ID") while an unselected producer (`derivation-backends`) publishes a successor contract revision B on its ref and all active workers remain mid-phase.
- **Observable consequence**: `dispatch.md` documents neither the required event dict shape (`{"kind": ..., "attempt": ...}`) nor any wakeup mechanism for external ref changes. In `test_refresh_installed_workers_steering_and_receipt_race`, the test must forge a synthetic `{"kind": "receipt", "attempt": attempt}` event via `observe_hint()` to wake `wait()` so `host.steer()` runs; a host following only `dispatch.md` will not trigger `steer()` on external contract updates until an active handle happens to emit an event (though final acceptance still rechecks pins under the lock).

---

### What I Verified
- `skills/milestone/process-roadmap/examples/derivation-backends.json` matches the six-milestone dependency graph from Issue #171 (26→27→{28, 29, 30}→31, with 31 phase 1 depending on `contract` and `duckdb` as `base` inputs and phase 3 depending on `pyrel` and `souffle` as `artifact` decision inputs).
- `.planning/milestones/parallel-milestones/evidence/close/example-status.txt` matches every milestone, phase count, and dependency edge declared in `derivation-backends.json`.
- `.planning/milestones/parallel-milestones/evidence/close/journey.txt` exhibits consistent SHA chaining for both `dvtp` and `dvtm`: 28/29/30 launch from 27's close revision, 31 phase 1 launches from 28's close revision and completes phases 1–2 before 30's first receipt while 29 is failed, and 31 phase 3 launches from its phase 2 revision only after both 30 and 29 close.
- The SHA-256 of `skills/milestone/process-roadmap/references/dispatch.md` in `.planning/milestones/parallel-milestones/evidence/close/delivery.md` (`20f2b8b7b582aabf1fecc1ad19f07d6d7bf23f3d87116cc357659835d7bc7f00`) matches the supplied packet SHA-256 verbatim.
- `tests/test_process_roadmap.py` provides thorough deterministic coverage for read-only enforcement (`checked()` audit hook + `core.fsmonitor`), decision proof rules (`supported`/`refused`/`blank`/`failed`/`silent`), successor proof validation (18 rejection cases in `test_refresh_rejects_unsupported_successor`, plus equal-output transitive invalidation, amended plans, and native-approval refusal), live-worker attach (`test_resume_r1_live_worker_advances_during_attach`), commit-before-checkpoint replay, and cache-loss transitive replay.

### What I Could Not Check
- Production code (`skills/milestone/process-roadmap/scripts/roadmap.py`, `dispatch.py`, `worker.py`), `SKILL.md`, `preview.md`, `README.md`, `docs/milestone.html`, `docs/coders.html`, and generated plugin copies (covered by the other scoped patches / omitted).
- `tests/test_process_roadmap_dispatch.py` (including `Host`/`RefreshHostBase`, `seed`, `checked_result`, and the 5 imported tests `early_duckdb`, `contention`, `successor`, `inputs`, `authority`), as well as `test_tools`, `test_commit_install`, `test_release_plugins`, and `devtools/plugin_parity.py`.
- Whether `plugins/dvtm/skills/process-roadmap-phase/scripts` referenced in `skills/milestone/process-roadmap/references/dispatch.md:27-28` exists in the repository (vs. `process-phase`).
- Executing pytest or the `delivery.md` shell commands, verifying cryptographic SHA-256 equality between `examples/derivation-backends.json` and `notes/phase-1-corpus/derivation-backends.json`, or checking whether PR head `566337c1` differs from `delivery.md`'s tested candidate `c173d2ad` in omitted files.
- Live unattended execution with a real Codex/Claude supervisor, real coding turns, or real multi-machine fencing (explicitly out of scope of the offline tests per `dispatch.md` and `delivery.md`).

### Truncation Check
- **Truncated**: No. All six files in the supplied packet terminate cleanly, and `journey.patch` contains the full 80-line diff for `skills/milestone/process-roadmap/examples/derivation-backends.json` and the full 2225-line diff for `tests/test_process_roadmap.py`.
- **Final supplied line** (`skills/milestone/process-roadmap/references/dispatch.md:180`):
  > `to the application.`

VERDICT: CHANGES_REQUESTED
