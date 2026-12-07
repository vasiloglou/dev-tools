<!-- Edited by review_tool.py sanitize: 1 absolute path(s) replaced with <repo> or <home>. The reviewer's words are otherwise unchanged; run.json holds the SHA-256 of the original. -->
The focused gate is still running with the pinned GND. I'll add its result when it finishes.

My verdict on phase-1-r1 is **CHANGES_REQUESTED**. The observer handles the corpus, the refusal cases and trace tampering correctly, but it reports two things as complete measurements when they aren't. Every file the brief names matched its SHA-256. I edited nothing in the repository. All reproductions ran in a scratch repo under `/tmp/p1review.FKo1`.

## Findings

**F1 · blocking · `skills/commit-checks/scripts/reach_probe.py:124`**
- **Problem:** tracing is switched off before Python shuts down, but `atexit` handlers still run project code in the main process and main thread. That is inside the stated scope.
- **Reproduce:** in the corpus `cli.py`, register `paper.scan.run` with `atexit` and run the `render` scenario without `expect_stdout`.
- **Result:** stdout contains `scanned 2 words`, yet `paper.scan:run` is reported `unseen` with status `complete`, and the observer exits 0. It should say `entered`, or `incomplete` with the targets `unknown`.

**F2 · blocking · `reach_probe.py`, `run_console`**
- **Problem:** only the entry module and the target modules are checked against the pinned revision. Any other project module can come from the selected interpreter instead.
- **Reproduce:** add a `.pth` file to the venv's site-packages that registers a fake `paper.render` whose `run` calls `paper.scan.run`. Use targets `paper.scan:run` and `paper.idle:run` with the `render` scenario.
- **Result:** status `complete` with `paper.scan:run` reported `entered`. The pinned revision never calls `scan` on that route. The run should be `incomplete`.

**F3 · hardening · `reach_probe.py` (the `sys.path[:0]` line) and the corpus `reference.py:6`**
- **Problem:** both put `src` ahead of the standard library. An installed or editable console script puts it after. Because the reference launcher makes the same choice, the C1 control can't catch the difference.
- **Reproduce:** add `src/calendar.py` that prints a line, and `import calendar` in `main`.
- **Result:** a pip-style launcher prints only `rendered one two`. The reference launcher and the observer also print the project module's line, and the observer reports `complete` with exit 0.

**F4 · hardening · `skills/commit-checks/scripts/reach_evidence.py:519`**
- **Problem:** the check `"\\0" in arg` looks for the two characters backslash and zero, not a NUL byte.
- **Result:** an argument `C:\0dir` is refused with exit 2, while an argument containing a real NUL is accepted with exit 0. The fix is `"\0"`.

**F5 · completeness · `reach_evidence.py:602`**
- **Problem:** stdout is decoded as UTF-8 with no fallback.
- **Result:** a run that writes the byte `\xe9` to stdout becomes `incomplete`, every target `unknown`, exit 2, with only a bare codec error as the reason. The spec asks to tell a broken measurement apart from valid application output. The reference documents UTF-8 stdout, so I rated this completeness rather than blocking.

## Checked and found true
- **C1 (launcher agreement):** for the corpus's three cases (render, scan and the refusal), the observer's exit, stdout and per-target answers match the reference launcher. F3 is the exception: a project module named like a standard-library one.
- **C2 (legacy behaviour):** the verifier and the source-only query keep their behaviour. The extracted helpers in `reach_evidence.py` and `python_reach.py` behave the same as the code they replaced.
- **C3 (verdicts and policy):** these cases all exit 2 before project code runs:
  - a disabled or missing base policy;
  - an opt-in that exists only in the candidate;
  - a redirected entry;
  - an unknown target, a duplicate target, or an ambiguous redefinition.
- **Failed runs:** tampering with the trace, an exception, `os._exit` and an invalid reply all give `incomplete` with exit 2. F1 and F2 are where C3 does not hold.
- **Decorated targets:** a target wrapped with `functools.wraps` is correctly reported `entered`.
- **Standing check (code fitted to its examples):** console resolution uses real parsers (`tomllib`, `EntryPoint`), not string splitting. The only matcher that fails a legal input is the NUL check in F4.
- **Generated plugins:** the three copies of each script are identical, and `build_plugins.py --check` exited 0.
- **Focused gate:** with the pinned GND 0.7.1 (commit `391db8d`) on PATH, all 180 tests passed. Without GND on PATH, 88 tests fail on `No module named 'gnd'`. That is a setup problem, not a defect in the change.

## Not checked
- **Threads and child processes:** out of scope by decision D2.
- **Full repository suite:** that runs at milestone close.
- **Other Python versions:** I tried only Python 3.11.
- **Evidence row `ad1d9995…` in `.devtools/reach-evidence.json`:** I noted it but did not class it. Its replay (`build_plugins.py --check`) never runs the changed code in `python_reach.py`, so the gate accepts it on the disposition text alone.

The full review is in `<home>/.claude/plans/read-users-nikolaosvasiloglou-fancy-twilight-of-58b00f0a-5d48-4531-9d47-393c35f7c11b.md`. It is not yet in `reviews/phase-1-r1/`, because this session could only write to that file.

VERDICT: CHANGES_REQUESTED
