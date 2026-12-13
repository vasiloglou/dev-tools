# Review reproductions at 1eab0828

A local clone without a remote, checked out at 1eab0828, received only the three modified test modules. The coordinator ran the selection below. These observations are independent of any later edits to those cases.

```sh
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugins.py tests/test_release_plugins.py tests/test_ci_local.py -k 'bootstrap_history or migration_history or metadata_schema or tracked_cache or skill_header or closed_policy or union_permissions or historical_release or untrusted_bootstrap_runner or release_migration' --tb=short
```

Exit 1 with `30 failed, 13 passed, 134 deselected in 68.08s (0:01:08)`. Collection completed. Three migration comparisons, four release migrations, four bootstrap jobs and one release runner check failed. Five metadata cases, two cache paths, three headers, five invocation policies and three alias or protocol cases failed. Several cases reached a generic early refusal instead of the required diagnostic. The historical release case already succeeded and adds coverage only.

The complete log contains private paths. The following digests refer to the retained local run outside history. The log is checkable only by a holder of those bytes.

```text
e58767315a81d4f604e02c98a9a3e7a56194c30556119b7962104be93b03eaae  redfix.txt
ab0ed69b367d05efcc513387a62b968c0113d403cad35189220229d1cde4cea3  tests/test_plugins.py
b6587fe1f1b14dbb2b1b91f4bfde913a24765023342e6319fc5feacb31858212  tests/test_release_plugins.py
4eff65f52de3d344658989964de8bb789e41206e9dcb155e5dbe8f688bdc68fa  tests/test_ci_local.py
```
