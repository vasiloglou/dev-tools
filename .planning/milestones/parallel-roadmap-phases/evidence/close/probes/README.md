# Close evidence for #248

The owner narrowed the local close claim on 2026-12-21 after reviewing the limitations from [close-r1](../../../notes/reviews/close-r1/review.md).

> Accept those limits for local close and name the follow-ups

This replaces the mid-phase recovery claim in plan §2 and G3 for this ruling only. The approved plan is retained. G2 has a separate limit on governed merge evidence. The dev-tools maintainer owns the following four follow-ups.

| Observation | Limit accepted at close | Follow-up and acceptance check |
|---|---|---|
| G3 · Stopped after a partial commit | A fully committed completion can settle. A stopped worker with only the tested revision remains held on resume. No automatic continuation between commits was demonstrated. | Before claiming stage-level restart, authenticate the exact committed prefix and remaining grant. Resume at the next authorized stage with no duplicate charges. Use the stopped-prefix example. |
| Phase 2 F1 · Lost ancestry | A verified writer must be an ancestor of the new tip and its entry must match. Restoring bytes alone works only with retained ancestry. A squash with the same bytes still waits. | Before supporting rewritten histories, define a verified successor operation over the old writer, authorized new proof, current entry and checkout. Retain the hold until then. Never clear the book by hand. |
| Phase 2 F3 · Stale status | Bound status and takeover both exit 1 on stale observations. Refresh the read-only snapshot and ask for status again. Never infer settlement. | At the next status contract change, distinguish an inconclusive read from an effect requiring reconciliation. Verify the exit and message for both operations. |
| G2 · Inherited merge control | The unmodified positive governed merge observation was not obtained. The original inherited case fails at the staged check on this branch and on 016de540. The dropped-evidence refusal works. | At the next governed fixture update, make its attribution path compatible with the component census and require both original cases to exit 0. Run the governed verifier on actual candidate merges before any live qualification. |

## Reproduce

The tests ran outside the checkout on beast-3. Copy each `.py.txt` file to a disposable directory without the final `.txt`, then run from the project root using the file names in the table. Point `RELEASE` at the released dvtm 0.2.103 root for the takeover example. Keep `test_close.py` and `test_stop.py` in separate invocations. The IDs change with each disposable Git history.

```sh
uv run --no-project --python 3.11 --with pytest python -m pytest -q "$dir/test_close.py" --tb=short
RELEASE="$P" uv run --no-project --python 3.11 --with pytest python -m pytest -q "$dir/test_stop.py" --tb=short
uv run --no-project --python 3.11 --with pytest python -m pytest -q "$dir/test_findings.py" --tb=short
uv run --no-project --python 3.11 --with pytest python -m pytest -q "$dir/test_inherited.py" --tb=short
```

| Script | Results | What it measures |
|---|---|---|
| test_close.py | [trace](trace.txt), [events](events.json) | Six linked checkouts, two-parent publications, agent identities, both source ranges, output checks and stale proof replay. Each fixture regression compares the expected product blobs with the tested and merged trees. |
| test_stop.py | [result](recovery.txt), [takeover](stop.json) | Uncertain stop after the worker completion, sibling progress, old reservation reader, one settlement per phase, stale status and an explicitly exposed partial. The [first attempt](first-stop.txt) used the wrong loader and [failed](first-recovery.txt). |
| test_findings.py | [result](findings.txt), [partial commit](prefix.txt), [squash](squash.txt) | These assertions confirm limitations. Exit 0 means the hold or wait reproduced. |
| test_inherited.py | [isolated control](isolated.txt), [original](parents.txt), [base](base.txt) | The extracted inherited scenario moves only product/feature.py to product/tests/feature.py in its Git fixture. The variant does not replace the failed original. The two original logs abbreviate the home directory as ~. |

The staged diagnostic on the failed inherited fixture reported the following in stdout.

```text
{"action":"Blocked","catalog":"guide/catalog/COMPONENTS.md","cause":"ambiguous_scope","recovery":"Resolve ambiguous_scope at product/feature.py, then retry changed","target":"changed","version":1,"workflow":"milestone"}
```

The fixture sets package_dir to src. The component census also considers Python files outside that package. The counted_source rule excludes tests directories. This explains the control difference. Neither test changes production settings.

[Selected gates](runs.json) include the generated-plugin build. No project-wide tests or live workers ran. The host remains responsible for decisions, regenerated catalog, verified notices, regression receipts and governed replay. A fixture accepting a merge ID cannot certify those host duties.
