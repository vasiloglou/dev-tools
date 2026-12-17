### Findings

**F1 (High) — Four fault cases in `test_refresh_rejects_unsupported_successor` fail for the wrong reason and mask supersession checks**
- **Path & lines**: `tests/test_process_roadmap.py:1073-1082` (`refresh_successor`) and `tests/test_process_roadmap.py:1180-1211` (`test_refresh_rejects_unsupported_successor`).
- **Concrete input**:
  - `wrong-parent` (`L1188-1189`), `off-topic-parent` (`L1190-1191`), `gap` (`L1186-1187`): `refresh_successor` writes `check.json` with `"prior": a` and `ruling.json` citing that `check.json` *before* calling `alter(body, fact)`. `alter` then mutates `body["supersedes"]["record"]` (to `first_predecessor`, `sibling`, or `999-close.md`) without rebuilding `check.json` or `ruling.json`.
  - `stale-check` (`L1196-1198`): `alter` replaces `body["supersedes"]["check"]` with `prior`'s old check pin while leaving `body["supersedes"]["ruling"]` pointing to the newly generated check pin.
  - Unseen legal-shaped inputs that refute coverage: (a) an on-topic successor record whose `supersedes.record` names `sibling` (off-topic) or `phase-2` (wrong unit) with a *consistent* `check.json` (`"prior"` matching `supersedes.record`) and `ruling.json` approving that `check.json`; (b) a successor record referencing `prior`'s stale `check.json` alongside a fresh `ruling.json` approving that stale `check.json`.
- **Actual outcome**: All four cases are already rejected by trivial pin mismatches (`check["prior"] != supersedes["record"]` or `ruling["check"] != supersedes["check"]`) before topic-ancestry, same-unit, missing/skipped-record chain-gap, or stale-check payload validation is ever reached. Additionally, `gap` never constructs an intermediate record on the topic (it only points to a nonexistent `999-close.md` at `a["revision"]`).
- **Expected outcome**: Build self-consistent `check.json` and `ruling.json` matching the fault under test (e.g., pass `parent=dict(a, revision=sibling)` for `off-topic-parent`, `parent=first_predecessor` for `wrong-parent`, rebuild `ruling.json` to cite the stale check for `stale-check`, and test a skipped/missing intermediate record with consistent pins for `gap`) so each case isolates its intended rule.

**F2 (Medium) — Test suite never reads or validates the shipped example `derivation-backends.json`**
- **Path & lines**: `tests/test_process_roadmap.py:36-38` (used by `Story.__init__`, `test_early_duckdb_preview`, `test_invalid_graph`, `test_no_effects`, `test_resume_journey`) vs `skills/milestone/process-roadmap/examples/derivation-backends.json:1-80`.
- **Concrete input**: `RAW = (NOTES / f"phase-1-corpus/{NAME}.json").read_bytes()` reads `.planning/milestones/parallel-milestones/notes/phase-1-corpus/derivation-backends.json`. Any edit or regression introduced into `skills/milestone/process-roadmap/examples/derivation-backends.json` (e.g., invalid schema field or broken `phase-3` artifact path).
- **Actual outcome**: `tests/test_process_roadmap.py` never opens `skills/milestone/process-roadmap/examples/derivation-backends.json`, so all preview and journey tests still pass if the shipped example drifts from the planning-notes copy, and the test suite is hard-coupled to internal `.planning/` notes.
- **Expected outcome**: Load `RAW` from `ROOT / "skills/milestone/process-roadmap/examples/derivation-backends.json"` (or assert byte equality between it and any fixture copy) so the test journey directly backs the PR claim about the shipped six-milestone example.

**F3 (Minor) — `preview.md` misstates the JSON form of a branch-ref starting `base`**
- **Path & lines**: `skills/milestone/process-roadmap/references/preview.md:28-29` (contradicting `preview.md:10,18` and `skills/milestone/process-roadmap/examples/derivation-backends.json:5`).
- **Concrete input**: A user writing `"base": "refs/heads/main"` based on `preview.md:28-29`: *"A starting base is a full local branch ref or an object such as `{"output":"catalog-data"}` naming a `base` input to its first phase."*
- **Actual outcome**: Contrasting *"a full local branch ref"* with *"an object such as `{"output":"catalog-data"}`"* implies a bare string is valid, whereas the schema (`preview.md:10,18`, `derivation-backends.json:5`, `tests/test_process_roadmap.py`) requires `{"ref": "refs/heads/main"}` and exits 2 on a bare string.
- **Expected outcome**: State explicitly that a starting base is an object `{"ref": "refs/heads/..."}` naming a full local branch ref or `{"output": "..."}` naming a `base` input to its first phase.

**F4 (Minor) — `test_resume_empty_book_never_authorizes_dispatch` permits exit code `0` for changed grant limit/selection**
- **Path & lines**: `tests/test_process_roadmap.py` (`test_resume_empty_book_never_authorizes_dispatch`).
- **Concrete input**: `fault="changed-limit"` or `fault="changed-selection"` where the local book was deleted and the fresh run grant disagrees with the saved run grant (`workers=2` or `selected=slugs[3:5]`).
- **Actual outcome**: The test asserts `any(word in report.lower() for word in ("error", "held", "wait"))` and checks `code` only for `private-operation-only` (`1`) and `no-saved-grant` (`2`). A regression returning `(0, "... wait ...")` on a mismatched run grant would pass.
- **Expected outcome**: Assert non-zero exit (`code == 1` and `"held"` in report, matching `test_resume_ambiguous_reservation_keeps_charge` and `test_pr190_round13_manifest_change`) for `changed-limit` and `changed-selection`.

---

### Evaluation of `pr.json` Claims Against This Patch

- **Six-milestone example (`derivation-backends.json`)**: The manifest structure in `skills/milestone/process-roadmap/examples/derivation-backends.json:1-80` accurately models the issue #171 GND dependency graph (26 -> 27 -> {28, 29, 30} in parallel, 31 `phase-1` on `contract` + `duckdb` with `base={"output":"duckdb"}`, 31 `phase-3` on `pyrel` + `souffle` as `decision` artifacts). However, per **F2**, `tests/test_process_roadmap.py` exercises `.planning/.../phase-1-corpus/derivation-backends.json` rather than the shipped example file.
- **Failed PyRel gate, early `rule-backends` entry, and resumption**: `test_resume_journey` exercises this end-to-end across both `dvtp` and `dvtm` (3 concurrent workers, `pyrel` gate failure holding its slot and retaining usage charges, `duckdb` finishing and unblocking `rule-backends` `phase-1`/`phase-2` while `souffle` is still live, `status` showing `need-pyrel`/`need-souffle`, settlement + `resume` completing `pyrel` and then `rule-backends` `phase-3`/`close`, and idempotent re-`resume`).
- **Preserving phase order, reservations, verified inputs, and usage charges**: Broadly covered across preview, refresh/supersession, steering, recovery isolation, child checkpoint exchange, and race tests, with the specific gaps in **F1** and **F4**.
- **Scope disclaimers in `pr.json`**: Accurately acknowledge simulated provider authority, omitted full CI / broader parity checks, and draft status.

---

### Verification Summary (Inference vs. Execution)

- **Method**: Static inspection/inference only on the supplied packet; **no commands or tests were executed**.
- **Verified (by static inspection)**:
  - `skills/milestone/process-roadmap/examples/derivation-backends.json:1-80` conforms to `preview.md`'s manifest structure (unique slugs/refs/output IDs, valid write scopes, distinct artifact destinations, acyclic DAG matching issue #171).
  - `tests/test_process_roadmap.py` covers read-only audit/snapshot enforcement (`checked` + `test_no_effects`), selection/gate waits, decision predicates (`supported`/`refused`/blank/failed/silent), history/ancestry/ref-move tampering, installed native approval replay and refusal of ordinary follow-ups, steering & receipt races, equal-output descendant invalidation, plan-amendment ruling + grant + charge preservation, and resume/takeover/interruption recovery cases.
- **Could not check (not in supplied packet or requires execution)**:
  - Production implementation (`roadmap.py`, `dispatch.py`, `worker.py`, `SKILL.md`, `dispatch.md`) and `tests/test_process_roadmap_dispatch.py` (`RefreshHostBase`, `seed`, `early_duckdb`, `contention`, `successor`, `inputs`, `authority`).
  - Whether `.planning/milestones/parallel-milestones/notes/phase-1-corpus/derivation-backends.json` and `phase-1-answers/*` match `skills/milestone/process-roadmap/examples/derivation-backends.json`.
  - Whether NFC/NFD Unicode path-alias normalization or parent/child output-vs-artifact overlap (`preview.md:33,44-45`) are tested in other packets.
  - All execution claims in `pr.json` (110 focused tests, plugin/component checks, GitHub Actions run, Walkthrough/Close record links at `c1d5eda1...`).

---

### Truncation Check

- **Truncated**: No. All three diff hunks in `journey.patch` are complete (`derivation-backends.json` 80/80 lines, `preview.md` 153/153 lines, `tests/test_process_roadmap.py` 2523/2523 lines), as are `pr.json` and `issue.md`.
- **Last supplied line** (`journey.patch`, `tests/test_process_roadmap.py:2523`):
  `+    assert not h.seen("launch", s.slugs[3]) and "order" in report`

VERDICT: CHANGES_REQUESTED
