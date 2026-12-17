# Phase 2 review repairs · 2026-12-16

The [findings ledger](../../notes/reviews/phase-2-r1/FINDINGS.md) records the disposition of F2–F4. The independent review covers eb16d4b4. No later review has examined repair e7d19add. The supervisor verified both measured attempts against the private extension journal with the released completed-usage checker. Qualification and implementation exited 0 with one and 24 observations respectively.

## Regression evidence

The supervisor applied the measured test changes first on beast-3 at c2c34d35. Python 3.11 and the pinned GND environment were used throughout. PT stands for uv run --no-project --python 3.11 --with pytest python -m pytest. PX adds --with pytest-xdist before python.

| Selection | Exit | Observed summary |
|---|---|---|
| PT tests/test_process_roadmap.py -k dispatch_r1 --tb=short -q before repair | 1 | 6 failed, 15 passed, 208 deselected in 192.60s (0:03:12) |
| Same tests after repair | 0 | 21 passed, 208 deselected in 105.10s (0:01:45) |
| PX tests/test_process_roadmap.py -q --tb=short -n 2 --maxschedchunk=2 | 1 | 10 failed, 219 passed in 3668.19s (1:01:08) |
| PT tests/test_process_roadmap.py --lf --lfnf=none -q --tb=short | 1 | 3 failed, 7 passed, 219 deselected in 1133.62s (0:18:53) |
| Same sequential retry for the remaining three | 0 | 3 passed, 226 deselected in 277.58s (0:04:37) |
| PT tests/test_dispatch_delivery.py tests/test_plugin_parity.py tests/test_plugins.py tests/test_sync.py -k "dispatch or roadmap_probe or worker_probe or roadmap_preview or paired_catalog or independent_cases_cover_the_verified_union" --tb=short -q | 0 | 20 passed, 723 deselected in 395.37s (0:06:35) |

The broad run encountered nine timeouts or barrier failures and one Git directory timestamp difference. Both sequential retries disabled automatic Git maintenance for the test process with gc.auto=0 and maintenance.auto=false. No assertion, timeout or source changed between runs. All 229 roadmap cases have a successful observation across the runs. The cause of the intermittent failures remains unproven.

- F2 failed on forward producer movement at admission. The repaired reader verifies the same direct and transitive proof chain before accepting a newer producer tip. The positive case advances through receipt acceptance. Ten controls cover changed bytes, records, plans, revocation, a rewrite, a transitive change, movement during replay, consumer and coordinator movement and a changed starting ref.
- F3 failed for two inline backtick spans. Both are distinguished from actual fenced examples.
- F4 failed for refresh-cache and two paths containing action words. The reason determines the next action independently of the identifier.

## Delivery

Origin/main at 0ca95c18 already carried 0.2.56. Both plugin copies were generated at 0.2.57 without publishing. The build, merge-base export check, strict component index, staged checks and offline parity exited 0. The reach gate initially needed fresh bindings for unchanged build, parity and release spans. The replay exited 0 with 13 cumulative and three local obligations, none missing.

~~~text
plugin parity: 8 solo, 12 dual, 204 paths, 59 executable pairs, 0 skipped, sha256=6dc68c5032c616102eac64f7e5c7bea87ca7a4bbe7f55f2ec87d7491b9ed235b
~~~
