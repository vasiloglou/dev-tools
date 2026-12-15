# Extension delivery review

Gemini read all 40 changed files in the diff through tests/test_sync.py. It checked the proposal and effect, refusal paths, both policies, packaging, parity, docs and evidence controls. The later duplicate file bodies and plan were truncated. The spec appeared in the diff. Gemini did not run commands or read the full trial exports.

[Reproduction on the reviewed sources](../../phase-2/review-controls.md)

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | Unavailable check-out and re-parsing accepted input | yes | blocking | fixed | 542d9656b7cb92d1aaed638cfdbe655c201e1086 | Missing and malformed populations exit 1. Duplicate entries and YAML expose the second parser. Reordered JSON already works. Check each input with test_checkout_population. |
| F2 | Hardcoded caller mode | yes | hardening | fixed | 542d9656b7cb92d1aaed638cfdbe655c201e1086 | test_model_change_caller_mode uses a real 0664 copy. Compare the source mode and digest. |
| F3 | Authored contract counted as generated | yes | completeness | fixed | 542d9656b7cb92d1aaed638cfdbe655c201e1086 | Check the six changes against the manifest and correct trials.md. |

The unnumbered style observations concern redundant substring checks behind exact digests, pinned fixture formatting, and JSON decoding at the beginning of a pinned output. The installed artifacts and builder have separate parser and mutation checks. No general YAML editing or arbitrary GND output formats are claimed.

Two substantive rounds maximum. Stop earlier for a majority of findings caused by repair or two consecutive flat or rising counts with falling severity. Use executable controls for any remaining defects.

| Round | Seats | Counts | Caused by repairs | Blocking | Severity | Verdict |
|---|---|---|---|---|---|---|
| 1 | Gemini | 3 | 0/3 | 1/3 | Unrated | CHANGES_REQUESTED |
