### Findings

**F101** `skills/workflow-routing/scripts/prompt.py:718-725,797-798,1167-1168` — **False positive: `#` lines truncate `## Open questions` and bypass the sweep.**
`_native_sections` resets `active = None` on any unfenced line starting with `#` that does not match `titles`.
- *Counterexample:* `002-phase-1.md` has `## Open questions` containing `### Follow-up` or `#176: who owns archival?` followed by `Who retains backups?`; or `003-close.md` has `## Open questions` starting with `### Remaining` followed by an unresolved question.
- *Expected vs actual:* Expected: all questions under `## Open questions` are required in `verification.json` `sweep`, and unresolved close questions reject completion. Actual: `_native_sections` drops the `#` line and all following lines in that section, falsely emitting completion.

**F102** `skills/workflow-routing/scripts/prompt.py:702,832-835,1015-1018,1176-1180` — **Self-contradictory `auto-intake.md` binding breaks delegated native trees.**
Delegated plan (`1176-1180`) and phase (`1015-1018`) approvals both bind to `notes/auto-intake.md`, require a single `dvt-decision` (`702`), and `pin()` it unchanged through C3 (`833`), yet require mutually exclusive payloads (`scope="plan"` vs `scope="spec"` with `phase` and `spec_sha256`).
- *Counterexample:* Any valid `auto=true` milestone with delegated approval on both plan and `phase-1`, or on two phases (`phase-1` and `phase-2`).
- *Expected vs actual:* Expected: valid delegated native milestones emit completion. Actual: no single `auto-intake.md` can satisfy both predicates, so completion is always withheld.

**F103** `skills/workflow-routing/scripts/prompt.py:607-648,1240-1247` — **Record-format close rejected when citing normal external files.**
`_close_evidence` merges all external cited paths into `tree` (`1240`) before running `_native_path` and `_native_text` across all of `tree` (`1245-1247`).
- *Counterexample:* A legal record-format close citing `tests/test_verification.py` (matches `_native_path`), `prompt.py` (contains `dvt-close`), a binary file (`UnicodeDecodeError` at `626`), or a non-JSON file starting with `{` (`JSONDecodeError` at `625`).
- *Expected vs actual:* Expected: external cited files are digest-verified without triggering native classification or decode failures. Actual: `_close_evidence` routes to `_native_close` (which fails) or raises a caught `ValueError`, suppressing completion.

**F104** `skills/workflow-routing/scripts/prompt.py:900-904,1152-1154` — **Changing or deleting `.devtools/review_tool.settings.json` between units breaks native replay.**
`review_command` calls `self.pin(path, at)` (`903`), requiring the settings blob at `plan-r1`/`phase-1` to match `self.tree[path]` at C3, and `1153` only loads it when present at `proof.head`.
- *Counterexample:* A valid native milestone where `.devtools/review_tool.settings.json` is updated or removed between `plan-r1`/`phase-1` and `close` (while constant within each unit's `[policy..base..parent]` at `944-948`).
- *Expected vs actual:* Expected: each review validates against settings committed at `at`. Actual: `pin()` raises `ValueError` or `KeyError`, withholding completion.

### Verified
- Static review of `skills/workflow-routing/scripts/prompt.py` (`1-77`, `488-1269`, `1331-1342`, `1751-1756`): C3 change sets, residual counting, owner/delegated close decision bindings, and `_NATIVE_PHASE` exclusion of `AB2`.
- `tests/test_tools.py:11488-11642`: single-phase `.planning` native close parity, residual counts (`0`/`1`/`3`), malformed sweeps, bad approval/attestation/citation/grant cases, and `004-close-records.md` correction.

### Could not check
- Omitted sections of `prompt.py` (`78-487`, `1270-1330`, `1343-1750`), `phase_verification.py`, and runtime execution.
- Native parity under `my plans` (renamed to `.planning` at `tests/test_tools.py:11498`), multi-phase milestones, and delegated plan/phase approvals.

END-176-native-47da51bd14
VERDICT: CHANGES_REQUESTED
