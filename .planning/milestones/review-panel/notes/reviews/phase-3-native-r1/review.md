**Scope of this review:** I read the diff only and ran nothing. Line numbers are post-change, computed from hunk headers, so treat them as ±2. Code outside the hunks (`repo_root`, `cmd_brief` argument validation, the body of `transaction`) is unseen.

## Blocking

**1. An empty project settings file silently turns `required` into `legacy`** — `review_tool.py:236-243` (`load_runtime_settings`)

Outside a plugin install, the project file's `panel_policy` and `panel_coordinator` are copied over the base settings unconditionally. `load_settings` has already filled absent keys with defaults, so a project file that omits `panel_policy` overrides `required` with `legacy` and blanks the coordinator.

- **Repro:** `SETTINGS_FILE` has `"panel_policy":"required"`. In the project, run `echo '{}' > .devtools/review_tool.settings.json`, then `review_tool.py run review --dry-run`.
- **Result:** the run proceeds, and `phase_tool.py:2667` (`audit_check`) accepts `run.json` evidence. Delete the `{}` file and the same command is refused.
- **Fix:** override only keys present in the raw project JSON, and never relax `required`.

**2. PR freshness is keyed on `subject`, but the PR is bound on `brief["pr"]`** — `review_tool.py:2295-2301` versus `:1183-1184`

`freeze_panel_packet` embeds `pull_request {base, head}` whenever `brief["pr"]` is set. `panel_caller_packet` only requires pinned refs and re-queries `pr_view` when `subject == "pr"`.

- **Repro:** `brief review --subject spec --pr 7 --question q`, then `panel-prepare review`, run the round, push to PR 7, then `panel-gate …`.
- **Result:** the gate returns evidence for a moved PR.
- **Caveat:** this holds only if `cmd_brief` accepts `--pr` with a non-`pr` subject; the test passes both flags independently, and no constraint is visible.
- **Fix:** key the check on `brief.get("pr")`.

**3. The gateway can start a forward after it has been torn down** — `review_tool.py:2032-2039`, `:2002-2019`

`ThreadingHTTPServer` uses daemon handler threads that `server_close()` does not join. Shutdown never closes the admission.

- **Repro:** inside the `with`, open a socket and send the headers plus `Content-Length` minus one bytes of the approved body. Exit the `with`. Send the last byte within 5 seconds.
- **Result:** `forward()` runs after `panel_wire_gateway` has returned. The send is still at most one, but it happens after the caller has recorded cessation.
- **Fix:** mark the admission consumed under its lock in `finally`, and join handler threads (`daemon_threads = False`).

## Non-blocking

- **Replacement routes are not scoped to the synthetic campaign** (`RoutePin.validate`, ≈`:1231-1236`). `cli_driver` is accepted for any purpose. The approval covers only the synthetic campaign; in code, only the separate coordinator and owner rulings confine it. A production roster of seven could be four providers, including the driver's own harness.
- **The Codex launch arguments changed but the pin digest did not.** `panel_cli_recipe` adds `--disable …` and `web_search` flags, so existing qualifications now cover a different launch. Check the new flag names against the pinned client version.
- **The gateway has no production caller.** `panel_cli_recipe` does not point the CLI at it. The live campaign relies on the bridge's self-reported `observed_request`, and nothing ties `wire_sha256` to a coordinator grant.
- **Uncaught exceptions in the gateway handler print a traceback with the client address.** Examples are `RecursionError` from deeply nested JSON, `http.client` errors from `forward`, and a write timeout. This contradicts the "never log" comment.
- **`panel-round.json` is undocumented.** `audit_check` requires it with exactly two keys, but `SKILL.md` never mentions it, and `dedup-audit` returns only `panel-prepare`.
- **Read-only SQLite cannot recover a hot journal.** Gate reads will refuse until a writer runs. Confirm that this surfaces as `safety_state_unavailable` and not a traceback.
- **`audit_check` now returns an extra `evidence` key on the legacy path.** Confirm no stored receipt is compared against the whole dict.
- **`skills/review-panel/SKILL.md` links to `../process-phase/…`.** That resolves only in the installed layout, not the source tree.

One-use consumption itself, the read-only transaction refusing mutation, digest stability for existing pins, and refusal under `required` in `run`, `status`, `post` and `_watch` all look correct as written.

VERDICT: CHANGES_REQUESTED
