**Consequential defects:** None.

**Verified (code inspection):**
- **F1 (`tests/dependency_trial.py:584,681-688`):** Observed reader refusals (`worker_output`, `tool`, `turn_failed`) with `mapping["submitted"] is None` set `stale_edits=0` (`missed_dependencies=1` if dependent); lost observations (`timeout`, `identity`, `provider`) stay `None`. Unrecognized digests set `stale_edits=0` on independent slots and `None` on dependent slots.
- **F2 (`tests/dependency_trial.py:180-200`):** `provider_error` fails closed on RPC, unknown `codexErrorInfo`, non-int or `{401,402,403,407,429}` statuses, and `stop_terms`.
- **Continuation guard (`tests/dependency_trial.py:283-286,393-398,710-718`):** `workspaceRoutingReady` is accepted only during `account/rateLimits/read` with matching ChatGPT plan; `--resume-auth-sha256` matches one exact pre-dispatch authentication halt without rerunning reserved slots.
- **Determination:** Cannot be refuted. All three `dependent-*-native` rows had `0` stale edits (so `>=2` stale wins is impossible), two routed slots failed, `independent-1-routed` lacked tokens (`inconclusive` -> retain `native`), and measurable relay shares (<0.05%) are below 25%.
- **Standing-check matchers (non-consequential given retirement):** `stop_terms` (`:186-188`) raises `turn_failed` (`halt=False`) on `{"codexErrorInfo":{"responseStreamFailed":{"httpStatusCode":400}},"message":"rate-limit"}` (should halt as `provider`); `reader_continuation` (`:681`) and `SAFE_EVENT`/`DIGEST` (`:41,53`) match structured lists/flat tokens.

**Could not check:** Running `pytest`, git commits, or replaying raw `summary.json`/`attempts.jsonl`/`verdicts.json` (not in packet).

VERDICT: APPROVE
