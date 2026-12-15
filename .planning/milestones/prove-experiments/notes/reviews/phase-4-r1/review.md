### Findings

#### F1 (High — Integrity / T5): `validation.json` with `"execution_sha256": null` bypasses the `execution.json` SHA-256 check and can yield `supported`
- **Location:** [phase_tool.py](file:///skills/phase/process-phase/scripts/phase_tool.py#L2615), [phase_tool.py](file:///skills/phase/process-phase/scripts/phase_tool.py#L2852)
- **Cause:** `_control_file` skips raw-byte digest verification whenever `name in ("challenge.json", "execution.json", "validation.json") and expected is None`. `_challenge_validation` validates `report["execution_sha256"]` solely by calling `_control_file(folder, "execution.json", report["execution_sha256"]) == execution`, without first requiring `report["execution_sha256"]` to be a non-null 64-character lowercase hex digest.
- **Concrete input:** Take the `ok` fixture in `fault_fixture` and set `"execution_sha256": null` in `validation.json` (optionally also modifying `execution.json`, e.g., changing `"seconds": 1` to `"seconds": 999`, without touching `validation.json`).
- **Observed behavior (by trace):** `_control_file(folder, "execution.json", None)` bypasses the SHA-256 comparison and returns `execution`; `execution == execution` evaluates `True`; `check --prove 04` in `required` mode reports `challenge <trial> supported, ...` and exits `0`.
- **Expected behavior:** Reject `"execution_sha256": null` as malformed evidence (`challenge <trial> missing or invalid evidence`, exit `1` in `required` mode), preserving the raw digest binding to `execution.json`.

#### F2 (Medium — Withheld view scoring / Standing check): `_challenge_validation` hardcodes `inadequate_measurement` for every nonempty `withheld` list
- **Location:** [phase_tool.py](file:///skills/phase/process-phase/scripts/phase_tool.py#L2891-L2893)
- **Cause:** When `withheld` is nonempty, `_challenge_validation` unconditionally appends `f"withheld {subset}/{total} inadequate_measurement"`, fitted to the test fixtures where `withheld` always removes at least one designated control case.
- **Concrete input:** A complete 3-case trial (`a, b, c`) with designated controls on `a` and `b` (both detected, 0 reference mismatches, 0 missing observations) and `"withheld": [c]` in `validation.json`.
- **Observed behavior (by trace):** `_fault_score` returns `subset = 2`, `outcomes = "ignore-branch detected, reject detected"`, and `_challenge_validation` appends `"withheld 2/2 inadequate_measurement, ignore-branch detected, reject detected"`.
- **Expected behavior:** Derive the withheld view's status from the withheld view's adequacy (e.g., report `inadequate_measurement` only when `subset < total` or retained reference/missing errors occur, not when all designated faults remain detected).

#### F3 (Medium — Multi-trial isolation / T6): One malformed, duplicate, or foreign `fault_plan_*` binding clears valid bindings for all other trials in the phase
- **Location:** [phase_tool.py](file:///skills/phase/process-phase/scripts/phase_tool.py#L2910-L2920), [phase_tool.py](file:///skills/phase/process-phase/scripts/phase_tool.py#L3115-L3120)
- **Cause:** `_fault_bindings` raises `ValueError` on the first invalid line, and `check_challenge` catches it by resetting `pins = {}`. Subsequent per-trial checks receive `pins.get(trial) is None` even for unaffected trials whose own bindings were valid.
- **Concrete input:** Two complete, valid trials `EXP-001-trial` and `EXP-002-trial` registered in `04-EVIDENCE/prove.md`, with `04-CONTEXT.md` containing:
  ```yaml
  fault_plan_EXP-001-trial: <valid-pin-1>
  fault_plan_EXP-002-trial: <valid-pin-2>
  fault_plan_EXP-099-trial: <valid-pin-2>
  ```
  (or `fault_plan_EXP-002-trial: not-hex`).
- **Observed behavior (by trace):** Emits `challenge invalid evidence for fault plan bindings` and also falsely downgrades `EXP-001-trial` (and `EXP-002-trial`) to `challenge <trial> inadequate_measurement, ..., unbound fault plan` — unlike a stale 64-hex hash on `EXP-002-trial`, which keeps `EXP-001-trial` `supported`. `test_fault_multiple_trials` misses this because it only checks `"invalid evidence" in response`.
- **Expected behavior:** Report invalid/duplicate/foreign binding errors without discarding valid, non-conflicting bindings for other trials in the same phase.

#### F4 (Low-Medium — T1 verification & `freeze_faults` input validation): T1 tests do not verify contrasting behavior for four of seven faults, and `freeze_faults()` does not validate decision values or get tested on refusals
- **Locations:** [test_phase_trials.py](file:///tests/test_phase_trials.py#L1130-L1140), [test_phase_trials.py](file:///tests/test_phase_trials.py#L1144-L1177), [experiment.py](file:///examples/prove-lending/experiment.py#L170-L191)
- **Concrete inputs:**
  1. Replace `read-future` and `ignore-availability` in [subjects.py](file:///examples/prove-lending/subjects.py#L51-L57) with `return "allow"`, and `unknown-as-deny` with `return "allow" if payload["events"] is not None else "deny"`.
     - **Observed behavior (by trace):** `test_fault_controls()` (which tests only one eligible payload where all faults except `always-deny` return `"allow"`) and `test_fault_measurement()` (which checks only `matrix[control["case"], control["fault"]] == control["faulty"]`) still pass, failing to distinguish `read-future` or `ignore-availability` from `always-allow`.
     - **Expected behavior:** Assert contrasting controls per fault (e.g., `read-future` returns `"deny"` on `on-loan/base` or `other-desk/base`; `ignore-availability` returns `"deny"` on `inactive/base` or `eligible/late`; `literal-patron` returns `"deny"` on `inactive/base` and `"allow"` on `eligible/decimal`; `unknown-as-deny` returns `"deny"` on `inactive/base` and `"allow"` on `eligible/base`), including without GND.
  2. Mutate `fault-answers.json` to `{"always-allow": ["deny", "bogus"], ...}` (invalid decision outside `allow`/`deny`/`unknown`).
     - **Observed behavior (by trace):** `freeze_faults()` checks only `answers[matches[0]] != expected or expected == faulty`, so it accepts `"bogus"` and freezes an invalid `fault-plan.json` (and no T1 test exercises `freeze_faults()` on mutated answers or duplicate controls).
     - **Expected behavior:** Validate `faulty in ("allow", "deny", "unknown")` (and distinct non-reference fault names) inside `freeze_faults()`, and exercise its refusal paths in T1.

#### F5 (Low — Standing check on frontmatter parsing): `_fault_bindings` uses raw line-splitting that rejects legal YAML quoted strings/keys and inline comments
- **Location:** [phase_tool.py](file:///skills/phase/process-phase/scripts/phase_tool.py#L2910-L2920)
- **Cause:** `_fault_bindings` scans raw frontmatter lines with `line.startswith("fault_plan_")`, `line.partition(":")`, and `digest.strip()` rather than normalizing YAML scalar quoting/comments.
- **Concrete inputs in `04-CONTEXT.md`:**
  - `fault_plan_EXP-001-trial: "0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef"` (or `'...'`, or trailing `# comment`): `digest.strip()` retains quotes/comment, failing `re.fullmatch("[a-f0-9]{64}", digest)` and returning `"challenge invalid evidence for fault plan bindings"`.
  - `"fault_plan_EXP-001-trial": 0123...`: `line.startswith("fault_plan_")` skips the line silently, leaving the trial unbound (`inadequate_measurement, ..., unbound fault plan`).
- **Caveat:** `parse_frontmatter` is not in the supplied packet, so I could not verify whether the repository's existing frontmatter reader strips YAML quotes/comments itself.

---

### Additional Test-Coverage Observations (Non-blocking; Reader Logic Verified)
- In [test_phase_trials.py](file:///tests/test_phase_trials.py#L1255-L1295), `test_fault_status` does not directly exercise `missing base`, `missing reduction`, an unexecuted C3 observation in `observations.json`, a missing *fault* observation row (`case == "missing"` pops candidate row `(b, "product")`), or a `reference` mismatch isolated from a designated control case. Static tracing of [phase_tool.py](file:///skills/phase/process-phase/scripts/phase_tool.py#L2800-L2992) confirms the reader handles all of these safely (either `inadequate_measurement` or `missing or invalid evidence`, never `supported`).
- `test_fault_budget` ([test_phase_trials.py](file:///tests/test_phase_trials.py#L1180-L1193)) tests `LIMIT`, `SECONDS`, and `crash` in `measure()` but does not run `check --prove` on the truncated trial end-to-end.

---

### Standing Check — Matchers and Patterns Inspected
1. **`_control_file` root-file guard** ([phase_tool.py](file:///skills/phase/process-phase/scripts/phase_tool.py#L2615), called from line 2852): Tested with `validation.json` having `"execution_sha256": null` -> **Finding F1**.
2. **`withheld` summary formatting** ([phase_tool.py](file:///skills/phase/process-phase/scripts/phase_tool.py#L2891-L2893)): Tested with `withheld: [c]` (non-control case) -> **Finding F2**.
3. **`_fault_bindings` line parser** ([phase_tool.py](file:///skills/phase/process-phase/scripts/phase_tool.py#L2910-L2920)): Tested with quoted value `"<64-hex>"`, inline comment `<64-hex> # note`, quoted key `"fault_plan_<trial>"` -> **Finding F5**.
4. **Hardcoded `"ignore-branch"` checks in `_challenge_validation`** ([phase_tool.py](file:///skills/phase/process-phase/scripts/phase_tool.py#L2856), [L2878](file:///skills/phase/process-phase/scripts/phase_tool.py#L2878)): Tested with a generic fixture using `candidate="product"` and faults `bug-a`, `bug-b` (with C3 `observations.json` still carrying `"reference"` and `"ignore-branch"`). Works cleanly; coupling is inherited from C3 `_challenge_execution` (`subjects = ("reference", "ignore-branch")`). **Style / inherited C3 coupling.**
5. **`int(branch) != int(v["desk"])` in `freeze_faults`** ([experiment.py](file:///examples/prove-lending/experiment.py#L189)): Tested with int `1`/`2` and decimal string `"2"`; works on all valid lending identifiers (`oracle`/`checkout` reject non-canonical strings). No breaking legal input.
6. **`m.startswith(f"challenge {trial} {status},")` in `_validation_probe`** ([plugin_parity.py](file:///devtools/plugin_parity.py#L1181)): Matches the probe's own controlled output format consistently with `_challenge_probe`. **Style only; no breaking input.**

---

### What Was Verified (Static Review / Manual Trace)
- **Designated fault detection & scoring:** Traced `_fault_score` and `_challenge_validation` ([phase_tool.py](file:///skills/phase/process-phase/scripts/phase_tool.py#L2821-L2895)): exact designated-case matching against confirmed reference and independent answers, zero credit for wrong-case errors or missing/reference-mismatched rows, withheld view preserving original denominator and reporting `survived` only on nonempty fully agreeing retained controls (`untested` on empty retained set or reference/fault disagreement).
- **Priority, coverage & subject roles:** Traced `_validation_status`, `_challenge_execution`, `_challenge_manifest`, and `check_challenge`: `inadequate_measurement` takes precedence over `product_defect` and `supported` on C2 gaps, missing base/variant coverage, truncation, incomplete reductions, missing observations, reference errors, undetected faults, or missing plan anchor; `supported` requires full agreement, complete coverage, bound plan, and earlier gates passing; advisory mode preserves prior exits; `examples/prove-lending` remains `inadequate_measurement` due to inherited C2 `empty`/`unsupported` gaps.
- **Lending subjects & measurement harness:** Traced all seven faults in [subjects.py](file:///examples/prove-lending/subjects.py#L43-L63) against [fault-controls.json](file:///examples/prove-lending/fault-controls.json) and [fault-answers.json](file:///examples/prove-lending/fault-answers.json) (matching `phase-4-corpus/{controls,answers}.json`), pre-execution freezing, deepcopy isolation, C3 reuse without re-execution, shared 50-case / 30-second budget, and immutability checks in [experiment.py](file:///examples/prove-lending/experiment.py#L170-L278).
- **Compatibility & malformed inputs:** Traced C1–C3 and plain/advisory trial paths (preserved when no validation artifacts or bindings exist), orphan validation artifact handling via `_has_validation`, symlink/encoding/NaN/duplicate-key/unknown-field/stale-hash checks in `_control_file` and `_challenge_validation` (except F1).
- **Installed parity probe & mutations:** Traced `_validation_probe` ([plugin_parity.py](file:///devtools/plugin_parity.py#L1135-L1185)) and both mutations in `test_parity_challenge_validation` ([test_plugin_parity.py](file:///tests/test_plugin_parity.py#L740-L749)); both mutations are caught by the probe.
- **Normative docs & templates:** Checked [trials.md](file:///skills/phase/process-phase/references/trials.md#L143-L182), [discuss.md](file:///skills/phase/process-phase/references/discuss.md#L85-L87), and [PROVE.md](file:///skills/phase/process-phase/templates/PROVE.md#L43-L45) for alignment with spec obligations.

### What Could Not Be Verified
- **Truncated diff files:** `diff.patch` was truncated before `docs/phase.html`, `devtools/plugin_inventory.json`, `devtools/ci_local.sh`, `devtools/release_plugins.py`, `tests/fixtures/plugin-parity/cells.json`, and the generated `plugins/dvtm` / `plugins/dvtp` exports, so those files and pin/inventory/version bumps could not be inspected.
- **Omitted helper & fixture source:** Definitions of `parse_frontmatter`, `split_frontmatter`, `_execution_fields`, `_execution_source`, `_replay_deletions`, `_challenge_digest`, lines 1–1117 of `tests/test_phase_trials.py`, `tests/test_phase_trial_rules.py`, and `examples/prove-lending/{model,inputs,answers}.json` were not included in the packet.
- **Runtime execution:** No shell/execution tool is available in this review environment, so `pytest`, pinned GND 0.7.1 seed 17/29 runs, `build_plugins.py --check`, `components_index.py --check --strict`, and `ci_local.sh parity` were not executed.

VERDICT: CHANGES_REQUESTED
