Focused review of phase-5-r1 F3–F5 repairs in `skills/phase/process-phase/scripts/phase_tool.py` (and synced plugin copies).

**Findings (regressions)**
- **F1** (`skills/phase/process-phase/scripts/phase_tool.py:884-896`, `estimate_ranges`): `re.match(r"([0-9]+)[.)]?(?:[ \t]|$)", title)` with `depth = min(...)` lets any digit-prefixed H1 title hijack spec section depth. Counterexample: `# 01 — Reader Spec\n\n## 10. Size\ndvt-estimate {"source":[1,2]}\n`. Pre-patch returned `{"source":[1,2]}`; post-patch matches `"01"` at level 1 (`depth=1`), excludes `## 10. Size` at level 2, and returns `{}`.
- **F2** (`skills/phase/process-phase/scripts/phase_tool.py:724-746`, `planning_headings`/`phase_sections`): `heading[2].strip()` preserves CommonMark closing `#` sequences. Counterexample: `## 4. Phases\n### Phase 1\n## Verification ##\n| Case |\n|---|\n| Read |\n`. Post-patch yields `title="Verification ##"`, fails exact membership in `("verification","validation","gates")`, and ends `phase-1` prematurely (`gates=0` vs pre-patch `1`).

**Verified (by trace; matchers and inputs tried)**
- **F3** (`obligation_changes`, L800–809): deferred→active reactivation now counts in `transfers`; active→same, active→deferred, and newly added IDs remain unchanged.
- **F4** (`prose_decision`/`prose_estimate`, L944–954): rejects arbitrary suffixes (`...bytes. REJECTED`) and fenced fake rulings. Restricting `Adopt §7` to three literal lines is an explicit documented contract narrowing (`spec-note-contract.md`), not an undocumented fixture fit (extension/tightening, not a regression against the new spec).
- **F5** (`unfenced_lines` L683–697, `gate_count` L754–760, `measure_draft` L777–798, `plan_reuse_fields` L2113): traced CRLF/CR/LF + UTF-8 offsets, nested shorter/longer/mismatched/inline/4-space fences, `#comment` inside fences, and per-file roadmap summing (no cross-file table/fence bleed; duplicate IDs rejected; `plan_reuse_fields` behavior preserved).
- All five `phase_tool.py` copies and parity/release pin updates are consistent across the diff.

**Could not check**
- Packet truncated before full source files; could not inspect unshown helpers (`planning_signals`, `obligation_map`, `markdown_tables`, top of `prose_decision`), recompute SHA-256 pins, or execute `pytest` (read-only).

VERDICT: CHANGES_REQUESTED
