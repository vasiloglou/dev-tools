# Findings ledger: phase-1-r1

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | Parity probe omits required | yes | completeness | deferred | — | Add a required probe to the next plugin parity expansion. Required and governed branches are already tested against each solo install by test_desktop_usage_selected and test_desktop_usage_governed. Keep both suites in ENTRY. |
| F2 | Audit misses pathlib reads | no | hardening | rejected | — | On beast-3 the CPython open audit event for Path.read_text returned str True for type and equality with str(path). |
| F3 | Missing entry described as pending | yes | hardening | fixed | 2d87a8c0 | Checked exact page text against the live table and verify.md. Only fresh entry permits pending verification. Wording repair after review. |
| F4 | Escaped pipes in exception decisions | yes | completeness | deferred | — | Reproduced unauthorized hook exception with a valid DEC-001 and escaped separator before the marker. Same split in base 31a88c74. Preserve governed enforcement per plan §4. Refer decision_cells alignment to the owner’s next governed completion change, with entry and replay fixtures together. Use plain text for this exception meanwhile. |
