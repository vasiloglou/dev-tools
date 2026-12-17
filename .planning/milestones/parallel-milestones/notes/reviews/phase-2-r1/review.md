### Findings

**F1 — `skills/milestone/process-roadmap/scripts/worker.py:242-254`**
- **Reproducer:** Run a phase with `limits={"review": 1, "repair": 1, "controller": 3, "capture": 3, "commit": 1}` where `diff` requests repair, `repair` and `affected-gates` complete, and `diff` runs again (or requests a second `repair` turn).
- **Expected vs actual:** Each review or repair turn must debit a distinct key against the host limit and wait once exhausted. Because `Supervisor.debit` hashes only `[self.t["attempt"], self.t["unit"], stage, action]` (`:247`) and skips `host.debit` whenever `key in self.charged` (`:248-249`), every second and subsequent `review("diff", unit)` or `repair`/`recovery` turn in the same unit bypasses `self.host.debit` entirely.
- **Impact:** Workers can execute unlimited re-reviews and repeated repair/capture/controller turns within a unit, violating host effect budgets and accounting invariants.

**F2 — `skills/milestone/process-roadmap/scripts/dispatch.py:437-445` (with `343-364`)**
- **Reproducer:** Producer milestone `P` declares output `O1` on `phase-1` (followed by `phase-2`, `close`). `P` completes `phase-1` at `rev1` and advances to `phase-2`; consumer `C` launches concurrently using `O1`. While `C` runs, `P` commits `phase-2` at `rev2` (a fast-forward child of `rev1`).
- **Expected vs actual:** `C` should continue because `rev1` and its verified proof remain immutable ancestors of `rev2`. Instead, `relevant_refs` (`:353`) pins `P`'s branch ref to `rev1`, and `check_refs` (`:444`) enforces exact equality `actual == pins` for all non-self refs, raising `Held("changed proof or topic")` on `C`'s next `current()` or `accept()` call.
- **Impact:** Overlapping a producer and consumer on any non-final phase output aborts the consumer into exit `1` (`held`), retaining its reservation and leaking its account slot.

**F3 — `skills/milestone/process-roadmap/scripts/dispatch.py:170-185`**
- **Reproducer:** A valid plan with an inline triple-backtick code span at line start: `b"# Plan\n\n```code``` note\n\n### Phase 1 - Build\n"`.
- **Expected vs actual:** CommonMark forbids backticks in a backtick code fence's info string, so this plan has no fenced block and `fenced_order` should return `False`. Because `:174-178` matches `rb"^ {0,3}(" + b"\x60" + rb"{3,}|~{3,})(.*)$"` without rejecting `` ` `` in `tail`, it opens a fence that never closes, marks `### Phase 1` ambiguous, and returns `True`.
- **Impact:** `RunEvidence.set_plan` (`:192-197`) clears `self.plans[slug]`, blocking dispatch of valid plans with `wait plan order`.

**F4 — `skills/milestone/process-roadmap/scripts/dispatch.py:962-976`**
- **Reproducer:** A milestone waits on legal output `"refresh-cache"` (`state = "phase-1 wait need refresh-cache"`) or contested path `"src/refresh.py"` (`state = "phase-1 wait path src/refresh.py"`).
- **Expected vs actual:** `coordinate` should emit `next=verify-inputs` and `next=wait-release`, respectively. Because `:968-973` substring-matches its own rendered `waits[slug]` string and checks `"refresh"` before `"need "` and `"path "`, both emit `next=refresh-checkout` (similarly, path `"src/need a.py"` emits `next=verify-inputs`).
- **Impact:** Public status reports misclassify next actions for legal output identifiers and file paths.

### What I Verified
- Audited all packet hunks across `dispatch.py`, `worker.py`, `roadmap.py`, `milestone_execution.py`, `plugin_parity.py`, docs, and tests, including reservation locking, generation checks, stop-before-release settlement, `write_inputs` preflight/`O_NOFOLLOW`/alias checks, and bidirectional wave/roadmap checks.
- Standing-check matchers traced: `dispatch.py:174` `fenced_order` (`b"```code``` note\n### Phase 1"` → F3); `dispatch.py:968-972` `coordinate` action classifier (`"need refresh-cache"`, `"path src/refresh.py"` → F4); `milestone_execution.py:39` `overlaps` (`"src/Café.py"` vs `"src/Cafe\u0301.py"`, `"src/"` vs `"src/a.py"` → pass); `milestone_execution.py:83` `literal` (`"a//b"`, `"a/.Git/b"`, `"a/b//"` → rejected); `worker.py:344` record `re.fullmatch` (`".../002-phase-1.md\n"` → rejected); `roadmap.py:825` worker-limit `re.fullmatch` (`"0"`, `"-1"`, `"10"` → pass); `dispatch.py:326` `ref[11:]` (style if `road.decode` enforces `refs/heads/`).

### What I Could Not Check
- Running pytest, parity probes, or live code execution (packet-only review).
- Unchanged helpers outside the packet (`roadmap.py` `Evidence`/`plan_order`/`decode`/`path_name`, `usage_controller.py`, `milestone_state.py` `Refusal`/`safe`, `milestone_execution.py` `capacity`/`sha`).
- Delivery check (last six words of supplied answers): `"a removed refusal probe breaks parity."`

VERDICT: CHANGES_REQUESTED
