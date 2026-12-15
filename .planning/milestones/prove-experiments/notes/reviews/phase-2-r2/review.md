### Findings

No findings.

*(Style / non-blocking observations only — no breaking input against C2 or T1–T7: in `examples/prove-lending/generate.py` line 91, `seed not in (17, 29)` accepts float `17.0` despite the `seed: int` annotation, and line 61 uses `!=` rather than `type(...) is not int`; `_challenge_manifest` in `phase_tool.py` rejects non-`int` seeds, and the CLI uses `type=int`. Also `test_challenge_conflict` in `tests/test_phase_trials.py` lines 836–842 is marked `skipif(not GND)` even though the pre-write `targets` check raises `FileExistsError` before `gnd` is invoked.)*

---

### Repairs Verified for Prior Round 1 Findings

1. **Contradictory GND sidecars and missing facts**: Repaired in `skills/phase/process-phase/scripts/phase_tool.py` (`_challenge_manifest`, lines 2773–2795). For generated cases, the reader now checks that `pop["facts"]` is a dict with at least one non-empty list and only lists of non-empty dicts, checks `type(source_seed) is int and source_seed == seed` (preventing `bool`/`int` confusion such as `False == 0`), requires `meta["target"] == constraint` and `meta["isolation_verified"] is True` for violating cases, and requires `isinstance(meta["expectations"], dict)` with `meta["expectations"][constraint]["expected_verdict"] == ("fail" if kind == "violating" else "pass")`. Covered by `test_challenge_sidecar` (`tests/test_phase_trials.py`, lines 759–792) across `target`, `isolation`, `verdict`, `seed`, `facts`, `list`, and `all`.
2. **Grouping copies by branch**: Repaired in `examples/prove-lending/generate.py` (`checkout` and `population`, lines 37–65). `population` now validates integer types (`type(...) is not int`), groups rows by `copy` into sets of `branch` values, rejects empty populations, computes `duplicates = [copy for copy, desks in groups.items() if len(desks) > 1]`, verifies `bool(duplicates) == (kind == "violating")`, and passes `copy=min(duplicates or groups)` to `checkout`, which filters `branches` to that copy and uses `desk = min(branches)`. Covered by `test_challenge_grouping` (`tests/test_phase_trials.py`, lines 795–817) for multi-copy conforming and violating cases plus a false-violating rejection.
3. **Mixed method rows suppressing advisory evidence**: Repaired in `skills/phase/process-phase/scripts/phase_tool.py` (`check_challenge`, lines 2841–2870). `inside` is computed from `facts["method_inside_home"]`; missing/outside-home methods only append `"challenge needs a registered method inside the trial home"` in `required` mode, while `if home:` always inspects trials for methods in `inside`, so supplied advisory evidence is still reported in `notes` alongside unrelated method rows outside the trial home without emitting spurious `"challenge needs"` notes. Covered by `test_challenge_mixed_methods` (`tests/test_phase_trials.py`, lines 820–833).
4. **Absence of a valid installed probe**: Repaired in `devtools/plugin_parity.py` (`Probes._challenge`, lines 1090–1128) and `tests/test_plugin_parity.py` (`test_parity_challenge_valid_manifest`, lines 699–708). `_challenge` now exercises both malformed `{}` evidence (`invalid evidence`) and a valid frozen authored manifest (`inadequate_measurement`) in both advisory and required modes, verifying `len(advisory) == 2 and advisory == enforced`, before unlinking `challenge.json` and restoring `04-CONTEXT.md`. The new mutation test replaces `manifest = _control_file(...)` with `raise ValueError` and asserts probe failure across both providers.
5. **Partial writes when a report already exists**: Repaired in `examples/prove-lending/generate.py` (`generate`, lines 92–99). Before writing any file, `generate` builds the full `targets` set (`challenge-model.json`, `challenge.json`, `run.json`, `manifest.json`, `challenge-inputs.json`, `challenge-expectations.json`, and `raw-<kind>`, `<kind>.json`, `<kind>.meta.json` for both classes) and scans `out.iterdir()` (catching broken symlinks as well as existing files/dirs), raising `FileExistsError` with zero writes. Covered by `test_challenge_conflict` (`tests/test_phase_trials.py`, lines 836–842).

---

### What I Verified

- **Facts, labels, and anchors (T1, T2)**:
  - `examples/prove-lending/model.json` uses GND version 4 with `held` (`copy` -> `branch` uniqueness constraint at `fact_types[held].constraints[0]`).
  - `decide(available, branch, active)` in `examples/prove-lending/generate.py` (lines 30–34) implements the exact 3-valued table (any `False` -> `"deny"`, all `True` -> `"allow"`, else `"unknown"`), checked over all 27 combinations in `test_challenge_decisions`.
  - All 9 entries in `examples/prove-lending/inputs.json` and `answers.json` agree with `decide`, match `.planning/milestones/prove-experiments/notes/phase-2-corpus/`, and `generate` rejects mismatched anchor keys.
  - Authored `boundary` (`activation=10 -> allow`) and `late` (`activation=11 -> deny`) cases and generated `conforming` (`allow`) vs `violating` (ambiguous branch `None -> unknown`, separating constraint failure from application deny) are consistent with `trials.md` and D2.
- **Stable IDs and canonical serialization (T1)**:
  - `canonical()` (`generate.py`, lines 15–17) and `_challenge_digest()` (`phase_tool.py`, lines 2725–2727) use identical canonical UTF-8 JSON (`sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False`).
  - `rows = sorted(doc["facts"]["held"], key=canonical)` normalizes fact order while retaining duplicates; `min(duplicates or groups)` and `min(branches)` keep selection deterministic.
  - Derived case IDs exclude `population_sha256` and `sidecar_sha256` (avoiding machine-path/timestamp drift from GND sidecars) while binding `origin`, `obligation`, `variant`, `input_sha256`, `seed`, `dependencies` (including `model`, `generator`, `adapter`, `decisions`, and pinned `gnd`), plus `class` and `constraint` for generated cases.
- **Coverage, budgets, and withheld support (T3, T5)**:
  - `generate.py` enforces per-seed caps `LIMIT = 50` and `SECONDS = 30` across frozen seeds `(17, 29)` (100 cases and 60s combined), records `run.json` with `truncated=True` on failure without emitting `challenge.json`, and leaves `empty` (`zero subjects`) and `unsupported` (`no generator coverage`) in `uncovered` with `count=0` and full denominator.
  - `_challenge_manifest` tracks `generated` separately from `seen` (authored cases cannot earn synthesis credit), rejects missing/duplicate/mismatched `uncovered` entries, and always reports `inadequate_measurement` with `0 executed` (advisory exits 0 with notes; required exits 1 with issues).
- **Malformed inputs and strict file reading (T4, T5)**:
  - `_control_file` (`phase_tool.py`, lines 2605–2622) rejects symlinks, directories, missing files, stale digests, invalid UTF-8, duplicate JSON keys, non-finite numbers (`NaN`/`Infinity`) and lone surrogates, and non-dict roots.
  - `_challenge_manifest` and `check_challenge` reject mismatched trial IDs, unknown/missing fields, non-`int` versions/seeds/counts, duplicate/foreign case IDs, missing/extra/swapped labels, missing classes, open/dropped/foreign-phase trials, invalid modes, and duplicate `challenge:` frontmatter lines; generated artifact reads only permit `"conforming"` / `"violating"` filenames inside `home / trial` after `TRIAL_ID.fullmatch` and `trial_directory` checks (no path escape).
- **Compatibility and documentation (T6, T7)**:
  - `check_prove` (`phase_tool.py`, lines 2913–2922) leaves legacy format-1 projects without `challenge:` untouched, enforces explicit `challenge:` on format-1 projects, preserves `claim_controls: required`, preserves ordinary trials without `challenge.json` in advisory mode, and leaves `judge_phase_facts` / paid-trial gating intact.
  - `skills/phase/process-phase/references/trials.md`, `discuss.md`, and `templates/PROVE.md` match the implemented schema, normative order, and rationale for why a matched binary pair is insufficient.
  - `.devtools/components/COMPONENTS.md`, `modules/_root.md`, `modules/skills.md`, search receipt `3bfb6134f31748c6bfddfcfb6d4a06d0.json`, reuse decision `86ed714076d54b5aa22e7ddcd8f0a9e9.json`, and `.devtools/reach-evidence.json` entries are present in the supplied diff.
- **Standing check — matchers and branches inspected**:
  - `phase_tool.py` line 2743 `re.fullmatch("[0-9a-f]{64}", value)`: traced with `"A"*64`, `"a"*64 + "\n"`, `"a"*63`, `"g"*64` — all rejected; exact 64-char lowercase hex grammar.
  - `phase_tool.py` line 2834 `re.match(r"^challenge\s*:", line)` vs `parse_frontmatter`: traced with `challenge: required`, `challenge\t: required`, `challenge: "required"`, `challenge: ''`, `  challenge: required`, `# challenge: required`, `challenge_mode: required`, duplicate `challenge:` lines, and trailing comments — agrees with `parse_frontmatter` across legal YAML frontmatter inputs.
  - `phase_tool.py` line 2615 `name == "challenge.json" and expected is None`: traced with unbound `challenge.json` vs child files passing `expected=None` or stale digests — child digests remain strictly enforced.
  - `generate.py` line 128 `values[1] is False` (replaced R1's literal `name == "other-desk"`): traced against `other-desk` (`False`), `missing-branch` (`None`), and `eligible` (`True`) — correctly driven by data rather than variant name.
  - `devtools/plugin_parity.py` line 1103 `n.startswith("challenge ")`: traced against `check_challenge` output and `_claim_controls` fixture (paired controls valid during `_challenge`, so `advisory == enforced` checks exact message parity without interference).

---

### What I Could Not Verify

- **Runtime execution**: No commands or tests were run in this review, including `pytest tests/test_phase_trials.py tests/test_phase_trial_rules.py`, `pytest tests/test_plugin_parity.py -k challenge`, real `gnd synth` 0.7.1 (`391db8dea8f0fd488d1e07fce7fae34d3579bb52`) synthesis and replay determinism on seeds 17 and 29, `devtools/build_plugins.py --check`, `components_index.py --check --strict`, or `devtools/ci_local.sh parity`.
- **Truncated diff artifacts**: `.planning/milestones/prove-experiments/notes/reviews/phase-2-r2/diff.patch` was truncated after ~6 MB, so I could not inspect `docs/phase.html`, `devtools/release_plugins.py` pins, `PLUGIN_VERSION`, rebuilt `plugins/dvtm` / `plugins/dvtp` copies, or verify `CASE_SHA256` against the full parity catalog.
- **Unsupplied surrounding helpers**: Pre-existing helpers referenced by the diff (`TRIAL_ID`, `literal_cell`, `_claim_markdown`, `check_claim_controls`, `judge_phase_facts`, `mixed_example`, and the rest of `devtools/plugin_parity.py`) were not included in the packet.

VERDICT: APPROVE
