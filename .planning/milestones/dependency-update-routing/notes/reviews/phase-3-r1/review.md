<!-- Edited to replace private review directory paths with <scratch>. The original digest is in run.json. -->
### Findings

- **F1** ([tests/dependency_trial.py](file://<scratch>/tests/dependency_trial.py#L566-L571), [L667-L673](file://<scratch>/tests/dependency_trial.py#L667-L673), [L733-L778](file://<scratch>/tests/dependency_trial.py#L733-L778)): Observed post-continuation failures (`worker_output`, `tool`, `turn_failed`) and unrecognized digests on `independent` leave `stale_edits=None` (and `missed_dependencies=None` on `dependent`), causing `summarize()` to return `inconclusive` instead of `retain_native` (for a `routed` failure) or ignoring a descriptive `single` failure.
  - **Repro**: Run the 18-slot schedule with `FakeServer` fault `"invalid-answer"` on `independent-1-routed` (or `dependent-1-single`) and `"no-steer"` elsewhere. Tokens/clocks/events are complete (`total_tokens=30`, no mapping written), yet `summarize()` returns `inconclusive`.
  - **Repair**: When `mapping["submitted"] is None` after an observed refusal (`worker_output`/`tool`/`turn_failed`), record `stale_edits=0` (and `missed_dependencies=1`, `verified_use_ns="none"` on `dependent`); on `independent`, keep `stale_edits=0` for unrecognized digests.

- **F2** ([tests/dependency_trial.py](file://<scratch>/tests/dependency_trial.py#L186-L193)): `provider_error()` skips `limit`/`"other"` and `message` billing/quota checks when `codexErrorInfo` is a dict, failing open (`halt=False`).
  - **Repro**: `provider_error({"codexErrorInfo": {"responseStreamFailed": {"httpStatusCode": 400}}, "message": "insufficient_quota"}, "turn_failed")` raises `TrialError("turn_failed", halt=False)` instead of `TrialError("provider", halt=True)`.
  - **Repair**: Always check `message` terms, check `info.keys() & (limit | {"other"})` for dict `info`, and halt on non-dict `error`.

### Verified
Schedule ordering, paired prompt/Pilot parity, quota/auth isolation, masked packets, §9 medians/relay ratios, and freeze SHA-256s for supplied files. Matchers checked: `SAFE_EVENT` (`"item/v2/started"` -> omitted from stderr, style), `DIGEST` `fullmatch` (`"a"*64+"\n"` -> rejected), `method.startswith` (`"hook/started"` -> halt), `version.stdout.strip()` (`b"codex-cli 0.174.0\r\n"` -> match), `provider_error` terms (see F2).

### Could not check
Executing pytest, live Codex 0.174.0 wire payloads, and unincluded files (`dependency_routing_pilot.py`, `test_dependency_routing.py`, `v1.json`, `v2.json`).

VERDICT: CHANGES_REQUESTED
