### Method
Static review only (no code or test execution). All outcomes below are static inference from the supplied packet (`.planning/reviews/pr-190-r17-inputs/pr.json`, `issue.md`, and `journey.patch`).

### Findings

**F1 — `status` reports a gate-failed, held milestone (`pyrel-derivations`) as `eligible`, and `test_resume_journey` does not check its row**
- **Path / line:** `skills/milestone/process-roadmap/references/preview.md:125-135`, `skills/milestone/process-roadmap/references/preview.md:146-148`; `tests/test_process_roadmap.py:~1894-1903` (`test_resume_journey`).
- **Reachable input:** In `test_resume_journey`, `pyrel-derivations` fails its `phase-1` gate (`h.answers[failed] == "held"`), leaves uncommitted work (`phase-1-work.txt`, `evidence/phase-1/inputs.json`) in its checkout, and retains an active slot in `h.account.active` (`len == 2`: `failed` and `souffle`). `status` is then invoked with `observer={"verify": h.verify, "live": {"status": "current", "active": [souffle], "paths": s.items[4]["writes"][P1], "free": 1}}`.
- **Actual outcome (static inference):** Because `status` uses preview's read-only observer (no book/checkout inspection), `h.verify` still returns approved `phase-1` gates on `pyrel`'s committed tip (confirmed later in the test when `pyrel` resumes without changing `s.by_tip` or committing), `free == 1 > 0`, `pyrel` is omitted from `active`, and `pyrel`'s write scope does not overlap `souffle`'s `paths`, `status` reports `pyrel-derivations` as `phases=eligible,wait` (`next=check-authority`) while it is actually held. `test_resume_journey` only asserts on rows 4 (`souffle`) and 5 (`rule-backends`), masking this. Moreover, `preview.md`'s `live` schema (`status`, `free`, `active`, `paths`) has no `held` field: omitting held milestones marks them `eligible`, listing them in `active` falsely claims `worker=active`, and adding their scope to `paths` misreports them as path contention (`wait-path`). This refutes the `pr.json` claim that "Preview and status show which milestones can proceed" and `issue.md`'s requirement to "Show progress and blockers per milestone."
- **Expected outcome:** Represent held reservations in the `live` observation contract (or at minimum include held write scopes / a held state so a held milestone is never reported `eligible`), pass the complete live state in `test_resume_journey`, and assert `pyrel-derivations` is not `eligible` in `status`.

**F2 — `tests/test_process_roadmap.py` never exercises the shipped `examples/derivation-backends.json` fixture**
- **Path / line:** `tests/test_process_roadmap.py:36-38`, `tests/test_process_roadmap.py:~1870-1873` (`test_resume_journey`); `skills/milestone/process-roadmap/examples/derivation-backends.json:1-80`.
- **Reachable input:** Corrupt or edit `skills/milestone/process-roadmap/examples/derivation-backends.json` (linked from `references/preview.md:50` and cited in `pr.json`), or remove `.planning/milestones/parallel-milestones/notes/`.
- **Actual outcome (static inference):** `tests/test_process_roadmap.py` loads `RAW` exclusively from `.planning/milestones/parallel-milestones/notes/phase-1-corpus/derivation-backends.json` and never reads or compares against `skills/milestone/process-roadmap/examples/derivation-backends.json` (nor the installed plugin's copy in `test_resume_journey`). Drift or breakage in the shipped example is undetected by this test file, while the tests remain coupled to internal `.planning/` notes.
- **Expected outcome:** Load `skills/milestone/process-roadmap/examples/derivation-backends.json` (and the installed plugin copy where testing installed plugins) or assert byte-for-byte equality with `RAW`.

**F3 — `test_resume_empty_book_never_authorizes_dispatch` skips exit-code and `"held"` assertions for `changed-limit` and `changed-selection`**
- **Path / line:** `tests/test_process_roadmap.py:~2165-2192` (`test_resume_empty_book_never_authorizes_dispatch`, specifically `~2186-2191`).
- **Reachable input:** Delete the local book after settling an unlaunched attempt, then invoke `resume` with a fresh run grant that alters `workers` (`fault="changed-limit"`) or `selected` (`fault="changed-selection"`).
- **Actual outcome (static inference):** The test asserts `any(word in report.lower() for word in ("error", "held", "wait")) and not calls`, and only asserts `code` for `private-operation-only` (`1`) and `no-saved-grant` (`2`). For `changed-limit` and `changed-selection`, `code` is never checked and `"wait"` is accepted, so a regression returning `code == 0` with a normal `"wait"` line instead of holding (`code == 1`, `"held"`, as checked in `test_resume_ambiguous_reservation_keeps_charge`) would pass.
- **Expected outcome:** Assert `code == 1` and `"held"` (consistent with `test_resume_ambiguous_reservation_keeps_charge` and `test_pr190_round13_manifest_change`) for `changed-limit` and `changed-selection`.

**F4 — `references/preview.md` misstates the JSON shape of a branch-ref starting `base`**
- **Path / line:** `skills/milestone/process-roadmap/references/preview.md:28-29` (cf. lines `10`, `18`).
- **Reachable input:** A manifest author follows the bullet prose ("A starting base is a full local branch ref or an object such as `{"output":"catalog-data"}`") and writes `"base": "refs/heads/main"` as a JSON string.
- **Actual outcome (static inference):** Contrasting "a full local branch ref" with "an object" implies a bare string is valid, contradicting line 18 (`"base": {"ref": "refs/heads/main"}`) and `derivation-backends.json:5`, and causing exit 2 on strict manifest decoding.
- **Expected outcome:** State explicitly: `an object {"ref":"refs/heads/..."} naming a full local branch ref, or {"output":"catalog-data"} naming a base input to its first phase.`

### Evaluation of `pr.json` Claims Against This Patch
- **"Preview and status show which milestones can proceed"**: Refuted for `status` on held milestones (F1). Preview coverage is otherwise strong across gates, decisions, ancestry, reordered plans, moving refs, native approvals, and read-only enforcement.
- **"The six-milestone example covers a failed PyRel gate, early entry into rule-backends after DuckDB completes, and resumption once both backend decisions are available"**: The scenario is exercised in `test_resume_journey`, `test_decisions`, and `test_early_duckdb_preview`, but against `.planning/.../phase-1-corpus/derivation-backends.json` rather than `skills/milestone/process-roadmap/examples/derivation-backends.json` (F2).
- **"Both installed examples produced identical read-only status output"**: `test_resume_journey` parametrizes `dvtp` and `dvtm` independently without comparing their `status` outputs across providers, and omits checking `pyrel`'s row (F1).
- **"preserve phase order, reservations, verified inputs and usage charges"**: Broadly supported by `test_refresh_*`, `test_resume_*`, and `test_pr190_*` tests, modulo F3 and untested successor edge cases noted below.

### Verified (Static Inference)
- `skills/milestone/process-roadmap/examples/derivation-backends.json` (lines 1–80): Valid v1 manifest matching the six-milestone GND DAG in `issue.md` (unique slugs/refs, distinct output paths and artifact destinations, valid write scopes, acyclic graph, `rule-backends` phase-1 on `contract`+`duckdb` and phase-3 artifacts on `pyrel`+`souffle`).
- `tests/test_process_roadmap.py` covers:
  - Read-only preview guarantees (`audit` hook + `feature_snapshot` + `core.fsmonitor` decoy in `test_no_effects`).
  - Decision/qualified proof predicates (`supported`, `refused`, blank reason, failed, silent, bad digest) and no artifact writes during preview (`test_decisions`).
  - Reordered `dvt-close` plans at starting bases and cycle detection using effective plan order (`test_first_phase_at_starting_base`, `test_new_output_base_order_controls_graph`).
  - Ordinary proof replacement chains, fork/rewrite/off-topic/followup checks, native-approval precedence, steering, receipt races, and recovery isolation/idempotency (`test_refresh_*`, `test_resume_*`, `test_pr190_*`).

### Could Not Check / Limitations
- **Omitted files (other two packets & records):** Production scripts (`roadmap.py`, `dispatch.py`, `worker.py`, `SKILL.md`, `references/dispatch.md`), `tests/test_process_roadmap_dispatch.py` (which supplies `Host`, `seed`, `replay`, and 5 imported G2 dispatch tests), `.planning/milestones/parallel-milestones/notes/phase-1-corpus/` and `phase-1-answers/`, generated plugin files, `docs/milestone.html`, and `006-close.md`. Because `test_process_roadmap_dispatch.py` and parity tests were omitted, we could not verify whether another test compares `examples/derivation-backends.json` to `phase-1-corpus/derivation-backends.json`, nor verify production code behavior beyond static inference from the spec and tests.
- **Unverified execution claims:** `pr.json` test counts ("27 focused recovery regressions, eight closure cases and seven follow-up cases", "110 focused tests", build/parity/CI runs) were not executed.
- **Unseen-input coverage gaps (cannot confirm pass/fail without production code):** `test_refresh_rejects_unsupported_successor` does not test lower-numbered successor records, `"decision": "rejected"` in `ruling.json`, or `check`/`ruling`/`inputs` placed outside `evidence/<unit>/`; `test_pr190_fresh_preinstalled_artifact(dirty=True)` does not assert that the earlier artifact input (`pyrel.json`) was not left behind when the second (`souffle.json`) fails; `test_selection_and_gates(case="no-verifier")` does not assert `verify` / `next=verify-decision`.
- **Truncation:** None observed in the supplied packet (`derivation-backends.json`: 80/80 lines; `preview.md`: 153/153 lines; `test_process_roadmap.py`: ends cleanly at the end of `test_pr190_round14_preinstalled_artifact`).
- **Last supplied line (`journey.patch`):**
  `+    assert not git(root, "status", "--porcelain")`

VERDICT: CHANGES_REQUESTED
