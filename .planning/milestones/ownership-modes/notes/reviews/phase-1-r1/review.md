### Findings

1. **Regression on untracked `.devtools-receipt.json` (`skills/components/scripts/ontology_admission.py:263-266`)**
   When `components_index.settings.json` is absent, `runtime_inputs()` runs `installed_bytes(root / ".devtools-receipt.json")`, which calls `tracked_bytes` whenever `.devtools-receipt.json` exists on disk.
   - **Input:** An existing valid `admission/1` (or `policy/2`) repo using a plugin exporter (outside `root`), with no `.devtools/components_index.settings.json` and a git-ignored/untracked `.devtools-receipt.json` (supported by `sync.copies`).
   - **Actual vs. expected:** Returns `status: "pending"` (exit 3, `"expected a tracked regular file: .devtools-receipt.json"`); should admit (exit 0) as before, since no managed settings file is missing from a committed receipt. Also, a tracked receipt lacking `"files"` raises `KeyError`. Breaks Claim 2.

2. **Regression on `--exporter` paths containing `..` (`skills/components/scripts/ontology_admission.py:530-534`)**
   Replacing `args.exporter.resolve()` with `args.exporter.absolute()` + `is_relative_to(args.root.absolute())` does not collapse `..` segments.
   - **Input:** `--root /tmp/repo --exporter /tmp/repo/a/../scripts/components_index.py` (or `--exporter /tmp/repo/scripts/../../outside/components_index.py`).
   - **Actual vs. expected:** `is_relative_to` matches lexically, passing `"a/../scripts/components_index.py"` into `tracked_bytes` -> `relative_path`, which rejects `..` and returns `pending` (exit 3); previously resolved cleanly and exited 0. For the second input, an external exporter is misclassified as inside `root`.

3. **Standing check — raw root-path check in `policy_path` (`skills/components/scripts/ontology_admission.py:59-64`)**
   `policy_path` checks `path == "."` on the raw string instead of `relative_path(path) == Path(".")` (unlike `selected_scope:131-133`).
   - **Input:** `policy/2` with `"mode": "disabled"` and `"exclusions": {"./": "all"}` (or `"mappings": "./"`).
   - **Actual vs. expected:** Passes `path == "."`. If `relative_path("./")` normalizes to `Path(".")` (as `selected_scope` implies), `disabled` mode admits `skipped` (exit 0) instead of `pending` (exit 3). *(Unverified against `relative_path` because `ontology_snapshot.py` was truncated.)*

4. **Standing check — string matching `ValueError` diagnostics (`skills/components/scripts/ontology_admission.py:188-191, 372-386`)**
   `verify_review` and `verify_ownership` classify `OwnershipFailure` by matching exact rendered error strings from `ontology_snapshot.py`.
   - **Input:** `advisory` mode with an overlong locator using `"path": "./src/core.py"` (unnormalized string kept by `policy_path`); if `snapshot()` formats the normalized `Path` (`"src/core.py"`), `str(exc)` misses `coverage_errors` and exits 3 instead of warning (exit 0). Similarly, any unwhitelisted coverage error (e.g., deleted locator path) would block. *(Labelled **style / unverified** since `ontology_snapshot.py` was truncated.)*

### What I Verified
- Inspected the full `diff.patch`: `policy/2` validation (`unique_object`, `validate_policy`), `disabled`/`advisory`/`required` dispatch, durable state isolation (`verified.json` and `snapshot-*.json` written only on verified ownership, untouched on `unverified`/`skipped`), deferred `confirm` binding to `policy_sha256` and `revision`, `warning` vs. `current_warning` selection (`ontology_admission.py:491-506`, `phase_tool.py:724-728`, `SKILL.md`s), and the new test matrix. Claim 1 holds across inspected paths.
- **Matchers checked:**
  - `re.fullmatch(r"[a-zA-Z0-9_.@-]+", reviewer)` — tested `""`, `"a b"`, `"rev\n"` (all rejected).
  - `re.fullmatch("[0-9a-f]{64}", ...)` — tested uppercase hex, 64 hex + `"\n"` (rejected).
  - `path == "."` — tested `"./"` (Finding 3).
  - `str(exc)` equality/membership in `verify_review` / `verify_ownership` — tested `"./src/core.py"` locator and deleted-file locator (Finding 4).

### What I Could Not Check
- The packet was truncated (`<truncated 578797 bytes>`) inside `README.md`, omitting the #126 spec and full files (`ontology_snapshot.py`, `ontology_admission.py`, `phase_tool.py`, `tests/test_ontology_admission.py`). I could not verify spec coverage beyond the diff, `ontology_snapshot.py` helpers/exceptions, `require_ontology_start` in `phase_tool.py`, test execution, or SHA-256 digests.

VERDICT: CHANGES_REQUESTED
