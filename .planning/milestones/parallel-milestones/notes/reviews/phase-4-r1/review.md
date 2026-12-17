### Findings

1. **Live-worker reattachment races with active progress and drops the attached handle** (`skills/milestone/process-roadmap/scripts/dispatch.py`, lines 820–821, 995, 1034, 1043, 1053–1063, 1094–1099).
   `saved_owners()` snapshots `row` (line 995); `recover_owner()` reads `revision` (line 1034), attaches via `ctx.host.attach(...)` (line 1053), and only then locks `book` to require `row == saved` (line 1058) and `check_refs(...) == revision` (line 1060). Any commit or book update by the live worker between snapshot and lock raises `Held`, caught in `coordinate()` (line 1094): the attached `handle` is abandoned unmonitored and the milestone is marked `held` using stale `row["state"]`. Furthermore, if a live worker committed `unit` and already has uncommitted checkout files, line 1043 calls `Worker.receipt_writers()` (`need(not live, "uncommitted effects", Held)`, line 821), contradicting line 1063 (`need(live or not dirty, ...)`). `test_resume_lost_launch_ack_reattaches_live_child` (`tests/test_process_roadmap.py`, lines 1986–2009) misses this by pausing the child at `before-worker-entry` until after attachment.

2. **`resume` invokes `supervisor.saved_run(name)` before validating `name`, `harness`, or grant fields** (`skills/milestone/process-roadmap/scripts/roadmap.py`, lines 910–916; `skills/milestone/process-roadmap/scripts/dispatch.py`, lines 1215–1226).
   Unlike `preview()` (`roadmap.py`, lines 870–871), `roadmap.resume()` and `dispatch.execute()` call `supervisor.saved_run(name)` before `Context` checks `ident(name)` or `harness`. Input such as `name="../escape"` reaches the supervisor's private lookup unvalidated. A grant dict matching `run_grant()` but omitting `"selected"` or `"workers"` also raises `KeyError` at line 1223 before schema validation.

3. **Ambiguity test accepts exit `0`; journey and host fixtures omit live multi-unit recovery** (`tests/test_process_roadmap.py`, lines 1759–1772, 1859–1862, 1959).
   `test_resume_ambiguous_reservation_keeps_charge` asserts `code in (0, 1, 2)` (line 1959), letting an exit-`0` `"wait"` pass on all 18 ambiguity/authority faults (including `"no-exclusion"`, `"dirty"`, `"topic-tip"`, `"slot"`). `test_resume_journey` lets Soufflé finish before calling `resume` (lines 1859–1862), never exercising live reattachment in the 6-milestone journey or asserting identical final effects between `dvtp` and `dvtm` (`phase-4-answers/README.md`, item 3). `ResumeHost` only updates `operations[attempt]["ticket"]` in `reserve()`/`launch()` (lines 1762, 1768), not on intra-worker unit transitions.

### Verified
- Read-only `status` routes through `preview(..., operation="status")` without locking or supervisor calls (`roadmap.py`, lines 826, 870–900, 950–951).
- Standalone `resume` rejects `--select`/`--workers` (`roadmap.py`, lines 933–936) and exits `2` requesting a supervisor (`roadmap.py`, lines 912–913).
- `execute()` checks `exclusive is True`, saved-to-fresh `run_grant` equality, and inventory/slot matching (`dispatch.py`, lines 993–1018, 1215–1231).
- Docs (`README.md`, `docs/milestone.html`, `SKILL.md`, `references/dispatch.md`) match the CLI and callbacks.
- Standing check (static trace): `dispatch.py:818` `.decode().split()` on `git rev-list --parents -1` (checked root, linear, merge outputs); `roadmap.py:931` `re.fullmatch(r"[a-z0-9-]+", operation)` (checked `"status"`, `"bad op"`, `"../x"`, `"résumé"`). Style: `tests/test_process_roadmap.py:1957,1973` slice `ref[11:]` assumes `"refs/heads/"` (breaks on `"refs/tags/v1"`).

### Could Not Check
- Running pytest, `build_plugins.py --check`, or verifying hashes in `ci_local.sh`/`plugin_parity.py`/`release_plugins.py`/`cells.json` (packet-only review).
- Unshown `dispatch.py` sections (lines 1–812, 848–992, 1105–1200, 1235+): whether `row["state"]` leaves `"reserved"` before `host.launch()` (if not, `dispatch.py:1051` blocks reattaching a live child after a hard crash during launch), `owner_key(t)` uniqueness against `dispatch.py:996`, and `execute()`'s outer exception handler.

Receipt: `"resume must request a qualified supervisor."`

VERDICT: CHANGES_REQUESTED
