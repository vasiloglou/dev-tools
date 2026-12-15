### Findings

No findings. No refutation of C6 or T1–T7 was found in the supplied shared source and test diffs.

Non-blocking observations (not findings):
- **Style / boundary note on `_trial_bindings`** (`skills/phase/process-phase/scripts/phase_tool.py:2927-2944`): scoping `inheritance_` matching to `marker = "inheritance_EXP-"` intentionally preserves unrelated frontmatter keys such as `inheritance_notes` and `inheritance_policy`. A mistyped dangling key like `inheritance_exp-001-trial: <64hex>` (wrong case) or `inheritance_001: <64hex>` with no `inheritance.json`/`inherited/` directory in the trial folder is ignored rather than flagged as a bad binding; whenever `inheritance.json` or `inherited/` exists, `_has_import(folder)` (`phase_tool.py:3091-3093`, `3307`) still forces validation and rejects the trial.
- **Test coverage note on local replay proposals during import** (`tests/test_phase_trials.py:1859-1895`): `test_inheritance_verdict` verifies that inherited discrepancies do not emit `replay proposal ` notes under `challenge_replays: propose`, while `test_inheritance_priority` exercises `local="defect"` without `challenge_replays: propose`. Positive emission of local-only replay proposals during an import is verified by code inspection (`phase_tool.py:3131`, `3317-3326`), though not directly asserted in the supplied tests.

---

### What Was Verified

1. **Structured per-obligation inheritance and schema validation (`skills/phase/process-phase/scripts/phase_tool.py:3039-3156`, `3187-3251`)**:
   - `_obligations` (`3039-3056`) validates shared requested and manifest obligation schemas: nonempty list, exact keys (`id`, `rule_sha256`, `scope`, `dependencies`, `required`), non-blank unique `id`, nonempty `scope` dict with non-blank keys, exact 5 dependency keys (`model`, `generator`, `adapter`, `decisions`, `gnd`), lowercase 64-hex digests, and nonempty unique non-blank `required` variant names.
   - `_scope_changes`, `_unknown_dimension`, and `_scope_match` (`3059-3088`):
     - `target["scope"]` with `None` at any nesting depth (dict/list) always returns `"unknown"`, even when absent from `source`.
     - Absent `source` with known target scope returns `"untested"`.
     - `source["scope"]` with `None` at any depth returns `"unknown"`.
     - Differences in `rule_sha256`, `set(required)` (order-insensitive), `dependencies.*`, or `scope.*` return `"changed"` with sorted differing field names.
     - Comparing values via `_challenge_digest` keeps JSON object key order immaterial, preserves array order, and keeps `bool` / `int` / `float` / `str` distinct (e.g., `1` vs `True` vs `1.0`).
   - `_challenge_manifest` (`3187-3251`) reuses `_obligations` and exports validated obligations via optional `details` without introducing a second verdict calculator.

2. **Local and source isolation, trust boundaries, and missing/defective evidence (`phase_tool.py:3091-3156`, `3289-3337`, `3384-3387`)**:
   - `_challenge_inheritance` (`3096-3156`) enforces `version == 1` (`type is int`), `report["trial"] == folder.name`, canonical earlier numeric `source.phase` (`phase_key(previous) < phase_key(phase)`), valid `TRIAL_ID`, lowercase 40- or 64-hex `revision`, real non-symlink directories (`trial_directory` for `inherited` and `inherited/<trial>`), no nested imports (`not _has_import(snapshot)`), and exact raw SHA-256 verification of `challenge.json`, `validation.json`, and `fault-plan.json`.
   - Re-judges the full prior snapshot via `_challenge_manifest(snapshot, trial, meta["plan_sha256"], details=prior)` (with `proposals=None`, so inherited discrepancies cannot emit replay proposals). Transitive linkage across `challenge.json` → `manifest.json` / `execution.json` → `validation.json` → `fault-plan.json` / `fault-observations.json` was traced through `_challenge_manifest`, `_challenge_execution`, and `_challenge_validation`.
   - Verifies each requested row's `source_sha256` against canonical `{source: meta, obligation: old}` when `id` is in `prior` and `None` when absent, defeating row swaps, substituted source digests, and unpinned new rows even if the outer CONTEXT pin is recomputed.
   - Any local C2–C4 artifact (file or symlink) or `local_pin` triggers full local `_challenge_manifest(folder, folder.name, local_pin, proposals=proposals, details=local)` and requires every locally measured obligation to be in `requested` with `_scope_match(observed, requested[name]) == "covered"` (blocking unrelated, conflicting, or unknown-target local evidence). Raising `ValueError` skips the `else` block in `check_challenge` (`3324-3330`), preventing proposals from invalid local trials from being emitted.
   - `check_challenge` (`3289-3337`) isolates invalid bindings per trial, checks kept/closed/answered/unchanged-conclusions facts for importing trials even in advisory mode, rejects importing trials with bad `fault_plan_` or missing `inheritance_` bindings, and preserves exit 0 with diagnostics in advisory mode vs exit 1 in required mode.
   - `check_prove` (`3384-3387`) catches orphan `inheritance_EXP-...` bindings even on non-`prove_format: 2` documents.

3. **Verdict priority and mixed methods (`phase_tool.py:3138-3156`, `3289-3337`; `tests/test_phase_trials.py:1699-1950`)**:
   - Verified all 9 `(source status, local status)` combinations for both disjoint (`A` reused, `B` local) and overlapping (`A` in both) obligations:
     - Inadequate source downgrades matching `"covered"` to `"untested"`, with `reused=0` and `name` remaining unless adequately discharged locally.
     - Any missing coverage, unknown target scope, or inadequate applicable measurement populates `remaining` and forces `inadequate_measurement` over `product_defect` via shared `_measurement_verdict(not remaining, defect)`.
     - Source `product_defect` stays visible whenever `reused > 0` (`defect = local_status == "product_defect" or (reused and status == "product_defect")`); unrelated local success cannot clear an unmeasured obligation or prior defect on matching scope.
   - Verified T1–T5 test coverage in `tests/test_phase_trials.py` (`test_inheritance_corpus`, 36-case `test_inheritance_invalid`, 15-case `test_inheritance_verdict` including `codex`/`claude` synced tools, `prior` claim controls, and `mixed` plain+importing methods, `test_inheritance_priority`, `test_inheritance_absent`, and `test_inheritance_dimensions`).

4. **Offline example, documentation, parity, and historical checks**:
   - `examples/prove-lending/walkthrough.py:1-198`, `examples/prove-lending/README.md:1-84`, and `tests/test_plugins.py:1441-1478`: verified fresh-project creation and occupied-destination refusal (`work.mkdir()`), Git-only `PATH` for plain registrations, seeds 17 and 29, 7/7 and withheld 6/7 checks, `ignore-branch` failure before `--approve-demo`, explicit review boundary and unchanged-tree check before locking, exact lock verification and altered-copy refusal, re-approval refusal preserving exact lock bytes, and phase 05 inheritance verifying `checkout=untested` / `inadequate_measurement` (exit 1) without re-executing subjects across both `dvtm` and `dvtp`.
   - `devtools/plugin_parity.py:1184-1220` and `tests/test_plugin_parity.py:746-781`: verified `_inheritance_probe` tests complete reuse (`checkout=covered`, exit 0), expanded scope (`checkout=changed`, exit 1), and corrupted row link (`invalid evidence`, exit 1) on both providers, and mutation tests kill both `_scope_changes` and `source_sha256` bypasses as well as verifying shared `_measurement_verdict` priority reuse.
   - `skills/phase/process-phase/references/discuss.md:106-110`, `references/trials.md:224-281`, and `templates/PROVE.md:48-52`: verified alignment with `phase_tool.py`, rationale for why copying earlier method rows misstates coverage, and absence of domain-specific (borrower/branch/lending) semantics in shared skill additions.
   - Two historical checks in `tests/test_plugins.py`:
     - `test_paired_catalog` (`1108`): updates expected `len(inventory["shared"])` from `179` to `180` while preserving `executable == 7`, empty `transitional` maps, and exact asset-set equality.
     - `test_paired_invocation` (`1147-1158`): strengthens the protocol check from `body.endswith(protocol)` to exact `body == build_plugins.skill_parts(baseline, side, path)[2]` against commit `378d6ef2c65a084f0ba29c4567e9121f95cb23eb` via `git --no-replace-objects cat-file blob`, while preserving the original header, `allowed-tools`, and `implicit_invocation` checks.

5. **Standing check (matchers and concrete inputs tried)**:
   - `_trial_bindings` (`phase_tool.py:2931-2939`): checked plain keys, single- and double-quoted keys with spaces/tabs before `:`, trailing `# comment` (with and without internal colons), single/double-quoted values, mismatched key or value quotes, colon inside quoted key (`'inheritance_EXP-001-trial:x': <hex>`), missing colon, uppercase hex, triple duplicate bindings, indented nested YAML keys, `#` comment lines, and unrelated keys (`inheritance_notes: previous result`, `inheritance_policy: unchanged`). All behaved as specified without bypasses.
   - `_obligations` (`phase_tool.py:3050`) and `_challenge_inheritance` (`3102-3104`): checked `re.fullmatch("[0-9a-f]{64}", v)`, `re.fullmatch(r"[a-f0-9]{40}(?:[a-f0-9]{24})?", meta["revision"])`, and `re.fullmatch(PHASE_ID, previous)` against uppercase hex, trailing `\n`, non-canonical phase `"4"`, equal/future phases, and non-string values (`None`, `int`, `list`). All fail closed.
   - `walkthrough.py` (`102-107`, `117`): checked `removeprefix("replay proposal ")` against `phase_tool.py`'s exact JSON note format and `endswith("AssertionError: expected deny, observed allow\n")` against the bundled demo regression.

---

### What Could Not Be Verified

- **Truncated `diff.patch`**: `.planning/milestones/prove-experiments/notes/reviews/phase-6-r1/diff.patch` was truncated after `.devtools/components/receipts/db3dcc194ea8480ba40b4f593b1d5a24.json` (5,994,669 bytes omitted), so the following artifacts were not present to inspect:
  - Regenerated plugin copies (`plugins/dvtp/`, `plugins/dvtm/`) and plugin version bump.
  - `devtools/plugin_inventory.json` (including which asset accounts for the 179 → 180 shared count), `devtools/ci_local.sh`, `devtools/release_plugins.py`, and `tests/fixtures/plugin-parity/cells.json`.
  - `docs/phase.html`.
  - `.planning/milestones/prove-experiments/notes/phase-6-corpus/` (`README.md`, `controls.json`, `answers.json` for T1's 12 corpus rows).
  - Pre-existing/supporting files under `examples/prove-lending/` (`model.json`, `generate.py`, `experiment.py`, `regression/*`) and `tests/test_phase_trial_rules.py`.
- **Unincluded helper definitions in `phase_tool.py`**: `TRIAL_ID`, `PHASE_ID`, `norm_phase`, `phase_key`, `trial_directory`, `_challenge_digest`, `_execution_require`, `_execution_fields`, `_execution_source`, `_replay_deletions`, and `Planning.__init__` (specifically whether `--root` is resolved for symlinked temp paths such as macOS `/var` → `/private/var` in `fixture_files`).
- **Git history and test execution**: no repository/shell execution was available, so pytest suites, `build_plugins.py --check`, `components_index.py --check --strict`, `ci_local.sh parity`, clean reproduction of historical failures on `522f4c4d`, preservation of `test_paired_first_transition`, and the blob contents of baseline `378d6ef2c65a084f0ba29c4567e9121f95cb23eb` could not be independently executed or checked.

VERDICT: APPROVE
