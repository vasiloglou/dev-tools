# Phase 1 checks and review coverage

Implementation 247aa621 replaced separate configuration readers with a command-scoped scalar parser. The first repairs are at 7e325d0d with updated reach evidence at b3f72771. The [six gate results](verification.json) and [console output](gates.txt) cover 7d9bbe98c58a3f223ed268683ee3a2f1db0cb896. This is an evidence-lane result under the [owner ruling](../../002-review-ruling.md). The numbered phase record requires a completed private driver observation after this implementation turn.

## Checks

The designated remote machine ran Python 3.11 with GND 0.7.1. The exact commands appear in [spec §12](../../notes/phase-1-spec.md). For MUTATIONS only, the environment exposed pytest-xdist with five workers and short tracebacks. FOCUS executed 387 tests including the configuration corpus. AUDIT selected one of those tests again. MUTATIONS executed 316 tests. No required case was skipped. BUILD and INDEX exited 0 without output. PARITY covered 8 solo and 12 dual cases, 194 paths and 56 executable pairs without skips.

The [reach check](reach.txt) used the retained anchor against codex/prove-base-abfbdc00. It exited 0 with eight cumulative and twenty local obligations, none missing. This comparison is against the approved base, abfbdc00. Main advanced during the phase. Reconcile the six reported conflicts and rerun the relevant comparisons before close. GitHub reported no checks for the conflicting branch at the tested head.

The [additional probe](installed-isolation.txt) ran the two-trial test directly against each generated script. For each invocation the fixture received a fresh project. The installed parity runner separately exercises a valid pair, wrong allow and conflicting pin. To repeat the additional probe from the repository root on the designated machine, use the following script.

```sh
python - <<'PY'
import tempfile,runpy
from pathlib import Path
api=runpy.run_path('tests/test_phase_trials.py')
project=api['project'].__wrapped__
for provider in ['dvtp','dvtm']:
 for layout in ['process-phase','process-roadmap-phase']:
  project.__globals__['TOOL']=Path(f"plugins/{provider}/skills/{layout}/scripts/phase_tool.py").resolve()
  with tempfile.TemporaryDirectory() as root:
   api['test_prove_configuration_isolation'](project(Path(root)), 'source', None)
  print(provider,layout,'two-trial isolation OK',flush=True)
PY
```

## Earlier attempts

- The first five configuration selections exited 1 against e4ec6963. The 320-input corpus and the [old reader observation](../../notes/phase-1-corpus/baseline.md) predate production changes.
- Two packaging attempts caught stale documentation and catalog digests. Refreshing both and the two runner pins restored the parity check.
- The initial isolation and audit tests exposed two bad test assumptions. An inheritance prefix followed by EXP and a colon is reserved. A local variable named scalar does not call the unrelated global function. Correct the fixture and check global symbol resolution. Six targeted cases then exited 0.
- Early reach checks needed the original anchor ref transferred to the remote checkout. The growing check_prove mixed goal validation with document selection. Extracting goal validation made the boundaries explicit. Regenerate the actual obligations and bind their replay evidence after each source change. The first staged commit check also requested component descriptions, which were updated before commit.
- Intermediate focused selections executed 367, 369 and 381 tests as coverage grew. Interrupted or superseded batches, including the partial mutation runs on 247aa621 and b3f72771, supply no final gate credit. The complete batch on 7d9bbe98 ran from a clean checkout.

## Independent reviews

Gemini 4 Neon High through agy requested changes in both rounds. No other model reviewed this phase. No review log or private usage data is included.

1. [Round 1](../../notes/reviews/phase-1-r1/review.md) on 247aa621 saw the generated reader and a truncated packet. It missed the spec and tests. The [ledger](../../notes/reviews/phase-1-r1/FINDINGS.md) covers five findings. Eleven regressions failed and the reverse-order control succeeded before repair. All twelve, the parser audit and the corpus succeeded afterward.
2. [Round 2](../../notes/reviews/phase-1-r2/review.md) on b3f72771 confirmed the end of the focused material, which included the spec and the shared source, documentation, parity and test diffs. The generated inventory after that material was truncated. The [ledger](../../notes/reviews/phase-1-r2/FINDINGS.md) covers two findings. Six cases failed and six controls succeeded before repair. The focused repair selection then executed 29 tests and exited 0.

The same reviewer returned five findings then two. Both second-round findings concerned the previous repair, a ratio of 2/2. The approved two-round limit and the convergence rule both stop review. Review status exits 1 for each older round against the latest commit because the bytes changed. The final repairs have executable evidence and no independent approval. The second review also noted that phase 1 addresses configuration only. Markdown and evidence validators remain separate obligations.

## Refactoring review

Refactors EXECUTED. Share document bytes for the lifetime of one command. Separate the goal checks and verdict predicate from the command coordinator. Distinguish delimiter closure from escape validity and pin attribution from parsing. Preserve the unrelated generic planning reader. The source reader gained 299 lines and removed 89 relative to the phase base. The trials tests gained 307 lines. Generated mirrors and the component pages are excluded.
