# Phase 2 snapshot reconciliation

The owner directed us to bypass the mutation-key appointment and freeze. The focused mutation fixture is implementation-authored, and its results carry that limit. The public mapping decisions remain independently reviewed as recorded in the pilot.

The prototype consumes the existing module fact export and a list of reviewed typed assertions. It reads the census from the committed Git tree independently of the export. It retains the structural fact payload with its digest, exposes unindexed Python paths as unresolved and marks other selected files unsupported. Use a clean checkout for the fact revision, with the export produced from those same bytes.

## Replay the public fixture

From the implementation checkout, set REFERENCE to a clean detached checkout at 314499028d906e3ef41633959ef3b7af95fc7f5d. Run the adapter with the already retained export.

```sh
pilot=.planning/milestones/architecture-ontology/notes/pilot
python3 devtools/ontology_snapshot.py --root "$REFERENCE" \
  --facts "$pilot/facts.json" --mappings "$pilot/reviewed-mappings.json" \
  --review "$pilot/public-mapping-review-r1/dispositions.md" \
  --source devtools --source skills --source docs/assets/shots/components.png \
  --output snapshot.json
```

Rerun with `--previous snapshot.json --output replay.json` and compare the two files with `cmp snapshot.json replay.json`. Both invocations and comparison exited 0. An independent Git listing matched all 1,311 census paths. The snapshot showed 23 indexed, 89 unsupported and 1,199 outside-scope paths, and four active reviewed mappings. The output SHA-256 was cee3f1958443ffb8850f48c5c104e3cf226776c3821b438a31482eb7dee63acb.

For mutation refresh, generate facts for the new committed revision. Keep the same mapping ID and issue a new reviewed ruling when moving a source locator. Until then, a previously accepted assertion with missing support remains stale. Refusals preserve the previous file. The CLI uses a temporary file and atomic replacement to publish a completed snapshot. Use `--require-current` when writing a verified snapshot so stale mappings refuse publication. Without this flag, the snapshot is a reconciliation report that may contain stale rows.

This phase exercises committed-tree reconciliation. Staged and ranged refresh, authenticated maintainer authorization, and workflow admission belong to later phases. Use a single writer for each snapshot path.

## Live exporter mutation replay

A disposable clone at the public fixture revision exercised the existing component exporter after each committed edit. At each revision the exporter and adapter exited 0. The recorded assertion states matched the planned outcomes.

| Git edit | Census paths | Active | Stale | Historical |
|---|---:|---|---|---:|
| Original and unchanged rerun | 1,311 | M1, M2, R1, R2 | None | 0 |
| Add indexed module to release | 1,312 | M1, M2, R1, R2 | None | 0 |
| Rename the release evidence file | 1,312 | M1, R1 | M2, R2 | 2 |
| Move the renamed release evidence file | 1,312 | M1, R1 | M2, R2 | 2 |
| Delete the moved release evidence file | 1,311 | M1, R1 | M2, R2 | 2 |

Each mutation updated the fixture catalogue's ownership and retained the authored mappings. The focused CLI tests exercise changed-locator review, absent exporter output, endpoint refusal, omitted fact ownership and atomic preservation of the previous verified output. The live replay used only the already public fixture. No sealed Phase 3 labels were accessed.


## Replay after review fixes

Both snapshot invocations and the unchanged comparison exited 0. The following Git commits and SHA-256 values identify the public live mutation replay. The starting Git census was also checked with git ls-files. Both facts export and reconciliation exited 0 at all five revisions.

| Case | Commit | Snapshot SHA-256 |
|---|---|---|
| Original | 314499028d906e3ef41633959ef3b7af95fc7f5d | cee3f1958443ffb8850f48c5c104e3cf226776c3821b438a31482eb7dee63acb |
| Add | 33318cec56c6e439cfd6eb1846126978cff3b5eb | 7b2554f3aec1b37cae5d6d6d41b5f6cb565733199e412cff48a6ec7b13ab6038 |
| Rename | 4ec2c3cbe581e3abd5c9d3fcabdfd37227554ea9 | 223a833895239772f756468c57513735ddee8fd25fba10c3819465d267cbd5d6 |
| Move | 1d20f6b94419aa55f6783b10a70b2b4d79255d76 | d205505cec4efb6817d5b32fc22d3392a5997759f03f164df94f569ffd4f986a |
| Delete | 1c281c35f3281436e25245a13127faaef69efb81 | 8367d5fa1c79f3e83a15179788ac558a4b5776d50f96ae4b124de927e20b897b |

The mutation revisions and their full snapshots are retained locally outside the repository. The tests exercise a standalone comparable Git fixture. The Fable round requested changes. Its 13 findings and the post-review verification dispositions are under reviews/phase-2-r1. One reviewer is one reviewer. The repaired bytes were checked locally.
