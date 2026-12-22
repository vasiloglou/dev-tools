All 104 SHA-256 values in the brief match the files. I ran no tests, gates or probes, as the brief requires, so every finding below comes from reading and none is reproduced by execution. Line numbers are in `skills/coders/scripts/usage_controller.py` unless another file is named.

## 1. Findings

**F1. A recovery on the automatic route cannot finish with a host that follows the documented `state()` contract.**
- Where: `supervised` sets `expected_recovery = False` at 2357-2358 and calls `eligible()` at once (2359). The manual path sets it to `None` (2296-2297) so the host can clear the flag later. The check is at 2139.
- Contract: `skills/coders/SKILL.md:273` says to clear the flag "after verified recovery", and no callback runs between the turn's completion and that check.
- Consequence: the paid recovery turn completes, then the walk raises and gates never run. The next walk with the flag still set is refused "pending" at 1900 because no gap is left. With the flag cleared, the unit is implemented again on another paid turn.
- Reproduce: in the `supervised` fixture, interrupt the work turn, set `host.recovery = True` and call `advance` again. The fixture host keeps the flag, as in `test_progress_review_gap_requires_reconciliation_and_fresh_recovery`. No test runs recovery on a version 2 ledger.

**F2. A failed qualification turn strands its own ledger.**
- Where: 1896-1902 counts the `qualification.json` gap, so an implementation walk is refused "pending". Nothing can reconcile a `gap`, because `settle` needs an inconclusive row (1337).
- With recovery set: the walk pays a new qualification and publishes it (2389-2396). The loop's next admission, still at stage recovery (2368), then finds no gap and is refused "pending".
- Consequence: spec §6.3.4 ("a proven unsuccessful attempt permits a newly authorized attempt") does not hold on the original ledger.
- Reproduce: run `test_qualification_withheld[failed]`, then rerun on the same ledger with four turns. The test instead moves to a new one-turn ledger and accepts "pending" or "capacity".

**F3. A refused walk can discard another checkout's evidence.**
- Where: on a binding mismatch, 2384-2388 commits `variants=[]` and a new generation before capacity and authority are checked (2025-2038).
- Why it matters: the binding includes per-route inputs, namely the executable path, inode and mtime (1865) and the module's policy constants (1861).
- Consequence: this contradicts spec §6.2. The other checkout's held hit fails at 2347 and its next walk must pay for qualification.
- Reproduce: run `test_qualification_binding[policy]` with a one-turn ledger, undo the patch, then start a fresh one-turn ledger. It should report `("reused","match")`; by reading it is invalidated and blocked on capacity.

**F4. `automatic` (2307-2315) reports every other failure as "authority" and tells the host qualification is blocked.**
- Leftover pending row: the ledger refusals at 887-894 and 912-914 become "Renew scoped supervisor authority." The remedy is `settle`, and the reason should be `pending`. `test_qualification_crash[discovery]` asserts only `Blocked`.
- Wrong CLI version or unsupported protocol: the probe at 1888 raises `Compatibility`, which previously surfaced its own text (2508-2509).
- Host stage failure: a `prepare` or `ready` that returns non-True, or an interrupted work turn, yields `("reused","match")` then `("blocked","authority")`. The stage name that `SKILL.md:292` tells the host to record is lost.

**F5. A drift refusal followed by any generation change blocks that work on that ledger for good.**
- Where: 2377-2383 requires the refused row's generation to equal the store's, and 2390 refuses when variants are empty and a retry row exists.
- Consequence: after `clear_qualification`, or an invalidation by another checkout, every later walk is refused "identity" and spends a startup.
- Reproduce: stop `test_qualification_retry_limit` after its first refusal, clear the combination, then advance again.

**F6. Host `plan`, `prepare` and `ready` now run inside the held admission.**
- Where: the deadline is set at 2322, the effects run at 2332 and the check is at 2340. Any failure there refuses the row (1953-1955).
- Consequence: a human gate pending in `prepare`, or preparation that outlasts `route["timeout"]`, costs a startup. Under the default combined cap it costs the turn slot, which exhausts the one-turn ledger B of story A1. On the manual path these effects cost nothing.
- Status: spec §6.1.5 chose this ordering, but the cost is stated nowhere.

**F7. `Admission.persist` takes the ledger lock non-blocking with no retry (1925).**
- Consequence: a concurrent reader, such as `milestone_usage` or a second supervisor's `run()` at 2453, raises `BlockingIOError` in the driver between `turn/start` and its next save. The paid turn is left `uncertain`.
- Contrast: the manual `drive` holds the lock for the whole turn, so the driver is never disturbed.

**F8. The "unconditional success" control does not test what it names.**
- Where: `tests/test_plugin_parity.py:1685` writes a literal backslash and `n`, confirmed from the bytes.
- Consequence: the appended line is a syntax error, so the case shows only that a broken script fails. Story E2's "replace its lookup with unconditional success" is unproven.

**F9. The two models are not the sole decision owners (no runtime consequence; an evidence claim).**
- Literal facts: all five `admit` facts (1963-1964), `issues`, `model` and `ledger` (1847-1848), `binding` and `inventory` (2027-2032, 2093), and `attempt` (2055, 2059).
- Hand-coded decisions: 1968-1978 and 2376-2414.
- Replays: both `changed_input` replays are refused elsewhere, by `read_account` (1622-1632) and by `codex_usage_evidence` (1274-1278), before the named model is consulted.

**F10. The roadmap worker cannot name the new stages in a refusal.**
- Where: `STAGES` at `skills/milestone/process-roadmap/scripts/dispatch.py:1395` lacks `work-intent`, `discovery`, `qualification` and `requalification`.
- Consequence: a denied qualification authority reaches the roadmap report as "wait", via `worker.py:269`.

**F11. `read_account` is stricter than the saved schema.**
- Inputs the fixtures lack: `planType: "unknown"`, which is in both exports' enum, and a `backendOrigin` with a path such as `https://chatgpt.com/backend-api`.
- Result: both are refused "identity" at 1629-1637. Whether a live server sends either is unknown.

**F12. A requalification can write a row the ledger then rejects.**
- Where: 2040 adds `requalifies` before `thread` sets `journal`. If the check at 2001 fails in between, the refused row fails 1697 on every later open, including settling.
- Likelihood: the window is two consecutive checks, so this is rare, but there is no repair path.

**F13. Coverage gaps.**
- Version 2 `settle` and `discovery_audit`.
- `PhaseSupervisor` on the automatic route; story D4 names a roadmap worker.
- The new `account/updated` refusal at 991, which also changes manual `drive`.
- The "second model" part of story B6.

## 2. Checked and found true

- **Copies:** the three copies of the controller, worker and `dispatch.md` are byte-identical.
- **A1 trace:** A writes a qualified and a completed row, and B writes one row. The combination excludes checkout, branch and provider (1645). The qualification thread gets no write tool.
- **Version isolation:** the gate is at 869-870. `drive` refuses a version 2 ledger, and a version 1 ledger stays on the manual path (2454).
- **Locks:** the combination lock spans the qualification turn. For work it covers validation and `turn/start` only (2344-2351). The ledger lock is never held across a callback or a lock wait.
- **Identity:** both identifiers are required with no email fallback. They are rechecked before submit and before publication.
- **Store:** `O_NOFOLLOW`, owner, mode and link-count checks, a 1 MiB bound, duplicate-key rejection, and the tag verified before fields are used. An orphan record is not a hit.
- **Story D1:** a work-only miss is refused before any host effect and charged per the cap rule.
- **#197 limits:** one requalification per work digest, which needs `max_startups` and three slots. The manual worker path is untouched.
- **Worker:** `reconcile` no longer creates inputs on fresh or version 2 state. Qualification is authorized only for the empty-file unit. Debits are keyed per stage and action.
- **Parity:** the "missing" control is valid.
- **Matchers, by reading:**
  - `read_digest` with uppercase hex: refused.
  - The reservation pattern with `token_hex(16)`: accepted.
  - The head split with a trailing newline: refused.
  - `read_account` with the two F11 inputs: refused.
  - The exception-to-reason map with `Compatibility("version")`: gives "authority".

## 3. Could not check

- **Executed results:** tests, parity, reader-audit, rules check and the component index, because the brief forbids running them here.
- **Retained outputs:** the tree holds no output for the §8 commands or for a pre-implementation A1 behaviour failure. `first-result.txt` shows only a missing test node.
- **Live server:** the real `account/read` values and when a server emits `account/updated`. The fixture is a schema projection and I used no network.
- **Generated files:** component index, receipts and reach evidence were checked by hash only.

VERDICT: CHANGES_REQUESTED
