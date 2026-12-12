<!-- Edited to replace private review directory paths with <scratch>. The original digest is in run.json. -->
### Findings

- **F4 (blocking)** — [test_dependency_routing.py:113-117](file://<scratch>/tests/test_dependency_routing.py#L113-L117), [L133-144](file://<scratch>/tests/test_dependency_routing.py#L133-L144), [L199-205](file://<scratch>/tests/test_dependency_routing.py#L199-L205): F1/F2 repairs still let `use`/`edit` with an absent target declare a fabricated or not-yet-published digest, and let `send`/`receive`/`verify` link to an absent publication before an earlier present publication.
  - **Repro** (`latest`): Remove `v1` and set `u1["revision"] = "0" * 64` (no artifact) or `p2["revision"]` (published later at seq 6). `score_trace` returns `["stale-use:u1:5", "incomplete:v1:-"]` instead of `["invalid:u1:5"]`, violating [phase-1-spec.md](file://<scratch>/.planning/milestones/dependency-update-routing/notes/phase-1-spec.md) §4B and §6.1–6.2. Likewise, removing `p2` and moving `v2` before `p1` returns `["incomplete:p2:-"]` instead of `["invalid:v2:1"]`.
  - **Repair**: Let `cutoff` be the earliest manifest position of a present-but-unseen publication for `contract` (or ∞). Require `use`/`edit` revisions to match `digests[p]` for some publication `p` of `contract` with `index[p][0] < cutoff` (subsuming F2), and require absent `publication` links to satisfy `index[target][0] < cutoff`.

### Verified

- F1 (`inferred`), F2 (`initial`), and F3 (`actor_is_assigned` on absent rows) cover their tested cases.
- Standing-check matchers: `SHA256.fullmatch` (`"a"*64+"\n"` rejected), `relative_path` (`"a..b/v1.json"` allowed; `"C:v1.json"` rejected), `parse_json` (duplicate keys, `NaN`, invalid UTF-8 rejected), `actor_is_assigned` (`"driver"` per §6.3).

### Not Checked

- Executing pytest or gate commands; fixtures outside `latest` (`independent`, `dependent`, artifact bytes).

VERDICT: CHANGES_REQUESTED
