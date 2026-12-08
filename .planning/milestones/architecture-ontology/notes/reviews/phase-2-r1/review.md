**Verdict: CHANGES_REQUESTED.** Invalidation can be bypassed in several one-step ways, and the focused test does not exercise several of the checks the notes credit it with.

## What I could verify

- **Not run:** this session had no repository and no execution, so every finding comes from tracing the pasted code by hand. I did not check the packet's SHA-256 values, the output digest `d31f57aa…`, the 1,311-path census, or the live-replay table.
- **Internally consistent:**
  - The census arithmetic holds (23 + 89 + 1,199 = 1,311).
  - The replay table's path counts and "Historical 2" match the code's semantics.
  - The four assertions and the session ID in `reviewed-mappings.json` match `dispositions.md`.
  - The line references 140, 141 and 495 in `dispositions.md` agree with the locators.
- **Independence:** I am the same model (Claude Fable 5.2) as the pilot reviewer, so this is not model-independent of that review.

File aliases:
- `S` = `devtools/ontology_snapshot.py`
- `T` = `tests/test_ontology_snapshot.py`
- `N` = `.planning/milestones/architecture-ontology/notes/phase-2-reconciliation.md`
- `M` = `.planning/milestones/architecture-ontology/notes/pilot/reviewed-mappings.json`
- `D` = `.planning/milestones/architecture-ontology/notes/pilot/public-mapping-review-r1/dispositions.md`

## Findings: invalidation and replay

1. **Omitting `--previous` disables all reconciliation** (`S:122`, `S:175`, `S:132-140`).
   - Consequence: with no previous snapshot there are no priors and no history, so a changed mapping under its old ruling is accepted and the existing output is overwritten with history erased. Nothing ties `--previous` to `--output`, to the same scope, or to an ancestor revision.
   - Repro: at `T:92`, rerun the refused same-ruling `renewed` mapping without `--previous`. Expect exit 2; the trace gives exit 0, `active`, and empty history.

2. **Deleting a stale mapping passes `--require-current`** (`S:142-144`, `S:184`).
   - Consequence: removing a mapping from the input needs no ruling. The row moves to history and the snapshot publishes as current.
   - Repro: after the rename at `T:80`, write `[]` to the mappings file and run with `--previous … --require-current`. Expect refusal or a recorded reviewed withdrawal; the trace gives exit 0.

3. **A superseded ruling can be replayed** (`S:133-138`).
   - Consequence: the check only rejects different content under the same ruling. Reverting to an earlier version under its earlier ruling passes, so an amended assertion (M1 and R1 were both "Amend") can be rolled back without review.
   - Repro: accept A under `review-1`, then B (assertion changed only) under `review-2`, then resubmit A under `review-1`. Expect exit 2; the trace gives `active`.

4. **Evidence in "unsupported" files is accepted with no ownership check** (`S:49-57`, `S:91-95`).
   - Consequence: a regular non-`.py` file has a digest and line count but no `components`, so the owner clause never fires. A mapping citing `src/opaque.rs`, or the PNG in the pilot scope (`N:15`), goes `active`, while an unindexed `.py` is stricter.
   - Repro: add a mapping whose only locator is `src/opaque.rs` lines 1–1 with the correct digest. Expect refusal; the trace gives `active`.

5. **Mapping fields are not typed; an integer ID breaks replay and the ruling check** (`S:70`, `S:127-131`, `S:142-143`).
   - Consequence: `"id": 7` is accepted but serialized as `"7"`, so `last.get(7)` misses on the next run. An unchanged rerun gains a history row, so `cmp` fails. A changed mapping under the same ruling is accepted. A mapping that later goes stale is refused as "new", which blocks publication.
   - Repro: run the fixture with `"id": 7`, rerun with `--previous`, and compare bytes. Then change the assertion under the same ruling.

## Findings: census

6. **Symlinks, submodules, non-`.py` Python and out-of-scope modules lose their ownership facts silently** (`S:47-57`, `S:61-62`).
   - Consequence: `link.py` (mode 120000), a gitlink (160000), `.pyi` files and extensionless scripts are all "unsupported". A submodule's contents are never censused. If the facts assign any such path, or a path outside `--source`, the `components` are dropped with no error because line 61 only checks presence in the tree.
   - Repro: commit a symlinked `src/link.py` and an owned `tools/x.py` outside scope, with facts rows for both. Expect refusal or a distinct disposition.

7. **`--require-current` ignores unresolved census rows** (`S:184`, `N:21`).
   - Consequence: a "verified" snapshot can publish with any number of unresolved Python paths, and with zero mappings.
   - Repro: at `T:74`, add `--require-current`. The trace gives exit 0 with `src/unknown.py` unresolved.

8. **Delegations carry no responsibility and nothing links them to an ownership mapping** (`S:74-78`, `M:43-66`, `M:68-93`).
   - Consequence: R1 and R2 state what is delegated only in prose. Withdrawing M1 leaves R1 `active` with no owner for the delegated responsibility. Two mappings can also claim the same responsibility for different components. Endpoint order is stored but never checked.
   - Repro: publish R1 without M1, then publish two `owns` mappings with the same `responsibility` and different components. Both are accepted.

## Findings: test and evidence strength

9. **The "endpoint refusal" test is vacuous, and many mutants survive** (`T:109-112`, `N:37`).
   - Consequence: `bad` reuses `mapping`, whose evidence path `src/original.py` is already gone, so it is refused for stale evidence whether or not `S:82` exists.
   - Mutants that pass the suite, by trace:
     - delete the endpoint check (`S:82`);
     - delete the owner-intersection clause (`S:94`);
     - drop the history lookup in the ruling check (`S:133`);
     - delete any of the guards at `S:59-60`, `S:61-62`, `S:68-71`, `S:87-90`, `S:96-97`, `S:105-107`, `S:128-129`;
     - replace `publish` with `path.write_bytes`, since every tested refusal happens before `S:186`.
   - Never exercised: delegation, a second component, in-place edits of an evidence file, ownership transfer, and revert.
   - Repro: run those mutants. For the endpoint case, use current evidence with an unlisted component.

10. **Publication is not durable and changes the file mode** (`S:158-166`).
    - Consequence: there is no `fsync` of the file or directory, so a power loss can leave an empty or truncated snapshot. `NamedTemporaryFile` creates the file as 0600, so every publish makes the snapshot owner-only. A symlinked output path is replaced by a regular file.
    - Repro: assert the output mode after a run under umask 022, and patch `os.fsync` to assert it is called.

11. **The live mutation replay is not reproducible from the packet** (`N:25-37`, `N:19`).
    - Consequence: there are no commit IDs, scripts or per-step digests, and the "planned outcomes" are implementation-authored. The `cmp` replay proves only determinism. The "independent Git listing" method is unstated, and if it was `ls-tree` it shares the implementation's source.
    - Repro: retain a script and per-step snapshot digests, and add the in-place edit, ownership transfer and component delisting cases.

12. **Mapping provenance is asserted but not bound** (`S:67-71`, `M:10`, `D:3`, `D:12`).
    - Consequence: `ruling`, `author` and `reviewer` are free strings, and the test self-issues `review-2` (`T:95`). No digest of `D` or `review.md` is in the mapping.
    - Review gaps the packet itself shows:
      - The reviewer saw author-selected excerpts with tools disabled, in 77 seconds.
      - `D:12` concedes the brief omitted the second call site at line 919.
      - The amended M1 and R1 texts ride on the same `r1` ruling with no visible re-review.
      - The typed fields (`relation`, `responsibility`, locator ranges) are not in the disposition table.
    - Authentication is deferred by `N:23`, but digest binding is in scope.
    - Repro: require a ruling-artifact digest in each mapping, and fail when it is absent from the tree.

13. **Minor issues.**
    - Digests are taken from blobs (`S:51-52`) but the test computes them from the working tree (`T:32`). Under `autocrlf`, LFS or filters, valid mappings are refused, and the clean check (`S:105`) does not prove the facts came from those bytes.
    - `--source src/` or `./src` is rejected (`S:31`).
    - A `--previous` file that is a JSON list raises an uncaught `AttributeError`, giving exit 1 with a traceback (`S:120`, `S:187`).
    - History is a content-keyed set sorted by bytes (`S:124`, `S:154`), so it has no order or revision and cannot show when a row was superseded.
