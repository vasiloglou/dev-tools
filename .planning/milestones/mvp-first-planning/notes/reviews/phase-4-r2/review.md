### Findings

**F1** (`skills/phase/process-phase/scripts/phase_tool.py:4460-4473`, plus synced copies in `plugins/dvtm` and `plugins/dvtp`): `gate_problems` checks `_premise_notes(pl, pdir, nn)` only under the single literal branch `if target == "tests_approved" and pdir:`, whereas line 4471 reads `context.read_text(encoding="utf-8")` for every status with `STATUSES.index(target) >= STATUSES.index("tests_approved")`.
- **Counterexample**: Symlink `.planning/phases/01-scan/01-CONTEXT.md` to an external file (without `evidence_gate: required`) and call `gate_problems(pl, "01", "plan_approved")` (or any later status).
- **Returned vs expected**: Skips `_premise_notes` and opens/reads the redirected file at line 4473 instead of refusing with `["premise: unsafe premise notes"]` before reading `context`.

### Verified
- **Partial sync & draft proof**: `roadmap_premises` (`phase_tool.py:1178-1197`) loads `native_adapter()` only when `_declaration_lines` matches; `premise_binding` (`milestone_state.py:170-194`) returns `None` when `depends == []` before reading `Path` `proof`.
- **Matchers tried**:
  - `_declaration_lines` / `_declaration_attempt` (`phase_tool.py:1142-1165`): matches `dvt-premises {"claims": {}, "depends": []}`, `dvt-premises`, `- dvt-premises null`, `~~dvt-premises~~ {`, `dvt-premises "unterminated`; ignores `<!-- dvt-premises -->`, ``See `dvt-premises` [above](#claims).``, `dvt-premises "hidden" names a claim.`, `dvt-premises "term".` (Pre-existing behavior: `See dvt-premises [1]` parses as a JSON array.)
  - `_premise_notes` (`phase_tool.py:1168-1175`): allows symlinked ancestor and `Path(".")`; blocks child symlinks in `roadmap_premises` and `check_prove`.
  - `gate_problems` `target == "tests_approved"` branch: failed on `target="plan_approved"` (F1).
- **Gate extraction**: `_plan_approval_problems` (`phase_tool.py:4425-4452`) preserves exact check order, `problems` state, and exception handling.
- **Fixture isolation**: `devtools/plugin_parity.py:1096-1130` sets `--local` `maintenance.auto=false` and `gc.auto=0` only in the disposable repo and keeps strict `_snapshot` comparison; `ci_local.sh`/`release_plugins.py` pins match.

### Could not check
- Packet truncated after `milestone_state.py:759`: full `phase_tool.py`, `rel()` behavior at `check_prove:2792` (`rel(pl.root, path)` with unresolved `pl.root` vs resolved `path`), `_snapshot()`, SHA-256 pin recomputation, and live test runs.

VERDICT: CHANGES_REQUESTED
