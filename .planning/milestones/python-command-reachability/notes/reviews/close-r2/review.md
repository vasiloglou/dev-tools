# Review close-r2: the close-review repairs at `62a759f`

The repairs fully fix r1's F1, F2 and F3, and the replay reproduces. F4 is only partly fixed: two kinds of bad caller input are still reported as `infrastructure`, which contradicts the sentence the repair added to `reach.md`. The F6 bookkeeping also points at a file that does not exist.

All 19 files have the SHA-256 the brief gives, and HEAD is `62a759f926700c261a69420e569bf34684a72a76`. Two of the named files are not in that commit at all: `close-verification.md` and `reviews/close-r1/{review,FINDINGS}.md` are untracked in the working tree.

## 1. Findings

**F1: F4 is only partly fixed. Some malformed invocation inputs still get `infrastructure` (hardening)**
- **Where:**
  - `skills/components/scripts/components_index.py:2869`: `failure_code = "infrastructure"` is set before the worker runs.
  - `skills/components/scripts/python_reach.py:2400`: the worker defaults to `code=getattr(error, "code", "infrastructure")`.
  - The worker's own checks of the input run in `console_scenario` (`:2333-2353`) and `console_argv` (`:2327-2330`).
- **What is wrong:** `reach.md:64` now says "Conflicting invocation options and unreadable or malformed scenario inputs rejected before analysis use `invalid_input`" and "Engine startup failures use `infrastructure`". Only JSON-syntax errors and option conflicts are caught in the launcher. A scenario file that parses as JSON but has the wrong shape, and an `--argv-json` value that is valid JSON but not a list, are both rejected in the worker before analysis. Both come back as `infrastructure`.
- **What I ran** (the engine was present; the input came from stdin, so no file was written):
  ```
  echo '{"version":2,"console":"paper","argv":[],"targets":[],"expect_exit":0}' \
    | python components_index.py reach forward --scenario /dev/stdin --gnd-python <gnd python>
  → {"code": "infrastructure", "reason": "expected console scenario version 1", ...}  exit 2
  python components_index.py reach forward --console paper --argv-json '{"a":1}' --gnd-python <gnd python>
  → {"code": "infrastructure", "reason": "argv must contain strings without NUL", ...}  exit 2
  ```
- **The same holds for a bad revision:** `--revision no-such-ref` gives `infrastructure` with "git rev-parse … Needed a single revision". `reach.md` does not name this case, but it is a caller mistake, not an engine startup failure.
- **Not affected:**
  - A missing engine correctly gives `infrastructure`.
  - The exit is 2 in every case.
  - The verifier's bounded routes are unaffected.
- **Consequence:** an adopter or verifier sorting failures by `code` treats a typo in a scenario file as a broken engine. The five new cases in `test_reach_reports_invalid_query_input` (`tests/test_reachability.py:1239-1249`) only exercise the inputs the launcher rejects itself.

**F2: the close-r2 packet points at a verification file that does not exist, and the old one still carries the grouped exit (completeness)**
- **Where:**
  - `close-question-sweep-r2.md:5` links `close-verification-r2.md`. No such file exists, tracked or untracked.
  - `close-verification.md` is the one the brief names. It is still the r1 verification for candidate `5d7c68e`, and line 15 still reports all the replay commands under a single exit 0.
  - The F6 row in `close-r1/FINDINGS.md:23` says "the close verification shows them together".
- **Consequence:** a reader who follows the sweep's link for the plan-ruling row finds nothing. The per-command exits actually live in `close-review-repairs.md:24-31` and `close-command-replay-r2.json`, not in any close verification. So F6 is fixed in substance, but the ledger points at the wrong file.
- **Not committed:** `close-verification.md` and the close-r1 review and ledger are untracked. They are not part of `62a759f`, even though the ledger says F5 and F6 were "Repaired at 62a759f".
- **Reproduce:** `ls notes/close-verification*` and `git ls-files | grep close-verification` (no hits).

**F3: the span check confirms the expected spans are present but does not exclude extra ones (hardening, no current consequence)**
- **Where:** `tests/test_reachability.py:1110`, `set(answers["sites"].values()) <= set(rows[0]["sites"])`.
- **What is wrong:** the test proves the required spans are present. It does not prove the other wrapper's spans are absent.
  - A `guarded-on` witness that also cited relay's forwarding line `wrapping.py:13:15-13:40`, or `@relay` at `39:1-39:6`, would still pass.
  - Likewise a `wrapped` witness that also cited the guard at `19:11-19:40`.
  - The answer key has no exclusion entries.
- **What the product does today:** I ran the query, and the witnesses are exact (see §2). So nothing is wrong now. This only weakens the test against a future regression.

## 2. What I checked and found true

- **F1 (spans), fixed:** every span in `answers.json` is correct for `wrapping.py` at the given hash. I checked each column by hand: `45:11-45:40`, `54:11-54:54`, `13:15-13:40`, `19:11-19:40`, `21:15-21:40`, `41:4-41:13`, `50:4-50:13`, and decorator names at `39:1-39:6` and `48:1-48:8`. I ran `reach forward --scenario` on the corpus for all three wrapper cases; the query was read-only, with no `--revision`:
  - `wrapped`: the handler witness holds exactly the cli dispatch, `39:1-39:6`, `13:15-13:40`, `45:11-45:40` and `41:4-41:13`. It holds no guard span and no line 21 or 48.
  - `guarded-on`: the witness holds `48:1-48:8`, the guard `19:11-19:40`, `21:15-21:40`, `54:11-54:54` and `50:4-50:13`. It holds no relay span.
  - `guarded-off`: no handler row, no gaps, status complete, exit 0. That matches `"possible": []`.
- **F2 (answer key), fixed:**
  - The key now covers the selected and unselected handlers, the import-only `paper.idle:run`, the observed but unresolved `paper.render:run`, and both outcomes of the conditional wrapper.
  - These entries are used by `test_pinned_console_route_uses_exact_invocation`, `test_forwarded_handler_from_shared_console_fixture` and `test_console_full_report_joins_independent_lanes`. The runtime lists are used by `test_console_corpus_matches_reference`, which now runs all 7 scenarios.
  - Together these meet the plan's Completion line (plan line 7) and P3's early-return case.
- **F3 (replay), fixed and reproducible:**
  - I recomputed the fixture's Git tree and commit hash in memory from `command-corpus/project`, with the script's identity, dates and message. It is `d9fb739e9f604f3fa24ecc5085ac678ed795a81e`, an exact match.
  - I reran `replay-command-close.py` with Python 3.11.15 and the GND on `PATH`. It exited 0 in 87 s.
  - The rerun's `commands` array, including every cwd, argv, `expected_exit` and `exit`, is byte-equal to the receipt.
  - Every report (observed, analyzed, joined, both limits, selected) is equal once machine-local paths (`scope`, `report_root`, interpreter `executable`) are removed.
  - The snapshot hashes do not depend on the temp path.
- **Individual exits:** the receipt shows 0/0/0/2/2/0, each against its expected exit.
  - Note on the receipt: `run()` raises on any mismatch, so a recorded `exit` always equals `expected_exit` by construction. The receipt shows a mismatch as an aborted script, never as a row.
- **F4, fixed in part:** the 5 launcher-side cases now give `invalid_input`, and a missing engine (`/nonexistent/python`) still gives `infrastructure`. The rest is F1 above.
- **F5, fixed:** the supplement gives the per-round counts, self-inflicted/total (0/2 for r2), the same-seat trend (3 to 2), and a row for S1 with a disposition. Records 005 and the earlier ledgers are unchanged.
- **Product unchanged after the repair:**
  - `62a759f` changes no file under `skills/`, `plugins/`, `tests/` or `devtools/`.
  - `close-repair-reach-final.json` binds head `7da0a40` with tree `2d3cf61…`, which matches `git rev-parse 7da0a40^{tree}`. It has 52 cumulative obligations with 0 missing and 0 errors, and `ok: true`.
  - The `plugins/dvtm` copies of `components_index.py`, `python_reach.py` and `reach_evidence.py` are byte-identical to the `skills/` sources.
- **No other unmet exit predicate:** I found none in plan §9 P1–P4 or the Completion line beyond F1, which is a documented-contract mismatch rather than a §9 predicate.

## 3. What I could not check

- **The full suite on the repair:** `close-tests-r2.txt` was still at about 93% when I read it, so I have no result for the repair candidate. I did not run the full suite or `build_plugins --check`, the strict index, the commit range or the coders gates.
- **Hosted CI:** it runs only after the close record reaches main.
- **Side effects of my runs:** the replay wrote only to its own temporary directory. My F1 probes and span queries wrote one scratch file in `/tmp`, which I removed. Nothing in the repository was changed.

VERDICT: CHANGES_REQUESTED
