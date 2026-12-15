No findings.

### What was verified

- **F1 repair (`apply_library` evidence validation and refusal handling):**
  - Verified in `tests/test_gnd_application_adoption.py:38-57`, `183-199`, `242-265`, `336-368`, and `457-482` that `apply_library` now validates `original_files`, `candidate_files`, `pin`, `baseline`, `recovery` (`recovery_ok` including `ok=True`, `errors=[]`, pinned report/model/verbalization digests, evidence IDs, and census paths), `validation` (`validation_ok` covering all 18 report fields including `acceptance_ready=True`, `outcome="accepted"`, `exit_code=0`, `error=None`, `issues=[]`, and zero failure counts), `conformance` (`conforms` checking `error=None`, `findings=[]`, matching `actual_sha256` and `recorded_sha256`, all four assertions ran with 0 findings, and both `current`/`renewed` satisfied), non-empty `inventory`/`generation`, recomputed and recorded `requirements`, and `comparison_inputs_sha256`.
  - Verified strict JSON type equality in `same`/`fields`/`exact_rows` (distinguishing `bool` from `int`, rejecting missing/extra keys in nested dicts and duplicate rows in lists) and safe refusal (`return False`, zero `KeyError`/`TypeError`/`AssertionError` leaks) on missing, `None`, malformed, or partial evidence structures.
  - Verified all 42 `BAD_EVIDENCE` controls plus `incomplete`, `missing-model`, `mode`, `changed`, and `changed-adapter` in `tests/test_gnd_application_adoption.py:485-587` assert `apply_library(...) is False`, zero `shutil.copytree`/`shutil.copyfile` calls, and unchanged target snapshots.

- **F2 repair (occupied destination and recomputed requirements on drift):**
  - Verified `allowed_changes` (`tests/test_gnd_application_adoption.py:448-454`) requires `pristine(before)` and `"renewal_gnd" in added` (using POSIX-normalized paths via `.as_posix()` at line 66 and `name == "renewal_gnd" or name.startswith("renewal_gnd/")`), so an existing empty `renewal_gnd/` directory with matching mode is rejected.
  - Verified `test_adoption_ownership[occupied]` (`tests/test_gnd_application_adoption.py:542-546`) updates `checked["original_files"]` to the occupied target and asserts `not allowed_changes(...)` and `apply_library(...) is False` with zero writes.
  - Verified `test_adoption_ownership[summary-drift]` (`tests/test_gnd_application_adoption.py:570-581`) recomputes `requirement_rows(...)` on the drifted proposal, asserts `{r["id"] for r in checked["requirements"] if not r["verified"]} == {"L3", "L5"}` and `not complete(checked["requirements"])`, and confirms `apply_library` refuses with zero writes.

- **F3 repair (formatting-independent T4 controls):**
  - Verified `test_adoption_model_owns_decision[contrary]` (`tests/test_gnd_application_adoption.py:419-432`) mutates `model.orm.yaml` via `ruamel.yaml.YAML(typ="safe")` rather than string slicing, checks operation/precondition IDs structurally, and re-validates the resulting model with `validate(model.parent)`.
  - Verified `test_adoption_model_owns_decision[checker]` (`tests/test_gnd_application_adoption.py:295-296`, `307-325`, `435-437`) injects the stale `model_digest` at the `gnd.api.transition` boundary inside `OBSERVE`/`observe_transition(..., stale=True)` without modifying `src/renewal.py` text, and asserts exit 2 / `renewal unavailable` alongside the real `exit_code=3`, `acceptance_ready=False`, `transition:model-digest-mismatch` checker report.

- **Approved plan A1–A2 and phase 1 T1–T6:**
  - Verified full `gnd-application-adoption-plan.md` (SHA-256 `e1c92539...`, matching `phase-1-spec.md` §2) and `phase-1-spec.md` obligations against `tests/test_gnd_application_adoption.py`, `tests/fixtures/gnd-existing-applications/library/original/*`, `tests/fixtures/gnd-existing-applications/library/adoption/*`, and `.planning/milestones/gnd-application-adoption/notes/phase-1/*`.
  - **T1 (`test_adoption_baseline`, `test_required_baseline`):** Independent host tests run under `python -I -S -B` with empty `PATH`; all 6 CLI cases match `baseline.json` (whose SHA-256 `8f5ef88b...` and all 5 original file hashes match the packet); missing test file and broken renewal source each block `baseline(root)`.
  - **T2 (`recovery`, `test_adoption_recovery`):** Pinned `gnd-public` commit `391db8de...` checked; inventory matches `model.recovery.json`; recovery bundle hashes (`model.orm.yaml` `f46d2612...`, `model.recovery.json` `3e01d268...`, `model.verbalization.txt` `4ecb0f89...`) match across recovery, adoption, and notes; stale source (exit 3) and missing report (exit 66) controls verified.
  - **T3 (`candidate`, `comparisons`, `test_adoption_equivalence`):** Validation, codegen, and conformance checked; all 10 trials (6 `L7` + 4 `L8`) compare original vs. candidate; all 8 renewal trials observe real `api.transition` calls and verify effective post-populations with `gnd verify --no-extraction`.
  - **T4 (`test_adoption_model_owns_decision`):** Contrary model flips overdue denial to approval; missing model and checker digest mismatch each return exit 2 / `renewal unavailable` with empty stdout; `summary` remains exit 0 / `L7 reserved`. `adoption/src/renewal.py` has no host-side renewal decision branch and matches denial strictly by identity `("precondition", "current_only", "current")`.
  - **T5 (`test_adoption_ownership`):** Fresh subtree ownership, pristine baseline, `changed-adapter` binding via `comparison_inputs_sha256`, 49 refusal controls with zero writes, and clean `apply` rehearsal verified.
  - **T6 (`test_adoption_coverage`):** Exact `L1`–`L5` accounting rejects missing, duplicate, invented (`L6`), unsupported-binding, and unverified rows.
  - **Record consistency:** Parametrized test count (6 + 2 + 1 + 10 + 3 + 50 + 1 = 73) matches `executed.txt`, `case-results.json["executed"]`, `pytest.txt` (`73 passed`), `verification.md`, and `README.md`. `repair.patch` matches the current `tests/test_gnd_application_adoption.py`.

- **Standing check — matchers inspected (static trace):**
  1. `tests/test_gnd_application_adoption.py:420-429` (`ruamel.yaml` safe parse/dump in `contrary` control): tested with 2-space indented YAML, `effects:`-before-`preconditions:` YAML, flow-style mappings, and comments -> handles all legal YAML variants.
  2. `tests/test_gnd_application_adoption.py:295-296` (`OBSERVE` wrapper on `api.transition` in `checker` control): tested with single-quoted/multiline request dict formatting in `src/renewal.py` -> independent of source formatting.
  3. `tests/test_gnd_application_adoption.py:66, 453` (`.as_posix()` and `name == "renewal_gnd" or name.startswith("renewal_gnd/")`): tested with `"renewal_gnd_extra"`, pre-existing empty `"renewal_gnd"`, and Windows path objects -> no breaking input.
  4. `tests/test_gnd_application_adoption.py:357-358` (`d.startswith("sha256:") and len(d) == 71` in `transition_ok`): tested with `"stale"` (rejected) and non-hex `"sha256:" + "g" * 64` (accepted if all four digest fields match) -> style only (digests are cross-checked across request/report/walk/verify from real GND output).
  5. `tests/test_gnd_application_adoption.py:549` (`control.split(".")` on `BAD_EVIDENCE` keys): tested with hypothetical dotted dict key -> style only (closed test-internal DSL table).
  6. `tests/test_gnd_application_adoption.py:176, 179` (`command.split()` and `proc.stdout.replace(str(root.resolve()), ".")` in `gnd()`): tested with space-containing filename argument -> style only (all call sites pass fixed space-free CLI strings).
  7. `tests/test_gnd_application_adoption.py:34` (`out.replace("L7", "L8")`), `117` (`"Ran 3 tests" in proc.stderr and proc.stderr.endswith("OK\n")`), `235` (`"stale-digest" in refusal["errors"][0]`), `572` (`pytest.raises(AssertionError, match="summary")`): tested against alternate loan IDs / multi-error ordering / alternate drift bodies -> style only (bound to SHA-256-pinned fixture and pinned GND output).
  8. `tests/fixtures/gnd-existing-applications/library/adoption/src/renewal.py` and `original/src/*.py`: structured JSON/API access only; no regex, split, or slice over structured text.

### What could not be checked

- **Live execution:** Review was read-only against the supplied packet; `pytest`, `gnd`, and Python scripts were not executed.
- **External / out-of-tree artifacts:** Private out-of-tree files (`app.json`, `app.xml`, `fixRedGnd1` referenced by SHA-256 in `verification.md` and `review-controls.md`), the external `gnd-public` repository at `391db8dea8f0fd488d1e07fce7fae34d3579bb52`, and the beast-3 environment are outside the supplied packet.

VERDICT: APPROVE
