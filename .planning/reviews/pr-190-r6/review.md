### Scope and Method

- **Method:** Static analysis only of the supplied packet (`.planning/reviews/pr-190-r6-inputs/pr.json`, `.planning/reviews/pr-190-r6-inputs/issue.md`, and `.planning/reviews/pr-190-r6-inputs/core.patch`). No code or tests were executed.
- **Truncation check:** Not truncated. All five diff entries in `core.patch` (`dispatch.md`, `dispatch.py`, `roadmap.py`, `worker.py`, and `milestone_execution.py`) end cleanly with complete hunk line counts.
- **Last supplied line (`core.patch`):**
  ```
           require(not any(overlaps(a, b) for t in others for a in t["paths"] for entry in wave for b in entry["paths"]),
  ```

---

### Findings

#### F1 — Directory-to-file replacement corrupts `dvt-roadmap-reservations.json` permanently
- **Path & Line:**
  - `skills/milestone/process-roadmap/scripts/roadmap.py:227-250` (`Snapshot.entry`, specifically line 250)
  - `skills/milestone/process-roadmap/scripts/dispatch.py:856-859` (`Worker.receipt_writers`) and `skills/milestone/process-roadmap/scripts/dispatch.py:877-878` (`Worker.accept`)
  - `skills/phase/process-phase/scripts/milestone_execution.py:127-132` (`roadmap_book`)
  - Also affects `skills/milestone/process-roadmap/scripts/dispatch.py:554-556` (`refresh`)
- **Input (legal unseen input):** A milestone whose unit write scope covers a directory (e.g., `writes["phase-1"] = ["src/", ".planning/milestones/m/"]`) where `src/foo/bar` exists at `t["tip"]`, and the unit deletes `src/foo/bar` and creates a regular file `src/foo` in the same commit (e.g., replacing a package directory with a single file).
- **Actual behavior:**
  1. `git diff --no-renames --name-only -z tip revision --` reports both `"src/foo"` and `"src/foo/bar"` in `changed`. `work_paths()` passes (for `"src/foo/bar"`, `Path.exists()` returns `False` on `ENOTDIR` and `Path.resolve()` returns `p`).
  2. In `Worker.receipt_writers()`, `ctx.db.entry(revision, "src/foo/bar")` hits `"foo"` (`mode == "100644"`), breaks early at `index=1 < len(parts)-1`, and returns `("100644", None)`.
  3. Line 858 checks `entry is None or entry[0] in ("100644", "100755")` without checking `entry[1] is not None`, so it records `writers["src/foo/bar"] = {"revision": revision, "entry": ["100644", None]}`.
  4. `Worker.accept()` publishes `["100644", None]` into `book["accepted"]` in `dvt-roadmap-reservations.json`.
  5. On the very next `ctx.locked()` call (starting with `Worker.finish()` immediately afterward, and every subsequent `run()`, `resume()`, or native wave), `roadmap_book()` validates `hex_id(pin["entry"][1], oid)` against `None`, fails with `Refusal("BAD_EXECUTION", "invalid roadmap writer revision")`, and `ctx.locked()` raises `Held("invalid reservations")`. The shared reservation book is permanently bricked until manually edited.
  6. Similarly, in `refresh()` (`dispatch.py:554-556`), if `pin["entry"]` is `None` (deleted) and a sibling's `tip` has a regular file at an ancestor path, `ctx.db.entry(tip, path)` returns `("100644", None)`, producing `actual = ["100644", None] != None` and falsely failing refresh for a deleted path.
- **Expected behavior:** When `Snapshot.entry()` returns `(mode, None)` because an ancestor is a regular file (`mode in ("100644", "100755")`), `receipt_writers()` and `refresh()` should treat the deleted descendant path as absent (`entry = None`), while still rejecting symlinks/submodules (`120000`/`160000`) in ancestor components.

---

#### F2 — `Supervisor.debit()` skips charging and budget enforcement on 2nd+ `repair`, `recovery`, or `diff` review rounds in the same unit
- **Path & Line:**
  - `skills/milestone/process-roadmap/scripts/worker.py:240-252` (`Supervisor.debit`, specifically lines 245-247)
  - Callers: `skills/milestone/process-roadmap/scripts/worker.py:328-334` (`Supervisor.authorize`), `skills/milestone/process-roadmap/scripts/worker.py:438-444` (`Supervisor.review`)
- **PR claim falsified:** `pr.json` ("preserving ... usage charges"), `issue.md` ("Keep delegation, budgets, independent reviews ... scoped to each milestone"), and `dispatch.md` ("Limit capture, controller, repair, review and commit effects separately").
- **Input (legal unseen input):** A milestone binding with `limits = {"capture": 3, "controller": 3, "repair": 1, "review": 1, "commit": 1}` where `phase-1` runs `implementation`, then `diff` review #1 requests fixes, `repair` turn #1 runs, and either `affected-gates` fails triggering `repair` turn #2 or `diff` review #2 runs after repair.
- **Actual behavior:**
  - `Supervisor.debit()` only checks `if not self.limits[action]:` (zero check) and relies on `self.host.debit(attempt, unit, action, key)` to enforce positive limits.
  - The idempotency key is `fingerprint([self.t["attempt"], self.t["unit"], stage, action])`, which has no turn/round discriminator.
  - After repair turn #1, the keys for `("repair", "repair")`, `("repair", "capture")`, and `("repair", "controller")` are already in `self.charged`. On repair turn #2, `if key in self.charged: continue` skips `self.host.debit(...)` entirely, allowing unlimited extra repair/capture/controller turns despite `limits["repair"] == 1`.
  - After diff review #1, the key for `("diff", "review")` is in `self.charged`. On diff review #2, `Supervisor.review()` skips `self.host.debit(...)` and invokes `self.host.review("diff", unit)` uncharged despite `limits["review"] == 1`. (Even without `self.charged`, reusing the same idempotency `key` would cause an idempotent `host.debit()` to charge 0.)
- **Expected behavior:** Include a monotonic turn/round discriminator (e.g., ledger attempt index for coding turns and a review round counter for `review`) in the debit key so each distinct repair/recovery turn or review round is debited against the milestone's remaining limits.

---

#### F3 — `resume()` permanently wedges stopped, settled `new=True` reservations interrupted between `slot_id` publication and `host.launch()`
- **Path & Line:**
  - `skills/milestone/process-roadmap/scripts/dispatch.py:702-726` (`admit`, specifically lines 711-724)
  - `skills/milestone/process-roadmap/scripts/dispatch.py:1056-1095` (`recover_owner`, specifically lines 1062, 1069-1070, 1094-1095)
- **PR claim falsified:** `pr.json` ("resume interrupted work while preserving ... reservations").
- **Input (legal unseen input):** A selected milestone whose topic branch does not exist yet (`t["new"] is True`, `binding["create"] is True`, `t["pins"][t["ref"]] is None`). `admit()` publishes the reservation, `host.reserve(deepcopy(t))` succeeds, and `admit()` publishes `row["slot_id"] = fingerprint(slot)`. Interruption/failure occurs either:
  - **(a)** before `host.setup()` creates the branch and checkout, or
  - **(b)** after `host.setup(deepcopy(t))` returns `True` (creating branch `t["ref"]` at `t["tip"]` and clean checkout), before `host.launch(deepcopy(t))` is called (e.g., coordinator crash or `authorize()`/`clean_checkout()` failure at lines 725-736).
  The host settles the unlaunched attempt (`state="stopped", settled=True`) with the latest ticket it received (from `reserve`/`setup`, where `t["pins"][t["ref"]]` is `None`), and calls `roadmap.resume()`.
- **Actual behavior:**
  - `saved_owners()` matches `op` to `row` (because `row["slot_id"]` matches and `reservation(t)` excludes `pins`).
  - In sub-case **(a)**, `recover_owner()` unconditionally calls `checkout(t)` (line 1062, requiring the checkout directory to exist) and `need(revision ...)` (line 1070, requiring `t["ref"]` to exist). Both fail.
  - In sub-case **(b)**, `admit()` mutated `t["pins"] = t["pins"] | {t["ref"]: t["tip"]}` locally at line 724 *after* `host.setup(deepcopy(t))`, so the host's saved ticket still has `t["pins"][t["ref"]] is None`. `recover_owner()` observes `revision == t["tip"]`, `committed = False`, and then at line 1094 calls `check_refs(ctx, t, committed=False, observed=observed)`, which checks `tip == t["pins"][t["ref"]]` (`t["tip"] == None`) and unconditionally raises `Held("changed proof or topic")`.
  - In both sub-cases, `coordinate()` catches the exception, marks the reservation `"held"`, never calls `host.release(op["slot"])`, and every subsequent `resume()` fails identically.
- **Expected behavior:** For a stopped, settled `new=True` operation: (a) if `saved["state"] == "reserved"` and neither branch nor checkout exists, release the slot and clear the reservation; (b) if `setup()` created the branch cleanly at `t["tip"]` with no commits (`revision == t["tip"]`) and clean checkout, allow `t["pins"][t["ref"]]` to be `None` (or accept `tip == t["tip"]`) when settling the unlaunched reservation so `resume()` releases the slot cleanly.

---

#### F4 — `recover_owner()` permanently wedges a stopped, settled, uncommitted reservation when an upstream input or gate changes before `resume()`
- **Path & Line:** `skills/milestone/process-roadmap/scripts/dispatch.py:1070-1074` and `1094-1095` (`recover_owner`)
- **PR claim falsified:** `issue.md` / `dispatch.md` recovery under changed inputs ("Before retrying a stopped attempt, require settlement, a clean checkout and verified history").
- **Input (legal unseen input):** Milestone 28 (`duckdb`, `phase-1`) is dispatched against verified `contract` A (`revA`). The coordinator is interrupted; worker 28 stops cleanly with no commits (`revision == t["tip"]`, clean checkout, `op["state"] == "stopped"`, `op["settled"] is True`, no `"receipt"` in `saved`). Before `roadmap.resume()`, Milestone 27 replaces `contract` A with verified successor `contract` B (`revB`) (or a gate ruling on 28 changes).
- **Actual behavior:**
  - `recover_owner()` runs `fingerprint(ev.fact(slug, unit, t["tip"])) == t["gate_id"]` (line 1072) and `verified_refs(ctx, t, ev)` (line 1073) even though `live` is `False` and `committed` is `False`.
  - `verified_refs()` compares current `ev` sources (`contract` at `revB`) against `t["sources"]` (`contract` at `revA`) and raises `Held("changed proof or topic")`.
  - `coordinate()` holds the reservation and never releases `op["slot"]`. Because `t["sources"]` in the saved operation will never again equal the updated graph, the dead reservation and slot remain permanently wedged across all future `resume()` calls, blocking milestone 28 from refreshing and running against B.
- **Expected behavior:** When `not live and op["settled"] is True and not committed and not saved.get("receipt")` and the checkout is clean (`not dirty`) at `t["tip"]`, the stopped worker produced zero Git effects; recovery should release `op["slot"]` and remove the reservation without requiring the historical ticket's upstream proofs/gate to remain unchanged, allowing `coordinate()` to re-evaluate the milestone against the current roadmap state.

---

#### F5 — Live recovery races with `Worker.accept()` / `Worker.finish()` and overwrites a healthy live worker's reservation to `"held"`
- **Path & Line:**
  - `skills/milestone/process-roadmap/scripts/dispatch.py:1032-1053` (`saved_owners`)
  - `skills/milestone/process-roadmap/scripts/dispatch.py:1090-1095` (`recover_owner`)
  - `skills/milestone/process-roadmap/scripts/dispatch.py:1139-1144` (`coordinate`)
  - `skills/milestone/process-roadmap/scripts/dispatch.py:620-627` (`hold`), `876-878` (`Worker.accept`), `937-938` (`Worker.finish`)
- **Input (legal unseen input):** Coordinator 1 crashes while a live child worker is running `phase-1` (`state="active"`, `generation=G`). Coordinator 2 starts `resume()`. `saved_owners()` snapshots `saved` (no `"receipt"`, `state="active"`, `generation=G`) and releases the lock. While `recover_owner()` performs unlocked `authorize()`/`checkout()`/`ctx.observe()`, the live child completes its commit and calls `Worker.accept()` (adding `row["receipt"] = pin`) or `Worker.finish("completed"|"wait")` (setting `row["state"] = "yielding", row["result"] = ...`).
- **Actual behavior:**
  - Neither `Worker.accept()` nor `Worker.finish()` increments `row["generation"]`.
  - When `recover_owner()` acquires `ctx.locked()`, `need(row == saved, "reservation changed", Held)` (line 1092) fails because `row` now has `"receipt"` or `"state": "yielding"`.
  - `coordinate()` catches the exception at line 1141 and calls `hold(ctx, op["ticket"], generation=row["generation"])` (line 1142).
  - Because `row["generation"]` is still `G`, `hold()` overwrites `row["state"] = "held"`.
  - If the worker had just called `accept()`, its next `current()`/`exchange()`/`finish()` fails with `Held("reservation changed")` (`row["state"] == "active"` fails). If it had just called `finish("completed")`, its `"yielding"` disposition is clobbered to `"held"`, preventing normal settlement.
- **Expected behavior:** For a `live` operation, either `recover_owner()` should handle normal in-attempt child progression (`accept()` / `finish()`) under the lock without failing into `hold()`, or `coordinate()` should avoid calling `hold()` over a row that legitimately advanced (and `Worker.accept()`/`Worker.finish()` or `hold()` should guard against clobbering a `"yielding"` or newly accepted live row).

---

#### F6 — Pre-existing verified artifact input is admitted by `roadmap.py`/`dispatch.py` but rejected by `worker.py` after launch
- **Path & Line:**
  - `skills/milestone/process-roadmap/scripts/roadmap.py:512-516` (`Evidence.input_links`)
  - `skills/milestone/process-roadmap/scripts/worker.py:161-163` (`write_inputs`)
- **Input (legal unseen input):** A milestone unit declares an `artifact` input (`{to: M, phase: phase-1, mode: artifact, output: O, dest: "inputs/o.json"}`), and the topic branch at `tip` already contains `inputs/o.json` with the exact verified bytes of `O` (for example, committed during manual artifact refresh per `dispatch.md:153-155`).
- **Actual behavior:**
  - `Evidence.input_links()` (`roadmap.py:513-514`) accepts an existing `entry` at `edge["dest"]` whenever `db.bound(tip, dict(path=edge["dest"], sha256=proof["sha256"]))` succeeds, so `preview` reports `eligible` and `dispatch.admit()` reserves a slot and launches the worker.
  - Inside the worker, `write_inputs()` (`worker.py:162`) unconditionally requires `db.entry(tip, dest) is None`, raises `Wait("inputs")`, and yields without running the unit; `coordinate()` adds the milestone to `stopped` (`phase-1 wait inputs`).
- **Expected behavior:** Either `write_inputs()` should allow an artifact destination that is already committed at `tip` and present in the checkout with the exact verified bytes (verifying `db.bound(tip, ...) == source and read_file(root, dest) == source` and pinning it without rewriting), or `candidate()`/`input_links()` should reject pre-existing artifact destinations before admitting and launching a worker.

---

### What Was Verified (Static Analysis)

- **Manifest & graph validation (`roadmap.py`):** Verified strict JSON duplicate-key/constant rejection, path normalization/case/Unicode alias checks, ref prefix/overlap checks, DAG topological ordering with cycle detection, two-pass deferred base resolution for new topics, and successor-chain replay (`accept`, `record_version`, `successor`, `unique_record`).
- **Steering & exchanged-unit notices (`dispatch.py`, `milestone_execution.py`):** Verified `reservation()` stores public proof coordinates in `notices`, `Worker.exchange()` updates `notices` in the shared reservation book, `roadmap_book()` validates the 6-element `notices` schema, and `steer_changed()` reads updated `notices` from `book["owners"]` and notifies affected active workers on verified proof changes without leaking private tickets.
- **Locking & atomic publication (`dispatch.py`, `milestone_execution.py`):** Verified `Context.publish()` writes temp file + `fsync` + `os.replace` + directory `fsync` under the progress lock; `admit()` releases the Git lock around host RPCs (`reserve`, `setup`, `launch`, `release`); `settle()` verifies confirmed stop (`host.stopped() is True`), replays close receipts, and checks ref pins before releasing capacity; `saved_owners()` isolates unmatched partial slot publication (`slot_id is None`) and concurrent child exchanges without settling stale tickets or failing recovery of other matched owners.
- **Writer pin advancement (`dispatch.py`):** Verified `refresh()` only advances a writer pin when a replayed successor in `evidence.record_history` for the exact `(slug, unit)` covers `path`, is an ancestor of `tip`, matches `pin["entry"]` at the prior revision and `entry` at the successor revision, and the producer's ref has not moved since observation.
- **Authority & checkout checks (`dispatch.py`, `worker.py`):** Verified `run_grant()` and per-milestone `binding()` fingerprinting, `enforce_paths=True` requirement, `route_files` drift detection, `scope()`/`parent_fd()` symlink/hardlink/alias/nested-`.git` guards, `bind_record()` marker/output binding, and `verify_commit()` single-parent ancestry and pinned-blob verification.

### What Could Not Be Checked

- **Execution and test results:** No test files were included in this packet and no commands/tests were executed; all findings are from static analysis.
- **Companion and unpatched modules:** `milestone_state.py`, `phase_tool.py`, `workflow-routing/scripts/setup.py`, `usage_controller.py`, `usage_capture.py`, `usage_accounting.py`, and the unpatched lines of `milestone_execution.py` (including `git()`, `safe()`, `sha()`, `capacity()`, and `self.db.tree()`/`historical()` — e.g., how `milestone_execution.py:820` behaves if `git merge-base` exits 1 on unrelated histories, whether `sha()` matches `native_hash()`, and whether `safe()` rejects broken symlinks).
- **Other PR packets:** Remaining authored product/skill/doc files, generated plugin copies, and test suites covered by the other two review packets.

VERDICT: CHANGES_REQUESTED
