# Review of PR #338, round 2

The three brief hashes match, and the checkout is at `60a969599ff599bba11968c5e6b39189bd2632d3`. I ran everything on beast-3 from a snapshot of the head and the base in a temp directory, which I removed afterwards. Nothing in the checkout changed.

## 1. Findings

### F1. A one-line arm counts as exercised when the replay skips it (C3 is false for this input)

- **Where:** `skills/commit-checks/scripts/reach_evidence.py:489-490`, which now decides the verdict through `removal_outcome` at `:278` and `:505`.
- **What is wrong:** `base_span_observed` is true when any traced line falls inside the removed span. When the arm's body sits on the header's line, evaluating the header alone hits that line.
- **Consequence:** a provably reachable removal whose code never ran is accepted as `exercised`, with a certificate and no `unexercised` reason.
- **Reproduce:**
  - Base `def root(x):\n    if x: return 1\n    return 0\n`, head `def root(x):\n    return 0\n`, root `app.py:root`, threshold 30.
  - Rows carry a disposition, with base and head `{"args":[False],"expect":0}`.
  - Observed: `ok=True`, `static=proved`, `outcome=exercised`, base hits `[2, 3]`. Expected: refused.
  - Control: the same arm on two lines is refused with "the base replay never ran the removed code".
  - A second input, `for x in xs: n += x` replayed with `[]`, is also accepted as `exercised`.
- **Scope:** `devtools/build_plugins.py` has 0 such arms out of 239, so this project's own root is not affected today. The script is shared product, so adopters are.
- **Suggested repair:** do not count a hit on a line that also holds code outside the removed span. Such an arm then stays `unexercised` and needs the acknowledgement.

### F2. A refusal the model does not know about (GND-first: second decision owner)

- **Where:** `reach_evidence.py:466-467` and `:507-508`; rules at `reach_evidence.orm.json:323-379`.
- **What is wrong:** the rule "supplied evidence must be true" for an unproved or unanalyzable removal lives only in Python's `errors`. The model derives `satisfied` from `removal` plus `fallback` or `bounded`, whatever the replay did.
- **Consequence:** the report refuses the obligation while showing `missing: []` and a `policy_proofs` certificate that it is satisfied. The `--summary` line would say "0 missing" above the error row (I read that line, I did not run it).
- **Reproduce:**
  - Base `def unused(): return 1\ndef root(x): return x\n`, head without `unused`.
  - Row with base `{"args":[2],"expect":2}` and head `{"args":[2],"expect":3}`.
  - Observed: `ok=False`, `missing=0`, one certificate, error "named entry, trace control or expected public outcome failed".
- **Suggested repair:** give the model a fact for "no scenario supplied", so the two rules read removal, fallback or bounded, and either unsupplied or observed.

### F3. The new error text is wrong when the disposition is missing

- **Where:** `reach_evidence.py:516-518`.
- **What is wrong:** every missing removal without an earlier error gets "the base replay never ran the removed code; exercise it or give an unexercised reason". A proved removal is also missing when its row has no disposition.
- **Consequence:** the author is told the old code never ran when it did, or told to give a reason they already gave.
- **Reproduce:**
  - The fixture of `test_reachable_removal_runs_the_old_code`, with `disposition` dropped from each row.
  - Observed: `outcome=exercised`, `base_span_observed=True`, and that error.
  - With `"unexercised": "needs a device"` and no disposition: `outcome=acknowledged`, same error.

### Style, no breaking input

- `removal_outcome` and the disposition check use `str.strip()`, so a zero-width space would count as a reason. I only read this; it was not run.

## 2. What I checked and found true

- **C1 holds.**
  - I ran 16 fixtures through the base and head verifiers side by side: six growth cases, six replacement cases and four retirement cases.
  - The overall `ok` and the verdict of every growth and root transition row were identical in all 16.
  - A separate growth replay that skips the added arm is refused by both with "head replay must hit a changed statement or verify changed metadata".
  - The three new rules all require a `removal` fact, which is added only for kinds other than `growth` and `root_transition` (`:443-445`).
- **C2 holds.**
  - Two removed arms of one function with one identical scenario cost two launches, one per side.
  - Each arm was judged on its own lines: the arm that ran was `exercised`, the other was refused.
  - The cache key covers every obligation-dependent field of the probe request: snapshot, entry, case, subject path and name. This part is from reading.
  - Nothing mutates a shared result after the run.
- **C3 holds apart from F1.**
  - The spec's example (helper deleted, replay takes the other branch) is refused.
  - A reason without a replay is refused; a blank or non-string reason is refused.
  - Outcomes are still checked for an acknowledged row.
  - A deleted function in a deleted module is `proved` and refused when not run.
- **Spec table, remaining rows.**
  - An unknown analyzer refusal raises before any route fact is added, so it stays an error (reading).
  - A removal under a root already retired at the phase start is now accepted with no row; the base verifier asked for one. That fits the approved "not analyzable" row.
  - A removed method arm that the root always runs is accepted with no evidence, even though the head returns 0 where the base returned 1. This also fits the approved row, but it is a wider class than the optional-import example the spec names.
- **Matchers tried (standing check).** The change adds no regular expression, split or slice over structured text. I tried:
  - the kind test `not in ("growth","root_transition")` with `deleted_module`, `deleted_definition` (function, class, method) and `removed_arm`;
  - `{"base","head"} & set(record)` with rows holding both keys, base only, and only an `unexercised` reason;
  - `fact in facts["removal"]` through the missing-disposition case in F3.
- **Reuse.** `shared_runs` follows the existing `cache` in `investigate`. Evidence is read once as JSON by the gate, with no second parse.
- **Generated copies.** `reach_evidence.py`, `reach_evidence.orm.json` and `reach_gate.py` are byte-identical in `skills/`, `plugins/dvtm` and `plugins/dvtp`. `reach_probe.py`, `reach_changes.py` and `skills/phase` are untouched.
- **Focused tests on beast-3.** `test_reach_evidence.py`, `test_reach_gate.py` and `test_reach_upgrade.py`: 124 passed, 8 failed. All 8 failures are down to my snapshot, as section 3 explains.

## 3. What I could not check, and why

- **Eight tests.** Six in `test_reach_upgrade.py` need Git history that an archive snapshot lacks (`git cat-file` exited 128). Two in `test_reach_gate.py` (`test_normal_entry_points_refuse_then_accept`, `test_automatic_begin_and_trusted_phase_coordinator`) fail the same way on the base snapshot with `INDEX_REQUIRED`.
- **The benchmark** (114.8 s to 55.1 s, 159 launches to 4) and the history counts in the spec. Both need the full repository on beast-3, and project rules keep such runs off this machine.
- **A shared timeout.** I read that `TimeoutExpired` is cached, but did not wait 120 s to see it.
- **Other gates.** I did not run `build_plugins.py --check`, the export check, `ci_local.sh parity` or the component index check.
- **PR checks.** When I looked, "Phase checks" had passed and the `gates` matrix job showed as skipping, so I saw no macOS result.

F1 gives a legal input for which C3 is false, and F2 has the model certify an obligation the gate refuses. Neither loosens the gate relative to `main`, and the repairs look small.

VERDICT: CHANGES_REQUESTED
