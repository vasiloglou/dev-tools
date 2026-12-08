All three repairs do what they claim, and I found no serious regression in the diff. This is by reading only; I ran nothing and could not see code outside the hunks.

## 1. Synced required policy survives an empty or legacy overlay — repaired

- **Empty overlay:** the project file is now loaded with the synced settings as defaults, so `{}` inherits the synced policy and coordinator instead of resetting them to `DEFAULT_SETTINGS`.
- **Legacy overlay:** the policy merge only goes one way, so a project can raise to `required` but `{"panel_policy":"legacy"}` cannot lower it.
- **Plugin mode:** that branch is behaviourally unchanged, so project policy stays user-configurable there.
- **Test:** the new test covers both overlays and should fail on r1.

Non-blocking:
- **Coordinator override:** an overlay can still replace `panel_coordinator`, including with `null`, as in r1. Add a case for `{"panel_policy":"legacy","panel_coordinator":null}` to show that `required` with no coordinator still fails closed.
- **Default argument:** `load_settings()` now uses the default bound at definition time rather than reading the `SETTINGS_FILE` global at call time. Any test that monkeypatches `SETTINGS_FILE` would silently stop taking effect; `load_settings(SETTINGS_FILE)` avoids that.

## 2. Any PR-bound brief revalidates PR metadata — repaired

`pr = brief.get("pr")` with `if pr or brief["subject"] == "pr"` runs the pin check and `pr_view` for every brief carrying a PR. A `pr`-subject brief with no PR is still refused.

Non-blocking:
- **Test strength:** the visible part of the parametrized test only shows the happy path. Confirm the unchanged remainder has a drift step, so the `spec` case would fail on r1.
- **Production refs:** the test passes `refs` in by hand. If the real path for a spec brief does not pin the PR's base and head, every spec brief with `--pr` will now be refused as `stale_subject`. That fails closed, but it would make the feature unusable.

## 3. Gateway shutdown cancels admissions and joins handlers — repaired

- **Cancel:** `admission.close()` runs before `server.shutdown()`, so a connection accepted but not yet admitted is refused.
- **Join:** with `daemon_threads = False`, handler threads are tracked, and the `with` exit's `server_close()` joins them.
- **Timeout:** moving it to the class attribute `timeout = 5` is needed for the join to end. The old per-request call ran only after headers were parsed, so a silent client would have blocked the join forever.

Non-blocking:
- **`_consumed` reuse:** `close()` sets the same flag as a real use. If anything reads it after the gateway exits to prove the seat made its request, that check is now always true; that would change my verdict, and a separate `_closed` flag would fix it.
- **Join bound:** shutdown now waits for any in-flight `forward`, so that call needs its own finite upstream timeout.
- **Test coverage:** the new test proves only the cancel half. Nothing exercises the join with a request in flight.

VERDICT: APPROVE
