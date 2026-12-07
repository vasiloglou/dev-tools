All 49 SHA-256 values in the brief matched the files. I edited nothing in the repository. The reproductions ran in scratch folders under `/tmp`, and I removed the two copies I made of the project.

**Short answer:** the six controls do close r1's F1–F5. I found one new counterexample next to the shutdown fix: project code that runs while Python shuts down, after the last `atexit` callback, is reported `unseen` even though it ran.

## 1. Findings

**F1 · `skills/commit-checks/scripts/reach_probe.py:125-135` (`finish`)**
- **Problem:** `finish` is registered on `atexit` first, so it runs last and writes the reply at the end of the `atexit` phase. Some project code still runs on the main thread after that, while Python tears the interpreter down: `__del__` on module globals and `finally` blocks in suspended generators. None of it is recorded, yet the report says status `complete`, scope `main-process-main-thread`, and the target `unseen`.
- **Reproduce:** at the top of the corpus `cli.py`, add:
  ```python
  from paper.scan import run as _scan
  class Closer:
      def __del__(self): _scan(Path('inputs/sample.txt'))
  KEEP = Closer()
  ```
  Run the `render` scenario without `expect_stdout`.
- **Result:** the observer exits 0 with status `complete` and stdout `'rendered one two\nscanned 2 words\n'`, but reports `paper.scan:run` as `unseen`. The output of the target it calls unseen is in the reported stdout. `reference.py` also prints both lines and exits 0. A generator version gives the same result: `def _gen(): try: yield 1 finally: _scan(...)` with `G = _gen(); next(G)`.
- **Context:** `reach.md:41` limits `entered` to import, the command and *registered* shutdown callbacks, so this case is outside the documented boundary. The report's `scope` field doesn't say so. The fix is either:
  - state that limit in the report and in `reach.md`, or
  - write entries out as they happen, so entries during teardown are kept.

  The owner decides whether this is blocking. r1's F1 had the same consequence and was classed blocking.

## 2. Checked and found true
- **The six controls:** on `757c502` they pass (6 passed). On a scratch copy of `3c9b11c` with r1's `diff.patch` applied, all six fail at their observation assertions, which is the right reason.
- **Shutdown cases that are handled correctly:**
  - `weakref.finalize` reports `entered`.
  - A `logging.Handler.flush` that runs at shutdown reports `entered`.
  - An `atexit.register` made from inside an `atexit` callback is never run by CPython. The observer and the reference launcher agree on that.
- **Origin:** a namespace-package layout (with `paper/__init__.py` removed) matches `reference.py` and isn't wrongly refused.
- **Standing check (code fitted to its examples):**
  - `console_target`, tried with `'paper.cli : main'`, extras `[extra]` and Unicode names: all resolve correctly. It correctly refuses `App.main` and a bare module.
  - Read only, no input built:
    - the decorator `first_line` minimum;
    - the filter that drops modules named like standard-library ones (a flat-token check);
    - the `<module>` name check in the trace.

  None of these has a breaking input.

## 3. Not checked
- **Threads and child processes:** out of scope under decision D2.
- **Other Python versions:** I ran only Python 3.11.
- **The 186-test selection:** not re-run; the driver already ran it.
- **Evidence row `a78a687b…` in `.devtools/reach-evidence.json`:** its replay, `build_plugins.py --check`, records no lines run in `python_reach.py`. I did not class it.

The same review is saved in the plan file, `~/.claude/plans/read-users-nikolaosvasiloglou-glowing-star-of-5e7f007c-6c3f-4351-81fb-aff3b0e0cc03.md`, for copying into `reviews/phase-1-r2/`. That was the only file this session could write.

VERDICT: CHANGES_REQUESTED
