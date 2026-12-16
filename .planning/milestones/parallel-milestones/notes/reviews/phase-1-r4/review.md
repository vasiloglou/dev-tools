Coverage (`early.txt` last 3 fields): `verified=contract,duckdb` `waits=2:after-1,3:after-2,3:need-pyrel,3:need-souffle` `next=check-authority`.

### Findings

**F1 — Moving-ref retry reuses stale `live="current"` state (`skills/milestone/process-roadmap/scripts/roadmap.py:744-755`)**
- **Scenario**: `duckdb-derivations` starts at `old^` (unclosed), `rule-backends` phase-1 is approved, and host supplies `live={"status":"current","free":1,"active":[],"paths":[]}` for that generation. During pass 1, `duckdb-derivations` advances to `old` (closing) while a worker concurrently claims the slot or `rule-backends`.
- **Expected vs actual**: On tip movement, preview must wait for a fresh observation without publishing stale eligibility (spec §6 step 5). Instead, `for _ in range(2)` retries `observe()` with the unchanged `observer` (`live["status"] == "current"`), sees stable tips on pass 2, and reports `live=current free=1` with `rule-backends` `eligible` (`next=check-authority`). `tests/test_process_roadmap.py:382-390` only moves a ref backward once, missing both this defect and lines 757–762.
- **Consequence**: Moving refs plus a stale host snapshot can silently enable a phase whose capacity or worker exclusivity is already consumed.

**F2 — Non-numeric `dvt-close` order breaks `new` topics and output bases (`skills/milestone/process-roadmap/scripts/roadmap.py:577-579`, `:144-145`, `:404-407`)**
- **Scenario**: (a) A confirmed `new` topic (`slug in observer["new"]`) has a base plan declaring `dvt-close {"phases":["phase-2","phase-1"]}`; or (b) any milestone with that `dvt-close` order declares `base: {"output":"duckdb"}` with its `base` input on its first phase `phase-2`.
- **Expected vs actual**: Effective `dvt-close` order should govern the graph and first phase. Instead: (a) `__init__` sets numeric fallback order before `graph()`, so `evaluate()` hits `require(self.orders[slug] == order, "plan-order")` and exits 2; (b) `decode()` hardcodes `elif unit == "phase-1"` for `base_inputs`, rejecting valid manifests with `error invalid-base`. (`check_paths` also never checks `self.base(slug)` for `new` topics.)
- **Consequence**: Valid reordered roadmaps fail with exit 2 instead of previewing, and `new`-topic graphs ignore committed `dvt-close` order.

**F3 — Unvalidated `live["paths"]` bypasses write-conflict blocking (`skills/milestone/process-roadmap/scripts/roadmap.py:612-617`, `:74-76`, `:653-656`)**
- **Scenario**: Host supplies `live={"status":"current","free":1,"active":[],"paths":["./.gnd-planning/milestones/rule-backends/notes/busy.md"]}` (or `"."`, `"/"`, or `"a//b"`).
- **Expected vs actual**: Non-canonical or malformed live paths should either match or degrade `live` to `unavailable` (as `live_state` does for duplicate `active` slugs). Instead, `live_state()` checks only `isinstance(p, str)`, `overlap()` compares raw `"/"`-split segments (`"." != ".gnd-planning"`), returns `False`, and marks `rule-backends` `eligible`.
- **Consequence**: Conflicting writes reported in non-canonical form silently allow overlapping work.

**F4 — Fixed `name[4:]` slice breaks 4+-digit native records (`skills/milestone/process-roadmap/scripts/roadmap.py:344`)**
- **Scenario**: Completed native milestone with record `1000-phase-1.md` (valid under `accept()`'s `[0-9]{3,}-` check at line 510).
- **Expected vs actual**: `_native_snapshot()` should detect completion and call `milestone.completion()`. Instead, `name[4:] == unit + ".md"` yields `"-phase-1.md" != "phase-1.md"`, skips `completion()`, runs `milestone.state(tip)`, and omits `record`.
- **Consequence**: Valid native completions with ≥1000 record numbers cannot earn `done` credit or release outputs (and may re-appear as `eligible`).

### Claims & Verification
- **Confirmed by static inspection**: Strict JSON/field/duplicate/cycle/selection refusal in `decode`/`graph`; SHA-256, ancestry, predicate, and input-history chain checks in `accept`; read-only audit guards in `_native_snapshot` and tests; paired plugin/sync wiring, inventory counts (`201` paths / `57` probes), and `SKILL.md` guards.
- **Defects against claims**: F2 (Claim 1), F4 (Claim 2), F1 & F3 (Claim 3).
- **Standing-check matchers tested**: `ident` (`:44`, `"a--b"`), `writes` unit (`:105`, `"phase-01"`), `OID` (`:177`), `path_name`/`branch` (`:52-67`, `"a/../b"`, `"my plans"`) — sound; `name[4:]` (`:344`, `"1000-phase-1.md"`) → **F4**; `overlap` on `live["paths"]` (`:75`, `"./..."`) → **F3**; `plan_order` (`:271-273`) and `accept` (`:524`) raw line scans match `### Phase 9`/`dvt-close`/`dvt-roadmap-record ` inside Markdown fenced code blocks (would reject valid prose examples with `plan-order`/`record`).
- **Unverified**: Runtime test/CI execution and out-of-packet companions (`workflow-routing/scripts/setup.py`, `process-phase/scripts/milestone_state.py`, remaining generated files).

VERDICT: CHANGES_REQUESTED
