# Live startup check after #264

On 2026-12-22 the owner requested a local repair, focused checks on
beast-3 and live verification across sessions and branches without a review.
This follow-up addresses the live identity question in the [close sweep](close-question-sweep.md)
for the observed Codex CLI and account only.

## Observation and repair

With 0.2.116 at 542e0856, both fresh ledgers reported blocked identity
before a thread started. Codex CLI 0.179.0 sent account/updated with reason
workspaceRoutingReady while the first account/read response was pending.
The response supplied both the user and workspace identifiers.

Peer.call now compares one initial routing notice with the requested
ChatGPT account reply. The notice cannot establish identity. A second
notice, a later notice, a different reason or a mode or plan mismatch
still blocks the attempt. Identity checks before dispatch and publication
are unchanged.

## Focused checks on beast-3

The new success case failed on both 0.2.116 providers before the repair.
After rebuilding at 0.2.117 this selection exited 0 with 30 cases.

```sh
uv run --no-project --python 3.11 --with pytest python -m pytest -q --tb=short \
  tests/test_usage_progress.py::test_qualification_routing_ready \
  tests/test_usage_progress.py::test_qualification_routing_refused \
  tests/test_usage_progress.py::test_qualification_account_update \
  tests/test_usage_progress.py::test_qualification_peer_switch \
  tests/test_usage_progress.py::test_qualification_reuse \
  tests/test_usage_controller.py::test_extension_refused_before_dispatch
```

## Live result on beast-3

The candidate dvtm package ran measured advance in two independent
Python processes. Each used an empty checkout on a different branch,
its own fresh ledger, the same signed-in ChatGPT user and workspace,
Codex CLI 0.179.0 and its default model gpt-6.3-astra. Neither work
request authorized file edits. No manual qualification or clear ran.

| Branch | Turn cap | Controller report | Recorded outcomes |
|---|---:|---|---|
| codex/qualification-first | 2 | performed / first-use | qualified, completed |
| codex/qualification-reuse | 1 | reused / match | completed |

The three native session IDs were distinct. Both work journals were
present. Only the first branch had a qualification journal. Both
checkouts stayed clean. Private identifiers and journals remain on
beast-3. This verifies supervised CLI use on that host. Desktop startup
and other accounts were outside the run.
