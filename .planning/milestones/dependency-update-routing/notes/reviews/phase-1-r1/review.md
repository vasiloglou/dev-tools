<!-- Edited to replace private review directory paths with <scratch>. The original digest is in run.json. -->
### Findings

**F1 — Contradictory references to an absent `verify`, `use`, or `send` are accepted** ([test_dependency_routing.py](file://<scratch>/tests/test_dependency_routing.py#L105-L110), [L127-L131](file://<scratch>/tests/test_dependency_routing.py#L127-L131))
- **Repro:** From `latest`, remove `v1` from `events` and set `u2["verify"] = "v1"`. Then `u1` (`seq=5`, `v1.json` digest) and `u2` (`seq=9`, `v2.json` digest) both link to absent `v1` with conflicting digests. (Same if `s1` is absent and two `receive` rows reference `s1` with different `recipient` or `publication`.)
- **Actual vs expected:** Returns `["incomplete:v1:-"]`; should return `["invalid:u2:9"]` because one `verify` event cannot have two revisions.
- **Repair:** Record inferred constraints per absent target (`revision` for `verify`/`use`; `(recipient, publication, revision)` for `send`) and reject conflicting subsequent references.

**F2 — `use`/`edit` before an observed initial publication bypasses causal-order and staleness checks** ([test_dependency_routing.py](file://<scratch>/tests/test_dependency_routing.py#L188-L191))
- **Repro:** From `latest`, remove `v1`, move `u1` before `p1` at `seq=1` (shift `p1, s1, r1` to `seq=2, 3, 4`), optionally setting `u1["revision"] = "0"*64`.
- **Actual vs expected:** Returns `["incomplete:v1:-"]` because `current is None` skips comparison; should return `["invalid:u1:1"]` since `u1` precedes observed initial publication `p1`.
- **Repair:** For `use`/`edit`, when `manifest["contracts"][contract]["initial"] in present`, require `last_publication.get(contract) is not None`.

**F3 — Forged actors in `manifest["expected"]` go undetected when absent** ([test_dependency_routing.py](file://<scratch>/tests/test_dependency_routing.py#L76-L87), [L195](file://<scratch>/tests/test_dependency_routing.py#L195))
- **Repro:** From `independent`, change `manifest["expected"][4]` (`p2`) actor to `"stranger"` and omit `p2` from `events`.
- **Actual vs expected:** Returns `["incomplete:p2:-"]`; should return `["invalid:-:-"]` because `"stranger"` cannot publish `"metadata"`.
- **Repair:** Validate actor roles for unseen `expected` rows (`producer` for `publish`, `"driver"` for `send`, assigned `consumers` otherwise) before emitting `incomplete`.

### Verified
- Inspected `score_trace`, `score_fixture`, fixtures, README, and spec §6.
- Standing-check matchers tested by trace with untested inputs: `SHA256.fullmatch` (`"0"*64+"\n"`, Arabic-Indic `"٠"*64`); `relative_path` (`"output/..foo/v1.json"`, `"//host/share/x"`, `"c:a/b"`); `parse_json` (multiline/Unicode escapes, nested duplicate keys, `-Infinity`). None broke.

### Could not check
- Running `pytest`, code execution, and live filesystem/symlink checks (no tools).

VERDICT: CHANGES_REQUESTED
