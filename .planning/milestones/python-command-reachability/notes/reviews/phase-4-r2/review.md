# Review phase-4-r2: Phase 4 repairs, `b477376..f38f8c0`

The repairs answer the question: yes. A complete runtime report must now carry a boolean outcome, the static failure keeps its version and scope, and the join identity is no weaker. One neighbouring input still loses the typed failure context, so I'm asking for changes.

All 38 files in the brief's table have the SHA-256 the brief gives. The reach report's `head_tree` (`c9ea9bd…`) is the tree of `f38f8c0`.

## 1. Findings

**F1: a lane that fails before its identity is bound loses its reason and code in the join** (`skills/commit-checks/scripts/reach_evidence.py:644` and `:696`)

- **What is wrong:** the binding check runs before anything else from the lanes is kept. If either report failed before it recorded `revision`, the join raises `"console reports differ or are missing the binding: revision"`. The CLI then prints `{reason, status, targets: [], version}`. The lane's own `reason` and `code` are dropped, and so are the runtime's target rows.
- **Consequence:** the spec says "Infrastructure failure retains its own reason and code." Here a missing engine reaches the user as an identity mismatch. The exit code (2) is still correct, and refusing the join is still correct. Only the diagnosis is lost.
- **Reproduced by running it** on a temporary copy of the command corpus with the `mixed` scenario:
  - **Static lane:** `reach forward --revision REV --scenario mixed.json --gnd-python /nonexistent/python` gives `{"reason": "[Errno 2] No such file or directory: '/nonexistent/python'", "status": "incomplete", …}`. Joined with a valid `observed.json`, it returned `{"reason": "console reports differ or are missing the binding: revision", "status": "incomplete", "targets": [], "version": 1}` and exit 2.
  - **Runtime lane:** `--observe-console --trusted-base deadbeef` gives reason `git rev-parse: fatal: Needed a single revision`. Joined with a valid `analyzed.json`, it returned the same "missing the binding: revision" output.
- **What it should return:** still exit 2, with each lane's `status`, `reason` and `code` (where present) carried in `runtime` and `static`. The refusal reason should say which lane was not bound.

**F2: the new guide text says a missing engine gets its own code, but a missing engine executable has no code at all** (`skills/components/references/reach.md:64`; the failure is built at `skills/components/scripts/components_index.py:2879`)

- **What is wrong:** `reach.md` now says "Missing engines and other infrastructure errors have a different code." When `--gnd-python` does not exist, `run_reach_query` writes its own failure with no `code`, `failure_version` or `failure_scope`. The output is the first F1 input above.
- **Consequence:** the documented typed contract does not hold for the most direct missing-engine case. Only the `python -S` case (GND not importable) gets `code: "infrastructure"`, and that is the only case the tests cover.
- **Note:** the code at line 2879 is older than this phase. The claim in the guide is new in this phase.

**S1 (style; carried over from r1, still not fixed):** the join's `unresolved` branch still counts gaps from any root (`analyzed["gaps"]`). Through the public CLI I found no input that breaks it.

## 2. What I checked and found true

**F1 repair (outcome verdict)**
- Line 633 refuses a complete runtime report whose `outcome_matches` is missing or not a boolean. Because the check is `type(...) is not bool`, `1` and `"false"` are refused too.
- Compared with the r1 diff, the only changes to the join are this check and the two added static keys.
- Neighbouring input, run through the CLI: a scenario whose `expect_stdout` does not match. The observer exited 1 and wrote `outcome_matches: false`. The join kept both verdicts per target and exited 1.
- A mismatched runtime report joined with the original scenario's static report was refused on `scenario_digest` (exit 2).

**F2 repair (typed failure fields)**
- `failure_version` and `failure_scope` are now copied into `static`.
- Scenario failures inside the per-root `try` return `analysis_failure(args, error, identity)`, so they carry the binding, the typed fields and `limit`.

**Join identity is not weakened**
- `revision`, `snapshot`, `console` and `scenario_digest` must be non-empty strings and equal on both sides.
- `source_dirs` and `argv` must be lists of strings and equal on both sides.
- The static report must be `forward` with `target_filter` present and `None`.
- Target identities are compared as name → (path, line), so order does not matter.
- A static report from `--explain-limits` with `--console --argv-json` and no scenario was refused on `scenario_digest`.
- Witnesses still come only from `analyzed["results"]`.

**Guide capture**
- I ran the `docs/adopt.html` command exactly as written: observe, then `reach forward --revision --scenario mixed.json`, then `--join-console` piped into the `python -c` projection.
- Output, both exits 0:
  ```
  paper.render:run  entered / unresolved
  paper.scan:run  unseen / possible
  ```
  This is byte-for-byte the text on the page.

**Standing check (code fitted to its examples)**
- No new regular expression or slicing.
- The matchers I tried, with these inputs:
  - `"console:" + name` root equality, on the corpus.
  - `joined_target_ids`, with reversed target order (the test covers it) and identity rows missing `path` (the pre-binding runtime report, refused earlier at the binding check).
  - The `outcome_matches` type check, with `"false"` and a missing value (the tests cover both) and a real CLI mismatch.
  - The digest binding, with `expect_stdout` changed.
- The projection uses `str.format(**row)` over the parsed JSON, not over text.

**Gates I ran**
- `tests/test_reach_evidence.py -k "join or bounded_routing"`: 8 passed, exited 0.
- `test_console_full_report_joins_independent_lanes`, `test_reach_reports_actual_gnd_relation_limit` and `test_pinned_static_scenario_through_delivery` (all layouts): 11 passed, exited 0. I used the GND venv's Python 3.12.
- `build_plugins.py --check` exited 0.
- `phase-4-reach-report.json` has `ok: true` and `evidence_ok: true`.

## 3. What I could not check

- **The new tests against the pre-repair code.** The r1 version of the join was never committed (`abcf14c` has no `join_console`), so I could not show them failing before the repair. I compared the repair with the r1 diff by reading instead.
- **The full suite and the replay lanes.** I did not run them; the milestone close owns them.
- **The plan file and ExitPlanMode.** Plan mode asked me to end by writing a plan file and calling ExitPlanMode. This was a read-only review with nothing to plan, ExitPlanMode isn't among my tools, and the brief forbids creating files. So the review above is the whole deliverable, and I wrote nothing to disk except temporary copies of the fixture.

VERDICT: CHANGES_REQUESTED
