### Scope, Packet Integrity, and Execution Status

- **Basis**: Static inspection and **inference only** from the supplied packet (`.planning/reviews/pr-190-r10-inputs/pr.json`, `.planning/reviews/pr-190-r10-inputs/issue.md`, `.planning/reviews/pr-190-r10-inputs/journey.patch`). No code or tests were executed.
- **Truncation**: **Not truncated.** All three patch hunks match their declared line counts (`derivation-backends.json`: 80 lines; `preview.md`: 153 lines; `test_process_roadmap.py`: 2,474 lines).
- **Final supplied line** (`journey.patch`, `tests/test_process_roadmap.py` line 2474):
  `+        ctx.db.close()`

---

### Findings

#### F1 — Four negative proof-replacement tests short-circuit on mismatched `check.json` / `ruling.json` pins instead of testing their claimed invariants
- **Path & Lines**: `tests/test_process_roadmap.py`, `refresh_successor` (~lines 1063–1097, specifically ~1081–1090) and `test_refresh_rejects_unsupported_successor` (~lines 1156–1228, specifically `alter()` ~1188–1211).
- **Repro Input**: Inspect `fault` in `{"wrong-parent", "off-topic-parent", "gap", "stale-check"}`:
  1. `refresh_successor()` writes `check.json` with `prior=old` (the valid prior `close` record `a`) and `ruling.json` citing that fresh `check` pin *before* calling `alter(body, fact)`.
  2. `wrong-parent` mutates `body["supersedes"]["record"]` to `first_predecessor` (`phase-2` record) while `check.json` still binds `prior=a` (`close`).
  3. `off-topic-parent` mutates `body["supersedes"]["record"]["revision"]` to `sibling` while `check.json` still binds `prior.revision=a["revision"]` (and `Story.sibling()` copies `by_tip` from `tip^`, so `sibling` lacks a verified `close` decision anyway).
  4. `gap` mutates `body["supersedes"]["record"]["path"]` to `999-close.md` while `check.json` still binds `004-close.md`.
  5. `stale-check` replaces `body["supersedes"]["check"]` with `prior`'s older check pin while leaving `body["supersedes"]["ruling"]` pointing to the new check pin (`ruling["check"] != supersedes["check"]`).
- **Actual Outcome (inferred)**: All four cases fail trivial pin-equality checks (`check["prior"] == supersedes["record"]` or `ruling["check"] == supersedes["check"]`) before exercising unit-mismatch rejection, on-topic ancestry validation, chain-gap detection, or stale-check content verification. A legal-shaped forged successor whose `check.json` and `ruling.json` *consistently* bind a `phase-2` record, a verified off-topic sibling, or a freshly ruled stale check is never tested.
- **Expected Outcome**: Build `check.json` and `ruling.json` consistently for each fault (e.g., `check.json` binds `prior=first_predecessor` for `wrong-parent`, binds a verified off-topic `sibling` for `off-topic-parent`, and `ruling.json` approves the reused old `check` pin for `stale-check`) so each case actually exercises the intended invariant.

#### F2 — `test_pr190_exchange_sources` asserts single-delivery deduplication when `host.steer()` returns `None` (missed delivery), contradicting the documented `steer` contract
- **Path & Lines**: `tests/test_process_roadmap.py`, `RefreshHost` contract comment (~lines 1255–1259) vs `test_pr190_exchange_sources` (lines 2266–2282, specifically line 2275 and lines 2279–2282).
- **Repro Input**:
  - `RefreshHost` documents `host.steer(attempt, text) -> bool`: *"True only acknowledges delivery. False or OSError means missed delivery."*
  - `test_pr190_exchange_sources` line 2275 supplies `steer=lambda *args: messages.append(args)`, which returns `None` (falsy / unacknowledged). Lines 2279–2282 call `api.steer_changed(ctx, active, sent)` twice and assert `len(messages) == 1`.
- **Actual Outcome (inferred)**: If `steer_changed` properly treats non-`True` returns as unacknowledged and retries, `test_pr190_exchange_sources` fails with `len(messages) == 2`. Conversely, if the test passes (as reported in `pr.json`), `steer_changed` records the notification in `sent` even when `steer()` did not acknowledge delivery (`False`/`None`), suppressing retries on missed deliveries, and this test locks in that defect.
- **Expected Outcome**: Return `True` from the stub when testing deduplication of acknowledged steering messages, and add an explicit test case for `steer() -> False` / `OSError` verifying retry behavior against the documented contract.

#### F3 — `tests/test_process_roadmap.py` never reads or validates the shipped example `skills/milestone/process-roadmap/examples/derivation-backends.json`
- **Path & Lines**: `tests/test_process_roadmap.py`, lines 36–38 (`NOTES`, `RAW`), ~line 269 (`test_early_duckdb_preview`), ~line 622 (`test_invalid_graph`), ~line 859 (`test_no_effects`); `skills/milestone/process-roadmap/examples/derivation-backends.json`, lines 1–80.
- **Repro Input**: Modify `skills/milestone/process-roadmap/examples/derivation-backends.json` (e.g., introduce a typo or schema mismatch) or remove historical milestone notes under `.planning/milestones/parallel-milestones/notes/`.
- **Actual Outcome (inferred)**: Because `RAW` is loaded from `.planning/milestones/parallel-milestones/notes/phase-1-corpus/derivation-backends.json` (and golden outputs from `phase-1-answers/`), all tests in `test_process_roadmap.py`—including `test_early_duckdb_preview` and `test_resume_journey`—completely ignore the shipped example in `skills/milestone/process-roadmap/examples/derivation-backends.json` while depending on historical planning notes.
- **Expected Outcome**: Load `RAW` directly from `skills/milestone/process-roadmap/examples/derivation-backends.json` (and assert installed plugin copies match in `test_resume_journey`), and move golden test expectations into `tests/` instead of `.planning/milestones/.../notes/`.

#### F4 — `references/preview.md` has two manifest-contract inaccuracies (bare-string `base` prose and a minimal manifest incompatible with its own proof-replacement rule)
- **Path & Lines**: `skills/milestone/process-roadmap/references/preview.md`, lines 13–24, lines 28–29, and lines 98–99.
- **Repro Input**:
  1. Author a manifest following lines 28–29 literally: `"base": "refs/heads/main"` (lines 28–29 read *"A starting base is a full local branch ref or an object such as `{"output":"catalog-data"}`"*, contradicting line 18's `"base": {"ref": "refs/heads/main"}` and line 10's strict-fields rule).
  2. Start from the complete example manifest on lines 13–24 (`"writes": {"phase-1": ["catalog/"], "close": ["exports/catalog.json"]}`) and attempt to replace an ordinary proof per lines 98–99 (*"Write the refreshed input manifest, check and ruling at new paths under the milestone’s `evidence/<unit>/` within its declared writes"*).
- **Actual Outcome (inferred)**: (1) `"base": "refs/heads/main"` is rejected as invalid JSON schema; (2) `.planning/milestones/catalog/evidence/<unit>/` falls outside the example's declared `writes`, so proof replacement (and worker `inputs.json` writes) cannot succeed with the documented example manifest.
- **Expected Outcome**: Change lines 28–29 to specify `{"ref": "<full local branch ref>"}` or `{"output": "<id>"}`, and include `".planning/milestones/catalog/"` in the example's `phase-1` and `close` `writes` on line 19 (matching `examples/derivation-backends.json`), or explicitly note that the minimal example is preview-only.

#### F5 — `test_resume_empty_book_never_authorizes_dispatch` fails to enforce a nonzero exit code or non-`wait` status for grant mismatches (`changed-limit`, `changed-selection`)
- **Path & Lines**: `tests/test_process_roadmap.py`, lines 2150–2176 (specifically lines 2170–2175).
- **Repro Input**: With `h.book` deleted and `h.run` modified (`workers=2` or `selected=[pyrel, souffle]`), `resume()` returns `(0, "... wait ...")` without calling `reserve()`.
- **Actual Outcome (inferred)**: Line 2171 accepts `"wait"` in the report, and lines 2172–2175 only assert `code` for `private-operation-only` (`1`) and `no-saved-grant` (`2`). A regression returning exit code `0` (`wait`) instead of failing closed (`1` or `2`) on a mismatched run grant would pass.
- **Expected Outcome**: Assert `code in (1, 2)` (matching the grant-mismatch contract in `test_resume_ambiguous_reservation_keeps_charge`) and `"error"` or `"held"` (not `"wait"`) for `changed-limit` and `changed-selection`.

---

### Evaluation of PR Claims, Examples, and Meaningful Coverage

- **PR claims vs. supplied patch (`pr.json` & `issue.md`)**:
  - **Supported by the supplied tests (by static inspection)**:
    - The six-milestone journey in `test_resume_journey` genuinely exercises parallel dispatch up to worker limit 3 (`duckdb`, `pyrel`, `souffle` simultaneously active), a failed PyRel gate keeping its slot/usage/charges, early entry of `rule-backends` phases 1–2 after DuckDB closes while Soufflé is still active, read-only `status` output, owner cleanup and `resume`, phase 3 waiting for both PyRel and Soufflé close receipts, and idempotent re-resume.
    - Read-only preview guarantees are strongly tested (`sys.addaudithook`, `core.fsmonitor` trap, `feature_snapshot` in `test_no_effects` and `test_installed_native_completion`).
    - Non-final producer progress, contract refreshes across both `base` and `artifact` modes, transitive invalidation when intermediate output bytes are unchanged (`test_refresh_base_copy_and_equal_output_descendant`), plan amendment requiring both ruling and grant while preserving spend (`test_refresh_amended_plan_requires_ruling_and_grant_keeps_charges`), native-approval history refusal of ordinary follow-ups, and crash/interrupt recovery races (`test_resume_*`, `test_pr190_*`) have substantial, concrete coverage.
  - **Weakened / unsupported by this patch**:
    - `test_process_roadmap.py` does not test the shipped `examples/derivation-backends.json` (F3), four proof-replacement rejection cases short-circuit (F1), and `test_pr190_exchange_sources` conflicts with the `steer` acknowledgment contract (F2).
- **Legal inputs beyond the examples not covered in this packet**:
  - **Proof replacement**: lower/equal record number with a valid `supersedes` block (`preview.md` line 89); `check.json`/`ruling.json`/refreshed `inputs.json` placed outside `evidence/<unit>/` or outside unit `writes` (`preview.md` lines 98–99); `ruling.json` with `"decision": "rejected"` or extra keys; `changed-plan` where the verifier attests the amended `plan_sha256` on the successor.
  - **Manifest & Git edge cases**: parent/child path overlap between an output path and an artifact `dest` (`preview.md` lines 44–45); Unicode NFC vs NFD path-alias collisions (`preview.md` line 33, only ASCII case-folding is tested); metadata paths (`.git/`, `.devtools/`) in `writes`/`dest` (`preview.md` line 32); legal Git repositories with multiple root commits (`--allow-unrelated-histories` / orphan branch vs `preview.md` line 74's unique-root-commit requirement).
  - **Multi-artifact partial write on error**: in `test_pr190_fresh_preinstalled_artifact(dirty=True)` (lines 2445–2474), `rule-backends` `phase-3` has two artifact inputs (`pyrel.json`, `souffle.json`); when the second (`souffle.json`) is dirty, line 2467 checks that `inputs.json` is absent but does not verify the first (`pyrel.json`) was not written before failing.

---

### What Was Verified vs. What Could Not Be Checked

- **Verified (via static inspection of the packet)**:
  - Schema, paths, writes, outputs, and inputs of `skills/milestone/process-roadmap/examples/derivation-backends.json` against `references/preview.md` and `issue.md`.
  - Internal consistency of `skills/milestone/process-roadmap/references/preview.md`.
  - Test logic, fixture construction, assertions, and negative-case realism across all 2,474 lines of `tests/test_process_roadmap.py`.
  - Alignment of `pr.json` claims and `issue.md` acceptance criteria with the supplied fixture, reference doc, and test suite.
- **Could Not Check (limitations)**:
  - No execution of pytest or any scripts (all outcomes are inferred, not observed).
  - Production implementation files (`roadmap.py`, `dispatch.py`, `worker.py`, `SKILL.md`, `references/dispatch.md`) and imported test modules (`tests/test_process_roadmap_dispatch.py`, `test_tools.py`, `test_release_plugins.py`, `devtools/plugin_parity.py`) are outside this packet.
  - External files referenced by `tests/test_process_roadmap.py` (`.planning/milestones/parallel-milestones/notes/phase-1-corpus/derivation-backends.json` and `phase-1-answers/*`), so byte equality between `phase-1-corpus/derivation-backends.json` and `examples/derivation-backends.json` and the exact golden answer text could not be checked.
  - Claims in `pr.json` about beast-3 test runs, GitHub Phase checks, build/parity/component checks, and identical read-only status output across both installed examples (if verified in another packet).

VERDICT: CHANGES_REQUESTED
