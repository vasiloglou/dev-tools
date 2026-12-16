### Receipt Confirmation

Received complete packet. Exact end marker from `.planning/milestones/gnd-first-mvp-first/notes/phase-4/results.md`:

> `End of phase 4 evidence. Coverage marker GND4-15-197-56.`

No commands were executed; this review is based solely on static inspection of the supplied packet against `.planning/milestones/gnd-first-mvp-first/notes/phase-4-spec.md`.

---

### Findings

#### F1 — Medium: Stale `decision_id` leaks across iterations on invalid decision IDs
- **Location:** `skills/components/scripts/rules_check.py:1407-1415` (specifically line `1408`)
- **Code:**
  ```python
  for decision in decisions:
      decision_id = repair_text(decision.get('id'), 'decision id') if isinstance(decision, dict) else None
  ```
- **Reproduction (input outside fixtures):** Pass a version-1 repair packet with two decisions where the first is valid (`"id": "edge"`) and the second is a dict with a missing, blank, padded, or non-string ID, e.g. `{"version": 1, "decisions": [<valid edge decision>, {"id": " "}]}`.
  - Iteration 1 binds `decision_id = "edge"`, evaluates all 5 GND rules, and records `counts["edge"]`.
  - Iteration 2 evaluates `repair_text(decision.get('id'), 'decision id')` before assigning to `decision_id`, raising `Problem('missing or ambiguous decision id')`.
  - The `except` handler at lines `1414-1415` still sees `decision_id == "edge"` from iteration 1 and emits `{"decision": "edge", "rule": "repair_evidence", "binding": null, "remedy": "missing or ambiguous decision id"}`.
- **Consequence:** Although the command still fails closed with exit `1`, a malformed later decision is misattributed to the preceding valid decision (which also appears as passed in `bindings["edge"]`), breaking decision-to-result binding in multi-decision packets.
- **General remedy:** Reset `decision_id = None` at the top of the `for decision in decisions:` loop before validating `decision.get('id')`.

#### F2 — Low: `--repair-evidence --format json` emits an inconsistent JSON schema on invalid GND settings
- **Location:** `skills/components/scripts/rules_check.py:1637-1643` (specifically lines `1640-1642`)
- **Reproduction (input outside fixtures):** Run `rules_check.py --root PROJECT check --repair-evidence repair.json --format json` when `PROJECT/.devtools/rules_check.settings.json` contains malformed JSON (e.g. `{`).
  - `load_settings` raises `SystemExit`, and lines `1640-1642` print `{"ok": false, "results": [{"rule": "repair_evidence", "binding": null, "remedy": "invalid GND settings: ..."}]}`.
  - Every other `--repair-evidence --format json` path (`check_repairs`, lines `1414-1417`) emits `{"ok": ..., "results": [{"decision": ..., "rule": ..., "binding": ..., "remedy": ...}], "bindings": {...}}`.
- **Consequence:** Structured consumers reading `report["bindings"]` or `finding["decision"]` from `--repair-evidence --format json` will hit `KeyError` on invalid GND settings instead of parsing a uniform report.
- **General remedy:** When `repair` is active in the `SystemExit` handler, emit the full repair report shape with `"decision": None` in the finding and `"bindings": {}` at the top level.

#### F3 — Medium: Malformed-GND judgment tests lack a positive control on the `fake_gnd` harness and do not verify failure reasons
- **Location:** `tests/test_review_tool.py:504-510`
- **Reproduction:** In `test_gnd_first_repair_strict_json_and_missing_judgment`, the loop tests `("pass", 0)`, `("pass", True)`, `("vacuous", 1)`, `("unchecked", 1)`, and `("missing", 1)` against `fake_gnd(project, gnd_report(*rows, rules=[], version=16), settings=settings)` and asserts only exit code `1`. It never runs a `("pass", 1)` baseline through that same `fake_gnd`/`gnd_report` setup expecting exit `0`, nor does it check `results[0]["remedy"]`.
- **Consequence:** `repair_judgment` (`rules_check.py:1370-1387`) also rejects reports whose `outcome` is not `"accepted"` or whose process exit disagrees with `exit_code` (note `devtools/plugin_parity.py:1914-1915` had to be patched specifically to add `outcome` to `fixture_judge.py`). Without a passing `("pass", 1)` control on `fake_gnd`/`gnd_report` and assertions on `remedy`, all five negative cases can pass trivially for a single unrelated harness mismatch without proving that `binding_count=0`, `binding_count=True`, `vacuous`, `unchecked`, and `missing` are individually rejected.
- **General remedy:** Assert `check_repair(project, checker, [selection], 0)` on the `("pass", 1)` `fake_gnd` control first, then assert the expected `remedy` substring (`incomplete GND binding counts` vs `GND could not judge`) for each mutated case.

---

### Example-Specific Code Check

- **Production code (`skills/components/scripts/rules_check.py`, `skills/milestone/process-phase/scripts/review_tool.py`, workflow references, docs):** Checked for hardcoded decision IDs, rule IDs, fixture filenames, or boolean-only outputs. None found: `repair_result` canonicalizes any non-null JSON value (`sort_keys=True, separators=(',', ':'), allow_nan=False`), `repair_model` parameterizes over arbitrary `decision` IDs and `challenges`, and `FITTED_CHECK` states all six duties generally without reference to prerequisites or fixture names.
- **Offline parity test double (`devtools/plugin_parity.py:1891, 1895`, style/test-double limit, not a production finding):** `fixture_judge.py` checks `term.startswith("$")` and `var.startswith("$")` assuming all bound antecedent constants are strings. An input outside the fixtures—a guarded rule whose antecedent binds an integer constant such as `{"code": 1, "decision": "$decision"}`—would raise `AttributeError` in `fixture_judge.py`. Because `fixture_judge.py` is explicitly scoped as an offline protocol double for the exercised guards (not production code), this is noted as a harness limit rather than a blocking defect.

---

### Separation of Human Responsibilities vs. Machine Checks

- **Enforced by machine checks (`rules_check.py`, `review_tool.py`, parity probes):**
  - Strict UTF-8 JSON parsing without duplicate keys or `NaN`/`Infinity`; exact schema fields and version `1`; non-empty unique decision list.
  - Project-relative regular-file path checks rejecting traversal (`..`), absolute paths, backslashes, non-canonical paths, and symlinks (`path.resolve() != path`).
  - SHA-256 byte-integrity binding across `reuse.evidence`, `observations`, `input`, `model`, `replay`, `external.ruling`, and `external.regression`.
  - Replay metadata binding (`decision`, `challenge`, `input`, `model`) and strict exit (`0`/`1`, non-bool) + non-null JSON output checks.
  - Single-axis isolation (`changed_input` changes only `input` bytes; `changed_model` changes only `model` bytes).
  - GND guarded-rule evaluation of agreement (`repair_agrees_*`) and output variation (`repair_varies_*`) with strict checks on process exit vs `report['exit_code']`, `outcome`, exact `binding_count == 1` (`int`), `first_empty_atom_index is None`, and non-empty failing bindings; refusal (exit `1`) on missing GND.
  - Scoped external-predicate binding of `decision`, `invariant`, `owner`, `observations`, `predicate`, `regression`, `approved is True`, nonblank `approved_by`, selected model membership, and `expected.code == 1`.
  - Diff-only standing check attachment in `review_tool.py` (`phase`/`pr` only; excluded from `spec`/`plan`/`close`) and unchanged ledger/coverage/stop rules.
- **Human / owner responsibilities (not established by passing machine checks):**
  - Selecting which new or materially changed decisions are in scope relative to the approved baseline, and reconciling actual changed paths against the spec selection.
  - Verifying provenance and faithfulness of recorded inputs, models, and replays (the checker never executes supplied commands or re-runs consumers).
  - Ensuring expected public outcomes were specified independently of the implementation under test.
  - Judging whether a changed input is genuinely legal and meaningful, whether a changed model is a faithful challenge, and whether a claimed external boundary/exception is legitimate and approved by the actual owner.
  - Authorizing any additional review rounds when a round budget is exhausted with an open blocker.

---

### What I Verified

- **GND judgments (`skills/components/scripts/rules_check.py:473-495, 1344-1389`):** `judge(..., diagnose=True, match_exit=True)` enforces `type(exit_code) is int` and `exit_code == done.returncode`. `repair_model` generates 5 guarded rules (6 with `external`) with pinned `challenge` constants so each rule has exactly 1 binding per decision. `repair_judgment` checks exact rule-key equality, verdict count, `type(count) is int and count == 1`, verdict state matching `fail`/`pass`, `first_empty_atom_index is None`, non-empty failing bindings, `unclear` empty, and `outcome`/`exit_code` agreement.
- **Axes and variation (`rules_check.py:1326-1336, 1358-1361`):** Verified that `changed_input` must alter only `input` SHA-256 and `changed_model` must alter only `model` SHA-256 relative to `original`, and that varying only `exit` with identical `output` fails `repair_varies_*`.
- **Authorization, result binding, and stale evidence (`rules_check.py:1208-1341`):** Verified content-addressed SHA-256 checks on all referenced artifacts, `repair_external` exact-value binding (all compared values are strings or dicts of strings, avoiding Python `1 == True` coercion), non-empty `reuse.evidence`, and `approved is True` check. Identified F1 on multi-decision invalid IDs and F2 on invalid-settings JSON shape.
- **Diff-only selection and existing review stop rules (`skills/milestone/process-phase/scripts/review_tool.py:184-205`, `review-convergence.md:125-130`):** Only `FITTED_CHECK` changed in `review_tool.py`; `DIFF_SUBJECTS`, reviewer selection, ledger checks, coverage invalidation, and stop rules remain intact. `repair_brief_probe` and `test_gnd_first_repair_installed_brief_aliases` verify `phase`/`pr` include the six duties while `spec`/`plan`/`close` exclude them.
- **Workflow & documentation coverage:** Verified all six duties appear across spec, implementation, diff review, and verification in both milestone (`spec-note-contract.md`, `standing-rules.md`, `review-and-record.md`, `review-convergence.md`, `verification-selection.md`) and phase (`specify.md`, `implement.md`, `verify.md`) references, plus `skills/components/references/rules.md` and `docs/{components,milestone,phase}.html`. Verified internal SHA-256 consistency in the worked packet in `rules.md`.
- **Pin and manifest consistency:** Verified SHA-256 pins for `devtools/plugin_parity.py` and `tests/fixtures/plugin-parity/cells.json` match across `devtools/ci_local.sh`, `devtools/plugin_parity.py`, and `devtools/release_plugins.py`. Verified all changed reference hashes in `cells.json` match `.planning/milestones/gnd-first-mvp-first/notes/phase-4/generated.sha256` (42 generated paths).
- **Seeded failures and mutations:** Verified `test_gnd_first_repair_delivered_and_seeded_ledger` exposes the `"literal"` consumer via `changed_input`, exposes the `"duplicate"` consumer only via `changed_model`, passes `"general"`, and exercises open/fixed/mutated ledger states on both `dvtp` and `dvtm`. Verified `test_gnd_first_repair_installed_mutation` tests three meaningful installed-plugin mutations (`rules_check` exit code, `review_tool` model-variation wording, and `DIFF_SUBJECTS` leak to `spec`). Identified F3 in `test_gnd_first_repair_strict_json_and_missing_judgment`.

---

### Supported Claims and Limits

- **Claim 1** (*"Both workflows carry the six rules through spec, implementation, diff review and verification. The existing ledger and stop rules remain in effect."*): **Supported** by the authored diff for canonical workflow references, `review_tool.py`, `rules.md`, and docs. Limit: rendered plugin copies are verified only via digest matching between `cells.json` and `generated.sha256`, not raw text.
- **Claim 2** (*"The selected repair checker binds observations, compares outcomes with GND and holds on incomplete evidence or an unsupported exception."*): **Partially supported**—fail-closed behavior, file/replay binding, axis checks, external approval checks, and GND verdict checks are implemented, but **F1** breaks decision attribution on a malformed subsequent decision, **F2** drops `decision`/`bindings` fields on invalid GND settings, and **F3** leaves the 5 malformed-GND test cases without a `fake_gnd` positive control or `remedy` check.
- **Claim 3** (*"A changed input and changed model expose two different seeded patches. The general repair and bounded predicate satisfy the selected checks in the installed paths."*): **Partially supported**—the two seeded patches and general repair are exercised on both installed `dvtp` and `dvtm` paths (`test_gnd_first_repair_delivered_and_seeded_ledger` and `repair_probe`), whereas the bounded external predicate is tested only on the synced path (`test_gnd_first_repair_scoped_external_predicate` uses `project / RULES`, and `repair_probe` does not include an `external` decision), though `generated.sha256` shows identical `rules_check.py` digests in both plugins.

---

### What I Could Not Check

- **Runtime execution:** No pytest, parity, build, or GND commands were run; test outcomes in `results.md` are treated as author-reported observations, not independently executed evidence.
- **Pre-existing code outside the diff:** Could not inspect `checkout_root()`, `load_settings()`, `trial_gnd_command()`, `bindings()`, `findings()`, `describe()` (including `describe(None)` in non-JSON `--format text` error output), or `tests/test_tools.py` helpers (`gnd_report`, `fake_gnd`, `ProgressProject`), nor verify whether `run_check` has any other flags omitted from the mixed-selector check at `rules_check.py:1623-1624`.
- **Omitted generated artifacts:** Full contents of the 42 generated files under `plugins/dvtp` and `plugins/dvtm`, `.claude-plugin/marketplace.json`, and full `devtools/plugin_parity.py` / `cells.json` bodies were omitted under compact transport, so digest correspondence to actual file bytes could not be recomputed.
- **Mixed-selector & text-format coverage:** No test in the diff exercises `--repair-evidence` combined with another selector (exit `2`) or `--format text` output.

VERDICT: CHANGES_REQUESTED
