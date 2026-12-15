### Findings

#### F1. `_challenge_manifest` accepts contradicting GND sidecars, boolean sidecar seeds, and factless populations (Refutes T1, T4)
- **Where**: `skills/phase/process-phase/scripts/phase_tool.py:2776-2785` (and duplicated in `plugins/dvtm/skills/process-phase/scripts/phase_tool.py`, `plugins/dvtm/skills/process-roadmap-phase/scripts/phase_tool.py`, `plugins/dvtp/skills/process-phase/scripts/phase_tool.py`)
- **Defect**: For `origin == "generated"`, `_challenge_manifest` already inspects GND sidecar and population fields, but:
  1. Only checks `case["constraint"] in meta["expectations"]` without checking `isinstance(meta["expectations"], dict)`, without verifying `meta["expectations"][case["constraint"]]["expected_verdict"] == ("fail" if kind == "violating" else "pass")`, and for `violating` without verifying `meta["target"] == case["constraint"]` and `meta["isolation_verified"] is True`.
  2. Checks `meta["baseline_seed" if kind == "violating" else "seed"] == seed` without `type(...) is int`, even though `manifest["seed"]` permits `0` and `1` (in Python `False == 0` and `True == 1`).
  3. Checks `pop["population"]["label"] == kind` without checking that `pop` contains a nonempty `"facts"` dict.
- **Concrete input**:
  - `manifest.json` with `"seed": 0` and one generated case (`"origin": "generated"`, `"class": "violating"`, `"constraint": "fact_types[held].constraints[0]"`) with valid hashes and derived `id`.
  - `violating.json`: `{"population": {"label": "violating"}}` (no `"facts"`).
  - `violating.meta.json`: `{"population_sha256": "<sha>", "class": "violating", "baseline_seed": false, "expectations": {"fact_types[held].constraints[0]": {"expected_verdict": "pass"}}, "isolation_verified": false, "target": "other"}` (or `"expectations": ["fact_types[held].constraints[0]"]`).
- **Actual**: `_challenge_manifest` accepts the evidence and reports `inadequate_measurement, 1 cases, 1 generated, ...` (exit 0 in advisory mode).
- **Expected**: Raise `ValueError` and report `challenge <trial> missing or invalid evidence` (exit 1 in `required` mode).

#### F2. `examples/prove-lending/generate.py` checks global branch count on a single copy instead of grouping facts by copy (Violates §6 and standing check)
- **Where**: `examples/prove-lending/generate.py:47-61` (and test gap in `tests/test_phase_trials.py:733-744`)
- **Defect**: Spec §6 states *"A copy belongs to at most one branch. A branch can hold many copies. ... Check the actual grouped facts independently for a duplicated copy with different branches."* Instead of grouping `rows` by `r["copy"]`, `population()` rejects any population with more than one copy (`len({r["copy"] for r in rows}) != 1`) and then tests `len({r["branch"] for r in rows}) > 1` globally—fitted to the single-copy fixture output rather than the model's uniqueness relation. Additionally, `test_challenge_generation_failure` (`fault == "wrong"`, `tests/test_phase_trials.py:733-744`) writes `meta.write_text("{}")` (never testing a valid sidecar) and only tests `conforming`-with-duplicate, never `violating`-without-duplicate.
- **Concrete inputs**:
  - Legal conforming population (one branch holding two copies): `{"population": {"label": "conforming"}, "facts": {"held": [{"copy": 1, "branch": 1}, {"copy": 2, "branch": 1}]}}` with a valid conforming sidecar.
  - Legal violating population (copy 1 duplicated across branches 1 and 2, copy 2 at branch 3): `{"population": {"label": "violating"}, "facts": {"held": [{"copy": 1, "branch": 1}, {"copy": 1, "branch": 2}, {"copy": 2, "branch": 3}]}}` with a valid violating sidecar.
- **Actual**: Both raise `ValueError("expected one copy")`.
- **Expected**: Independently group `held` facts by `copy` to verify whether any copy has `> 1` distinct `branch`, separate from any single-copy checkout projection.

#### F3. `check_challenge` emits spurious notes on unselected format-2 phases with mixed method rows and skips supplied `challenge.json` in advisory mode (Refutes T6 / advisory behavior)
- **Where**: `skills/phase/process-phase/scripts/phase_tool.py:2830-2856` (and plugin copies)
- **Defect**: `if not home or not methods or len(facts.get("method_inside_home", [])) != len(methods):` appends `"challenge needs a registered method inside the trial home"` and skips the per-trial loop; line 2854 then flushes `messages` into `notes` whenever `settings or facts.get("method_inside_home")` is truthy.
- **Concrete input**:
  - Unselected format-2 phase (`04-CONTEXT.md` has `prove_format: 2`, `trial_home: trials/04`, no `challenge:` key) whose §5 Method record has two rows: row 1 cites a registered trial inside `trials/04`, and row 2 cites a non-trial asset outside `trials/04` (so `len(facts["method_inside_home"]) == 1 != len(methods) == 2`, while `facts["method_inside_home"]` is truthy).
- **Actual**:
  1. When row 1 has no `challenge.json`, `check --prove 04` emits the spurious note `"challenge needs a registered method inside the trial home"` despite challenges being unselected and absent.
  2. When row 1 *does* supply a `challenge.json`, advisory mode never reads or reports it at all because line 2830 short-circuits before the `else:` loop.
- **Expected**: Unselected phases with no `challenge.json` emit no challenge notes; advisory mode inspects supplied `challenge.json` on valid trial-home rows without being suppressed by unrelated method rows.

#### F4. Installed plugin parity probe never exercises a valid frozen challenge manifest or `inadequate_measurement` (Gap in T7)
- **Where**: `devtools/plugin_parity.py:1084-1099` and `tests/test_plugin_parity.py:686-696`
- **Defect**: `Probes._claim_controls` only writes `save("challenge.json", {})`, which immediately fails `fields(report, ...)` on line 2746 of `phase_tool.py`. Thus both installed plugins (`dvtm` and `dvtp`) only observe `challenge <trial> missing or invalid evidence`, never `_challenge_manifest` validation of `manifest.json` / `challenge-inputs.json` / `challenge-expectations.json` or the `inadequate_measurement` reporting path.
- **Concrete input / mutation**: Replacing `_challenge_manifest` body after `fields(report, ...)` with `raise ValueError` (or breaking `_challenge_digest` / `inadequate_measurement` formatting) would still pass both `devtools/plugin_parity.py` and `tests/test_plugin_parity.py::test_parity_challenge` on both providers.
- **Actual**: Parity probe passes without executing valid-manifest validation in either installed plugin.
- **Expected**: Probe both a valid frozen challenge (`inadequate_measurement`, advisory exit 0 / required exit 1) and an invalid/missing challenge in both installed plugins.

#### F5. `generate.py` writes `run.json` (`truncated: false`) and partial artifacts before checking overwrite of `challenge.json` (Refutes T4 overwrite atomicity)
- **Where**: `examples/prove-lending/generate.py:110-145`
- **Defect**: `save(out / "challenge.json", canonical(report))` runs on line 144 *outside* the `try:` block and *after* `save(out / "run.json", ... truncated=False)` on lines 142-143.
- **Concrete input**: An existing trial directory `out` that already contains `challenge.json` (and no `challenge-model.json`).
- **Actual**: `generate()` writes `challenge-model.json`, `raw-conforming/`, `conforming.*`, `raw-violating/`, `violating.*`, `manifest.json`, `challenge-inputs.json`, `challenge-expectations.json`, and `run.json` with `"truncated": false`, and then raises `FileExistsError` on `challenge.json`, leaving `run.json` falsely claiming a completed non-truncated run beside the old `challenge.json`.
- **Expected**: Refuse pre-existing target files before writing (or write `challenge.json` before marking `run.json` as `truncated: false`).

---

### Style / Standing-Check Observations (no confirmed breaking input in packet)
- `skills/phase/process-phase/scripts/phase_tool.py:2823`: `re.match(r"^challenge\s*:", line)` matches raw frontmatter lines alongside `parse_frontmatter(text)` (duplicate matcher over frontmatter). Tested conceptually against duplicate keys (`challenge: advisory` + `challenge : required` -> caught), indented keys (`  challenge: required`), and multiline block scalars (`note: |\n  challenge: advisory`)—labeled **style / unverified** because `split_frontmatter` and `parse_frontmatter` are not in the supplied packet.
- `skills/phase/process-phase/scripts/phase_tool.py:2615`: literal filename check `name == "challenge.json" and expected is None` inside `_control_file`. Checked: deliberately restricts digestless reads to the root `challenge.json` while keeping child digests mandatory. **Style** only.
- `examples/prove-lending/generate.py:112`: `len(required) - 2 > LIMIT` hardcodes `- 2` for the two uncovered variants (`empty`, `unsupported`). **Style** (brittle if uncovered variants change).
- `examples/prove-lending/generate.py:115`: literal branch `member=[2 if name == "other-desk" else 1, 1]` inside the fictional example's anchor builder. **Style** (scoped to the 9 fixed anchors in `inputs.json`).
- `skills/phase/process-phase/scripts/phase_tool.py:2742`: `re.fullmatch("[0-9a-f]{64}", value)`—exact grammar of a lowercase SHA-256 hex digest; checked against uppercase hex, 63 chars, and trailing newline (`"a"*64 + "\n"`), all properly rejected. Appropriate matcher.
- `tests/test_phase_trials.py:706-708` and `608-615`: tests check `"2 cases"` / `"0 cases"` / `"13 cases"`, but do not explicitly assert `"0 generated"` (T3 authored-no-synthesis-credit) or `"2 generated"` / uncovered variant counts/reasons in the prove output, nor `challenge: required` exit 1 on the generated lending corpus; and `boundary`/`late` outcomes are only asserted inside the GND-skipped `test_challenge_replay` rather than `test_challenge_decisions`.

---

### What I Verified
- **Decision table & anchors (T2)**: Checked `decide()` in `examples/prove-lending/generate.py:30-34` across all 27 `(True, False, None)^3` inputs (`False` -> `deny`, all `True` -> `allow`, else `unknown`). Verified all 9 anchor pairs in `examples/prove-lending/{inputs,answers}.json` match `.planning/milestones/prove-experiments/notes/phase-2-corpus/{inputs,answers}.json` (identical git blob hashes `3a0c44ad` and `ce5562f4`) and match `decide()`. Verified `boundary` (`activation=10`, `loan_end=10` -> `allow`), `late` (`activation=11` -> `deny`), `conforming` (`allow`), and `violating` (`unknown`).
- **Canonical hashing & stable IDs (C2, T1, T4)**: Verified `_challenge_digest` (`phase_tool.py:2725-2727`) and `canonical` (`generate.py:15-17`) both use sorted keys, compact separators, `ensure_ascii=False`, `allow_nan=False`, UTF-8 bytes, and lowercase SHA-256, excluding `population_sha256`, `sidecar_sha256`, timestamps, and paths from case IDs while binding `origin`, `input_sha256`, `obligation`, `variant`, `seed`, and `dependencies` (and `class`/`constraint` for generated cases).
- **Malformed file & schema checks (T4, T5)**: Verified `_control_file` rejects symlinks, directories, hash mismatches, invalid UTF-8, duplicate JSON keys (`object_pairs_hook=unique`), non-finite numbers (`NaN`/`Infinity`), and lone UTF-16 surrogates (via `.encode()`). Verified `_challenge_manifest` rejects unknown/missing fields, non-int/boolean `version`/`seed`/`count`/`denominator`, mismatched `trial`, duplicate/foreign cases, missing/extra labels, swapped post-freeze expectations (via `expectations_sha256`), and missing/duplicate `uncovered` entries. Verified `check_challenge` rejects duplicate or unknown `challenge:` modes with exit 1 and reports `inadequate_measurement` (exit 0 advisory, exit 1 required) for valid unexecuted corpora.
- **General skill boundary & docs**: Verified lending policy stays under `examples/prove-lending/` and tests, while `skills/phase/process-phase/` stays general. Verified `references/trials.md`, `references/discuss.md`, `templates/PROVE.md`, and `docs/phase.html` document the matched-pair limitation, coverage/uncovered counts, mode semantics, and `inadequate_measurement`.
- **Cross-file consistency in packet**: Verified `skills/phase/process-phase/scripts/phase_tool.py` matches the three visible plugin copies (`plugins/dvtm/skills/process-phase/`, `plugins/dvtm/skills/process-roadmap-phase/`, `plugins/dvtp/skills/process-phase/`), `PLUGIN_VERSION` and both `plugin.json` files bumped `0.2.23` -> `0.2.24`, both `phase_tool.sha256` files match (`71d30cf9...`), and the pinned SHA-256 values for `plugin_parity.py` (`23d95fb2...`) and `cells.json` (`cc5d712c...`) match across `plugin_parity.py`, `ci_local.sh`, and `release_plugins.py`.

---

### What I Could Not Verify
- **Runtime execution**: No command/test execution was possible from the packet alone (`pytest`, `gnd synth` 0.7.1 determinism/replay for T1, `build_plugins.py --check`, `components_index.py --check --strict`, `ci_local.sh parity`, reachability checks).
- **Truncated diff tail**: `diff.patch` was truncated after 5,444,090 bytes, so `plugins/dvtp/skills/process-roadmap-phase/*`, `tests/fixtures/plugin-parity/cells.json`, `.claude-plugin/marketplace.json`, and any remaining files after that offset could not be inspected.
- **Unchanged/surrounding repository code outside diff hunks**:
  - `split_frontmatter`, `parse_frontmatter`, `trial_home`, `trial_directory`, `trial_facts` (notably whether `facts["method_inside_home"]` deduplicates by trial ID, which would also break `len(facts["method_inside_home"]) != len(methods)` at `phase_tool.py:2830` whenever two method rows cite the same trial).
  - Existing tests (`tests/test_phase_trial_rules.py`, `tests/test_sync.py`, earlier parts of `tests/test_phase_trials.py` and `tests/test_plugin_parity.py`) for full T6 regression coverage.
  - Exact byte SHA-256 of full files (`devtools/plugin_parity.py`, `tests/fixtures/plugin-parity/cells.json`, `phase_tool.py`) and actual GND 0.7.1 commit pin verification (`generate.py` hardcodes `PIN` rather than verifying the `gnd` binary's revision beyond `gnd_version == "0.7.1"` and `generator_version == "gnd-synth/1"`).

VERDICT: CHANGES_REQUESTED
