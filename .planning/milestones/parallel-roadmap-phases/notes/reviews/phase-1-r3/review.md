All 62 digests in the brief match. Nothing was executed: every result below is a trace by reading and needs reproduction on beast-3 before it is believed.

The three r2 repairs trace as fixed, and I found no false grant, effect or routing change. The repair commit `24e4cd3c` introduces two narrow wrong refusals on input the shared reader accepts. Neither can grant a slot.

Line numbers are in `skills/milestone/process-roadmap/scripts/roadmap.py`; both plugin copies share digest `13d6ce8f…`. Reproductions use the helpers in `tests/test_process_roadmap.py` (`numbered`, `phase_save`, `phase_call`, `phase_rows`).

## 1. Findings

F1.
**A heading with no space after "Phase" was ignored at `db601162` and is now refused, then holds the proof (line 1046; introduced by the F1 repair).**
- **What is wrong:** the repair dropped the `not content[5:6].isalnum()` guard. `## Phase16.5: scratch` now reaches `require(heading …)`, though `PHASE_HEADING` does not match it and the shared reader ignores it.
- **Reproduce:**
  1. `s = numbered(); body = s.roadmap.read_text(); t = s.head`
  2. `s.roadmap.write_text(body + "\n## Phase16.5: scratch\n"); phase_save(s, "scratch")`
  3. `phase_call(s, host=s.host)`
  4. `s.roadmap.write_text(body); phase_save(s, "remove scratch")`
  5. `phase_rows(phase_call(s, host=s.host))["17.1"]`
- **Expected (as at `db601162`):** step 3 exits 0 with 17.1 `slot=1`; step 5 gives `verified=16.5@t slot=1`.
- **Predicted at `64e25a08`:** step 3 exits 2 `error invalid-roadmap`; step 5 gives `verified=- holds=proof slot=-`, which no verifier can clear.
- **Other inputs:** `## Phase2 rollout` is refused at HEAD only, with no proof hold unless the number is the proved phase's.
- **Class hint:** hardening. It matches the ledger's "malformed numbered declarations and aliases stay refusals" and the committed `##  Phase 17.1: Alias` control. Either pin it with a test as intended or restore the guard.

F2.
**The new `key.isprintable()` check refuses an unrelated STATE key (line 1021; introduced by the F1 repair).**
- **What is wrong:** a top-level key containing a non-printing character such as NBSP, ZWJ or an inner tab is now refused. `parse_frontmatter` accepts it, and so did `db601162`.
- **Reproduce:** `s = numbered(); s.state.write_text(s.state.read_text().replace("base_branch:", "team\u00a0lead: x\nbase_branch:")); phase_save(s, "nbsp"); phase_call(s, host=s.host)`
- **Expected:** exit 0 with 17.1 `slot=1`.
- **Predicted:** exit 2 `error invalid-roadmap`.
- **Class hint:** hardening, marginal. History mode skips the key, so there is no lasting hold.

Unchanged boundary, no finding:
- A prose heading carrying the proved phase's own number, such as `## Phase 16.5 retrospective`, still holds that proof forever once committed and removed. This predates the repair and falls under the ledger's alias ruling.
- Quoted keys with a space before the colon (`'notes' : x`) or a colon inside (`"a:b": x`) are still refused, as the unquoted `note : x` always was.

Style, no finding:
- Lines 1056–1060 hand-roll the scan that `reader.PHASE_ID` already states. I found no input where they differ.

## 2. What I checked and found true

- **r2 F1 fixed.**
  - `## Phase-out`, `## Phase Überblick`, `## Phase à venir`, `## Phase (optional) hardening` and a bare `## Phase` all skip at line 1053.
  - `'notes': draft` and `"note": x` are accepted.
  - A quoted `'completed_phases'` or `'phase_status'` is still refused.
  - No heading the reader sees is skipped: `\d` and `isdecimal()` cover the same characters.
- **r2 F2 fixed.**
  - With key 16.5, `## Phase 18.1 - Draft` and `## Phase 18a: Draft` are skipped in history.
  - Also skipped: `16.50`, `16.5.1`, `16..5` and a five-segment number.
  - `016.05`, fullwidth `１６.５`, `-16.5` and `.16.5` still hold, as do the `reopened`, `alias` and `duplicate-status` controls.
- **r2 F3 fixed.**
  - `phase_folder` (lines 1158–1164) now uses the candidate modes of `_exposure_plans` (`phase_tool.py:5951–5953`).
  - A symlink or submodule sibling gives two candidates, so `scope=? holds=scope slot=- next=declare-scope`.
  - A lone link also holds; a regular-file sibling is still ignored.
  - The new filter is a superset of the old, so it cannot grant where the old one refused.
- **C1 and C3.** Since `db601162` only these three hunks and one test changed under `skills/`, `plugins/`, `tests/`, `devtools/` and `docs/`. Selection, routing, delivery and rendering are untouched.
- **C2.** Every relaxation only skips lines the shared reader cannot see as a declaration. A declaration still needs a `PHASE_HEADING` match and agreement with `parse_roadmap`.
- **Copies and evidence.**
  - The source and both plugin copies of `roadmap.py`, `model.orm.json` and `preview.md` match by digest.
  - All five `phase_tool.py` copies share `97bd1293…` and define `STATE_KEYS`.
  - `model-results.json` binds consumer `13d6ce8f…`.
  - The plugin version is 0.2.104 against 0.2.103 on `main`.
- **Tests.** `test_selected_phase_review_residual` traces to its asserted rows in all three cases.

## 3. What I could not check, and why

- Every prediction above and every gate exit code: the brief allows no execution on this Mac and no SSH.
- Gates on the repaired bytes: the committed `verification.json` still records head `db601162` and reader-audit `30d967f6…`, as the brief says it will until this round completes.
- Whether `feature_snapshot` and the audit hook tolerate the symlink in the `symlink` case.
- The GND conformance and transition files, which are kept on beast-3 outside Git.

VERDICT: APPROVE
