# Review phase-4-r1: phase 4 diff, `b477376..abcf14c` plus uncommitted changes

All 33 files listed in the brief have the SHA-256 the brief gives, so I read the bytes it names. Paths below are under `skills/`. The copies in `plugins/dvtm` and `plugins/dvtp` are byte-identical to them. The two `reach.md` copies differ only in how command paths are written.

## 1. Findings

**F1: the join treats a missing `outcome_matches` as a match** (`skills/commit-checks/scripts/reach_evidence.py:682`)
- **What is wrong:** the exit code is `1 if observed.get("outcome_matches") is False else 0`. A completed runtime report that has no `outcome_matches` field, or one that holds a non-boolean value, joins with exit 0.
- **Consequence:** the spec says exit 0 means "both input reports completed and the outcome matched." Here the join claims that without any evidence. Version-1 `--observe-console` reports written before this phase have no such field, and neither do hand-built ones. A run whose real exit differed from `expect_exit` then joins as a success.
- **Reproduce (run):** call `join_console` with a runtime report with `status="complete"`, `exit=1` and no `outcome_matches`, plus a matching static report. It returned exit 0. With `outcome_matches: "false"` it also returned exit 0. When the runtime report is complete, the join should require `outcome_matches` to be a boolean and refuse the report otherwise.

**F2: the join drops the typed failure fields from the static lane** (`reach_evidence.py:677-678`)
- **What is wrong:** the static detail copies only `status, context, metadata, model, extractor, code, reason, limit`. It leaves out `failure_scope` and `failure_version`.
- **Consequence:** in a joined report over an incomplete static lane (for example `context_limit` with scope `subject`), a reader can no longer tell a subject-scoped limit from a query-scoped infrastructure failure. Those are the legacy typed contract fields the spec says keep their meaning.
- **Reproduce (run):** join a complete runtime report with a static failure that has `code="context_limit"` and `failure_scope="subject"`. `report["static"]` has the keys `['code', 'reason', 'status']` and exit is 2.

**F3: the join capture on the site is not the command's output** (`docs/adopt.html:589-590`)
- **What is wrong:** the page shows `paper.render:run  entered / unresolved` and `paper.scan:run  unseen / possible` as the output of `--join-console`. The command prints one sorted JSON object (`join_console_cli` does `print(json.dumps(report, sort_keys=True))`). Nothing in the code renders this two-column text.
- **Consequence:** this breaks the rule that captures on the site are real output. A user who runs the command gets something different from what the page shows.
- **Checked by reading and running:** I ran the `--explain-limits` capture next to it on the same fixture (10,001 `missing()` calls), and it is real. It gave `bound 10000`, `completed_relation_rows {reachable: 4, retained: 0}` and `relation reachable_gap`, with exit 2. The page shows a subset of the keys.

**S1 (style; no input found that breaks it): the join counts gaps from any root** (`reach_evidence.py:667`)
- The join picks `unresolved` whenever `analyzed["gaps"]` has any entry, without filtering gaps by `root == "console:<name>"`. It does filter `results` by root.
- A synthetic report with a gap whose root is `other:x` turned a target into `unresolved`.
- Through the public CLI this cannot happen: `run_reach_query` refuses `--entry`, `--script` and `--console` together with `--scenario`, and non-selected profiles skip gaps (`python_reach.py:2487`). Filtering gaps by root would make the join independent of that guard.

## 2. What I checked and found true

**Context limit (`context_limit`, `python_reach.py:1197-1206`)**
- `contexts` is `len(self.contexts)`: the admitted distinct bindings.
- The contributor list is a `Counter` over admitted binding owners, sorted by count descending and then by owner, capped at 10.
- `next.site` is set only where the caller passes the real call-site `loc`: imports (l.567), calls (l.1116) and loader execution (l.1144). The other three `context()` calls give only the owner, which matches "when available."
- The 1,000-context cap is unchanged.

**Output limit (`output_limit` / `infer`)**
- I read GND 0.7.1's `check_with_extensions` (`gnd/api.py:815-832`). The bound is shared through `remaining`, and an `output-limit` extension carries no `rows`. So `relation_rows` never appears with the pinned engine, and `completed_relation_rows` holds only counts the engine returned.
- The named relation is the first limited relation in request order. Because the bound is shared, that relation can be under 10,000 rows on its own. The completed counts show this (10,000 minus their sum), and `reach.md` says "shared output bound."
- When GND exits 3 or 70, every relation comes back `unavailable`. That path ends as code `infrastructure`, separate from `output_limit`.

**Legacy verifier contract**
- `reach_evidence.query` sends no `scenario` and no `explain_limits`, and still reads only `code`, `reason` and `failure_scope` (l.158-159).
- Without those two flags, `report()` raises again (l.2479), and `analysis_failure` leaves `limit` out.
- Exit 0/2 and the legacy fields are kept. `scope` now reports the original repository root instead of the temporary pinned view; that is consistent with `components_index`'s own fallback.

**Join identity**
- Revision and snapshot are bound on both sides by the resolved commit (`pinned_reach_view` and `commit()`).
- `scenario_digest` is the same canonical `sha256(json.dumps(sort_keys, separators))` on both sides, over the same validated dict.
- Source directories and argv are compared in order. Target identities come from the same `console_definition` helper.
- Reverse mode and a target filter are refused. A static report from the working tree (no `revision`) is refused.
- Neighbouring counterexamples I checked:
  - argv `["mixed","scan"]`, a target filter, another revision and another digest each exit 2. This is the test, and I re-read the code that enforces it.
  - A static failure that happens before identity is computed carries no binding, so the join refuses it.
- No affirmative source witness is derived from an observed entry: `witnesses` come only from `analyzed["results"]`.

**Incomplete-engine path**
- With the engine run under `python -S` (so GND cannot be imported), the import error is caught inside the scenario `try`.
- The static failure keeps its identity and has code `infrastructure`.
- The join exits 2 and keeps the `entered` and `unseen` runtime rows.

**Gates I ran**
- 15 focused tests exited 0. They include the bounded-routing test, `test_console_full_report_joins_independent_lanes`, `test_reach_reports_actual_gnd_relation_limit`, the context-pruning test and the delivery-layout runs.
- `build_plugins.py --check` exited 0.
- `phase-4-reach-report.json` has `ok: true` and `evidence_ok: true`, with 52 cumulative and 7 local obligations: 46 `unsupported_target` and 6 `unproved`.

**Standing check (code fitted to its examples)**
- The new code adds no regular expression and no parsing by split or slice.
- The matchers I tried were the `"console:" + name` root equality, the relationship vocabulary branch, the `joined_target_ids` validation and the digest canonicalization.
- Inputs I tried: reversed target order (same rows), a foreign-root gap (S1), and a missing or string `outcome_matches` (F1).
- I found no other breaking input.

## 3. What I could not check
- I did not run the full suite. The milestone close owns it.
- I did not run the join through a real synced installation beyond what the parametrized delivery test does.
- I did not trace GND's native Soufflé output-limit path; I read only the Python API path.

VERDICT: CHANGES_REQUESTED
