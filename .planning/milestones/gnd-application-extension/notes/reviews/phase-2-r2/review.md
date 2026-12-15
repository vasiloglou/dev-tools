### Findings

No findings.

---

### Verification of Round 1 Repairs (F1–F3)

- **F1 (Unavailable check-out and re-parsing accepted input) — Verified fixed:**
  - `tests/fixtures/gnd-existing-applications/extension/checkout.py:27-37` wraps `load_model(MODEL)`, `load_population(args.native, model=model)`, step construction, and `api.transition(model, pre, steps)` in `try...except Exception as exc:`, emitting `{"status": "unavailable", "diagnostic": type(exc).__name__}` to `stderr`, writing nothing to `stdout`, and returning exit `2`. Only an evaluated GND violation (`outcome == "violated"`, `code == 1`, `acceptance_ready is False`, `error is None`, `evaluated is True`) returns exit `1` (`checkout.py:41-44`).
  - `tests/fixtures/gnd-existing-applications/extension/checkout.py:16-18, 29, 47-55` removes raw `read_bytes()` and the second `json.loads(source)` parser, instead reading `pre.facts` directly from GND's `load_population`. Missing `"entry"` or absent `row` on an unexpected `accepted` report now returns exit `2` (`checkout.py:47-49`) instead of raising `ValueError` (exit `1`). All matching occurrences of `row` are removed (`checkout.py:51`), and order-insensitive multiset equality (`_fact_counts`) compares `actual` against `expected` (`checkout.py:16-18, 52-54`).
  - `tests/test_gnd_existing_applications.py:623-691, 721` adds `CHECKOUT_CASES` (`present`, `absent`, `missing`, `corrupt`, `reordered`, `duplicate`, `yaml`), exercises them standalone in `test_checkout_population` and on both candidate and applied trees via `check_application`, and asserts exit codes, empty `stdout` and traceback-free JSON diagnostics on exit `2`, input immutability, and tree immutability.
  - `tests/fixtures/gnd-existing-applications/extension/README.md:28-32` accurately documents the repaired caller behavior and exit codes (`0`, `1`, `2`).

- **F2 (Hardcoded caller mode) — Verified fixed:**
  - `tests/test_gnd_existing_applications.py:729-734` introduces `copy_checkout_caller(caller, candidate)`, which reads `caller.lstat().st_mode`, asserts `stat.S_ISREG(mode)` (rejecting symlinks), copies with `shutil.copy2` (which preserves permission bits via `copystat`/`os.chmod` independent of `umask`), and returns `(mode, digest(caller))`.
  - `tests/test_gnd_existing_applications.py:737-744` (`test_model_change_caller_mode`) tests a real `0o664` copy against `snapshot(candidate)[CALLER] == expected == (stat.S_IFREG | 0o664, digest(caller))`.
  - `tests/test_gnd_existing_applications.py:770` replaces the hardcoded `stat.S_IFREG | 0o644` in `model_change()` with `copy_checkout_caller(...)`, and `model_change()` preserves that mode when copying from `candidate` to `target` (`tests/test_gnd_existing_applications.py:778-780`).

- **F3 (Authored contract counted as generated) — Verified fixed:**
  - `.planning/milestones/gnd-application-extension/notes/phase-2/trials.md:5` now states: `Check-out changed the model, two authored files (the caller and architecture contract), two derived artifacts and the manifest.`
  - This matches all 6 entries in `changes` in `model_change()` (`tests/test_gnd_existing_applications.py:694-700, 749-770`): 1 model (`app/model.orm.yaml`), 2 authored files (`app/service/checkout.py` and `app/service/architecture.contract.yaml`, asserted `ownership == "extension"` on line 752), 2 derived artifacts (`app/service/artifacts/model.verbalization.txt` and `app/service/artifacts/model.artifacts.json`, asserted `ownership == "derived"` on line 751), and 1 manifest (`app/service/.gnd-codegen.json`).

---

### Standing Check: Matchers and Structured-Text Operations Checked

1. `tests/fixtures/gnd-existing-applications/extension/checkout.py:29` (`load_population(args.native, model=model)`):
   - Checked against: nonexistent path (`../../checkout-missing.json`), truncated JSON (`b"{"`), block-style YAML with comments, single/double quoting, Unicode (`"Zoë"`), and line breaks.
   - Result: All population parsing is delegated to GND's `load_population` with no host-side regex, split, or secondary `json.loads`; any I/O or parse failure is caught and mapped to exit `2` (`unavailable`).
2. `tests/fixtures/gnd-existing-applications/extension/checkout.py:16-18, 47-54` (`_fact_counts`, `row not in entries`, list comprehension filtering `entry != row`):
   - Checked against: missing `"entry"` key or absent `row` on an erroneous `accepted` report (returns `2`), reordered rows (`[Eve, Ada]`), and repeated matching entries (`[Ada, Eve, Ada]`).
   - Result: Operates on parsed GND structures rather than raw text; handles reordered rows and repeated retracted entries cleanly. Two edge inputs depend on GND's uninspected transition serializer and are listed under *What Could Not Be Checked* (untouched duplicate rows such as `entry: [Ada, Eve, Eve]`, and removing the final remaining `entry` row `entry: [Ada]`).
3. `tests/test_gnd_existing_applications.py:639` (`f"population: {canonical(data['population'])}\nfacts: {canonical(data['facts'])}\n"`):
   - Fixture generator (not a parser/matcher) emitting valid YAML (top-level block mapping with flow-style JSON values) that fails `json.loads`. Sound for its test role.
4. `tests/test_gnd_existing_applications.py:661-663` (`"Traceback" not in result["stderr"]` and `json.loads(result["stderr"])`):
   - Checked against: multiline traceback prefixed or suffixed to JSON, or non-JSON error output. Both fail `json.loads(result["stderr"])` and/or the traceback assertion. Sound.
5. `tests/test_gnd_existing_applications.py:729-734` (`copy_checkout_caller`):
   - Checked against: regular files with modes `0o664`, `0o644`, `0o600`, and a symlink (rejected by `lstat()` + `stat.S_ISREG(mode)`). Sound.

---

### What Was Verified

- **Packet completeness:** `diff.patch` covers all 7 modified files since round 1, and full bodies of all modified files plus the approved plan (`gnd-application-extension-plan.md`), `phase-2-spec.md`, round 1 `review.md`, `FINDINGS.md`, and `review-controls.md` are present without truncation.
- **No regressions in isolation or relative paths:** `checkout_case()` writes inputs to `app / "../../checkout-{name}.json"` / `"../../checkout.yaml"`, which resolves to `tmp_path` in `test_checkout_population`, `directory` for `candidate`, and `directory / "provider"` for `target` — outside every snapshotted trial tree and without colliding with `active.json`/`unicode.json` or breaking `checked == tested`.
- **Cross-file evidence consistency:**
  - `.planning/milestones/gnd-application-extension/notes/phase-2/executed.txt` lists 111 test cases (51 in `test_gnd_existing_applications.py`, including the 8 new cases, and 60 in `test_gnd_application.py`), matching `.planning/milestones/gnd-application-extension/notes/phase-2/verification.md:3, 8`.
  - `.planning/milestones/gnd-application-extension/notes/phase-2/review-controls.md:9-19` accounts for all 51 tests in `test_gnd_existing_applications.py` (6 failed, 3 passed, 42 deselected against the pre-repair code) and reproduces all three round-1 findings.
  - `.planning/milestones/gnd-application-extension/notes/reviews/phase-2-r1/FINDINGS.md:9-11` and `verification.md:1` agree on repair commit `542d9656b7cb92d1aaed638cfdbe655c201e1086`.
  - `trials.md:5` count of 11 case results matches the 11 keys produced by `installed_trial()` (`tests/test_gnd_existing_applications.py:809-838`), and SHA-256 digests are updated for the recaptured evidence.
- **Plan and spec alignment:** Checked against `gnd-application-extension-plan.md` §§0–10 and `phase-2-spec.md` for baseline preservation, ownership accounting, complete ID coverage, and GND decision ownership.

---

### What Could Not Be Checked

- **Runtime execution:** Read-only review; neither `pytest` nor GND commands were executed.
- **GND internal behavior on two untested legal population shapes:** Without GND's source code or runtime execution, could not confirm whether `api.transition` preserves duplicate counts for untouched facts (e.g., `entry: [{"person": "Ada"}, {"person": "Eve"}, {"person": "Eve"}]`, where `_fact_counts` expects `Eve: 2`) or retains `"entry": []` vs omitting `"entry"` when retracting the last remaining entry (`entry: [{"person": "Ada"}]`).
- **External trial captures and unincluded delivery suite output:** The full JSON contents of `dvtp.json` and `dvtm.json` are recorded outside this packet (only their SHA-256 digests appear in `trials.md`), and the second plan §9 pytest command (`tests/test_plugins.py tests/test_sync.py tests/test_plugin_parity.py tests/test_release_plugins.py tests/test_ci_local.py`) is not separately shown in `verification.md` (though `devtools/ci_local.sh parity` and `devtools/build_plugins.py --check` are logged, and no plugin/parity/sync files changed in round 2).

VERDICT: APPROVE
