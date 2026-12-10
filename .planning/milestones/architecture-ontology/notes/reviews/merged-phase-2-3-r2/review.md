# Follow-up review: 44c9f9b against 11abff4

**Verdict: READY.** I found no concrete reproducible blocker in the diff, and all three prior findings are fixed as written. This is static reading only; I ran nothing, and line numbers are post-image positions derived from the hunk headers.

## Prior findings

| Finding | Status | Anchor |
|---|---|---|
| Enhanced eligibility compared the whole Python view and ignored cited Rust | Fixed | `components_index.py:1603` `ontology_receipt_current`, called from `search_facts` at `:1653` |
| Exact lookup rejected builder output without structural evidence | Fixed | `components_index.py:2017` `ontology_search` |
| Omitted withdrawn rows turned stale | Fixed | `ontology_snapshot.py:203` `snapshot` |

- **Receipt eligibility:** the check now covers the snapshot digest, format and revision, catalogue equality with the receipt head, and a per-locator file digest for the bound mapping IDs in any language. Malformed bindings fail closed.
- **Ordinary receipts and ancestry:** `not binding` short-circuits exactly as before, and the head is only read when ancestry holds.
- **Exact lookup:** the test now builds its snapshot through the real builder and looks up `r1`, `widget.scan`, the responsibility ID, and an abstaining ID.
- **Retired components:** the builder now marks mappings to retired components stale (`ontology_snapshot.py:141-147`), and search skips them instead of raising (`components_index.py:1991-1993`).
- **Withdrawn rows:** the row is carried verbatim, so `accepted[identifier] != row` is false and no history entry is added.

## Blockers

None.

## Hardening (non-blocking)

1. **Null digest passes** (`components_index.py:1627-1628`): a missing source gives `None`, which equals a locator whose `sha256` is JSON `null`. Return `False` when `source is None`.
2. **Empty mapping list passes** (`components_index.py:1618`): `binding['mappings'] == []` skips the loop, leaving only the snapshot and catalogue checks. Require a non-empty list, or confirm `--record` never writes one.
3. **Withdrawn state is trusted from `previous`** (`ontology_snapshot.py:203`): this is the first non-stale state inherited without input-side review. Require `row["mapping"].get("disposition") == "withdrawn"`, and confirm how a manual `--previous` file is authenticated.
4. **Loosened structure access** (`components_index.py:2017`): `data.get('structure', {})` also accepts a snapshot with no `structure`, and a non-dict value now raises `AttributeError`, which the unseen `except` may not catch. `data['structure'].get('evidence', {})` fixes the finding without loosening.
5. **Padded IDs in older records** (`ontology_snapshot.py:88-90`): the whitespace check runs before the disposition check. A previously accepted padded `id` or `responsibility` can no longer be re-supplied or withdrawn; it can only go stale by omission.
6. **Upgrade impact of retirement** (`ontology_snapshot.py:141-144`): a repository with active mappings on deprecated components will fail `--require-current` until a reviewed withdrawal or re-ruling. This fails closed, but deserves a release note.
7. **Uncached reads** (`components_index.py:1615`): the catalogue and snapshot are re-read for every enhanced receipt, where the old code cached per head.

## Evidence gaps

- **Staged and range positive control:** `tests/test_tools.py:5113-5123` asserts only that the enhanced receipt is ineligible. An always-false result under `--staged` or `--range` would pass.
- **Staged and range attribution:** old lines 5075-5085 are outside the diff, so I cannot tell whether the snapshot still matches the binding digest at staging. If it does not, those assertions never reach the cited-Rust check. The worktree case at `:5090-5093` does prove it.
- **Search-side retired branch:** nothing tests `components_index.py:1991-1993`. It is reachable only with pre-repair snapshots or facts lacking `component_has_status`, and I cannot see whether `stale += 1` runs before query matching.
- **Leftover `available` references:** the name is removed at `:1941`, and the rest of `ontology_search` is outside the diff. No test supplies structural edges, so a leftover reference there would not be exercised.
- **Status fact shape:** only `deprecated` is tested (`tests/test_ontology_snapshot.py:81-87`). I cannot confirm the exporter's `duplicate-of` shape, that `is_retired` agrees with it, or how `components` is used elsewhere in `snapshot`.
- **Withdrawn omission through the CLI:** the test at `tests/test_ontology_snapshot.py:322-340` calls `snapshot()` directly with re-stamped facts, not `--staged` or `--range-base`. It does not assert history is unchanged, edit or move the withdrawn row's cited source, or cover rows already turned stale by the old defect.
- **Unseen helpers:** `view_file` (commit-ish handling outside worktree mode, path confinement, `OSError`, end-of-line filters) and `search_json` (exception type).
- **Plugin copies:** the rebuilt copies and `devtools/ontology_snapshot.py` are not in the diff, so I cannot confirm they match.

## Checks not performed

I did not run the 36-test repair suite, the plugin rebuild, the strict component checks, or the cumulative replay (9 obligations, 0 missing). Those remain reported local evidence. I also ran no Git-backed reproduction of worktree, staged or range selection, and did not inspect any code outside the hunks.