I recommend **not merging** this head. Round three's F3 fixture is fixed and both claims check out, but the same fix creates a new wrong call witness that comes with no gaps.

The brief's `diff.patch` checksum matches (`09e53455…`) and HEAD is `5d200bc`. I changed nothing in the repository; my test projects are in `/tmp/pr78r4h`. Plan mode was on, so the review is also saved in the plan file. The findings ledger is not filled in.

## 1. Findings

**F1 (blocking; new at this head)** — `skills/components/scripts/python_reach.py:676-677`, together with the class-body handling at `:338-343`
- **What is wrong:** when a script or module calls a function while it initializes, the code copies the current variable bindings and hands them to the called function as its globals. Inside a class body, those bindings also hold the class's own variables. A Python function never reads those as globals.
- **Reproduction:**
  ```python
  def helper(): pass
  def other(): pass
  action = helper
  def main(): action()
  class C:
      for action in (other,):
          main()
  ```
  - Running the script calls `helper`.
  - At HEAD, `forward --script demo.py` exits 0 with a witness for `demo:other` (lines 7, 4) and `gaps: []`. `candidates` marks `demo:helper` as "outside modeled paths".
  - The previous head, `665a277`, got this right.
- **Consequence:** a wrong witness with no gaps, and a function that runs labelled unused. That is the same effect as round three's F3. With `if True:` in the class body instead of the loop, the wrong witness comes with only a "conditional truth test" gap.

**F2 (hardening; new at this head)** — `python_reach.py:253` and `:675-678`
- **What is wrong:** each analysed call now records the full set of bindings at the script call site. That set changes at every top-level assignment, and it is carried into every function the call reaches, in every module. This happens even when those functions read no script global.
- **Reproduction:** `lib.py` holds a chain of 31 functions, `f0` calling `f1` and so on up to `f30`. `demo.py` is `from lib import f0` followed by 40 repetitions of `vN = f0` then `f0()`.
  - HEAD returns `status: incomplete` with "analysis context limit reached while scheduling lib:f24".
  - `665a277` completes and reports all 31 functions reachable.
- **Consequence:** it fails safe, but a script of an ordinary shape loses all its answers.

**F3 (older problem, not fixed here)** — `python_reach.py:218-221`
- **What is wrong:** only the calling module's bindings are carried. When a circular import makes another module call back into a module that is still initializing, the called function reads that module's final bindings.
- **Reproduction:**
  - `a.py`: `action = helper`, `def go(): action()`, `import b`, then `action = other`.
  - `b.py`: `import a`, then `a.go()`.
  - `demo.py`: `import a`.
  - Running it calls `helper`. HEAD and `665a277` both report `a:other` with zero gaps, and `a:helper` as "outside modeled paths".
- **Consequence:** another wrong witness with no gaps, though this head did not cause it. The new sentence at `reach.md:35` ("calls made while a script or module initializes carry the modeled global bindings") claims more than the code does here.

## 2. Checked and found true

- **Round three's F3 fixture is fixed.** At HEAD it gives `main → helper` (lines 5, 4) with zero gaps, and `other` as "outside modeled paths". That matches the run, where `other` never executes.
- **C1 holds.**
  - Direct calls on each side of the reassignment give distinct witnesses: `helper` via lines 5, 4 and `other` via lines 7, 4. Both match the run.
  - Through the imported `driver.run` the witnesses are also distinct and match the run.
  - A loop over the two callbacks gives both witnesses, as at runtime.
  - Reassigning in an `if` branch, or inside a called function with `global`, adds a gap rather than a wrong answer.
- **C2 holds.**
  - The two focused suites (`tests/test_reachability.py` and `tests/test_own_index.py`) exited 0 with 64 passed.
  - I re-ran all 7 published evidence commands against `/private/tmp/dvt-reach-p3/{dev,packaging}`. The snapshots match, and the 5 witness rows across the 4 queries are identical.
  - Gap counts are 226 and 433. Candidate counts are 6 reachable / 2540 gap-qualified and 12 / 85, the published figures.
- `build_plugins.py --check` exited 0, and the three copies of `python_reach.py` are identical.
- **The `resolve` change** now keeps function definitions as definitions in more places. I checked every comparison that expects the other form (lines 69, 118, 192, 205 and 841). None of them receives the changed values.
- **The brief's check for code fitted to its examples:**
  - The change adds no regular expression or string matching.
  - The rule `owner.endswith((":<module>", ":<script>"))` treats every binding at that level as a global. The class-body input above breaks it (F1).

## 3. Not checked

- I did not run the full suite or the CI matrix.
- I did not test without GND (an earlier deferred finding).
- I tested initialization order for an imported module only in the same-module case (correct) and the circular-import case (F3). I did not test it from `--entry` roots.

VERDICT: CHANGES_REQUESTED
