### Findings (Static Inference — No Execution)

#### F1: Clean post-`reconcile` waits (including manual `close-ruling` under `auto=false` and `limits[action] == 0` / refused `debit`) unconditionally convert to `held`
- **Paths & lines**:
  - `skills/milestone/process-roadmap/scripts/worker.py:170-177`, `227-234`, `241-259`, `268-275`, `393`, `400-410`, `497-503`
  - `skills/milestone/process-roadmap/scripts/dispatch.py:401-403`, `413-417`
  - `plugins/dvtm/skills/coders/scripts/usage_controller.py:1000`, `1009-1014`
- **Concrete input**:
  1. **Manual close gate (`auto=false`)**: A milestone with all phases complete is admitted to `unit="close"` (`dispatch.py:413-417` clears preview's `"close-ruling"` wait so the worker obtains the ruling). `usage_controller.py:1009` calls `reconcile(None)` -> `Supervisor.prepare_inputs(None)` (`worker.py:409,393`) -> `write_inputs` creates untracked `{planning}/milestones/{slug}/evidence/close/inputs.json` (`worker.py:170,177`). At `close-ruling` (`usage_controller.py:1013-1014`), the host's `authorize(route, selection, None, "close-ruling", None)` returns `False` because the owner has not granted close approval yet.
  2. **Zero/exhausted limit or debit**: A valid milestone binding sets `limits["capture"] = 0` or `limits["controller"] = 0` (legal per `dispatch.py:401-403`, `>= 0`), or `host.debit(...)` returns `False` on the first action during `Supervisor.authorize` / `Supervisor.review` (`worker.py:249-257`) after `reconcile(unit)` has already created `evidence/{unit}/inputs.json`.
- **Actual outcome**: `Supervisor.permit` / `Supervisor.debit` calls `self.wait(...)`, setting `adapter.wait_reason` and raising `Wait`. `advance_worker` (`worker.py:500`) calls `adapter.confirm_wait()`, which calls `self.current(audit=True, settling=True)` (`worker.py:234`). Because `write_inputs` already wrote untracked `inputs.json` (and any artifact copies), `owner.audit()` returns non-empty `live`, so `worker.py:271-272` raises `Held("uncommitted effects")`. `advance_worker` catches it, sets `status = "held"`, and calls `owner.finish("held")`. Parent `settle()` fails with `Held("uncertain worker effects")`, exits `1`, keeps the reservation and capacity slot held, and leaves `inputs.json` dirty on disk (which also blocks `retire_unused` via `clean_checkout` on `resume()`). Every `self.wait(action)` in `Supervisor.debit` and every post-`reconcile` `self.wait(stage)` in `Supervisor.permit` is unreachable as a `"wait"` disposition.
- **Expected outcome**: A clean refusal before any coding turn or irreversible effect (`close-ruling`, `plan`, `prepare`, `ready`, `implementation`, `close-review`, `limits[action] == 0`, or first-action `debit == False`) should not leave dirty inputs behind or escalate to `held`; it should settle cleanly as `"wait"` with its public reason, release the reservation and slot, and exit `0` (refuting `pr.json` / `dispatch.md` on ordinary waits and `#171` on manual gates under `auto=false`).

#### F2: `preview`/`status` reports `eligible` for legal `mode: "base"` manifests that `dispatch` and `record_version` reject
- **Paths & lines**:
  - `skills/milestone/process-roadmap/scripts/roadmap.py:128-142`, `150-152`, `522-537` (`530-533`), `674-677`
  - `skills/milestone/process-roadmap/scripts/dispatch.py:421-426`, `431-432`
  - `skills/milestone/process-roadmap/scripts/worker.py:157-160`
- **Concrete input**:
  - A manifest passing `decode()`: `m1` (`base: {"ref": "refs/heads/main"}`, produces `out-1` at `phase-1` on `refs/heads/m1`) and `m2` (`base: {"ref": "refs/heads/main"}`, `inputs: [{"to": "m2", "phase": "phase-1", "mode": "base", "output": "out-1"}]`) — or `m3` (`base: {"output": "out-1"}`) with a `mode: "base"` input `out-2` on `phase-2` from parallel sibling `m2`.
  - `m1` completes `phase-1` at `rev_m1` (descendant of `main`, not merged into `main`); `refs/heads/m2` merges `rev_m1` so `out-1` is in `m2`'s ancestry and bound at `m2`'s `tip`.
- **Actual outcome**: `roadmap.py` `Evidence.input_links` (`roadmap.py:530-532`) checks `ancestor(rev_m1, tip)` and `bound(tip, proof)`, so `preview`/`status` reports `m2` as `eligible` (`verified=out-1 waits=- next=check-authority`). However, `dispatch.py` `candidate()` (`421-426`) sets `base = ev.base("m2") = tip_main` and requires `ancestor(rev_m1, base) and bound(base, link)`, rejecting `m2` with `phase-1 wait base inputs`; `worker.py:158` and `roadmap.py:674-675` enforce the same `base` check (and reject `phase-2` `mode: "base"` inputs from parallel siblings because `base` is frozen at `ev.starting[slug]`). Similarly, `decode()`/`preview()` do not verify that `{planning}/milestones/{slug}/evidence/{unit}/inputs.json` falls inside `writes[unit]`, whereas `dispatch.py:431-432` rejects with `wait inputs scope`.
- **Expected outcome**: `decode()`/`preview()` and `dispatch`/`record_version`/`write_inputs` should agree on legal manifests so `preview`/`status` never reports an unrunnable milestone as `eligible` (refuting `pr.json`'s claim `"Preview and status show which milestones can proceed"`).

#### F3: `coordinate()` omits or stale-reports `verified=` proofs after `resume()` live attachment and in-worker `exchange()`
- **Paths & lines**:
  - `skills/milestone/process-roadmap/scripts/dispatch.py:1187`, `1194-1208`, `1210-1226`, `1280-1288`, `1294-1303`
- **Concrete input**:
  1. **`resume()` live attach**: `duckdb` (consuming `contract`) is `live` at interruption. `roadmap.resume()` attaches it (`dispatch.py:1208`), placing `duckdb` in `active` (`busy`). `duckdb` completes `close`, settles, and is added to `stopped` (`dispatch.py:1288`).
  2. **`run()` in-worker `exchange()`**: `rule-backends` enters `phase-1` after `duckdb` completes (`proofs["rule-backends"]` is captured at `dispatch.py:1225` as `["contract", "duckdb"]`). While `rule-backends` runs `phase-1`/`phase-2`, `pyrel` and `souffle` finish; `rule-backends` exchanges in-worker into `phase-3` (consuming `pyrel-decision`, `souffle-decision`) and `close`, settles as `completed`, and is added to `stopped` (`dispatch.py:1288`).
- **Actual outcome**: `proofs[slug]` is only populated at `dispatch.py:1225-1226` for slugs in `pending` (which excludes `busy | held | stopped`). Case 1 reports `duckdb completed verified=- next=none`; Case 2 reports `rule-backends completed verified=contract,duckdb next=none`, omitting `pyrel-decision` and `souffle-decision`. (Owners held during recovery at `dispatch.py:1196-1205` likewise report `verified=-`.)
- **Expected outcome**: Refresh `proofs` from the final observation (or upon recovery/settlement) so the public report reflects all verified inputs for every selected milestone.

---

### What Was Verified (Static Analysis Only)
- **Manifest & graph validation (`roadmap.py`)**: Duplicate keys, NaN/Infinity rejection, ref/path normalization (NFC + casefold), ref prefix conflicts, output/destination overlap checks, cycle detection across both initial and deferred `base: {"output": ...}` milestones, and successor proof chain / `followup` close checks (`decode`, `graph`, `Snapshot.entry`, `Evidence.successor`, `accept`, `record_version`).
- **Reservation locking & native-wave mutual exclusion (`dispatch.py`, `milestone_execution.py`)**: Atomic `NamedTemporaryFile` (`0o600`) + `fsync` + `os.replace` publication; strict `roadmap_book` schema/mode/hardlink validation; bidirectional path overlap, worker-limit, and hashed-account capacity checks between roadmap reservations and native waves (`available`, `overlaps`, `roadmap_book`, `Execution`).
- **Cross-process exchange & recovery invariants (`dispatch.py`)**: Child `Worker.exchange` updating the shared owner record + optional `checkpoint_exchange`; parent `settle()` checking `attempt`/`slot_id`/`yielding` without over-constraining on initial `generation`/`unit`; `saved_owners`, `recover_owner`, and `retire_unused` retaining uncertain slots/reservations rather than reconstructing private authority from shared state; PID check in `owner_state()` only failing closed to `"held"`.
- **Measured controller & native reader wiring (`worker.py`, `roadmap.py`, `installed-context.txt`)**: `Supervisor` callback sequence matches `usage_controller.py`'s `worker`/`phase`/`run` flow for multi-phase and close-only runs (modulo F1); `_native_snapshot` runs in an isolated `-I -S -B` interpreter with a read-only audit hook and supplies `phase_tool.py` for `milestone_state.py`'s `prerequisite_policy`/`plan_prerequisites`/`binding`.

### What Could Not Be Checked
- **No execution**: Zero code or tests were executed; all findings and verifications are static inference from the supplied packet. The test counts, build/component/plugin checks, parity runs, and GitHub Actions pass claimed in `pr.json` were not verified.
- **Files omitted from this packet**: The other two review packets (docs, `SKILL.md`, `preview.md`, examples, tests, generated `plugins/dvtm` and `plugins/dvtp` copies) and referenced companion modules (`workflow-routing/scripts/setup.py`, `phase_tool.py`, and non-excerpted portions of `usage_controller.py`, `milestone_state.py`, and `milestone_execution.py` — e.g., whether `Refusal` is a subclass of `(OSError, ValueError, TypeError, KeyError)` caught at `dispatch.py:276`, `milestone_state.py:completion()` fork handling, and `milestone_execution.py:capacity`/`safe`/`git`).

### Packet Completeness & Last Supplied Line
- **Truncation**: The JSON packet, `pr.json`, `issue.md`, and all diffs in `core.patch` are **not truncated**. `installed-context.txt` is an intentional excerpt (starting at `usage_controller.py:936` and `milestone_state.py:785`, ending mid-method in `binding()`).
- **Last supplied line** (`installed-context.txt`):
  `        expected = f"{self.plan} sha256 {digest(plan)}"`

VERDICT: CHANGES_REQUESTED
