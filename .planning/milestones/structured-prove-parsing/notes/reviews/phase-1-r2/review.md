### Findings

**F1. Unclosed quoted key with a missing colon silently bypasses global controls and breaks trial pin isolation**
- **Location:** `skills/phase/process-phase/scripts/phase_tool.py:2957-2979` (`_front_entry`)
- **Cause:** `_front_entry` conflates an unclosed quote with a closed quote missing a trailing colon. When `line[start]` is `'` or `"`, `_quoted_scalar(line, start)` returns a truthy `decoded` covering the entire remainder of the line even when the closing quote is missing (`valid=False`). Because line 2967 checks `if decoded and (colon < 0 or end <= colon):` without verifying that the quote actually closed, `key` is set to the entire unclosed string instead of falling through to the whitespace-splitting recovery branch (`else:` at lines 2970–2979).
- **Exact input 1 (global control bypass):**
  ```yaml
  ---
  trial_home: trials/04
  "claim_controls required
  ---
  ```
  (Same for `'claim_controls required`, `"claim_controls\trequired`, `"challenge required`, `'prove_format 2`, or `'claim_controls'' required`.)
  - **Observed:** `_front_entry` yields `FrontToken("key", "claim_controls required", 3, 1)` and `FrontToken("error", "", 3, 25)`. In `_prove_settings`, `"claim_controls required"` is neither in `modes` nor a `_pin_prefix`, so it is silently ignored (`settings.errors == ()`, `settings.fields == {"trial_home": "trials/04"}`). Against a kept trial with a wrong allow observation, `check --prove 04` exits `0` instead of `1`.
  - **Expected:** Global configuration error on line 3 for `claim_controls` (matching `claim_controls required` and `"claim_controls" required`), exiting `1`.
- **Exact input 2 (pin isolation & attribution failure):**
  ```yaml
  ---
  trial_home: trials/04
  challenge_replays: propose
  "fault_plan_EXP-001-a <64-hex-1>
  fault_plan_EXP-001-a: <64-hex-1>
  fault_plan_EXP-002-b: <64-hex-2>
  ---
  ```
  - **Observed:** Line 4 produces `key.text == "fault_plan_EXP-001-a <64-hex-1>"`. `_resolve_pins` extracts `trial = "EXP-001-a <64-hex-1>"`, for which `_trial_id(trial)` is `False`: (a) it records an unattributed error (`trial=None`), setting `allow_proposals = False` in `check_challenge` and suppressing replay proposals for the independent valid trial `EXP-002-b`; and (b) `"EXP-001-a"` is never added to `pins.invalid`, so line 5 still binds `pins.faults["EXP-001-a"]` and allows the conflicted trial `EXP-001-a` to earn `supported` in advisory mode.
  - **Expected:** Trial-local error attributed to `EXP-001-a` on line 4; `EXP-001-a` in `pins.invalid` with zero support/proposals; `EXP-002-b` retains its eligible proposal.
- **Fix direction:** Track whether `_quoted_scalar` actually closed its quote (`closed`) separately from escape/separator validity, and take the `key = decoded` branch on line 2967 only when `closed and decoded and (colon < 0 or end <= colon)`.

**F2. Plain unrelated metadata keys containing spaces are truncated at whitespace and rejected as malformed controlled settings**
- **Location:** `skills/phase/process-phase/scripts/phase_tool.py:2970-2979` (`_front_entry`), `skills/phase/process-phase/references/trials.md:57-60`
- **Cause:** The whitespace-truncating recovery loop (`while stop < len(key) and key[stop] not in " \t"`) runs even when `colon >= 0` on an unquoted entry with no unmatched quote delimiter.
- **Exact inputs:**
  ```yaml
  ---
  trial_home: trials/04
  challenge note: keep local
  ---
  ```
  and
  ```yaml
  ---
  trial_home: trials/04
  fault_plan_EXP-001-a note: draft
  fault_plan_EXP-001-a: <64-hex>
  ---
  ```
  - **Observed:** For `challenge note: keep local`, `_front_entry` truncates `"challenge note"` to `key="challenge"` with `valid=False`, causing `_prove_settings` to emit a global error (`challenge needs one valid setting`, line 3) and clear `settings.fields` (`check --prove 04` exits `1`). For `fault_plan_EXP-001-a note: draft`, `_front_entry` recovers `key="fault_plan_EXP-001-a"` with `valid=False`, invalidating the valid `EXP-001-a` pin on line 4.
  - **Expected:** Per spec §6.2–§6.3 and §6.5 ("A key can be plain or enclosed by matching single or double quotes... Use exact decoded names, case sensitive. Other unrelated keys... have no effect" / "If no complete key and separator can be read, use the first colon..."), a complete plain key with a colon and no quote delimiter should be matched by its exact name and ignored when unrelated — or, if spaces in plain keys are intentionally forbidden by the flat grammar (as the inline comment on line 2971 implies), that restriction must be documented in `references/trials.md` and the spec rather than silently breaking legal YAML metadata keys.

---

### Round 1 Repairs Check

1. **Missing colons (`_front_entry:2964-2983`):** Repaired for plain keys (`claim_controls required`) and closed quoted keys (`"claim_controls" required`, `"fault_plan_{trial}" {pin}`), **but incomplete for unclosed quoted keys** (`"claim_controls required`, `"fault_plan_EXP-001-a <pin>`) — see **F1**. Note that `test_prove_parser_contract` (`tests/test_phase_trials.py:2177-2180`) missed this because its truncation loop ran on `'"challenge": "required"'`, which has a colon immediately after the closing quote.
2. **Doubled key quotes (`_front_entry:2957-2979`):** Verified working. Inputs `""claim_controls": required`, `''claim_controls': required`, `""fault_plan_{trial}": {pin}`, `""claim_controls" required`, `""claim_controls" : required`, `"""claim_controls": required`, `"claim_controls"" : required`, and `'claim_controls'' : required` all decode cleanly to the damaged controlled key with `valid=False`.
3. **Invalid field visibility (`_prove_settings:3060-3065`):** Verified working. `fields.pop(name, None)` clears prior valid values on duplicate/continuation failure, and `if errors: fields.clear()` guarantees an empty `fields` mapping whenever any global error (including unclosed frontmatter, invalid value, or wrong-role key) is recorded.
4. **Pin family attribution (`_resolve_pins:3076-3087`):** Verified working. Checking `trial in target` (family-specific) and guarding the bind with `elif trial not in invalid:` ensures an invalid `inheritance_EXP-001-a` paired with a valid `fault_plan_EXP-001-a` (in either order) clears both maps, adds `EXP-001-a` to `invalid`, and emits a single error naming only `"inheritance"`.
5. **Direct challenge errors (`check_challenge:4233-4234`):** Verified working. `check_challenge` now returns located `issue` entries from `settings.errors` before calling `trial_home(pl, nn)`, avoiding a `ToolError` exception on direct invocation.

---

### Refactoring Assessment & Phase Scope Separation

- **Phase boundary discipline:** Configuration parsing (`_front_tokens`, `_prove_settings`, `_resolve_pins`, `_prove_document`, `_trial_id`) is cleanly separated from Markdown structure parsing (`markdown_tables`, `_goal_section`, `_claim_markdown` — deferred to phase 2) and JSON evidence validation (`read_trials` close-digest check, `_challenge_inheritance` phase/revision checks — deferred to phase 3). Extracting `_measured_verdict` and `_selected_goals` simplifies `check_prove` without prematurely rewriting Markdown table parsing.
- **Structure & hygiene:** Immutable `NamedTuple` records (`FrontToken`, `SettingError`, `ProveSettings`, `TrialPins`) and command-scoped caching on `Planning.prove_documents` keep state scoped to one command with zero process-global caches. Displaced regex helpers (`TRIAL_ID`, `_trial_bindings`, `_challenge_settings`) are cleanly deleted. Error messages carry line/column locations and omit raw values.
- **Minor non-blocking design/style notes:**
  - Separating `closed` from `valid` in `_quoted_scalar`/`_front_entry` will directly eliminate the state conflation behind **F1**.
  - `pl.prove_documents` (`phase_tool.py:3093`) is keyed by `path` rather than `(path, role)`; keying by `(path, role)` avoids a latent hazard if `None` or the same path is ever queried under both roles.
  - `ProveSettings.fields` retains unvalidated pin scalars (e.g. `fault_plan_EXP-001-a: bad`) when `settings.errors` is empty; no production caller reads pins from `settings.fields` (only `_resolve_pins` via `occurrences`), so this is safe today, though easy to misread by future callers.
  - In `devtools/plugin_parity.py:1954-1958`, the installed-provider conflicting-pin probe exercises one trial rather than a two-trial isolation pair (two-trial isolation is tested for source + both synced clients in `test_prove_configuration_isolation`).

---

### What Was Verified (including Standing Check)

- **Matchers audited & inputs traced statically:**
  - `_trial_id` (`phase_tool.py:2906-2910`): traced `EXP-001-a`, `EXP-001-`, `EXP-001--a`, `EXP-001-A`, `EXP-٠١٢-a`, `exp-001-a`, `EXP-0001-a`, `EXP-01-a`, `None` — exact match to §6.4 ASCII grammar.
  - `_pin_prefix` (`phase_tool.py:2913-2920`): traced `fault_plan_`, `fault_plan_x`, `inheritance_EXP`, `inheritance_exp-001-a`, `inheritance_EXP_001-a`, `inheritance_EXP001-a`, `inheritance_expected`, `inheritance_explanation`, `inheritance_notes`, `inheritance_EXPé` — exact match to §6.4.
  - `_quoted_scalar` (`phase_tool.py:2923-2943`): traced `''`, `''''`, `'''`, `""`, `"a\\b"`, `"a\"b"`, `"a\nb"`, `"a\\`, `"a\"`, `'a\nb'` — handles all quote/escape rules accurately.
  - `_front_entry` (`phase_tool.py:2952-2999`): traced valid/quoted/escaped keys, colons inside quoted keys (`"challenge:note": ok`), paths with `#` (`data/#04`, `trial_home:#04`, `trial_home: #comment`), NUL bytes, block/flow indicators (`|`, `>`, `&`, `*`, `!`, `[`, `{`), doubled quotes, missing colons, and unquoted spaced keys — surfaced **F1** and **F2**.
  - `_front_tokens` (`phase_tool.py:3002-3018`): traced empty text, missing opening `---`, trailing spaces on `--- `, unclosed frontmatter, CRLF, body `---` blocks, and indented comments.
  - `_prove_settings` (`phase_tool.py:3021-3066`): traced orphan indentation, indentation after comments, continuations under unrelated vs global vs pin vs wrong-role keys, duplicate keys in both orders, wrong-role global & pin keys, and `body_line`.
  - `_resolve_pins` (`phase_tool.py:3069-3088`): traced duplicate pins, cross-family pin errors in both orders, unregistered valid IDs vs malformed reserved IDs, and uppercase/short/long/non-hex digests.
  - `_measured_verdict` (`phase_tool.py:4302-4307`): traced `Go`, `Go `, `Pivot: x`, `Pivot:  `, `Pivot:`, `Kill`, `Kill: x`, `Killed`, `Kill_1`, `Kill-1`, `""` — equivalent to the prior regex on single-line cells.
  - Call-site migration: verified `trial_home`, `read_trials`, `trial_folders`, `cmd_trial`, `_challenge_inheritance`, `check_challenge`, `check_prove`, and `branch_facts` in the supplied diff use the new parser/validator with no `re` usage in the configuration path.
  - Docs & parity pins: verified `references/trials.md`, `docs/phase.html`, `devtools/PLUGIN_VERSION`, `devtools/plugin_parity.py`, `devtools/ci_local.sh`, `devtools/release_plugins.py`, `tests/fixtures/plugin-parity/cells.json`, `.devtools/components/COMPONENTS.md`, and `tests/test_phase_trials.py` excerpts for consistency.

---

### Packet Coverage & What Could Not Be Checked

- **End of focused material:** Seen (`END OF FOCUSED MATERIAL for b3f72771. The helper also supplies the full patch and files.`).
- **Omitted / truncated files:** In `files[]`, `.planning/milestones/structured-prove-parsing/notes/reviews/phase-1-r2/diff.patch` was truncated inside `.devtools/reach-evidence.json` (`<truncated 8295070 bytes>`). Everything after that truncation point was omitted, including the rest of `.devtools/reach-evidence.json`, generated plugin mirrors (`plugins/dvtp/...`, `plugins/dvtm/...`, `.claude-plugin/marketplace.json`), and any subsequent files in `files[]` (such as full source files, the committed `phase-1-corpus/inputs.json` and `answers.json`, or gate logs).
- **Execution checks not run:** No shell/Python execution tools were available in this review environment, so pytest (`FOCUS`, `AUDIT`, `MUTATIONS`), `build_plugins.py --check`, `components_index.py --check --strict`, `devtools/ci_local.sh parity`, and SHA-256 verification of `devtools/plugin_parity.py` and `tests/fixtures/plugin-parity/cells.json` could not be executed.

VERDICT: CHANGES_REQUESTED
