# Phase 3 r1 review: standalone Python safety contract replay

I made no edits to the repository. All repro inputs lived in throwaway temp repos and a throwaway venv (Python 3.14, pytest 9.2), all since deleted. All 23 SHA-256 values in the brief match the files on disk.

## 1. Findings

**F1 (blocking): a branch forked before a contract existed is not checked, and exits 0 with the contract broken.** `python_contracts.py:161-171`.
- Policy, required flags and grants are read from `merge_base(target, head)`, not from the target. A branch forked before the target adopted a policy, or before a contract became required, is judged by that older state.
- Repro A: commit without a policy and branch `fork`. Add a required contract on `main`. On `fork`, set `VALUE = 4`. `compare --target main` gives `status: disabled`, `selected: 0`, exit 0.
- Repro B: the fork point has the contract with `required: false`, and `main` later sets `true`. Same edit gives `violations: 1`, exit 0.
- Consequence: a regression in a required contract that the target already protects passes the public CLI.
- This contradicts the new SKILL.md text ("Only protected-base policy is enforced") and adopt.html ("With a required contract in the protected base, exit 1…").
- The spec does say "resolve a unique merge base", and Phase 4 owns "protected target configuration". So the fix may belong to integration, but the false green is in this phase's public command today.

**F2 (hardening): the code under test can fake a passing result.** `python_contracts.py:108-148`.
- The JUnit file is written into the directory that `TMPDIR` points to, so the code under test knows where it is.
- The verdict only checks that the file holds one testcase without `skipped`/`error`/`failure`, plus the exit code. It never checks that the testcase's name matches the registered node.
- Repro: `app/helper.py` writes `<testsuite><testcase name="x"/></testsuite>` to `$TMPDIR/result.xml`, then calls `os._exit(0)`. Result: `satisfied`, exit 0.
- This needs hostile code under test (the spec defers that to the project's sandbox). Still, it is fake evidence treated as green, and checking the testcase's name against the node would cost little.

**F3 (hardening): there is no isolated home.** `python_contracts.py:108-112`.
- The environment leaves `HOME` unset, so Python falls back to the real home directory.
- Repro: the replayed test recorded `(None, '/Users/<owner>')` for `(os.environ.get("HOME"), Path.home())`.
- Consequence: the spec asks for an isolated home, but tests and plugins still read files from the real home.

**F4 (completeness): directory entries in `inputs` pass validation but never work.** `python_contracts.py:53-58, 90-93, 123-131`.
- Repro with `inputs: ["tests/test_c.py", "tests/fx"]`:
  - Editing only `tests/fx/a.txt` selects nothing (exit 0). The digest looks up `tree.get("tests/fx")`, which is always None, so a fixture edit is never seen as a change.
  - After a helper edit the case is selected, and `unlink()` on the directory raises `PermissionError`, giving unverified, exit 2.
- Consequence: a policy that validates can never be satisfied, and fixture edits inside it go unseen. Either reject directories in `inputs` or support them.

**F5 (completeness): any edit to `pyproject.toml`, `setup.cfg` or `tox.ini` fails every required contract.** `python_contracts.py:24, 84-87`.
- The whole file is part of every case's digest, whether or not the edit touches pytest settings.
- Repro: a `version="1"` → `"2"` bump gives `satisfied` + `unapproved`, exit 1.
- Consequence: a routine version or lint-config change needs a separate protected grant for each contract. The spec says new files at those paths "count as changes", but it targets edits that "can weaken" a case, and this one cannot.

**F6 (nit): advisory cases exit differently in trial and enforced mode.** `python_contracts.py:214-215`.
- An unverified advisory case exits 2 in trial mode but 0 in enforced mode.
- Repro: an advisory-only policy with `--python /nonexistent`.

**F7 (nit): a branch that corrupts the policy gets exit 2, not 1.** `python_contracts.py:171, 241-244`.
- Repro: candidate policy `{` gives a top-level `status: unverified`, exit 2, and no case rows.
- That reads as "could not verify" rather than an unapproved change (exit 1).

**F8 (style; breaks a project rule): dev-tools' own path is baked into shared code.** `python_contracts.py:25-26`.
- `GLOBAL_INPUTS` hard-codes `skills/commit-checks/scripts/python_contracts.py`, which breaks "keep project roots and policies out of shared code".
- In a consuming project the runner lives at `.devtools/commit-checks/scripts/`, so its version is never part of the result's binding. No breaking input; I only read this.

## 2. What I checked and found true

- **Tests and build:**
  - The locked tests are unchanged since `a8af3dc`.
  - `pytest tests/test_python_contracts.py`: 14 passed.
  - `build_plugins.py --check` exited 0.
  - The dvtm and dvtp copies of `python_contracts.py` are byte-identical to `skills/`, and `install.py` delivers the script.
- **The branch cannot weaken its own expectation in these ways:**
  - Edited test, fixture or `pytest.ini` all replay the accepted bytes; this is the locked corpus case.
  - Removing the policy, removing a case, or flipping `required` to false gives `unapproved` and exit 1, because the replay uses the accepted case and its `required` flag.
  - A new root or `tests/conftest.py` is removed. Every `tests/` file from the branch is deleted before the replay.
  - `-c` pins the config file, and plugin autoload, `PYTEST_ADDOPTS` and `PYTEST_PLUGINS` are all disabled.
- **Stale evidence cannot pass:**
  - `--prior` only sets the `evidence` label and never the result.
  - `--inspect` always reports unverified, so a selected required case exits 2.
- **Failure handling:**
  - Missing interpreter, timeout, missing JUnit file, skip, error or a parametrized multi-collect all give unverified.
  - Exit precedence 2 > 1 > 0 holds across cases.
  - Renames and deletions are selected from both the old and new path.
- **Fitted-code check (the brief's "code fitted to its examples"):**
  - `re.fullmatch("[0-9a-f]{64}")` states a flat hex-digest grammar, which is fine.
  - `nodeid.partition("::")`: I tried a parametrized id containing `::` (read only); the file part is still correct.
  - `str(safe(x)) != x` rejects `app/`. That is strict, not wrong.
  - `Path.is_relative_to` for `watch`: checked by reading that `application/x.py` does not match `app`.
  - JUnit is read with ElementTree, a real parser.
  - `Path(path).parts[0] == "tests"` and `is_relative_to("tests")` hard-code the test root, so projects that use `test/` or `src/pkg/tests` cannot register contracts. No wrong verdict results, so this is style or completeness.

## 3. What I could not check

- Behaviour under a real project sandbox, and with real project virtualenvs that have extra plugins installed.
- Windows paths.
- The full test suite: per AGENTS.md it runs at close, not during a phase.
- `docs/adopt.html`: I read the diff only and did not render it.

VERDICT: CHANGES_REQUESTED
