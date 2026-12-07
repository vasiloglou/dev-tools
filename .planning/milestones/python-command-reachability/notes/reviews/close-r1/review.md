# Review close-r1: milestone close at `5d7c68e`

The records and gates support most of the plan's exit predicates. Three are not fully supported by the evidence: the Phase 3 span check, the answer key's coverage, and the ability to replay the budget controls. The last Phase 4 repair was also never reviewed, and it adds one minor defect.

All 11 files have the SHA-256 the brief gives. HEAD is `5d7c68e5169528f18dd4c5f2db1aee260e390e96`.

## 1. Findings

**F1: the Phase 3 span check is looser than the plan requires and never checks the guard span**
- **Where:** `tests/test_reachability.py:1093-1097`, against plan §9 P3 ("compare the source spans… against the fixture answer key") and `phase-3-spec.md` ("check source spans for application, wrapper invocation, the call to the captured definition, and any forwarding guard").
- **What is wrong:** the test builds `marks` from every line containing `return captured(`, plus every `@<factory>` line, plus the call line. It passes when any 3 of those lines appear in the witness.
  - For `relay`, the set includes the `return captured(` lines of `relay`, `guarded` and `rebound` (wrapping.py 13, 21 and 35), and also the `@relay` on `packaged` (line 39), not only the one on `routed`.
  - The guard line (wrapping.py 19, `if not kwargs.get…`) is never in `marks`.
  - `answers.json` has no span key, and no other test pins `wrapping.py:<line>`. I grepped for both.
- **Consequence:** a witness that cites the wrong decorator application, the wrong wrapper's forwarding line, or drops the guard span still passes. So the P3 predicate "compare spans against the answer key" is not established.
- **How to reproduce:** read only. List `marks` for `factory="relay"` against the corpus file. Then run `grep -n "kwargs.get\|wrapping.py:[0-9]" tests/*.py`: there is no hit in the reach tests.

**F2: the checked-in answer key covers only the runtime verdicts that the Completion predicate names**
- **Where:**
  - `notes/command-corpus/answers.json`, which holds only entered/unseen lists per scenario.
  - Plan line 7: "A checked-in answer key covers the selected and unselected handlers, an import without a call, a conditional wrapper, and an observed call the model cannot resolve".
  - Plan §3, which calls for a "separate answer key".
  - `close-question-sweep.md:6`, which closes on "the checked-in command corpus".
- **What is wrong:**
  - The corpus defines `guarded`, but no corpus function applies it. Only `@relay` on `packaged` is applied.
  - The static expectations (import-only, conditional wrapper, unresolved call) exist only as test parameters, for example `test_reachability.py:1075-1081`.
- **Consequence:** an adopter who replays the corpus as the README says cannot check static results, or any conditional-wrapper case, against the answer key. The sweep's closure overstates what the key holds.

**F3: the budget-control replays at close cannot be reproduced from the repository**
- **Where:**
  - `close-command-replay.json` commands [3]-[5]. Their scopes are `/private/var/folders/…/tmpk9re_miv/fanout` and `…/limit`, there is no `--root`, and no working directory is recorded.
  - Command [2] uses a bare `python` and unsaved `observed.json`/`analyzed.json`.
  - `close-verification.md:15` and `:39-40`, which call these commands "pinned".
- **What is wrong:** the context-limit fixture used at close (`app.py`, 1,020 leaves, next site `app.py:2023`) is not checked in. It is also not the fixture in the test (`paper.cli` in `test_console_prunes_before_context_allocation`). The same applies to the 10,001-call relation-limit fixture.
- **Consequence:** nobody can rebuild snapshots `7fcf7c67…` and `9cebe33…` or rerun the limit evidence. Only the adopter fixture is pinned: I rebuilt `42fd9f9` byte-exact from the corpus and the README recipe.

**F4: an unreviewed repair types caller usage errors as `infrastructure`**
- **Where:** `skills/components/scripts/components_index.py:2879-2880`, added in `f5a45c4`. No review round read this commit, and the review-helper status in record 005 exited 1. The text it implements is `reach.md:64`: "Missing engines and other infrastructure errors have a different code".
- **What is wrong:** every exception before the worker runs now produces `code: "infrastructure"`. That includes these usage errors:
  - "explicit argv requires exactly one console" (`:2865`)
  - "the scenario selects the console…" (`:2862`)
  - "console invocation arguments are unavailable for safety queries" (`:2859`)
  - a malformed `--argv-json`
  - a missing `--scenario` file
- **Consequence:** `reach forward --console a --console b --argv-json '[]'` reports a caller mistake as an infrastructure failure. The exit is still 2, and the bounded-routing set at `reach_evidence.py:158` is unaffected. Found by reading only.

**F5: the Phase 4 record and the ledgers are incomplete (record completeness)**
- **Missing ratio:** `005-phase-4.md:73` gives neither the self-inflicted ratio nor the same-seat trend. Plan §8 and `review-convergence.md` ("compute them — never estimate them") require both. Records 002 (line 75) and 003 (line 73) state them.
- **Missing S1 rows:** `phase-4-r1/review.md:22` and r2 both report S1 (the join counts gaps from any root, now `reach_evidence.py:706`). Neither ledger has a row for it, despite "one row per finding the review returned".
- No runtime consequence.

**F6 (style):** `close-verification.md:15` shows one exit 0 for a group of commands in which two (commands [3] and [4]) exited 2 as expected. Under the project's "a record says exited 0" convention, it should list each command's exit against its expected exit.

## 2. What I checked and found true

- **Brief hashes:** all 11 match.
- **Record evidence digests:** every record's digests match the bytes at the commit that added the record. Only `phase-1-spec.md` and `command-corpus/answers.json` differ at HEAD, which is what `close-verification.md:34` states.
- **Adopter fixture:** I computed the Git tree and commit hashes in Python from `command-corpus/project` with the README identity, dates and message. The result is `42fd9f9a160bb695c119f85401d3e7f1d08e1c28`, an exact match. The SHA-256 of `mixed.json` is `818413ed…`, which also matches.
- **Replay contents:**
  - The observed lane gives render entered and scan unseen, and the analyzed lane is complete.
  - The join gives `paper.render:run entered / unresolved` and `paper.scan:run unseen / possible` (via `mixed.py:14-15`).
  - The joined revision, snapshot, scenario digest, argv and source dirs are equal across both lanes.
  - The context limit reports ceiling 1000, 1000 contexts, contributors ordered by (−count, owner), and a next site.
  - The output limit names `reachable_gap` with bound 10000.
  - The selected `["light"]` run is complete with only `<module>`, `main` and `selected`.
- **Review ledgers:**
  - Every finding is reproduced and disposed. There are no open rows.
  - Plan-r3 deferrals are bound to the phase specs.
  - Phase-2-r2 F3 is rejected with a documented boundary that the sweep carries.
  - Phase-3-r2 approves.
- **Join code at HEAD** (`reach_evidence.py:663-714`):
  - An unbound incomplete lane keeps both lanes' diagnostics and evidence, and exits 2.
  - A complete runtime report needs a boolean `outcome_matches`.
  - An incomplete static lane gives `unknown` rows, keeps the runtime rows, and exits 2.
  - The exit band is 0/1/2 as the spec states.
- **Bounded routing:** the routing of `context_limit` and `output_limit` (`reach_evidence.py:158`, `:427-433`) is unchanged, and `infrastructure` stays outside the bounded set.
- **Full suite:** `close-tests.txt` shows 1688 passed and 3 skipped. All 3 skips are UTF-8 filename skips in `test_tools.py`, not GND skips. That meets the plan-gate rule that a skipped GND control supplies no evidence.
- **GND pin:** the pin in `close-verification.md` (`391db8de…`) matches `CONTRIBUTING.md:13`.

## 3. What I could not check

- **Running anything:** plan mode allowed read-only actions only, so I ran no tests, no GND queries, no gates and no replays. That includes the F1 and F4 reproductions, which I established by reading.
- **Recorded gate exits:** I did not re-measure the full suite, `build_plugins --check`, the strict index, the commit range check, or the coders check. I relied on the recorded exits.
- **Hosted CI:** it runs only after the close record reaches main.
- **Commands [3]-[5]:** their fixtures are not in the repository (F3).

VERDICT: CHANGES_REQUESTED
