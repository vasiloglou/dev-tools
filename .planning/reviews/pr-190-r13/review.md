### Scope & Method

Static code review of the supplied packet only (`pr.json`, `issue.md`, and `core.patch` covering `dispatch.md`, `dispatch.py`, `roadmap.py`, `worker.py`, and `milestone_execution.py`). **No code or tests were executed**; all findings below are derived by static tracing and inference against the supplied source and PR claims.

---

### Evaluation of PR Claims (`pr.json`)

The PR claims that a trusted supervisor can run independent milestones concurrently and resume interrupted work *"while preserving phase order, reservations, verified inputs and usage charges"*, and that `process-roadmap` works across both plugins. Static analysis with legal inputs beyond the six-milestone example disproves four of those claims:

1. **Usage charges & budgets (F1):** Repeated `diff` reviews, `repair` turns, or `recovery` turns within a single unit reuse the same debit idempotency key and are skipped by `self.charged`, bypassing `host.debit()` and milestone limits.
2. **Reservations & uncommitted/unaccepted effects (F2):** A `Wait` occurring after `prepare_inputs`, after a coding turn, or after `stage("commit")` (before `stage("complete")` acceptance) passes `confirm_wait()`, releases the reservation/slot, exits `0`, and either leaves uncommitted edits in the checkout or drops committed written paths from `book["accepted"]`.
3. **Writer accounting on superseded proofs (F3):** `refresh()` skips successor-proof checks when a stale sibling still matches the obsolete writer pin in `book["accepted"]`, allowing the stale sibling to run on superseded bytes and overwrite `book["accepted"]`.
4. **Restart error handling (F4) and `dvtm` native-phase support (F5):** `resume()` exits `0` (`wait run authority`) instead of `1` (`held saved run authority`) when `HEAD`/manifest disagrees with the saved run grant, and `_native_snapshot()` omits the `process-roadmap-phase` fallback used elsewhere for `dvtm`.

---

### Findings

#### F1 (High) — Repeated `diff` reviews and `repair`/`recovery` turns within a unit are uncharged and bypass limits
- **Location:** `skills/milestone/process-roadmap/scripts/worker.py`, lines 245–257 (`Supervisor.debit`, specifically lines 250–252), called from `Supervisor.authorize` (line 339) and `Supervisor.review` (line 450).
- **Root cause (static trace):** `debit()` computes `key = dispatch.fingerprint([self.t["attempt"], self.t["unit"], stage, action])` and skips `self.host.debit(...)` whenever `key in self.charged`. Neither `key` nor `self.charged` distinguishes successive invocations of the same `(unit, stage)`. Even without `self.charged`, `dispatch.md` specifies `host.debit(..., key)` as idempotent on `key`, so reusing `key` suppresses subsequent charges.
- **Repro input:** A milestone binding with `limits = {"capture": 2, "controller": 2, "repair": 1, "review": 1, "commit": 1}` where `phase-1` runs: (1) `implementation`, (2) first `review("diff", "phase-1")` requesting changes, (3) first `repair` turn, (4) second `review("diff", "phase-1")` requesting changes, (5) second `repair` turn.
- **Actual outcome:** Step (4) computes the same `[attempt, "phase-1", "diff", "review"]` key already in `self.charged` and skips `host.debit()`, running a 2nd review despite `limits["review"] == 1`. Step (5) skips `host.debit()` for all three actions (`repair`, `capture`, `controller`), running a 2nd repair and 3rd capture/controller turn despite all limits being exhausted.
- **Expected outcome:** Each distinct coding turn (`work()` -> `authorize()`) and each distinct `review()` invocation must carry a unique monotonic sequence/nonce in the debit key so every turn and re-review is charged against `host.debit()` and enforces `limits`.

#### F2 (High) — `Supervisor.confirm_wait()` releases reservations and exits `0` with uncommitted checkout edits or an unaccepted Git commit
- **Location:** `skills/milestone/process-roadmap/scripts/worker.py`, lines 227–232 (`Supervisor.confirm_wait`), lines 266–273 (`Supervisor.current`, specifically lines 268–270), and lines 491–505 (`advance_worker`); interacting with `skills/milestone/process-roadmap/scripts/dispatch.py`, `Worker.finish` and `settle` (lines ~935–982).
- **Root cause (static trace):**
  1. In `Supervisor.current(audit=True)`, `dispatch.need(not live, "uncommitted effects", dispatch.Held)` is guarded by `if self.revision:`. When `self.revision is None`, `confirm_wait()` accepts a non-empty `live` set and ignores `self.usage_proof`.
  2. When `self.revision is not None` (after `stage("commit")` committed to Git) and `self.owner.accepted is None` (before `stage("complete")` calls `self.owner.accept()`), `confirm_wait()` validates `verify_commit()` and `current(audit=True)` with `allow_commit=True`, and `Worker.finish("wait", ...)` does not require `self.accepted` or an unchanged branch tip.
- **Repro inputs:**
  - *Case A (uncommitted effects):* A milestone with legal `limits["review"] == 0` (or `host.authorize`/`host.debit` returning `False` on `review`, `repair`, or `commit`) completes `prepare_inputs` and the `implementation` coding turn (mutating worktree files and setting `usage_proof`), then hits `self.wait("review")`. (Even earlier, `limits["controller"] == 0` hits `self.wait("controller")` after `prepare_inputs` has already written `inputs.json` and artifact copies to disk.)
  - *Case B (unaccepted commit):* `stage("commit", "phase-1", proof)` commits revision `R1` (modifying a shared path) and sets `self.revision = R1`; next, `host.authorize(..., "phase-1", "complete")` returns `False`, triggering `self.wait("complete")` before `self.owner.accept()`.
- **Actual outcome:** In Case A, `confirm_wait()` succeeds despite dirty `live` files and spent coding-turn capture, `finish("wait", ...)` publishes `state="yielding"`, and `settle()` releases the slot, deletes `book["owners"][key]`, and returns exit `0` — stranding uncommitted changes with no owner. In Case B, the reservation is released and exit `0` is returned while `R1` is committed on the branch without recording its written paths in `book["accepted"]`, allowing a sibling sharing that path to run without refreshing onto `R1`.
- **Expected outcome:** `confirm_wait()` must fail closed (`Held`, exit `1`) whenever `live` is non-empty, whenever `self.usage_proof is not None` without an accepted receipt, or whenever `self.revision is not None` and `self.owner.accepted is None`.

#### F3 (High) — `refresh()` admits stale siblings on obsolete writer pins after a verified successor proof updates a shared path
- **Location:** `skills/milestone/process-roadmap/scripts/dispatch.py`, lines 558–581 (`refresh`, specifically line 564).
- **Root cause (static trace):** The check for a verified replacement record in `evidence.records` / `evidence.record_history` only runs inside `if actual != pin["entry"] and evidence is not None:`.
- **Repro input:**
  1. Milestone `A` (`phase-1`) writes `shared.py` (`blob H1`) at revision `R1` via `Worker.accept()`, recording `book["accepted"]["shared.py"] = {"revision": R1, "entry": ["100644", H1]}`.
  2. Milestone `A` (`phase-1`) is later replaced out-of-band by a verified successor proof at `R2` (descended from `R1`) updating `shared.py` to `blob H2`. `evidence.records[("A", "phase-1")]` is `R2` and `("A", "phase-1", R1)` is in `evidence.record_history`, while `book["accepted"]["shared.py"]` still points to `R1`/`H1`.
  3. Milestone `B` (`phase-1`), which also declares `shared.py` in `writes["phase-1"]`, is still on a **stale** branch descended from `R1` (not `R2`) with `shared.py` at `H1`. `B` is admitted before any refreshed sibling advances the pin.
- **Actual outcome:** `ancestor(R1, tip_B)` is `True` and `actual == pin["entry"]` (`["100644", H1]`), so the `if actual != pin["entry"]` successor loop is skipped completely. Stale sibling `B` is admitted on obsolete `H1`; when `B` commits and accepts, `Worker.accept()` overwrites `book["accepted"]["shared.py"]` with `B`'s commit, silently losing `R2`.
- **Expected outcome:** `refresh()` must unconditionally check whether `pin["revision"]` has a verified successor in `evidence.records`/`evidence.record_history` for that unit/path before comparing against `tip`, requiring `B` to include `R2`/`H2` (failing with `Wait("refresh shared.py")` if stale) regardless of milestone admission order.

#### F4 (Medium) — `resume()` exits `0` (`wait run authority`) instead of `1` (`held saved run authority`) when `HEAD`/manifest disagrees with the saved grant
- **Location:** `skills/milestone/process-roadmap/scripts/dispatch.py`, lines 1333–1347 (`execute`) and lines 244, 256–257 (`Context.load` / `Context.run_authority`).
- **Root cause (static trace):** In `execute()`, line 1333 first verifies `fingerprint(grant) == fingerprint(supervisor.run_grant())`. Line 1337 then constructs `Context(...)`, whose `load()` calls `self.run_authority()`, which checks `fingerprint(host.run_grant()) == fingerprint(self.grant)` and raises `Wait("run authority")` (default `error=Wait`). Consequently, whenever `ctx.grant != grant`, `Context(...)` raises `Wait` and `execute()` returns exit `0` at lines 1346–1347 — making the `if recovering: need(fingerprint(ctx.grant) == fingerprint(grant), "saved run authority", Held)` guard at lines 1339–1340 effectively dead code (reachable only under a race where `run_grant()` changes between lines 1333 and 1337).
- **Repro input:** An interrupted run with unreleased entries in `operations` and saved `grant` (`manifest_sha256 = H1`, matching `supervisor.run_grant()`), resumed after `HEAD`'s roadmap manifest changes to `H2` (or with `grant["selected"]` not in manifest order).
- **Actual outcome:** `resume()` returns `(0, "wait run authority\n")`, reporting ordinary wait/exit `0` despite active/unsettled `operations` needing reconciliation.
- **Expected outcome:** During `recovering=True`, a grant mismatch between `ctx.grant` and `grant` must raise `Held("saved run authority")` and exit `1`.

#### F5 (Medium, inferred plugin layout) — `_native_snapshot()` does not fall back to `skills/process-roadmap-phase/scripts/milestone_state.py`
- **Location:** `skills/milestone/process-roadmap/scripts/roadmap.py`, lines 296–302 (`_native_snapshot`), compared with `skills/milestone/process-roadmap/scripts/dispatch.py`, lines 75–77 (`companions`), `skills/milestone/process-roadmap/scripts/roadmap.py`, lines 822–826 (`delivery`), and `skills/milestone/process-roadmap/references/dispatch.md`, line 25.
- **Root cause (inference from packet evidence):** `dispatch.md` line 25 (`source = "plugins/dvtm/skills/process-roadmap-phase/scripts"`) and `dispatch.py:companions()` (lines 75–77: fallback from `process-phase/scripts` to `process-roadmap-phase/scripts` when `milestone_state.py` is absent) indicate that `plugins/dvtm` places `milestone_state.py` under `skills/process-roadmap-phase/scripts/`. However, `_native_snapshot()` hardcodes `scripts = plugin / "skills/process-phase/scripts"` with no fallback.
- **Repro input:** Preview or dispatch under installed `plugins/dvtm` on a roadmap whose milestone has a native phase (`{folder}/notes/{unit}-approval.json` present in Git history).
- **Actual outcome (inferred):** If `plugins/dvtm` does not also bundle `skills/process-phase/scripts/milestone_state.py`, `_native_snapshot()` fails `require(reader.is_file(), "missing-native-reader")`, `installed_fact()` returns `None`, and the milestone permanently blocks on `verify` under `dvtm` while succeeding under `dvtp`.
- **Expected outcome:** `_native_snapshot()` should apply the same `process-phase/scripts` -> `process-roadmap-phase/scripts` resolution as `dispatch.py:companions()`.

#### F6 (Low) — A fenced `dvt-close` example alongside a real `dvt-close` line aborts the entire roadmap instead of isolating that producer
- **Location:** `skills/milestone/process-roadmap/scripts/dispatch.py`, lines 168–199 (`fenced_order` and `RunEvidence.set_plan`), interacting with `skills/milestone/process-roadmap/scripts/roadmap.py`, lines 268–279 (`plan_order`).
- **Root cause (static trace):** When a plan contains both a fenced `dvt-close ...` example and an unfenced `dvt-close ...` line, `fenced_order()` sets `ambiguous = True` and `explicit = True`, returning `ambiguous and not explicit == False`. `RunEvidence.set_plan()` then calls `super().set_plan()` -> `road.plan_order()`, which collects all lines starting with `b"dvt-close "` without tracking fences, sees `len(close) == 2`, and raises `Invalid("plan-order")`.
- **Repro input:** Any roadmap containing an unrelated milestone `A` plus milestone `B` whose `notes/b-plan.md` has a fenced code block showing an example `dvt-close {"phases": ["phase-1"]}` and a real unfenced `dvt-close {"phases": ["phase-1", "phase-2"]}`.
- **Actual outcome:** `ctx.observe()` raises `Invalid("plan-order")`, aborting the entire run (exit `2`) and blocking unrelated milestone `A`, contrary to `RunEvidence`'s isolation guarantee (*"An ambiguous order blocks this producer and its dependents only"*).
- **Expected outcome:** Either `fenced_order()` should always treat a fenced `dvt-close ` line as ambiguous regardless of `explicit`, or `plan_order()` should ignore fenced lines.

#### F7 (Low) — Final `coordinate()` report omits verified inputs for live-attached resumed milestones and inputs verified during in-worker `exchange()`
- **Location:** `skills/milestone/process-roadmap/scripts/dispatch.py`, lines 1215–1217 and 1294 (`coordinate`).
- **Root cause (static trace):** `proofs[slug]` is only populated when `slug` enters the `for slug in pending:` loop.
- **Repro input:** (a) `resume()` attaches a live worker for `M` (which stays in `busy` until `settle()` adds it to `stopped`), or (b) `rule-backends` enters `phase-1` with only `duckdb-ok` verified, then while active exchanges in-process through `phase-3` (verifying `pyrel-decision` and `souffle-decision`) and `close` before settling as `completed`.
- **Actual outcome:** The final report prints `verified=-` for (a) and only `verified=duckdb-ok` for (b), omitting proofs actually verified and consumed.
- **Expected outcome:** Refresh `proofs[slug]` from a final observation (or on `settle()`/`recover_owner()`) before rendering the report.

---

### What Was Verified (Static Inspection Only)

- **Manifest validation & DAG checks (`roadmap.py:decode`, `graph`):** Verified rejection of duplicate slugs/refs, overlapping ref prefixes, overlapping topic/base refs, unknown selections/outputs/units, case/Unicode path-spelling aliases, cycles (including deferred new topics with output bases), and self-edges.
- **Git snapshot & path safety (`roadmap.py:Snapshot`, `dispatch.py:Database`, `worker.py:parent_fd`):** Verified `O_NOFOLLOW`/`O_DIRECTORY`/`O_EXCL` fd-relative file handling, symlink/gitlink/hardlink rejection, `.git` nested checkout rejection, and `Database.git` binary `ls-tree` parsing (with `Context.load()` initializing `self.db.batch` before `copy(self.db)` in `observe()`).
- **Locking & native wave coordination (`dispatch.py:available`, `native_tracks`, `milestone_execution.py:roadmap_book`, `Execution`):** Verified mutual exclusion between roadmap reservations and native waves on milestone/branch/checkout/paths/worker capacity, fail-closed validation of `dvt-roadmap-reservations.json`, and `0o600` atomic temp-file publication (`NamedTemporaryFile` + `fsync` + `os.replace`).
- **Successor proof chaining & `source_owners` (`roadmap.py:accept`, `record_version`, `successor`, `dispatch.py:source_owners`):** Verified multi-version record history/proof history replay for replacement proofs, and verified that `source_owners` prevents consuming an unaccepted commit while allowing early consumption once a producer's receipt is accepted or exchanged.

### Limitations & What Could Not Be Checked

- **Execution:** No Python interpreter, Git fixture, or pytest suite was run; all findings are static analysis/inference.
- **Partitioned/omitted files:** The other two review packets, tests (`tests/test_process_roadmap.py`), generated plugin directories (`plugins/dvtm/`, `plugins/dvtp/`), `SKILL.md`/`preview.md`, `usage_controller.py`, `milestone_state.py`, `phase_tool.py`, and `workflow-routing/scripts/setup.py` were not supplied. In particular, F5 relies on inference about `plugins/dvtm`'s layout from `dispatch.md:25` and `dispatch.py:75–77`, and interactions with `milestone_state.py`'s `db.tree()` (in `milestone_execution.py:821`) and `usage_controller.advance()` callback ordering could not be directly verified against their source.
- **Truncation check:** The supplied packet is **not truncated**; all three JSON entries and all diff hunks in `core.patch` are complete.
- **Final supplied line (from `core.patch`):**
  > `                 "POOL_LIMIT", "a reserved wave already owns this path" + detail)`

VERDICT: CHANGES_REQUESTED
