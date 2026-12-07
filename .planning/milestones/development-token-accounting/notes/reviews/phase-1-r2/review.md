I've finished the review. I wrote nothing to disk: every counterexample ran in memory with `python3.12 -I`. I didn't create the plan file because this task is a read-only review, not an implementation.

# Phase 1 r2 review: `4c72fa2` → `0a24447`

All 25 SHA-256 pins in the brief match the files on disk. `./check-packet` exits 0: the digests verify, 8 fixture cases match, all 7 controls in `review_controls.py` print "verified", and all 5 `--mutate` options exit 1.

**Summary:** the round 2 code closes the specific counterexamples from round 1, and C2 holds. C1 doesn't hold. Two Claude records with the same identity can disagree on phase or price, and the runner keeps whichever comes first with no issue raised. A conflict in one Codex segment also makes that segment's other events disappear without any issue.

## 1. Findings

**F1 (blocking): Claude copies that disagree on phase, scope or price are dropped silently, so the result depends on input order.** `phase-1-corpus/verify.py:109-111`
- **What's wrong:** two terminal copies count as a conflict only if `usage` or `model` differ. Codex compares the whole event (`verify.py:143`). The spec asks the runner to "keep event-local bindings and report conflicts" (spec line 89).
- **Repro 1 (phase):** in `claude-buckets`, append a copy of event `a` with `event_id: "a2", phases: ["phase-9"]`.
  - Result: one row with `phase_id: "phase-1"` and `issues: []`.
  - Reverse the event order and you get one row with `phase_id: "phase-9"` and `issues: []`.
  - The same change on Codex (`codex-buckets`) gives `conflicting_copy`.
- **Repro 2 (scope and run):** a copy with `phases: [], project_scope: false, run_id: "run-z"` is also discarded silently.
- **Repro 3 (price):** in `claude-priced`, add a copy of `a` with `tier: "priority"` and `rates.tier: "priority", rates.output: 40`.
  - In file order the result is `micro_usd: 210`. Reversed, it's `micro_usd: 570`. Both are `status: priced` with no issue.
- **Consequence:** first-round finding F3 is only closed for usage and model. Phase attribution and cost depend on file order and nothing flags it. That is wrong evidence being accepted, which refutes C1.
- **Missing control:** `review_controls.py:34-36` tests a Claude copy only with different `output_tokens`.

**F2 (blocking): when a Codex segment has a conflict, its other events vanish with no issue, and a fork of it is labelled `inherited`.** `verify.py:147-151`, `:155-160`
- **Repro:** in `codex-repeated`, insert a second copy of event `b` with `total.input_tokens` raised by 1.
- **Result:** the only issues are `('b', 'session-a', 'conflicting_copy')` and `('a', 'session-fork', 'inherited')`.
  - Session-a's event `a` (100 input tokens) produces no row and no issue. Events `c` and `d` also produce no issue, although the unmodified fixture reports them as `synthetic` and `unreconciled_delta`.
  - The fork's `a` is reported as `inherited`, which means "already counted at the origin". But the origin was never counted.
- **What it should return:** an issue for each event in the dropped segment, and `unresolved_lineage` for the fork. The lineage check only looks at `origin in conflicts`, not whether the origin's segment was dropped.
- **Consequence:** observations leave the ledger silently, and the plan requires that dropped evidence be exposed.

**F3 (hardening): a Claude usage record with missing counters is marked `usage_basis: "observed"`.** `verify.py:119-122` with `:63`
- **Repro:** give `claude-buckets` event `a` the usage `{"service_tier": "standard"}`.
  - Result: a row with every token field `null`, `usage_basis: "observed"` and no issue.
- **Second repro:** usage `{"input_tokens": 50}` on a terminal event gives `output: null` but is still marked `observed`.
- **What it should return:** `unavailable` and `partial`. Spec check F2 says truncated usage must be "partial or unavailable".
- **Consequence:** an empty or truncated terminal record looks like a full measurement.

**F4 (hardening; I'm not certain it's a defect): a Codex row whose model is only declared gets priced.** `verify.py:40-41`, `:77-88`
- **Repro:** in `codex-cache-write`, replace `model` with `declared_model: "example-model"` and add a complete rate basis.
  - Result: `model_basis: "declared"` and `status: priced, micro_usd: 210`.
- **Why it matters:** the spec's design table says declared roles are corroboration and provider records supply the measured model. In the pilot, all 15 Codex identities have only a declared model and none has a reported one. If that rule holds, the row should be unpriced (`unmeasured_model`). Please confirm whether that's the intended rule.

**F5 (style, not demonstrated on a real trace): Codex `cwd` matching doesn't follow symlinks.** `phase-1-pilot.py:42`
- The worktree roots are resolved (`.resolve()`), but `cwd` is only normalized. `matched("/tmp/x/packet", [Path("/private/tmp/x/packet")])` returns `False`.
- I couldn't check whether real Codex `cwd` values use the `/tmp` alias. First-round F10 deferred only the Claude folder mapping, not this.

## 2. Checked and found true

- **First-round F1:** the null-tier and missing-rate cases now give `missing_*` statuses. Every rate is read with `.get`, the provider is checked, and a negative or non-integer rate gives `invalid_rate`.
- **First-round F2:** float and bool counters are rejected. Codex rows whose cache counters overlap so fresh input goes negative are rejected. Nested reasoning larger than output is rejected.
- **First-round F3 (Codex part):** a copy that differs in any field raises `conflicting_copy`.
- **First-round F4, with the flag:** an explicit `inherited`/`inherited_from` copy is excluded.
  - Without the flag, a copy is still counted twice. Copying Codex `a` into `session-b` gives a second row, and Claude behaves the same way.
  - Claude also trusts `inherited: true` even when no origin record exists: the issue is `inherited`, not `unresolved_lineage`.
  - The ledger defers native lineage detection to Phase 2, so I'm not reporting this as new. But "fixed" covers only inputs that carry the flag.
- **First-round F5:** `project_scope: false` gives `scope: unknown`.
- **First-round F6:** the codex, pricing and issue mutations each exit 1, and issues are keyed by run, session, segment, event, request and message.
- **First-round F7 and C2 hold:** `report()` writes `phase_binding_status: "unsupported"` and `review_usage_join_status: "not_attempted"`. `check_report` rejects any other value (I tried `"observed"`). The pilot write-up (lines 10 and 18) describes both as unmeasured, separate from the counter-availability counts.
- **First-round F8:** files and rows are now counted separately, along with unidentified rows, unrecognized versions and an `unknown` reviewer bucket.
- **First-round F9:** the gate keeps the original and amended pins, and the amended pins match the bytes on disk.
- **Matchers I tried** (standing check):
  - `VERSION` with `0.174.0-alpha.17` and `2.1.334` (accepted), and `1.0.0-rc1` and `0.175.0-dev` (rejected and counted as unrecognized). It describes the whole flat version token, so it isn't a finding.
  - `HEX`: a whole-token digest pattern, fine.
  - `in_window` with `Z`, milliseconds, nanoseconds and a space separator: all accepted. A timestamp with no timezone is skipped and isn't counted in `excluded` (style).
  - `"--ephemeral" in argv`: an exact match on one list element. I had no legal Codex argv variant to test it with (style).
  - The Claude folder `re.sub` is first-round F10, deferred.

## 3. Not checked

- I didn't run `phase-1-pilot.py capture`, `report` or `check` against real traces. The private snapshot, `~/.codex` and `~/.claude` are out of scope.
- I couldn't check the pilot numbers (50/20 candidate files, 27 Codex files rejected as out of scope, the review inventory), because review base `7a3b194` isn't in this repository.
- I didn't run the components-index, commit-check or reach gates. They depend on tools outside this packet.

VERDICT: CHANGES_REQUESTED
