# Compare two implementations offline

From the dev-tools checkout with Python 3.11+ and pytest installed, run

```sh
python -B -m pytest -q -s -p no:cacheprovider tests/test_trial_comparison.py \
  -k 'matched_implementations or failed_trial_and_partial_coverage or trial_import_comparison'
```

This prints two bounded reports and checks both installed importers. The
fixture copies the scripts into temporary directories, uses an isolated
home and substitutes a local writer for the provider. No provider account,
network or client is needed. The patch stays in the disposable project.

Both candidates must double the input and then add one. The same committed
test checks a positive and a negative input. The trial using the absolute
value of the input fails the negative case. Inspect these expectations
alongside the emitted pairs.

| Measurement | Primary | First trial | Failing variant |
|---|---:|---:|---:|
| Test exit | 0 | 0 | 1 |
| Added / deleted lines | 2 / 1 | 1 / 2 | 1 / 2 |
| Reproduced blocking / hardening / completeness | 0 / 0 / 0 | 1 / 1 / 0 | unknown |
| Fresh input | 20 | 10 | 10 |
| Cache read | 7 | 3 | 3 |
| Cache write | 4 | 0 | 0 known, one row unknown |
| Output | 9 | 10 | 10 |
| Reasoning output | 2 | 2 | 2 |

The two runs each have one matched outcome. Only the first has a matched
review and complete cache-write evidence. The primary's 17 seconds, review
observations and token counts are synthetic. The trial time comes from the
pre-import run and may round to zero. Git and the locked test supply
independent line counts and exits. Replay checks the retained observations
without authenticating their author or reproducing a run. It gives no
cost verdict or authority to adopt a patch.

Run `python -B -m pytest -q -p no:cacheprovider tests/test_trial_comparison.py -k zero_line_comparison`
to replay a measured failure and a success with no edits, an unchanged
primary, empty-file creation and deletion, and a change of executable bit.
Each pair contributes one outcome. Removing the retained zero-byte patch
drops matched coverage to zero.
