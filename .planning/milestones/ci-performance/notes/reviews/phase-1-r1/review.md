## Findings

### 1. [High] `evaluate()` fabricates replay gains whenever original groups have unequal overheads (`devtools/ci_matrix.py:121-128`, `devtools/ci_matrix.py:96-105`)
`freeze()` assigns units into unnamed buckets `0..3` starting from `loads = [0.0] * 4`, placing the heaviest unit into bucket `0`. `evaluate()` then pairs replayed bucket `i` with original group `i`'s overhead (`zip(selected, trace["overhead"])`), even though LPT bucket `0` does not correspond to original group `0` (`plugins`), bucket `1` does not correspond to `core`, etc.

**Legal uncovered input (traced statically):**
An original 4-group trace (and matching independent validation run) with unequal per-group overheads (which occurs naturally because `overhead = elapsed - spent` includes per-item pytest dispatch/reporting overhead and `core` has many more tests than `plugins`):
- `plugins` (index 0): 1 test `A`, cost `10.0s`, `collection=1.0s`, `elapsed=11.0s` (`overhead[0] = 1.0`)
- `core` (index 1): 1 test `B`, cost `20.0s`, `collection=10.0s`, `elapsed=30.0s` (`overhead[1] = 10.0`)
- `tools-phase` (index 2): 1 test `C`, cost `1.0s`, `collection=1.0s`, `elapsed=2.0s` (`overhead[2] = 1.0`)
- `tools-other` (index 3): 1 test `D`, cost `1.0s`, `collection=1.0s`, `elapsed=2.0s` (`overhead[3] = 1.0`)

- **What the code returns:** `freeze()` places `B -> 0`, `A -> 1`, `C -> 2`, `D -> 3` — the **exact same 4 test groups** as the original selectors, only relabeling `0 <-> 1`. `evaluate()` computes `before = [11.0, 30.0, 2.0, 2.0]` (`before_peak = 30.0`) and `after = [20.0 + 1.0, 10.0 + 10.0, 2.0, 2.0] = [21.0, 20.0, 2.0, 2.0]` (`after_peak = 21.0`), returning **`gain = 0.30` (a fabricated 30% speedup with zero tests moved)**.
- **What it should return:** `gain <= 0.0` (`after_peak >= before_peak`) for any permutation of the original groups; specifically `0.0` on an unmoved partition.
- **Why tests missed it:** `matrix_sample` (`tests/test_ci_local.py:283`) gives all 4 groups an identical synthetic `1.0s` overhead.
- **Lean fix:** Do not index `trace["overhead"]` by original group index when scoring replayed groups. Apply a permutation-invariant conservative per-group overhead to every `after` group (e.g., `extra = max(trace["overhead"])` so relabeling original groups can never yield `gain > 0`, or decompose fixed `max(collection)` plus per-node dispatch overhead), and add a test with unequal overheads verifying that relabeling original groups never yields a positive gain.

---

### 2. [Medium] `compare()` permits reusing the same run as both `before` and `after` (`devtools/ci_matrix.py:88-93`)
`evaluate()` checks `proposal["training_run"] != trace["run"]` (`devtools/ci_matrix.py:113`), but `compare(before, after)` does not check `left["run"] != right["run"]`.

**Legal uncovered input (traced statically):**
`ci_matrix.compare(training, training)` (or CLI `python -m devtools.ci_matrix compare train-*.json train-*.json`).
- **What the code returns:** `None` (CLI prints `{"outcomes": "identical"}` and exits `0`).
- **What it should return:** `ValueError("comparison runs must be distinct")`.
- **Lean fix:** Add `require(left["run"] != right["run"], "comparison runs must be distinct")` in `compare()`, and guard `isinstance(proposal["training_run"], str) and proposal["training_run"]` in `evaluate()`.

---

### 3. [Medium] `pytest_configure` misses environment isolation (`PYTEST_ADDOPTS`/`PYTEST_PLUGINS`) and ordering/early-stop options (`devtools/ci_matrix.py:146-152`)
`CONTRIBUTING.md:187` instructs not to export `PYTEST_ADDOPTS` or `PYTEST_PLUGINS` so nested pytest runs stay unaffected, and `phase-1-spec.md` §2/§6 requires nested pytest isolation and preserved collection order. However:
1. `config.getini("addopts")` (`devtools/ci_matrix.py:150`) only inspects configured ini/pyproject `addopts`, not `os.environ["PYTEST_ADDOPTS"]` or `os.environ["PYTEST_PLUGINS"]`.
2. The forbidden-options tuple (`devtools/ci_matrix.py:147-148`) omits `failedfirst` (`--ff`), `newfirst` (`--nf`), `exitfirst` (`-x`), `maxfail` (`--maxfail`), and `stepwise_skip` (`--sw-skip`).

**Legal uncovered inputs (traced statically):**
- Running capture with `PYTEST_ADDOPTS="-q"` or `PYTEST_PLUGINS=devtools.ci_matrix` set in the environment: `pytest_configure` accepts it and leaks those variables into nested pytest runs (e.g., `test_ok` or `test_tools.py`), potentially corrupting nested runs or clobbering `--ci-matrix-output`.
- Running capture with `--ff` or `-x`: `pytest_configure` accepts it, runs the full session, and only fails later in `read_trace` (`"invalid selection"` for `--ff`, `"missing phase"` for `-x` on first failure).
- **Lean fix:** In `pytest_configure`, reject non-empty `os.environ.get("PYTEST_ADDOPTS")` and `os.environ.get("PYTEST_PLUGINS")`, and add `failedfirst`, `newfirst`, `exitfirst`, `maxfail`, and `stepwise_skip` to the forbidden options tuple.

---

### 4. [Medium] `run_process` timeout cleanup inside `worker()` can hang on lingering pipe-holding grandchildren (`devtools/plugin_parity.py:348-364`)
Inside `worker()`, `_IN_WORKER` is `True` (`devtools/plugin_parity.py:2921`), so `leader = False` (`devtools/plugin_parity.py:348`). Keeping children in the worker's session is right so the outer 240s `killpg` can reap everything if the worker times out. However, if an inner `invoke(..., timeout=30)` child spawns a grandchild that inherits `stdout`/`stderr` pipes and the child times out:
- `leader` is `False`, so `os.killpg` is not called.
- `proc.kill()` (`devtools/plugin_parity.py:363`) kills only the direct child.
- `proc.communicate()` (`devtools/plugin_parity.py:364`) has **no timeout** and blocks waiting for EOF on pipes still held open by the grandchild — turning a 30s `invoke()` timeout into a 240s hang until the outer worker times out.

Additionally, on the `leader = True` normal-exit path (`completed = True`), `os.killpg(proc.pid, signal.SIGKILL)` runs *after* `proc.communicate()` has already reaped `proc.pid`; catching only `ProcessLookupError` (`devtools/plugin_parity.py:360`) leaves `PermissionError` unhandled if a PGID edge case or PID reuse occurs.

- **Lean fix:** In `finally` when `not completed`, bound the drain/reap (e.g., `try: proc.communicate(timeout=5)` then close pipes and `proc.wait()` if still open), and catch `(ProcessLookupError, PermissionError)` on `os.killpg`.

---

### 5. [Medium] Missing test coverage across `ci_matrix` and `plugin_parity` (`tests/test_ci_local.py:262-407`, `tests/test_plugin_parity.py:1610-1735`)
No existing tests were removed or weakened, but the new tests leave concrete gaps in the new code:

1. **Selector drift untested (`devtools/ci_matrix.py:10-15`, `tests/test_ci_local.py`):** `SELECTORS` in `devtools/ci_matrix.py` is hardcoded and never verified against `.github/workflows/gates.yml` (`WORKFLOW` is already loaded in `tests/test_ci_local.py`). Any selector drift between workflow and replay tool would go undetected.
2. **Untested `ci_matrix` paths (`tests/test_ci_local.py`):**
   - CLI `main()` (`selectors`, `freeze`, `replay`, `compare`, and error exit `1`) and `replay()` are untested.
   - Opt-in no-op (`-p devtools.ci_matrix` *without* `--ci-matrix-output`) and `pytest_configure` refusal paths (`config.args != ["tests"]`, forbidden options, non-empty `addopts`, unknown group, missing run/revision) are untested.
   - End-to-end 4-group real pytest capture (including `test_tools.py` with `dvtp`/`not dvtp`) fed into `read_trace(..., original=True)`, `freeze()`, `evaluate()`, and `compare()` is untested (`test_matrix_capture_is_opt_in_and_records_pre_selection_and_all_phases` runs only `core` on 2 toy files and never passes the JSON to `read_trace`).
   - `test_matrix_refuses_incomplete_or_mismatched_reports` sets `reports[1][fault] = -1` for `"elapsed"` and `"collection"` (`tests/test_ci_local.py:338-339`), testing only `seconds(-1)` and never `elapsed < spent + collection` (`devtools/ci_matrix.py:80`). It also omits `original=True` refusals (`original selector changed`, `invalid tools partition`, `split original module`), `exitcode` refusals (`2`, `5` with non-empty `selected`), `setup`-failed/skipped with unexpected `call`, and `evaluate()` invalid-assignment refusals.
   - `matrix_sample` has only 1 node per module and identical training/validation timings, so multi-node module cost aggregation, intra-module collection order preservation, differing validation timings, and unequal group overheads are untested.
3. **Untested `plugin_parity` cleanup & paired-fault paths (`tests/test_plugin_parity.py:1610-1735`):**
   - `test_parity_pool_overlaps_and_validates_in_canonical_order` mutates only `dvtm` for `"missing"` and `"substitute"` (`tests/test_plugin_parity.py:1644`), not a **paired substitution** (both `dvtp` and `dvtm` dropping the same probe and adding the same fake path so `tools["dvtp"] == tools["dvtm"]` at count 56).
   - `test_parity_process_cleanup_reaps_before_return` mocks `Popen` and `os.killpg`: it never asserts `killpg` is *not* called when `in_worker=True`, never tests `ProcessLookupError` handling, and never tests a real timed-out subprocess + grandchild to verify OS-level reaping.

---

### 6. [Low] `read_trace` accepts `bool` for `exitcode`, allows failing traces in `freeze()`/`evaluate()`, and `Capture.started` is uninitialized in `__init__` (`devtools/ci_matrix.py:51`, `devtools/ci_matrix.py:161-169`)
- **Boolean `exitcode` (`devtools/ci_matrix.py:51`):** `report["exitcode"] in (0, 1)` accepts JSON `true`/`false` because `True == 1` and `False == 0` in Python (unlike `seconds()` at line 25 and `evaluate()` at line 119, which explicitly reject `bool`). Fix: `type(report["exitcode"]) is int and (...)`.
- **Failing traces in replay (`devtools/ci_matrix.py:51, 96, 110`):** Allowing `exitcode == 1` is reasonable for `compare()`, but `freeze()` and `evaluate()` accept failing traces (including `setup` failures that omit `call` phases and shrink costs), and `read_trace` does not reject `exitcode == 0` when a phase has `outcome == "failed"`. Requiring `exitcode in (0, 5)` (or zero failed phases) when `original=True` prevents basing CI regrouping on broken runs.
- **`Capture.started` (`devtools/ci_matrix.py:161-169`):** If a prior `pytest_sessionstart` hook raises before `Capture.pytest_sessionstart` runs, `pytest_sessionfinish` raises `AttributeError` on `self.started`. Fix: initialize `self.started = time.perf_counter()` in `Capture.__init__`.

---

## Testable Implementation Issues vs. Hosted Verification Still Pending

- **Testable implementation issues (fixable and verifiable locally on beast-3 now):** Findings 1–6 above — replay overhead coupling, `compare()` self-reuse, `pytest_configure` env/option guards, `run_process` inner-worker timeout drain, `exitcode` typing/normal-run enforcement, `Capture.started` initialization, and the missing local tests (including `SELECTORS` vs `gates.yml` parity, real 4-group capture, paired substitution, and real-process timeout cleanup).
- **Hosted verification still pending (cannot be proven locally):**
  - Collecting real baseline training + validation traces on each hosted matrix platform/Python (macOS + both Linux Python versions) before editing `.github/workflows/gates.yml`.
  - Confirming hosted runner wall-clock targets (median parity wall time <= 90%, peak macOS pytest <= 90%, no increase in Linux peaks or total compute, with runner queue wait recorded separately).
  - Measuring actual candidate runs after any future regrouping to capture effects offline replay cannot model (changed session/module fixture repetition, interpreter startup, and OS/CPU contention).
  - The claim `"No hosted speed claim"` is consistent with the diff (`CONTRIBUTING.md` and `phase-1-spec.md` explicitly hold hosted confirmation separate).

---

## Advice on Retaining Normal Same-Workload Traces for Platform Comparison

1. **Retain complete, normal (`exitcode == 0`, zero unexpected skips/errors) 4-group JSON captures per platform and Python version** at the exact same Git revision before any workflow edit: at least two independent runs (`training` and `validation`) on macOS and on each Linux Python target, plus matched external wall-clock timings with queue time recorded separately. Failing runs (`exitcode == 1`) alter executed phases (e.g., setup errors drop `call` phases) and should not be used for performance baselines.
2. **Keep real platform traces separate from synthetic unit-test fixtures:** `matrix_sample` in `tests/test_ci_local.py` has only 6 measured modules plus 3 synthetic units and synthetic `1.0s` overhead; keep it strictly as a regression fixture and archive real full-suite traces with their revision, OS/runner image, Python version, `universe`, `outcomes`, `collection`, and `elapsed`.
3. **Cross-platform qualification of one shared workflow regrouping:** Because `.github/workflows/gates.yml` runs the same 4 selectors across macOS and Linux, a grouping frozen from macOS timings (where subprocess-heavy modules like `test_feature_choices` or `test_tools` have much higher fork/spawn overhead) can shift peaks on Linux. Currently `evaluate()` requires `proposal["identity"] == trace["identity"]` (`devtools/ci_matrix.py:114`), which is right for preventing accidental cross-platform mix-ups during same-platform replay, but means you will need either an explicit cross-platform scoring option (checking matching `revision`, `universe`, and `outcomes` across platforms) or direct matched candidate measurements on every Linux and macOS target to confirm no Linux peak/total-compute regression before merging any workflow selector edit.
4. **Watch `-k` selector representativeness:** Because the original workflow uses pytest `-k` substring expressions, retaining full `universe` + `selected` traces per platform also lets you verify that no test outside `tests/test_tools.py` or the plugin test files accidentally matches a substring selector and splits a module.

---

## What Was Verified (Including Standing Check Matchers)

- Reviewed the complete `diff.patch` across all 15 touched/added files, including all 221 lines of `devtools/ci_matrix.py`, the `devtools/plugin_parity.py` hunks, `devtools/ci_local.sh` and `devtools/release_plugins.py` hash updates, `CONTRIBUTING.md`, `phase-1-spec.md`, `phase-1-gate.md`, `.devtools/components/*` updates, and the new tests in `tests/test_ci_local.py` and `tests/test_plugin_parity.py`.
- Verified that no existing tests were modified or removed in `tests/test_ci_local.py` or `tests/test_plugin_parity.py`, that both caller pin files (`devtools/ci_local.sh:43` and `devtools/release_plugins.py:196`) carry the same updated SHA-256 string (`58ba72f92f1edeb32546b846dda708b578358b5124fe5339d3a9231ebd7a94e3`) and leave `cells.json` unchanged, and that `.github/workflows/gates.yml` was not modified (all four original selectors retained).
- Verified `check()` in `devtools/plugin_parity.py:3017-3054` submits both providers and all `solo`/`dual` routes to the same `ThreadPoolExecutor(max_workers=4)`, validates `tools[provider].keys() == requests.keys()`, validates providers and `solo`/`dual` routes in canonical catalog order, cancels pending futures in `finally`, and produces a deterministic `sort_keys=True` evidence digest.
- **Standing check matchers / splits / special cases checked (statically traced; no execution tool available):**
  1. `devtools/ci_matrix.py:57, 68, 181` — `node.split("::")[0]`:
     - Tested with `tests/test_x.py::TestCls::test_fn[a::b]`: returns `"tests/test_x.py"` (correct).
     - Tested with `"::test_x"` and `path=""`: passes `"::" in n` on line 36 (`"" == ""`); minor corrupt-input edge (style/hardening).
     - Tested with non-identifier filename `tests/test_a::b.py::test_x`: truncates to `"tests/test_a"` (style; standard Python test modules cannot contain `::`).
  2. `devtools/ci_matrix.py:70` — `if module == "tests/test_tools.py":` (special-case literal branch):
     - Tested with `tests/test_other.py::test_ci_local_helper` + `tests/test_other.py::test_normal`: `read_trace(..., original=True)` safely refuses with `ValueError("split original module")`. Style/spec-mandated literal, though coupled to the hardcoded `SELECTORS` copy.
  3. `devtools/ci_matrix.py:121-125` — `zip(selected, trace["overhead"])`:
     - Tested with unequal group overheads `[1.0, 10.0, 1.0, 1.0]` and 4 single-test groups: **broke** (fabricated 30% gain on an unmoved relabeled partition; reported in Finding 1).
  4. `devtools/ci_matrix.py:146-152` — `config.args == ["tests"]`, forbidden-options tuple, `config.getini("addopts")`:
     - Tested with `PYTEST_ADDOPTS` / `PYTEST_PLUGINS` env vars and `--ff` / `-x`: **broke** (accepted at configure time; reported in Finding 3).
     - Tested with `tests/` (trailing slash): rejected as `"capture requires the unfiltered tests directory"` (style/minor).
  5. `devtools/ci_matrix.py:51` — `report["exitcode"] in (0, 1)`:
     - Tested with JSON boolean `exitcode: true`: **broke** (accepted due to Python `True == 1`; reported in Finding 6).
  6. `devtools/ci_matrix.py:64-66` — `list(rows) == expected` phase check:
     - Tested with skip in setup, error in setup, skip in call, xfail/xpass in call (including empty-reason `@pytest.mark.xfail()` with `wasxfail == ""`): all handled accurately.
  7. `devtools/plugin_parity.py:348-364` — `leader = not _IN_WORKER` cleanup branch:
     - Tested with `_IN_WORKER = True` + timed-out child with pipe-holding grandchild: **broke** (unbounded `proc.communicate()` hangs until outer 240s timeout; reported in Finding 4).

## What Could Not Be Checked

- **Truncated packet:** The supplied packet was truncated (`<truncated 429275 bytes>`) inside `.devtools/components/graph.md`. Consequently, the full snapshots of the remaining packet files — including the r2 plan document (referenced as bound by `phase-1-spec.md`), `.github/workflows/gates.yml`, full `devtools/plugin_parity.py` (including `route_cell`, `installed_probes`, `catalog`, and any shared state outside the diff hunks), full `devtools/ci_local.sh`, full `devtools/release_plugins.py`, and existing tests in `tests/test_ci_local.py` and `tests/test_plugin_parity.py` — were not visible.
- **No execution / hashing environment:** This review had no shell or Python runtime, so tests could not be executed, the updated SHA-256 pin `58ba72f92f1edeb32546b846dda708b578358b5124fe5339d3a9231ebd7a94e3` could not be recomputed against the full bytes of `devtools/plugin_parity.py`, and the beast-3 local measurements / hosted runs could not be independently verified.

VERDICT: CHANGES_REQUESTED
