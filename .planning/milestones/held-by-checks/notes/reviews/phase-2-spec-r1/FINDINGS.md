# Findings ledger: phase-2-spec-r1

One row per finding the review returned, under the reviewer's own id. Fill every cell:

- Reproduced: yes or no. A finding is believed only once it is reproduced against the bytes.
- Class: blocking, hardening or completeness, assigned here, not by the reviewer
  (review-convergence.md).
- Disposition: fixed, deferred, rejected or open.
- Repaired at: for a fixed finding, the commit or tag that holds the repaired bytes. Those
  bytes are unreviewed until a later round reads them; `review_tool.py status` says which.
- Notes: the regression test for a fixed finding, the target for a deferred one, the reason
  for a rejected one.

If the review returned no findings, replace the table with the line: No findings.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | Stable model reference | yes: GND v0.5.2 builds the header with the model argument | blocking | fixed in spec | pending local commit | F1 specifies the basename for extraction and verification. |
| F2 | Git line-ending conversion | yes: git cat-file --filters yielded different hashes for the same blob with autocrlf true and false | blocking | fixed in spec | pending local commit | F2 adds LF attributes and cross-checkout verification. |
| F3 | Rule gate can run no examples | yes: rules_check.test tracks absent examples separately from its wrong count | blocking | fixed in spec | pending local commit | F3 requires all three IDs and six measured outcomes. |
| F4 | Legacy fixture uses the current writer | yes: _older_note calls handed_over and edits Markdown only | hardening | fixed in spec | pending local commit | F4 separates authentic legacy and current-companion fixtures. |
| F5 | Joining literal and encoded paths | yes: runs/a b and runs/a%20b encode to different strings | hardening | fixed in spec | pending local commit | F5 encodes verified literal paths once. |
| F6 | Surrogate display case | yes: _CONTROL accepts controls but omits U+DC80 through U+DCFF, which a UTF-8 writer cannot encode | hardening | fixed in spec | pending local commit | F6 requires the public write with a visible entry. |
