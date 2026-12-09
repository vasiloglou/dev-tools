# Review of architecture-ontology at 11abff45: CHANGES_REQUESTED

The Phase 2 committed-tree reconciliation is sound for what its tests exercise, but the Phase 3 receipt eligibility rule and the builder-to-lookup contract are not established.

This is a static read of the pasted excerpts only. I ran nothing: no tests, no reproductions, no blob digest checks. Every reproduction below is derived from the code, not observed.

## Blocking

1. **Enhanced-receipt eligibility is tied to whole-source equality, not to the snapshot or its mappings** (`components_index.py:1626-1638`).
   - **Over-invalidation:** line 1636 requires every counted `.py` file and `COMPONENTS.md` in the view to be byte-identical to the receipt's `head`.
     - Reproduction: after `tests/test_tools.py:5070`, add `src/widget/extra.py` and record a decision citing the enhanced receipt. `facts --search` then drops it from `eligible`, and line 1646 counts it unresolved.
     - An enhanced receipt therefore cannot back a decision about any new or changed counted module, which is what the "existing reuse decision receipt" exists for (`phase-3-spec.md:10`, "invalidates only the corresponding enhanced evidence").
     - `check_search_brief` passes a filtered `evidence` set at line 1822, so the equality probably never holds there; lines 1800-1819 were not supplied.
   - **Under-invalidation:** the equality covers only files `wanted()` selects (lines 1462-1470). Evidence under a snapshot `--source` scope but outside the counted directories can change without invalidating the receipt. This depends on `counted_source` and the exporter, which I could not see.
   - **Mappings unread:** `binding['mappings']` is written at line 2007 and never read. Nothing rechecks the cited mappings' state or evidence digests.
   - **Test coverage:** the only assertion on line 1636 is `test_tools.py:5082-5085`, which mutates the evidence file itself. The "stale" case at 5072-5079 invalidates by file digest (line 1630), not by mapping state.
   - **Fix:** recheck the digests of the cited mappings' evidence in the view instead of comparing all sources. If the owner intends point-in-time receipts, this becomes a documentation and test item.

2. **A builder-verified snapshot can make every lookup exit 2, and no test feeds builder output to lookup.**
   - **Missing `evidence` key:** the builder stores the whole facts payload as `structure` (`ontology_snapshot.py:207`) and requires only `format`, `revision` and two fact relations (lines 134-143). Lookup requires `data['structure']['evidence']` (`components_index.py:1997`).
     - Reproduction: the facts shape in `tests/test_ontology_snapshot.py:43-46` publishes with `--require-current`. Any `search --ontology` on that snapshot then fails with "invalid ontology structural evidence", including queries that should abstain.
     - Whether the real `facts --modules` export always carries `evidence` is not shown.
   - **Retired or subsystem endpoints:** the builder accepts any endpoint in `component_is_listed` (lines 138, 108). Lookup rejects retired or subsystem endpoints at lines 1924 and 1972, before the query filter at 1979. If the exporter lists retired components, retiring one that has an active mapping breaks all lookups while `check_current` passes.
   - **Test coverage:** the lookup test uses a hand-written snapshot (`test_tools.py:5039-5051`) with no `scope`, `history` or `facts_sha256`, a fake inventory and `review_sha256` of `"1" * 64`.

## Non-blocking defects

3. **A withdrawn mapping becomes stale when omitted** (`ontology_snapshot.py:195-197`). Publish a withdrawal, then rerun with that entry pruned from the mappings file. The row is rewritten as `stale`, `check_current` refuses at line 322, and lookup reports it as a stale mapping. Re-adding the withdrawn entry recovers it. No test reconciles a published withdrawn row; `test_ontology_snapshot.py:308` is check-only.

4. **The consultation binding is optional** (`ontology_snapshot.py:312`). The test refuses `"ontology": None` (`test_ontology_snapshot.py:230-234`), but deleting the key passes. Any legacy receipt with an ancestor `head` then satisfies `--consultation`.

5. **IDs are not canonical.**
   - The builder accepts IDs with surrounding whitespace (line 86), but lookup strips the query (`components_index.py:1925`). A responsibility `"scan.source "` is active yet unreachable by ID, and lookup falsely abstains.
   - Matching uses casefold across three namespaces with no label for which one matched.
   - Two `owns` mappings for one responsibility are both accepted. `--limit 1` shows only the alphabetically first owner, with no ambiguity notice (lines 1987-1995).
   - Summaries omit the mapping and responsibility IDs, so identical summaries collapse at line 1995.

6. **Committed-mode provenance is declarative.** `check_mapping_review` runs only in maintenance mode (line 181). `test_ontology_snapshot.py:114-116` renews a mapping by changing the ruling string while citing the same unrelated `review.md`. This is consistent with the owner's ruling, but "issue a new reviewed ruling" (`phase-2-reconciliation.md:22`) is unenforced there.

7. **A stale mapping reactivates without a new ruling when its bytes return.** An unchanged mapping is recomputed at lines 166-171, so renaming the file back restores `active`. This is defensible but untested, and it sits awkwardly with "until then … remains stale".

## Evidence gaps

8. **Legacy snapshots:** there is no fixture. Missing `history`, `scope`, `revision` or `review_sha256` surfaces as a bare `KeyError` exit 2 (lines 150-182). A snapshot without `tree` is refused by lookup as "does not match the clean current Git view" (lines 1919-1922). `FORMAT` is unversioned across the repairs.

9. **Refusals are not reason-anchored:** `test_mutations_and_atomic_refusal` asserts only exit 2 (lines 49-56). Argparse errors and any caught `KeyError` or `TypeError` also exit 2, so a regression could pass.

10. **Untested lookup paths:**
    - Lookup by assertion ID, by component ID and for `owns` mappings.
    - `--limit`, and an unknown ID while active mappings exist.
    - Abstention with `--record`. By code it writes a receipt with empty `mappings` that is eligible.
    - Enhanced receipts in staged or range tree views.
    - A receipt produced by `record_search` accepted by `check_consultation`. The test hand-writes a receipt without `path` (`test_ontology_snapshot.py:198-199`), which line 1629 would reject with `KeyError`.

11. **Notes:**
    - The mutation-replay commits and snapshots are "retained locally" (`phase-2-reconciliation.md:53`), so the table's digests are not publicly reproducible.
    - `phase-2-reconciliation.md:24` defers staged and ranged refresh to later phases, yet it is merged and tested.
    - No run of the A2 fallback on public inputs is evidenced; the 28-test count predates it (`phase-3-spec.md:29-33`).

## Optional hardening

12. Smaller items:
    - `previous_snapshot` reads any out-of-repository path unverified (line 300).
    - A non-ancestor prior revision after a squash or rebase has no recovery except dropping history (line 157).
    - The staged synthetic commit hash varies with the `GIT_AUTHOR_NAME` and `GIT_COMMITTER_NAME` environment variables (lines 263-268).
    - A binding to a digest-matching non-JSON file raises at `components_index.py:1632`, even for a baseline.
    - The `manual` parameter is never passed (line 418).
    - Author and reviewer distinctness is a string comparison only.

## What holds

- **Census:** it comes from `ls-tree` independently of the facts (lines 51-80), and facts naming absent paths are refused.
- **Refusal and replay:** refusals never touch the output (publish at 428 follows all checks), and unchanged replay is byte-stable.
- **Stale detection:** content, rename, move, delete, owner change and delisted endpoint all mark a mapping stale (lines 108-121).
- **History:** ruling rollback is refused against history (lines 175-180).
- **Lookup:** it fails closed on a dirty tree or mismatched revision, and ordering is deterministic.

## Not seen

`validate_search_record`, `counted_source`, `files_at`, the facts exporter, `judge_search` and the search rules, `check.py`, and `reviews/phase-2-r1`. Findings 1 (under-invalidation and brief) and 2 depend partly on these.

**CHANGES_REQUESTED**