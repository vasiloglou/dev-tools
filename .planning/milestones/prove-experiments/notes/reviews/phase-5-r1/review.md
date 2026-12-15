### Findings

**F1. Overbroad frontmatter regex in `check_challenge` rejects unrelated `challenge_replays*` keys**
- **Location:** `skills/phase/process-phase/scripts/phase_tool.py` (lines 3153–3156; repeated in `plugins/dvtm/skills/process-phase/scripts/phase_tool.py` lines 3153–3156)
- **Code:**
  ```python
  replay_settings = [line for line in front or [] if re.match(r"""^['"]?challenge_replays\b""", line)]
  if replay_settings and (len(replay_settings) != 1 or not re.fullmatch(
          r"""(['"]?)challenge_replays\1\s*:\s*(['"]?)propose\2(?:\s+#.*)?\s*""", replay_settings[0])):
      return [issue(location, 0, "prove", "challenge_replays needs one propose setting")]
  ```
- **Refutes:** Spec §6.1 / D4 / T6 (*"Absence preserves existing output"*, *"Preserve prior exits"*) and the standing check on regexes over YAML frontmatter. Because `\b` matches the boundary between `s` (`\w`) and any non-word YAML key character (`-`, `.`, `/`), `replay_settings` captures unrelated flat keys starting with `challenge_replays` (unlike `settings` on line 3150, which requires `\s*:`).
- **Concrete inputs (in any `prove_format: 2` phase `NN-CONTEXT.md`):**
  1. Absent `challenge_replays`, unrelated hyphenated key:
     ```yaml
     ---
     challenge: advisory
     challenge_replays-note: reviewed
     ---
     ```
     **Returned:** `re.match(r"""^['"]?challenge_replays\b""", "challenge_replays-note: reviewed")` matches; `re.fullmatch(...)` returns `None`; `check_challenge` returns `[issue(location, 0, "prove", "challenge_replays needs one propose setting")]` and `check --prove` exits `1`.
     **Expected:** `challenge_replays` is absent; ignore the unrelated key and preserve the prior exit (`0` in advisory mode).
  2. Valid `challenge_replays: propose` alongside an unrelated key:
     ```yaml
     ---
     challenge_replays: propose
     challenge_replays-note: reviewed
     ---
     ```
     **Returned:** `len(replay_settings) == 2`, so `check_challenge` returns the configuration issue and exits `1` with no proposals.
     **Expected:** Accept the single `challenge_replays: propose` setting and emit proposals normally.
- **Fix:** Anchor the key matcher to the key delimiter with balanced quotes, e.g. `re.match(r"""^(['"]?)challenge_replays\1(?:\s*:|\s*$)""", line)`.

**F2. `templates/PROVE.md` omits the spec-required link to `references/specify.md`**
- **Location:** `skills/phase/process-phase/templates/PROVE.md` (lines 43–45)
- **Refutes:** Spec §6 (*"Use skills/phase/process-phase/references/trials.md for proposal semantics and references/specify.md for review and lock order. Link them from templates/PROVE.md."*).
- **Evidence:** Line 40 links `references/trials.md`, while the new regression comment block at lines 43–45 references `NN-TESTS.md` without linking `references/specify.md`.
- **Fix:** Mention `references/specify.md` in the added comment in `templates/PROVE.md` and rebuild plugin deliveries.

---

### Style note (not a finding)
- `tests/test_phase_trials.py` line 1431 (`promotion_hash`) calls `json.dumps(value, sort_keys=True, separators=(",", ":"))` without `ensure_ascii=False`, whereas `trials.md` specifies UTF-8 without ASCII escaping for `replay_sha256` and `expected_sha256`. On the ASCII lending corpus in T1 the hashes are identical, so no test input breaks.

---

### What I verified
- **Trial isolation (`phase_tool.py` lines 3160–3195, `test_phase_trials.py` `"mixed"`, `"foreign"`, `"unkept"`):** Per-trial `proposals = []` staging only runs after all C2/C3/C4 and `_validation_status` checks succeed; `trial not in invalid` blocks proposals for a trial with invalid `fault_plan_<trial>` bindings without affecting unrelated valid trials; exceptions from a malformed trial do not discard proposals from valid trials; unregistered, unkept, modified-conclusion, or outside-home trials are excluded.
- **Deterministic provenance & hash links (`_replay_proposal` lines 2947–2957, `_challenge_manifest` lines 3135–3138, `check_challenge` lines 3190–3192):** All 15 version-1 fields match Spec §6.3; wall time (`seconds`) is omitted; file digests bind original bytes while `replay_sha256` and `expected_sha256` use `_challenge_digest`; output order is deterministic by `(trial, variation_id, subject)`; identical reduced payloads from distinct origins retain separate identities.
- **Selection & prior exits (`_challenge_execution` lines 2996–3014, `check_prove` line 3248, `test_promotion_controls`, `test_promotion_legacy`):** Excludes truncated runs, incomplete reductions (and rejects `incomplete` when `truncated` is `False`), missing or wrong reference observations, reference mismatches, matching/unexecuted observations, and C4-only fault observations without replays; retains zero-deletion replays; preserves advisory/required verdicts, prior `check_prove` failures (`claim_controls`), and legacy phase handling (for unquoted `challenge_replays`).
- **Fixture comparison (`examples/prove-lending/regression/review.py`, T4):** Rejects duplicate JSON keys (`object_pairs_hook=unique`), rejects `NaN`/`Infinity` (`allow_nan=False`), normalizes whitespace/key order, matches `check_challenge` escaping (`ensure_ascii=True`), works on `CHECK_FAILED` JSON reports, and rejects a relabeled fixture even with refreshed `expected_sha256` and `replay_sha256`.
- **Red & green assertions (`examples/prove-lending/regression/test_checkout.py`, `p04_helpers.py`, `README.md`, `subjects.py`, T3):** Traced `checkout` on both `{"checkout": 10, "desk": 1, "events": [["grant", 2, 7, 9]], "local": 7}` (red exit 1 with `AssertionError: expected deny, observed allow` on `ignore-branch`, pass on `reference`) and the same-desk contrast (rejects unconditional denial, passes on `reference` with exit 0); `checkout` receives input data only; unknown/unset `CHECKOUT_SUBJECT` fails; locked bytes are unchanged across subjects and `subjects.py` remains outside the lock.
- **Normal approval & lock behavior (`check_testlock`, `cmd_testlock`, `fixture_files`, T4–T5):** Initial approval precedes `--write --fixture`; `fixture_inventory: "exact"` detects edits to every locked fixture field, helper, and test, as well as fixture removal and added extra files; repeated `--write` fails with `LOCK_EXISTS` and `--relock` without `--dec` fails with `NEEDS_DEC`, leaving lock bytes unchanged; legacy lock semantics without `fixture_inventory` are preserved.
- **Parity, docs, and generality (`devtools/plugin_parity.py`, `tests/test_plugin_parity.py`, `docs/phase.html`, `trials.md`, `specify.md`, T7):** `_promotion_probe` checks proposal fields/digests and locked-fixture tamper detection; `test_parity_challenge_promotion` mutates both `expected_sha256` and `locked_fx[path] != current_fx[path]` across both `SIDES`; SHA-256 pin literals match across `devtools/plugin_parity.py`, `devtools/ci_local.sh`, and `devtools/release_plugins.py`; shared skill docs stay general with no lending-specific rules.
- **Standing-check matchers tested:**
  - `phase_tool.py:3153` `re.match(r"""^['"]?challenge_replays\b""", line)` — tried `challenge_replays-note: reviewed`, `'challenge_replays-note': reviewed`, `challenge_replays: propose` + `challenge_replays-note: reviewed`, indented `  challenge_replays: propose` (**F1**).
  - `phase_tool.py:3154–3155` `re.fullmatch(r"""(['"]?)challenge_replays\1\s*:\s*(['"]?)propose\2(?:\s+#.*)?\s*""", ...)` — tried plain/single-quoted/double-quoted keys and values, trailing spaces, `# comment`, `propose#nospace`, mismatched quotes `'challenge_replays": propose`, `Propose`, `write` (all behaved correctly).
  - `phase_tool.py:3191` / `review.py:14,20–21` `"replay proposal " + canonical(...)` — tried indented JSON, reordered keys, duplicate keys, `NaN`, non-ASCII Unicode `"café"`, relabeled payload with refreshed self-digests (all behaved correctly).
  - `devtools/plugin_parity.py:1224,1227` `.replace("challenge: required", "challenge_replays: propose")` and `n[len("replay proposal "):]` — checked against the controlled probe fixture and spec prefix (OK).

---

### What I could not verify
- **Live execution:** Could not run `pytest`, GND 0.7.1 synthesis on seeds 17 and 29, `devtools/build_plugins.py --check`, `components_index.py --check --strict`, `devtools/ci_local.sh parity`, or `release_plugins.py`.
- **Truncated patch contents:** `diff.patch` was truncated after ~5.68 MB, so I could not inspect `plugins/dvtp/**`, generated copies beyond `plugins/dvtm/skills/process-phase/scripts/phase_tool.py`, `tests/fixtures/plugin-parity/cells.json`, `devtools/plugin_inventory.json`, or transitional maps.
- **Unincluded helper definitions and tests:** `parse_frontmatter` (so I could not verify whether a legacy `version != "2"` phase with a quoted invalid key such as `'challenge_replays': write` enters `check_challenge`), `split_frontmatter`, `_challenge_digest`, `_replay_deletions`, `cmd_check`, `trial_facts`, `check_claim_controls`, `tests/test_tools.py`, and `tests/test_phase_trial_rules.py` were not in the supplied packet.
- **Pinned file digests:** Could not recompute SHA-256 digests for full `devtools/plugin_parity.py`, `tests/fixtures/plugin-parity/cells.json`, `phase_tool.sha256`, or the bound inputs in `phase-5-ruling.md` from partial diffs.

VERDICT: CHANGES_REQUESTED
