# Reproductions before phase 2 repairs

The coordinator ran the new tests in a disposable local clone at f546b6b4 without a remote. Only the two test files below were copied from the proposed change.

```sh
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugins.py tests/test_commit_checks.py -k 'paired_custom_override or paired_gsd_archive or paired_legacy_spelling or paired_roadmap_grammar or paired_hint_from_header_only or paired_workflow_guard or paired_milestone_links' --tb=short
```

Exit 1 with `22 failed, 4 passed, 195 deselected in 6.34s`. Two custom overrides, two GSD histories, one argument hint, four provider spellings, two coordinator links, three headings and eight direct guards failed. These failures include every requested repair family. The SHA-256 values below name the observed intermediate files and diagnostic output retained outside history. Only a holder of these local bytes can recheck the digests.

```text
da4985b45cfd9fdc556d740b14ad4c1725e03154fa2403b53ea51b3f7efcca61  p2red.txt
cb383bbdb90a8bef858cd4d337a0f4912e8b74979a6cb41c8515f961ea25f774  tests/test_plugins.py
e95406828196bf17dfccf190955ecdb67eb56fab0965921f8a776814b65c120b  tests/test_commit_checks.py
```
