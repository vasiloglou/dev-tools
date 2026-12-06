# phase-2-r1 review: does the shared verifier implement the approved phase 2 spec?

No: four reproduced defects should block the release, and four more are hardening.

All 27 SHA-256 values in the brief matched, so this review reads the bytes the brief names. The 9 focused tests in `tests/test_reach_evidence.py` pass on Python 3.11 and 3.14, but only when `gnd` is installed. Without it, all 9 fail with `No module named 'gnd'`. `build_plugins.py --check` exited 0. I edited nothing in the repository. Reproductions ran in scratch Git repos in a temp directory, with gnd pinned to the CI commit `391db8d` in a temporary `uv run --with` environment.

## 1. Findings

### Release blockers

**F1. Two identical new calls on one line make the verifier refuse permanently.** `skills/commit-checks/scripts/reach_evidence.py:304-309` and `:221`
- **What's wrong:** `changed_calls` returns the same `(target, span)` once per call. Both calls get the same obligation key, so the `obligation` facts hold a duplicate. The derived `required` extension removes duplicates, so `judge` raises "policy obligation enumeration mismatch".
- **Consequence:** the CLI exits 2 with an internal error and names no subject or remedy, which the plan requires of every refusal. No evidence file can fix it.
- **Reproduce:** in the base, `root` is `return x`. In the head, `root` is `if x: return helper(x) + helper(x)` / `return x`, with threshold 1. Both `ev.verify(...)` and the CLI raise `policy obligation enumeration mismatch` (CLI exit 2).

**F2. Retirement is accepted while the old entry is still callable.** `reach_evidence.py:341-350`
- **What's wrong:** the only checks are `expectation == observed` and that `resolve` finds no top-level `def` with the old name. `resolve` doesn't see assignments or imports.
- **Consequence:** R3 requires a retirement to "prove the old public entry disappears", but here a root that still exists counts as retired.
- **Reproduce:** base has `def root(x)` and `def control(x)`. Head has `def next_entry(x)`, `root = next_entry` and `def control`. The retirement row uses `"expected": "present"` with a control. Result: `ok True`, `retirement: ['present', 'present']`, no errors.

**F3. A replacement root can be any unrelated function that already existed.** `reach_evidence.py:294-296`
- **What's wrong:** the replacement only has to resolve on head.
- **Consequence:** R3 requires a replacement row "anchored in the base and head diffs".
- **Reproduce:** base has `app.py:root` and an unchanged `other.py:unrelated`. Head deletes `root`, and the evidence names `other.py:unrelated` as the replacement. Result: `ok True`, with a `root_transition` and a `deleted_definition` obligation, both satisfied.

**F4. When `policy_base` is passed, the evidence file chooses the base root.** `reach_evidence.py:283-287`
- **What's wrong:** if the policy root can't be relocated from `policy_base` to `base`, the code takes `transition.phase_base` straight from the evidence document. Any function that resolves on base is accepted, and no `root_transition` obligation is emitted.
- **Consequence:** this contradicts E1 ("resolve root identity from AST/file on the cumulative base") and R3 ("resolve transitions at phase-local snapshots as well").
- **Reproduce:** `api.py:main` is the policy root at `policy_base`. Base deletes `api.py` and adds `other.py:noop`. The evidence sets `phase_base = other.py:noop`. The obligation kinds are `['removed_lines', 'growth']`: there is no transition row.
- **Scope:** only the `verify(..., policy_base=)` API reaches this path today, not the CLI. It blocks the phase 3 callers that will pass it.

### Hardening

**F5. A changed `.py` file outside `source_dirs` aborts the whole run.** `reach_evidence.py:301,304`
- **What's wrong:** the classifier's `include` defaults to `["."]`, independent of `source_dirs`. `module_name` (line 301) runs outside the per-row `try`.
- **Consequence:** the run aborts with exit 2 and the message "expected exactly one analysis source directory for tests/t.py", without naming an obligation or a remedy.
- **Reproduce:** `source_dirs: ["src"]`, and only `tests/t.py` changes. The run raises that error.

**F6. The import matcher resolves package and relative imports to the wrong target** (from the brief's standing check). `reach_evidence.py:164-180`
- **What's wrong:** with `from pkg import sub` then `sub.f()`, it returns `pkg:sub:f` instead of `pkg.sub:f`. With `from .helpers import h` then `h()`, it returns `pkg.app:h` instead of `pkg.helpers:h`. Both run on the real AST through `changed_calls`.
- **Consequence:** the worker reports the wrong label as `unsupported_target`. The verifier treats that as a known limitation and routes it to `bounded`, so the real new dependency is never investigated statically. The cause is wrong resolution, not a real limitation.

**F7. The retirement probe runs project code inside the head snapshot itself.** `reach_evidence.py:381-383`
- **What's wrong:** `retired_outcome` imports the project module with `cwd=snap.root`, the head snapshot directory, not a copy. `run_case` copies the snapshot first; this path does not.
- **Consequence:** import-time side effects could change the "read-only" snapshot that later worker queries and replays use. I found this by reading only and did not run it.

**F8. Malformed evidence crashes with exit 1, the same code as missing evidence.** `reach_evidence.py:313-314`
- **What's wrong:** if an evidence row is a list instead of an object, `record.get` raises an uncaught `AttributeError` (line 314 is outside the `try`).
- **Consequence:** the CLI prints a traceback and exits 1, the code also used for "evidence missing". This is fail-closed, but the two cases can't be told apart. Read only, not run.

## 2. What I checked and found true

- **Worker proofs:** in reverse mode, `infer` certifies `reachable(target)` for `owners & wanted`, plus the matching `retained` rows. `certify` regenerates the population, kernel-replays it, and checks each certificate root's fact type and tuple against the requested target. The engine check (`readiness`) refuses when there are no certificates.
- **Policy proofs:** `judge` requires complete `required` and `satisfied` extensions, compares `required` with the independently enumerated obligations, and certifies every satisfied row in batches of 64. The tamper test (dropped premise → exit 1; removed observed fact → exit 3) passes.
- **Snapshot and obligation identity:** keys include the policy, the tool hashes, both snapshots' source blobs, the root, the subject, the relationship, the target and the span. An unrelated source commit invalidates receipts (tested), and so does a different logical root (tested).
- **Unknown failures refuse:** the worker's `infrastructure` code, a non-zero exit, and missing proofs all become errors, so `ok` is false. Typed limits route to `bounded` and still need a disposition and replay.
- **Missing evidence refuses:** no record, a missing head scenario, a wrong expected value, an entry that didn't run, or a wrong docstring all refuse.
- **Growth:** a replay that enters the function but skips the added lines refuses. This follows the plan's wording, which allows "at least one head replay" per subject and a focused, subject-specific entry. So sharing coverage across roots and the `focus` entry are not defects.
- **Deletion:** base and head scenarios are both required, and `base_span_observed` is recorded as a separate field, matching amendment 1.
- **Advisory boundary:** nothing in `skills/`, `hooks/`, `docs/` or CI calls `reach_evidence.py` as a gate. It is only installed (`install.py` RUNTIME) and documented in `docs/adopt.html`. Candidate labels play no part.
- **Matchers tried:**
  - Git `ls-tree -z` and `cat-file --batch` header parsing: these follow the full record format, so no finding.
  - The probe's qualname prefix match (`f` vs `foo`, `<locals>` handling): correct.
  - `literal_covers` uses the AST: no breaking input found.
  - The import resolution in `changed_calls` broke, as reported in F6.

## 3. What I could not check

- **Cross-project and workflow enforcement:** these are phase 3 gates.
- **The released worker's lost proof certificates:** the spec says the docs should describe this, and I didn't find wording for it in the `adopt.html` hunk. I didn't search further.
- **Line events across interpreters:** I ran the tests on 3.11 and 3.14 only, so 3.12 and 3.13 behavior for multi-line added statements is untested.
- **Sync adoption:** `worker_path()` has a candidate path for the `sync` layout that I didn't exercise.

VERDICT: CHANGES_REQUESTED
