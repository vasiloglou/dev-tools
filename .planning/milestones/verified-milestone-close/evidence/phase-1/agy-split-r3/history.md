### Findings

- **F1** (`skills/workflow-routing/scripts/prompt.py:668-688`, `1549-1551`): `_correction_signal` misses structured decisions, native declarations, and revocations in `NNN-close-records.md`. `marker` (`674`) only matches line-start `dvt-*` followed by `{`, `[`, or EOL, and `dvt-*` is absent from `keys` (`672-673`); `field` (`677`) only matches keys after optional `- ` or `{`/`,`. Counterexamples in a valid-header `004-close-records.md` body: `dvt-decision: revoked`, ```` ```dvt-close\nquestions: []\n``` ````, `> decision: revoked`, or `- **Decision:** revoked` (matching `FIELD_LINE` at `31`). Expected: reject correction and withhold completion. Actual: `_correction_signal` returns `False`, emitting completion with `corrections.count == 1`.

- **F2** (`skills/workflow-routing/scripts/prompt.py:622-634`, `691-729`, `1410-1411`): `_external_native_signal` and `_structured_decision(..., external=True)` miss cited external decisions, attestations, and markers before allowing record-format fallback:
  1. `decision` (`716`) captures trailing YAML comments into `match[1]`, so `decision: owner approved # ok` in cited `docs/ruling.md` fails `_DECISION_VALUE.fullmatch` (`727`); `- decision: owner approved` misses `^[ \t]*decision`; `ruling: owner approved ...` is unchecked.
  2. `_structured_decision` (`628-632`, `external=True`) ignores `{"attestation": {"sha256": "..."}}` in cited `docs/receipt.json` without `plan_sha256`/`attestation_sha256`/`milestone`/`decision`, and line `706` skips JSON arrays (`[...]`) in text/YAML files.
  3. Non-`plan|spec`, non-`_native_path` external docs (`714-715`) omit `dvt-close|obligation|mvp|plan-review` and miss inline/HTML-comment `<!-- dvt-decision ... -->`.
  Expected: require native verification. Actual: returns `False` and allows record-format fallback (`residuals.count == "unknown"`).

- **F3** (`skills/workflow-routing/scripts/prompt.py:1451-1456`, `1473-1476`, `45-54`): `_check_archive_bytes` discards the attribute value (`_`) from `git check-attr --all -z --stdin` (`1455-1456`) and reads `transformed` files via `bounded_file` (`1476`), enforcing `MAX_FILE` (256 KiB) despite line `1474` checking `budget.remaining` (8 MiB). Counterexample: `.gitattributes` sets `* -ident` (emitting `(path, b"ident", b"unset")`) or `*.md ident` (no `$Id$`) on an unmodified, uncited 300 KiB archived file `.planning/milestones/old/artifact.bin`. Expected: completion succeeds. Actual: `bounded_file` raises `ValueError("file exceeds lookup limit")`, withholding completion.

### Verified
- Git traversal (`345-407`): pins `HEAD`, rejects shallow repos and `info/grafts` (`lexists`), disables replace/lazy-fetch/fsmonitor/commitGraph, walks unfiltered first-parent edges (512-commit cap), rejects merges/roots through close while ignoring earlier merges, records both rename endpoints and `later_paths`.
- Record-format approval (`479-577`, `1374-1431`): enforces scoped subjects, unique trailers, canonical plan binding, single owner ruling + ordinary gate, and strict milestone additions.
- Symlinks & races (`45-54`, `1443-1563`, `1672-1709`): rejects symlinks in `tree`/citations/`_REVIEW_SETTINGS`, verifies archived symlinks via `lstat`/`readlink` without dereferencing, disables `filter.*.{clean,process,required}` before `diff-files`, runs two workspace passes, rechecks `HEAD`, and bounds time/bytes/files/envelope.

### Could Not Check
- Omitted sections of `prompt.py` (`_native_close`, `_native_lines`, `_native_close_message`, `opt_in`, `write_guard`, `LOOKUP_ERRORS`), installation/sync/upgrade paths, and runtime tests.

END-176-history-59d98bb5b1
VERDICT: CHANGES_REQUESTED
