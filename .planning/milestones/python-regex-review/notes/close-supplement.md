# Close review evidence supplement

The product revision is cd8da210 on base 020fde87. All later files are milestone records. Gemini requested more evidence on the four-phase close. The owner asked for minimal CI on the Mac. The supplemental checks ran on beast-3.

## F1 · Release

At cd8da210, `uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_release_plugins.py::test_toolchain_pin_regenerates_source_and_both_plugin_copies -q` exited 0 (1 passed in 4.64s). `uv run --no-project --python 3.11 python devtools/release_plugins.py status` exited 1 as designed for a pending release. It reported 104 changed plugin files since 0.2.45 and 0.2.66 ready, with no stale generated files. No tag was created. The BUILD, EXPORT and PARITY gates in record 007 exited 0.

## F2 · Full runs and exact rechecks

Private raw logs retained on beast-3 under dev-tools-regex173.gFYpVlDI, SHA-256 below. Private temporary paths are omitted from the public record.

```text
close-results/SLOW.log 0fb8396d8fbd3a40befe5c40c1fa7dedf189a199a3829860e4db83d806eb8f7c
final173/SLOW.log 9550c580526ddb47f8da5cdd48183603d760e4f6bea1100d096a72de6c16d0d5
repaired-results/SHIP.log 3a47a5e7155bb83aa4a68a51afab90187e9df8c6b8718ffcdd4a75f32d98fe73
repaired-results/SCRATCH.log 17d262425b543621958b6acada2360d3b31bf25d2d743515e8c2a9af0eb0ca88
```

At 43b9b108, `uv run --no-project --python 3.11 --with pytest python -m pytest tests -q` with inherited parallel options exited 1 (6694 passed, 5 failed, 4 skipped). See notes/review-history/two-phase-close-r1/FINDINGS.md for the commands and reruns. At b846f33 the full run in record 007 exited 1 (7070 passed, 12 failed, 4 skipped). Both skipped three invalid UTF-8 filename fixtures on macOS and the opt-in live model test. No green full suite is claimed.

Every failed node in the second run is listed below. SHIP covers the first four. SCRATCH covers the remaining eight. Both ran on cd8da210 with a private `TMPDIR=$(mktemp -d /tmp/dvt173.XXXXXXXX)` exported. SHIP used PYTEST_ADDOPTS='-n 3 --dist worksteal'. SCRATCH ran after unsetting PYTEST_ADDOPTS. Scratch isolation was a runner correction. The four delivery cases required code or catalog repairs.

```text
tests/test_reach_upgrade.py::test_parity_upgrade_reach[plugins-v0.2.45-False-phase]
tests/test_reach_upgrade.py::test_parity_upgrade_reach[plugins-v0.2.45-False-milestone]
tests/test_plugins.py::test_paired_catalog[dvtp]
tests/test_plugins.py::test_paired_catalog[dvtm]
tests/test_review_tool.py::test_agy_packet[success]
tests/test_review_tool.py::test_agy_packet[nonzero]
tests/test_review_tool.py::test_agy_packet[timeout]
tests/test_review_tool.py::test_agy_packet[invalid-utf8]
tests/test_review_tool.py::test_agy_packet[subject-changed]
tests/test_review_tool.py::test_agy_packet[missing-agent]
tests/test_review_tool.py::test_agy_panel
tests/test_review_tool.py::test_replacement_route_reuses_native_cli_controls[deepseek-agy-gemini-4-neon-high-high]
```

## F3 · Residuals

The first close F3 questioned capture and delegation. The interrupted driver remains a gap, superseded by a fresh implementation with 93 observations. Phase attestations retain observed usage. The owner approved the redesign, delegated further rulings and accepted misses. P2-R1 was rejected after the old and new passive doctor reported identical results for the managed legacy hook. The first close F4 concerned incomplete documentation. The revised sweep reports precision changes, dispatch fields and limitations from records 002 and 003. Rulings 001, 004 and 006 identify changes after the plan review. No reviewer approved those plan deltas. Ruling 006 uses affected verification after the two full runs.

## F4 · Later owner instructions

Ruling 006 authorized PR updates only. The owner subsequently wrote “ok merge” and “Yes, use the administrator exception for #182 only” after being asked about the missing GitHub approval. This authority applies only after checks clear. These later instructions authorize a future merge and supersede the earlier PR-only boundary. They do not authorize a release or represent a completed merge.
