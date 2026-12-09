# Phase 3 adversarial review: ontology lookup

**Verdict: CHANGES_REQUESTED.** I did not run anything: this is a static read of the pasted diff, and the working directory has no repository. Each repro below is derived from the code and still needs executing; behaviour of helpers outside the diff (`tokens`, `view_file`, `values`, `write_record`) is assumed where noted.

## Blocking

**1. A delegation target is ranked as an owner, with an identical score to the delegator.**
`components_index.py`, hunk `@@ -1876,6 +1893,89`, `for component in names: offer(component, label, offer_text, 1, summary, identifier)`.
- Both endpoints get the same label, text, score and summary, so only the alphabetical `id` tie-break decides top one.
- Repro: reverse `"components"` in the test fixture to `["widget.scan", "widget.job"]`. `widget.job` still prints first, now as the delegate target.
- This breaks "show each endpoint's responsibility separately" and "retain ownership and relation as separate evidence". It also contaminates the Gate C ownership top-one and top-three counts.

**2. "Reviewed" provenance is self-declared and never verified.**
Same hunk, snapshot gate and mapping loop.
- The only check is that the snapshot's own `revision` and `tree` fields equal HEAD. Nothing ties it to Phase 2 reconciler output, resolves `ruling`, or checks evidence locators against the tree.
- The test proves it: a hand-written JSON is accepted at authority 1, and its `src/widget/job.py:1-2` evidence is `def queue_render(): pass`, which does not support the assertion.
- `"evidence": []` or `"ruling": null` also pass, printing `[; ruling None]` as a reviewed hit.

**3. A catalogue declaration can outrank and replace a reviewed assertion.**
Same hunk, `offer()` and the unconditional catalogue loop.
- `score = (int(exact), authority, …)` puts an exact catalogue verb `(1, 0)` above a reviewed term match `(0, 1)`. `ranked` keeps one hit per component, so the reviewed hit, its locators, ruling and mapping ID are dropped.
- Repro (assuming `tokens` splits on non-alphanumerics without stemming): query `start render inventory enumeration` on the fixture. `widget.job` comes back as a catalogue declaration with `mapping: None`, ranked above the reviewed `widget.scan` hit.
- The approval allows catalogue support only "when no reviewed assertion matches", and declared verbs are not reviewed aliases.
- "Exact" is also token-subset (`label_terms <= words`), not an exact stable ID. Any query containing the words `widget` and `job` is exact for `widget.job`.

**4. Receipt eligibility accepts a snapshot the search itself would refuse.**
Hunk `@@ -1607,7 +1617,12` in `search_facts`.
- `current` compares file bytes only. It never re-checks the snapshot's `revision`/`tree` against the evaluated view or the receipt's `head`, and the recorded `mappings` are never read.
- Repro: after recording `enhanced`, commit a change to `src/widget/job.py` and leave `snapshot.json` alone. `search --ontology` exits 2, yet `facts --search` should still list `enhanced` as eligible.
- A committed snapshot cannot contain its own commit hash, so it must be untracked at search time. The test only covers that worktree case; staged-tree and per-commit PR evaluation are untested and will not find the file unless it is committed later.
- Any byte change, including a reformat or an unrelated mapping, invalidates every enhanced receipt on that path. That is coarser than "only the corresponding enhanced evidence".

**5. The enhanced path can mint an eligible receipt the default comparator would not.**
Hunk `@@ -3012,6 +3113,22` in `main`, plus the `offer()` threshold.
- The ontology branch returns before `search()` runs, and abstention still records a bound receipt with empty hits.
- Term matches need at least two overlapping words, so a query such as `render` abstains here while the default search has `widget.job` to offer.
- `--limit 0 --record` prints "ontology abstains" for a query that has matches and still writes a receipt.
- Whether an empty-hit receipt satisfies `require_search` depends on code outside the diff; it needs a test either way.

## Should fix

- **Same-name ambiguity is not surfaced.** Two active mappings with the same responsibility collapse silently to the lowest mapping ID. This is deterministic, but arbitrary.
- **Coverage is a global count, not a diagnostic.** A stale mapping for exactly the queried responsibility yields the same "no supported component matched" as a true miss. The docs say it "reports paths"; it prints two integers. States other than `active` and `stale` are skipped uncounted.
- **Write-side path is not validated like the read side.** `ontology_search` stores `Path(path).as_posix()` unchecked, while `validate_search_record` rejects `..` and absolute paths. If `view_file` accepts `sub/../snapshot.json`, the tool writes a receipt it later refuses to read.
- **No delivery sync is visible.** The diff touches one script, one doc and one test. If a Codex copy or built artifact exists, it is now out of step.
- **No freeze artifact.** The stopword list and thresholds are tuning constants with no recorded digest for the custodian to check before reserve queries.

## Test gaps against the spec list

- **Not covered:** exact ID, alias, collision, deterministic tie, observed relations (the fixture has `"evidence": {}`), catalogue-only fallback, and revision or tree mismatch (only the dirty worktree case is tested).
- **Old receipt reading:** the "legacy" receipt is written by the new code, not loaded from a pre-change fixture.
- **Fixture provenance:** the snapshot is synthetic rather than Phase 2 output.

## Held up on reading

- **Determinism:** sorted mapping iteration, strict `>` replacement and a total final sort key make the ordering deterministic, given a deterministic `tokens`.
- **Default path:** it is untouched when `--ontology` is absent.
- **Receipt compatibility:** `record_search` stays signature-compatible, and receipts without an `ontology` key validate and stay eligible as before.

## Gate C

Nothing here is evidence for Gate C. The reserve target of at least 11/12 ownership top-three hits, with all 9 baseline hits retained, is unobserved. Findings 1 and 3 would distort those metrics, so they should be fixed before the freeze.

CHANGES_REQUESTED
