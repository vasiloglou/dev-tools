### Findings

No findings.

*(Non-blocking observations / style notes — not findings):*
- `tests/test_phase_trials.py:2558-2562`: `test_prove_parser_contract_phase` exercises `facts --phase ０４ --trials` and `check --prove ０４`, while `trial --phase ０４` is not parametrized there (though `cmd_trial` in `skills/phase/process-phase/scripts/phase_tool.py:3520,3541` does call `_prove_phase`).
- `tests/test_phase_trials.py:2161-2166`: `globals_used` recurses only into child scopes with `get_type() == "function"` (not nested `class` scopes), and `dependencies` does not include `fn.decorator_list` or `fn.returns`; direct references to `forbidden` names there are still caught by `ast.walk(fn)`, and this is acceptable for a project-code regression test.

---

### What Was Verified

- **End marker:** Confirmed `END OF FOCUSED MATERIAL` is present at the end of the focused material in the packet.
- **Repaired cases:**
  - `skills/phase/process-phase/scripts/phase_tool.py:3102-3109` (`_trial_decisions`) and `tests/test_phase_trials.py:2544-2549`: Splits strictly on physical `\n` rather than `splitlines()`, rejecting `\u2028`, `\u2029`, `\v`, `\f`, `\x85` line-break smuggling while preserving CRLF (`\r\n`) rows.
  - `skills/phase/process-phase/scripts/phase_tool.py:3947-3954` (`_replay_deletions`) and `tests/test_phase_trials.py:2552-2555`: Uses `result.get("events")` with `_execution_require(isinstance(events, list) ...)` so missing or non-list `events` raises `ValueError` instead of `KeyError`.
  - `skills/phase/process-phase/scripts/phase_tool.py:3080-3084,3520,3541,6931,8143` and `tests/test_phase_trials.py:2558-2562`: Enforces ASCII phase arguments via `_prove_phase` on Prove CLI entry points (`cmd_trial`, `check --prove`, `facts --trials`) while preserving Unicode `isdecimal()` normalization in `norm_phase` for general planning commands.
  - `tests/test_phase_trials.py:2153-2231`: AST audit covers the live Prove function slice (`_trial_id` through `check_prove`), transitive local global callees (including generator expressions and default arguments), `ast.Import`/`ast.ImportFrom` (including dotted `re._parser` submodules), `ast.Assign` (including tuple unpacking) and `ast.AnnAssign` compiled-matcher propagation, `examples/prove-lending/experiment.py` import checks, and the explicit `external` boundary (`rel`, `issue`, `git`, `trial_checker`, `_premise_notes`, `premise_issues`, `judge_phase_facts`, all shared utilities/subprocess adapters/premise parsers outside the Prove grammar per §§4, 7).
- **Standing check — matchers and inputs traced:**
  1. `norm_phase` (`skills/phase/process-phase/scripts/phase_tool.py:290-298`): Traced `"04"`, `"4"`, `"03.1.2.3"`, `"03.1.2.3.4"`, `""`, `"03."`, `".03"`, `"03..1"`, `"０４"` (accepted for general CLI), `"²"` (rejected by `isdecimal()`), `'"04"'`, `" 04 "`. Exact decimal-segment grammar.
  2. `_prove_phase` (`skills/phase/process-phase/scripts/phase_tool.py:3080-3084`): Traced `"04"`, `"4"`, `"03.01"`, `"０４"`, `"04.１"`, `"٠٤"`, `"04\u00a0"`. Rejects all non-ASCII with `BAD_PHASE` (exit 2) and delegates normalization to `norm_phase`.
  3. `_prior_phase` (`skills/phase/process-phase/scripts/phase_tool.py:3087-3094`): Traced `("03", "04")`, `("03.1", "04")`, `("03", "03.1")`, `("3", "04")`, `("03.01", "04")`, `("003", "04")`, `(" 03 ", "04")`, `('"03"', "04")`, `("03\n", "04")`, `("03.", "04")`, `("04", "04")`, `("03.1.2.3.4", "04")`, `("9"*5000, "04")`, `("０３", "04")`, `(None, "04")`. Reuses `norm_phase` and `phase_key`; catches `(ToolError, ValueError)`.
  4. `_prove_hex` / `_pin_digest` (`skills/phase/process-phase/scripts/phase_tool.py:3072-3077`, used at lines `3195`, `4224`, `4280`, `4387`): Traced lengths `40`, `41`, `63`, `64`, `65` lowercase hex, uppercase `"A"*64`, `"０"*64`, `"a"*64 + "\n"`, `None`, `123`. Reused consistently for close digests, obligation pins, revisions `(40, 64)`, and manifest IDs.
  5. `_trial_decision` / `_trial_decisions` / `_require_trial_decision` (`skills/phase/process-phase/scripts/phase_tool.py:3097-3120`, used at lines `3414`, `3531`): Traced `"| DEC-007 |"`, `"| DEC-007 |\r\n"`, `"| DEC-07 |"`, `"| DEC-0007 |"`, `"| DEC-００７ |"`, `"| DEC-008"` (no closing `|`), `"| DEC-007 \\|"`, `"prose\u2028| DEC-123 |"`, `"prose\r| DEC-123 |"`, `"  | DEC-007 |"`. Matches §6 and §8.
  6. `is_trial_branch` (`skills/phase/process-phase/scripts/phase_tool.py:3316-3321`): Traced `("trial/04/007", "04")`, `("trial/04.1/007", "04.1")`, `("trial/04/７７７", "04")`, `("trial/04/007/", "04")`, `("trial/4/007", "04")`, `("trial/04/07", "04")`, `("trial/04/0007", "04")`, `("trial/04/007\n", "04")`, `(None, "04")`. Exact grammar.
  7. `_replay_deletions` (`skills/phase/process-phase/scripts/phase_tool.py:3944-3957`): Traced `"remove-note"`, `"remove-event-0"`, `"remove-event-1"`, `"remove-event-2"` (len 2), `"remove-event-0"` (len 0), `"remove-event-00"`, `"remove-event-01"` (len 10), `"remove-event-9"` (len 10), `"remove-event-10"` (len 11), `"remove-event--1"`, `"remove-event-+1"`, `"remove-event-１"`, `"remove-event-"`, `"remove-event-" + "9"*5000`, `None`, `1`, missing `"events"`, non-list `"events"`. Bounds digit length before `int()`, avoiding integer-conversion errors on 5000-digit input.
  8. `oracle.identifier` (`examples/prove-lending/experiment.py:61-67`): Traced `0`, `-1`, `True` (`bool` rejected via `type(raw) is int`), `"0"`, `"12"`, `"00"`, `"01"`, `"+1"`, `"-1"`, `"１"`, `""`, `" 1"`, `"1\n"`, `"1" + "0"*5000`. Preserves integer policy and drops `import re`.
  9. Installed challenge measurement and inheritance probes (`devtools/plugin_parity.py:1952-1955,1984-1993` and `tests/test_plugin_parity.py:1592-1605`): Checks exact comma-delimited `"0/1 detected"` / `"1/1 detected"` token (avoiding substring matches like `"21/1 detected"`), exercises `checkout=covered`, `checkout=changed`, and `invalid evidence` under both `"required"` and `"advisory"` modes, and pairs both with per-provider negative-control mutations.
- **Pin synchronization, docs, and component index:**
  - Verified identical SHA-256 pins for `devtools/plugin_parity.py` (`8f4686c7...`) and `tests/fixtures/plugin-parity/cells.json` (`f0c1ca75...`) across `devtools/ci_local.sh:42-43`, `devtools/release_plugins.py:195-196`, and `devtools/plugin_parity.py:94`.
  - Verified synchronized `trials.md` digest (`3d94f3e8...`) for both `process-phase` and `process-roadmap-phase` in `tests/fixtures/plugin-parity/cells.json:517,569`.
  - Verified documentation updates (`docs/phase.html:241-246`, `skills/phase/process-phase/references/trials.md:442-453`) and component index line-number/description updates (`.devtools/components/COMPONENTS.md`, `.devtools/components/modules/_root.md`, `.devtools/components/modules/skills.md`).

---

### What Could Not Be Checked

- Live execution of the §12 verification commands (`pytest`, `devtools/build_plugins.py --check`, `components_index.py --check --strict`, `devtools/ci_local.sh parity`, and runtime `sys.setprofile` guards), as only static packet evidence was supplied.
- Recomputing the actual SHA-256 digests of `devtools/plugin_parity.py`, `tests/fixtures/plugin-parity/cells.json`, and `skills/phase/process-phase/references/trials.md`, as full file bytes are not included.
- Generated plugin mirrors, `devtools/PLUGIN_VERSION` progression against Git tags (`0.2.41` -> `0.2.43`), and the portion of `.planning/milestones/structured-prove-parsing/notes/reviews/phase-3-r2/diff.patch` truncated after 8,481,894 bytes.
- Untouched lines outside the diff hunks in `skills/phase/process-phase/scripts/phase_tool.py`, `examples/prove-lending/experiment.py`, and `devtools/plugin_parity.py` (including whether `re` is referenced anywhere outside the shown hunk in `experiment.py` or how `cmd_trial` persists `args.decision`).

VERDICT: APPROVE
