### Verification of the two repairs

1. **Proof template reference to Specify** — **Verified.** `skills/phase/process-phase/templates/PROVE.md` (lines 43–46) now instructs reviewers to follow `references/specify.md` for review and lock order alongside the existing `references/trials.md` reference (line 36). `tests/test_phase_trials.py` (`test_promotion_guidance`, lines 1679–1686) asserts both references are present in the shared template and all four generated plugin skill templates.
2. **Exact flat key recognition in legacy and registered trials** — **Partially repaired; one breaking input remains (F1 below).** `_replay_settings` (`skills/phase/process-phase/scripts/phase_tool.py`, lines 3142–3144) and `check_prove` (lines 3253–3254) now reject unquoted/quoted prefix keys using non-colon separators (such as `challenge_replays-note`, `'challenge_replays-note'`, `"challenge_replays.meta"`, `challenge_replays/other`) and validate `challenge_replays` in both legacy (`prove_format != "2"`) and registered phases, while catching mismatched quotes like `'challenge_replays": propose`. However, the matcher still misclassifies a valid quoted YAML key containing a colon immediately after `challenge_replays`.

---

### Findings

**F1. `_replay_settings` misclassifies valid quoted frontmatter keys containing a colon after `challenge_replays` (`skills/phase/process-phase/scripts/phase_tool.py`, lines 3142–3144, 3158–3161, 3253–3254)**

In `_replay_settings(front)`:
```python
return [line for line in front or [] if re.match(r"""^['"]?challenge_replays['"]?\s*(?::|$)""", line)]
```
Because both `['"]?` quantifiers are independently optional, a quoted YAML mapping key whose name contains a colon right after `challenge_replays` matches the opening quote, `challenge_replays`, empty closing quote, optional whitespace, and the colon *inside* the quoted key.

- **Concrete legal input** (in `04-CONTEXT.md` frontmatter, in either a legacy `prove_format != "2"` phase or a registered `prove_format: 2` phase):
  ```yaml
  ---
  "challenge_replays:note": reviewed
  ---
  ```
  (The same occurs for `'challenge_replays:note': reviewed` or `"challenge_replays :note": reviewed`.)
- **Actual behavior:** `_replay_settings` returns `['"challenge_replays:note": reviewed']`. In `check_prove` (lines 3253–3254) this invokes `check_challenge` even for legacy phases; in `check_challenge` (lines 3158–3161), `re.fullmatch` fails and returns `[issue(location, 0, "prove", "challenge_replays needs one propose setting")]`, causing `check --prove 04` to exit 1 and (in registered phases) aborting before validating trials or emitting proposals from an accompanying valid `challenge_replays: propose` line.
- **Expected behavior:** `"challenge_replays:note"` is an unrelated flat YAML key, not `challenge_replays` and not malformed quoting. `_replay_settings` should return `[]` and `check --prove 04` should ignore the line and preserve existing exits/proposals.
- **Fix direction:** Distinguish a well-formed quoted key first (e.g., if a line matches `^(['"])((?:(?!\1).)*)\1\s*(?::|$)`, select it only when group 2 equals `"challenge_replays"`), and only apply the malformed-quote fallback when the line does not begin with a properly closed quoted key.

---

### What was verified

- **Trial isolation & staging (`skills/phase/process-phase/scripts/phase_tool.py`, lines 3172–3202; `tests/test_phase_trials.py`, lines 1567–1647):**
  - Proposals are staged in a fresh local `proposals = []` list per trial, populated at the end of `_challenge_manifest` (lines 3135–3138) only after manifest, execution, deletion replay, and optional C4 validation (`_challenge_validation`, `_validation_status`) all succeed, and emitted into `notes` only in the `else:` branch of `check_challenge` (lines 3195–3197).
  - Invalid `fault_plan_<trial>` bindings exclude only that trial (`trial not in invalid`, line 3190); malformed, unkept, or foreign trials cannot supply proposals and do not discard proposals from unrelated valid trials (checked in `test_promotion_controls` cases `"mixed"`, `"foreign"`, `"unkept"`, `"validation"`, `"stale"`, `"source"`).
- **Selection rules & prior exits (`phase_tool.py`, lines 2996–3013, 3158–3209; T1, T2, T6):**
  - `candidates[pair] = row` requires `not report["truncated"]`, `row["subject"] != "reference"`, and `pairs.get((key, "reference")) == answers[key]`, plus prior verification that `pair in failures`, `row["expected"] == answers[key]`, `row["observed"] == failures[pair]`, and `_challenge_digest(_replay_deletions(...)) == _challenge_digest(row["reduced"])`.
  - Truncated runs, incomplete reductions (which require `report["truncated"]`), missing or disagreeing reference observations, matching observations, and C4 `fault-observations.json` rows (loaded after the reductions loop) are excluded.
  - Zero-deletion replays (`transformations: []`) and coverage gaps elsewhere do not erase a verified discrepancy, and distinct variations with identical reduced payloads retain separate `(variation_id, subject)` entries.
  - Absent `challenge_replays` preserves existing output (`proposals = None`); prior exits in advisory, required, and `claim_controls: required` (`"prior"`) modes are preserved while `notes` still carries proposals on `CHECK_FAILED`.
- **Deterministic provenance & hash links (`phase_tool.py`, lines 2947–2957, 3135–3138, 3195–3197; T1):**
  - `_replay_proposal` binds `version`, `trial`, `seed`, `obligation`, `rule_sha256`, C2 `dependencies`, raw file digests (`manifest_sha256`, `variations_sha256`, `adapter_sha256`, `subjects_sha256`, `reductions_sha256`, `expectations_sha256`), canonical `_challenge_digest` values (`replay_sha256`, `expected_sha256`), and full `replay` dict, omitting wall time (`execution["seconds"]`).
  - Proposals are ordered by `(trial, variation_id, subject)` via `sorted(trials)` and `sorted(execution.get("candidates", {}).items())`.
  - `test_promotion_replay` (lines 1435–1484) independently recomputes every field and digest on seeds 17 and 29 against `phase-5-corpus/controls.json` and `answers.json`, checks repeat-read determinism, and verifies trial file hashes remain unchanged.
- **Fixture comparison, red/green regression, and lock behavior (`examples/prove-lending/regression/*`, `phase_tool.py` `check_testlock`/`cmd_testlock`, `tests/test_phase_trials.py` `exercise_promotion_lock`, lines 1487–1564; T3, T4, T5):**
  - `review.py` parses with `object_pairs_hook=unique` and `allow_nan=False`, comparing canonical compact sorted JSON against fresh `check --prove` `data.notes` (consistent with `check_challenge` line 3196 even for non-ASCII Unicode, as both use `json.dumps(..., sort_keys=True, separators=(",", ":"))` with default `ensure_ascii=True`). Rejects an edited expected label even with refreshed `expected_sha256` and `replay_sha256`.
  - `test_checkout.py` and `p04_helpers.py` pass only input `payload` to `checkout(payload, ignore_branch=...)`, refuse unknown/missing `CHECKOUT_SUBJECT`, assert red (`expected deny, observed allow`) on `ignore-branch`, green on `reference` with identical locked bytes, and include a same-desk contrast (`allow`) that rejects unconditional denial (verified by hand against `subjects.py` and `phase-5-corpus/`).
  - `exercise_promotion_lock` verifies normal initial `testlock --phase 04 --write --fixture tests/fixtures/p04_replay`, `check --testlock 04` exit 0, exit 1 on separate edits to locked expectation, replay, manifest link, generator, adapter, helper, test, removed fixture, and extra fixture, exit 0 after restoration, refusal on repeated `--write` (`LOCK_EXISTS`) and `--relock` without `--dec` (`NEEDS_DEC`), and unchanged lock bytes.
- **Parity probe & mutation tests (`devtools/plugin_parity.py`, lines 1106, 1125, 1188, 1215–1246; `tests/test_plugin_parity.py`, lines 752–764; T7):**
  - `_promotion_probe` checks single proposal extraction, `replay`, `expected_sha256`, `replay_sha256`, `manifest_sha256`, `adapter_sha256`, initial `testlock --write --fixture`, clean `check --testlock`, and detection of `"locked fixture modified"` after relabeling.
  - `test_parity_challenge_promotion` mutates both proposal binding (`expected_sha256`) and fixture lock comparison (`locked_fx[path] != current_fx[path]`) across both providers (`SIDES`) and requires exit 1 with `"promotion"` in stderr.
- **Shared skill wording (`skills/phase/process-phase/references/trials.md`, lines 188–223; `references/specify.md`, lines 74–90; `templates/PROVE.md`, lines 43–46):**
  - General workflow prose with no lending/branch-specific leakage; explains why identical reduced payloads preserve separate source identities; documents proposal schema, exclusion rules, independent human review, and Specify lock order.
- **Standing check — matchers tested:**
  - `phase_tool.py:3144` `_replay_settings` regex `^['"]?challenge_replays['"]?\s*(?::|$)`: tested `challenge_replays: propose`, `challenge_replays : propose`, `'challenge_replays': "propose"`, `'challenge_replays": propose`, `challenge_replays': propose`, `challenge_replays:`, `challenge_replays`, `challenge_replays-note: reviewed`, `'challenge_replays-note': reviewed`, `"challenge_replays.meta": reviewed`, `"challenge_replays ": reviewed`, `"challenge_replays:note": reviewed` (**broke — F1**), `'challenge_replays:note': reviewed` (**broke — F1**), indented `  challenge_replays: write`.
  - `phase_tool.py:3160` validation regex `(['"]?)challenge_replays\1\s*:\s*(['"]?)propose\2(?:\s+#.*)?\s*`: tested `challenge_replays: propose`, `challenge_replays: propose   `, `challenge_replays: propose\t# note`, `'challenge_replays': "propose" # note`, `challenge_replays: propose#notcomment` (rejected), `challenge_replays: PROPOSE` (rejected), `'challenge_replays": propose` (rejected), `challenge_replays: "propose'` (rejected).
  - `review.py:14,20` string match `"replay proposal " + canonical(candidate)`: tested key reordering, pretty-printed candidate JSON, duplicate keys, non-ASCII Unicode (`"café"`), `NaN`, edited label with recomputed digests, and missing/duplicate notes.
  - `plugin_parity.py:1224` `context.read_text().replace("challenge: required", "challenge_replays: propose")` and `n[len("replay proposal "):]`: scoped to the controlled parity probe fixture; no breaking input found.

---

### What could not be verified

- **Truncated packet contents:** `.planning/milestones/prove-experiments/notes/reviews/phase-5-r2/diff.patch` was truncated after ~6.5 MB, so the following were not present in the supplied text and could not be inspected:
  - `docs/phase.html` updates for proposal and approval boundaries.
  - `devtools/ci_local.sh`, `devtools/release_plugins.py`, `devtools/plugin_inventory.json`, transitional maps, and `tests/fixtures/plugin-parity/cells.json` (and whether `CASE_SHA256` matches `cells.json`).
  - Generated plugin deliveries under `plugins/dvtm/` and `plugins/dvtp/` (scripts, references, templates, and `PLUGIN_VERSION`).
  - Full pre-hunk context of `Probes.phase_tool` / `challenge()` / `_execution_probe` in `devtools/plugin_parity.py`.
- **Unmodified referenced test files:** `tests/test_phase_trial_rules.py` (paid trial compatibility in T6) and `tests/test_tools.py` (legacy lock tests in T5) were not included in the packet.
- **Runtime execution:** No shell or Python execution tools are available in this review environment, so pytest suites, GND 0.7.1 synthesis/measurement, `build_plugins.py --check`, `components_index.py --check --strict`, and `devtools/ci_local.sh parity` were not executed.

VERDICT: CHANGES_REQUESTED
