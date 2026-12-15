### Findings

**F1. `apply_library` accepts failed conformance reports and missing/failed validation evidence, and raises `KeyError` on partial evidence dicts instead of refusing.**
- **Location:** `tests/test_gnd_application_adoption.py:367-381`, `tests/test_gnd_application_adoption.py:399-400`
- **Defect:** Under `phase-1-spec.md` §6 ("No speculative success on missing evidence") and T5 ("incomplete model evidence ... prevents every application write"), `apply_library` is the application refusal gate. However:
  1. Line 377 checks only `conformance.get("model", {}).get("actual_sha256") != after[MODEL][1]`. It ignores `conformance["error"]`, `conformance["findings"]`, `conformance["assertions"]`, and `conformance["model"]["recorded_sha256"]`.
  2. `apply_library` never checks `evidence.get("validation")` at all (nor `recovery.get("errors")`).
  3. Unchecked dictionary indexing on `evidence["original_files"]`, `evidence["candidate_files"]` (line 370), `evidence["requirements"]` (line 372), and `recovery["model_sha256"]` (line 376) raises `KeyError` rather than cleanly refusing (`return False`) when partial evidence is supplied.
  4. In `test_adoption_ownership`, the only `"incomplete"` control (lines 399–400) deletes the entire `"conformance"` key, so none of these partial or failed evidence cases are tested.
- **Concrete reproductions:**
  - *Failed conformance report with matching model hash:* Pass `checked = evidence.copy()` with
    ```python
    checked["conformance"] = {
        "model": {"actual_sha256": evidence["candidate_files"][MODEL][1], "recorded_sha256": "0" * 64},
        "assertions": [{"id": "integrity", "ran": True, "findings": 1}],
        "findings": [{"id": "drift", "message": "generated code out of sync"}],
        "satisfied": [],
        "error": "conformance failed",
    }
    ```
    **Returned:** `apply_library(root, proposal, checked)` passes lines 370–378, executes `shutil.copytree` and `shutil.copyfile` (modifying `root`), and returns `True`. **Should return:** `False` with zero writes to `root`.
  - *Missing or failed validation:* Pass `checked = evidence.copy(); del checked["validation"]` (or `checked["validation"] = {"acceptance_ready": False, "outcome": "violated"}`). **Returned:** writes `renewal_gnd/` and `src/renewal.py` to `root` and returns `True`. **Should return:** `False` with zero writes.
  - *Partial recovery / missing requirements:* Pass `checked["recovery"] = {"ok": True}` or `del checked["requirements"]`. **Returned:** unhandled `KeyError`. **Should return:** `False` with zero writes.

**F2. `allowed_changes` fails to detect an occupied `renewal_gnd/` target directory, and T5 `summary-drift` does not verify `requirements`/`complete()` marks the drifted candidate incomplete.**
- **Location:** `tests/test_gnd_application_adoption.py:359-364`, `tests/test_gnd_application_adoption.py:397-412`, `tests/test_gnd_application_adoption.py:440-454`
- **Defect:**
  1. `allowed_changes(before, after)` checks `{MODEL, "renewal_gnd/generated/.gnd-codegen.json"} <= added` (line 363) but does not require `"renewal_gnd" in added`. If the target already contains an empty `renewal_gnd/` directory with matching mode (the exact setup of `control == "occupied"` at line 398), `before["renewal_gnd"] == after["renewal_gnd"]`, so `"renewal_gnd"` is in neither `changed` nor `added`.
  2. T5 in `phase-1-spec.md` requires: "Inject summary drift and require incomplete." Because `requirements` (lines 440–454) is computed only once at module scope from the clean `candidate`, `test_adoption_ownership[summary-drift]` passes the stale `evidence["requirements"]` (with `L3` and `L5` still `verified: True`) into `apply_library`, never recomputes `requirements` on the drifted `proposal` to assert `not complete(...)`, and never exercises `apply_library`'s `not complete(evidence["requirements"])` refusal branch (line 372).
- **Concrete reproductions:**
  - *Occupied target:* Take `root` from `original`, run `(root / "renewal_gnd").mkdir()` (matching `candidate / "renewal_gnd"`'s mode), and call `allowed_changes(snapshot(root), snapshot(candidate))`. **Returned:** `True` (even though `renewal_gnd` already occupies `root` and `shutil.copytree` would fail with `FileExistsError`). **Should return:** `False` (e.g., by requiring `"renewal_gnd" in added`).
  - *Summary drift:* In `test_adoption_ownership[summary-drift]`, `proposal / "src/summary.py"` is modified, yet `complete(checked["requirements"])` remains `True`; `apply_library` refuses solely via line 370 (`after != evidence["candidate_files"]`), not via an incomplete requirements table.

**F3. Standing check — YAML string slicing and Python source `.replace()` in T4 controls are fitted to exact fixture formatting.**
- **Location:** `tests/test_gnd_application_adoption.py:335-336`, `tests/test_gnd_application_adoption.py:344-346`
- **Defect:**
  1. Line 336 mutates structured YAML (`model.orm.yaml`) by slicing raw text with `text[:text.index("    preconditions:")] + text[text.index("    effects:"):]`, rather than parsing and updating the YAML structure.
  2. Lines 345–346 mutate Python source (`src/renewal.py`) with `.replace('"model_digest": model_digest(model)', ...)` without verifying any replacement occurred (whereas `OBSERVE` already demonstrates wrapping `api.transition` cleanly).
- **Concrete reproductions:**
  - *Legal YAML with 2-space indentation* (`  preconditions:` / `  effects:`): line 336 raises `ValueError: substring not found` instead of removing the operation's `preconditions`.
  - *Legal YAML with `effects:` placed before `preconditions:`* (valid since YAML mappings are unordered): `text.index("    preconditions:") > text.index("    effects:")`, so `text[:i] + text[j:]` **retains `preconditions:` and duplicates `effects:`**, corrupting the model instead of producing an unconditional operation.
  - *Legal Python using single quotes or a line break* (`'model_digest': model_digest(model)` or `"model_digest":\n    model_digest(model)`): `.replace(...)` silently returns unmodified source, so `run_library` returns `[0, "renewed L7\n", ""]` instead of testing the checker digest-mismatch refusal.

---

### Style / non-blocking notes

- **Style (`tests/test_gnd_application_adoption.py:60`):** `run_library` selects `[python_for_gnd()]` vs `[sys.executable, "-S"]` based on `(root / "renewal_gnd").exists()`. If an adopted candidate has the entire `renewal_gnd/` directory removed (rather than only `model.orm.yaml`), `run_library` switches to `-S` (dropping `gnd` from `sys.path`), turning a missing-model test into a missing-package import failure (both still return exit 2 / `renewal unavailable`). Conversely, an unadopted host with a stray `renewal_gnd/` directory would run under `python_for_gnd()` without `-S`.
- **Style (`tests/test_gnd_application_adoption.py:42, 364`):** `snapshot` uses `str(path.relative_to(root))` and `allowed_changes` uses `name.split("/")[0] == "renewal_gnd"`, which assumes POSIX `/` separators (`path.relative_to(root).as_posix()` is portable).
- **Style (`tests/test_gnd_application_adoption.py:152`):** `gnd(root, command, code=0)` splits CLI arguments with `command.split()`; a legal argument containing spaces (e.g., `validate "my model.orm.yaml" --format json`) would be mis-split. Passing a sequence of args avoids shell/whitespace splitting.
- **Style (`tests/test_gnd_application_adoption.py:85, 195`):** `baseline()` matches unittest stderr with `"Ran 3 tests" in proc.stderr and proc.stderr.endswith("OK\n")` (safe in context because `tests/test_library.py` is SHA-256 pinned, though brittle to test count/format changes). `test_adoption_recovery` checks `"stale-digest" in refusal["errors"][0]` rather than `any("stale-digest" in e for e in refusal["errors"])` (breaks if another error sorts first).
- **Style (`tests/fixtures/gnd-existing-applications/library/original/src/library.py:24-28`):** The original GND-free host pre-wires `except RuntimeError: print("renewal unavailable", file=sys.stderr); return 2` even though original `src/renewal.py` cannot raise `RuntimeError`. This is an explicit design choice to keep `src/library.py` unchanged during adoption while keeping formatting in the host.

---

### What was verified

- **Frozen baseline and host isolation (T1, L1–L5):** Verified `original/` (`docs/behavior.md`, `src/library.py`, `src/renewal.py`, `src/summary.py`, `tests/test_library.py`) has zero GND dependency; all 5 SHA-256 digests in `baseline.json` match the committed file hashes in the packet, and `baseline.json`'s own SHA-256 (`8f5ef88b...`) matches `tests/test_gnd_application_adoption.py:77`. Verified `baseline()` runs `tests/test_library.py` with `-I -S -B` and empty `PATH`, and `run_library()` asserts zero filesystem mutation across calls.
- **Recovery bundle fidelity (T2):** Verified `recovery/model.recovery.json` census (5 files), evidence byte lengths/line spans/SHA-256s (8 items), and `frontier:library` (`type()` in `src/library.py`) match `original/`. Verified `recovery/model.orm.yaml` (`f46d2612...`), `adoption/renewal_gnd/model.orm.yaml` (`f46d2612...`), `model.verbalization.txt` (`4ecb0f89...`), `model.recovery.json` (`3e01d268...`), and `adoption/src/renewal.py` (`492662fa...`) digests are consistent across all notes and `case-results.json`. Verified `test_adoption_recovery` tests stale-digest (exit 3) and missing-report (exit 66) refusals.
- **GND decision ownership and real interface (T3–T4):** Verified `adoption/src/renewal.py` contains no host-side approval/denial policy branch: it maps `loan["overdue"]` solely to the native `current` fact, invokes `gnd.api.transition`, binds digests/operation/bindings, denies only on `("precondition", "current_only", "current")`, publishes `renewed {effect['loan']}` only from an accepted `computed_post`, and turns any missing-model or checker error into `RuntimeError("renewal unavailable")` -> exit 2 with empty stdout. Verified `summary` stays independent of `renewal.py` and `gnd`. Verified `compare_library` executes the real unmodified CLI for all 10 trials (6 L7 + 4 L8) and `observe_transition` enforces exactly-one `api.transition` invocation plus `gnd verify --no-extraction` on effective post-populations.
- **Coverage accounting (T6):** Verified `complete()` and `test_adoption_coverage` reject missing, duplicate, invented (`L6`), unsupported-binding, and unverified (`verified=False`) rows.
- **Record consistency:** Verified the 30 parametrized test IDs in `tests/test_gnd_application_adoption.py` match `executed.txt`, `case-results.json["executed"]`, and `pytest.txt` (`30 passed`). Verified `auto-intake.md` matches `phase-1-spec.md` SHA-256 (`1d8e84b1...`) and `admission.json`, `hook.json`, `reach-start.json`, `reach-result.json`, and `verification.md` align on commit `b8408dd1...`.
- **Standing-check matchers inspected (static trace):**
  1. `tests/test_gnd_application_adoption.py:336` — `text.index("    preconditions:")` / `text.index("    effects:")` on YAML: tested with 2-space indentation and `effects:`-before-`preconditions:` YAML -> **breaking (F3)**.
  2. `tests/test_gnd_application_adoption.py:345-346` — `.replace('"model_digest": model_digest(model)', ...)` on Python source: tested with single-quoted/multiline dict entry -> **breaking (F3)**.
  3. `tests/test_gnd_application_adoption.py:152` — `command.split()` on CLI command strings: tested with space-containing path argument -> style (all call sites pass fixed space-free strings).
  4. `tests/test_gnd_application_adoption.py:155` — `proc.stdout.replace(str(root.resolve()), ".")`: tested with long POSIX `tmp_path` vs escaped Windows path -> style.
  5. `tests/test_gnd_application_adoption.py:364` — `name.split("/")[0] == "renewal_gnd"`: tested with Windows `\` relative path -> style (POSIX-only target).
  6. `tests/test_gnd_application_adoption.py:32` — `out.replace("L7", "L8")`: tested with baseline loan ID colliding with `"denied overdue\n"` (e.g., `"e"`) -> style (pinned to `"L7"` in `baseline.json`).
  7. `tests/test_gnd_application_adoption.py:85` — `"Ran 3 tests" in proc.stderr and proc.stderr.endswith("OK\n")`: tested with skipped test (`OK (skipped=1)\n`, properly rejected) and extra test -> style (test file is SHA-256 pinned).
  8. `tests/test_gnd_application_adoption.py:195` — `"stale-digest" in refusal["errors"][0]`: tested with multi-error list where `stale-digest` is at index 1 -> style.
  9. `tests/test_gnd_application_adoption.py:410` — `pytest.raises(AssertionError, match="summary")`: tested with summary drift that preserves `L7 reserved` (`def summary(loan): return "L7 reserved"`), which fails `allowed_changes` without `"summary"` in the message -> style (still raises `AssertionError`).
  10. `adoption/src/renewal.py` and `original/src/*.py`: verified structured JSON/API access only; no regex, split, or slice over structured text.

---

### What could not be checked

- **Truncated packet tail (`<truncated 17647 bytes>`):** The supplied packet truncated partway through the standalone copy of `tests/test_gnd_application_adoption.py` (all 464 lines of that file were still present in `diff.patch`), so any files listed after it in the packet — notably `gnd-application-adoption-plan.md` containing the verbatim text of A1–A2 — were not visible. A1–A2 were checked only through `phase-1-spec.md`'s obligations and design sections.
- **Live execution:** Per review instructions (read-only packet inspection, no test runs), neither `pytest`, `gnd`, nor Python scripts were executed; all behavior and counterexamples were traced statically.
- **External artifacts:** Out-of-tree `app.json` and `app.xml` digests cited in `verification.md`, the external `gnd-public` commit `391db8dea8f0fd488d1e07fce7fae34d3579bb52`, and the beast-3 environment are outside the supplied packet.

VERDICT: CHANGES_REQUESTED
