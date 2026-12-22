# Phase 1 casebook for #264

Read the stories first. Predict the public result, startups, turn charges, actual
dispatches, journal evidence and edits for each independent run. The answer key
is separate. Use only synthetic accounts and fake App Server events.

## Common input

Start with the [installed fixture](../../../../../tests/test_usage_progress.py)
and the [0.179.0 export](../../../../../tests/fixtures/codex-protocol/0.179.0.json).
Run each story under dvtm and dvtp in separate private roots. Only the
cross-provider case shares a root between providers. Within each story, A and
B are authorized local branches with different sessions and private state,
the same approved executable, model, trusted supervisor and effective inventory
unless varied. Use a fresh fixture per variation. A verified A means the first
run of A1 has completed. Start hit cases from that state.

Synthetic account response for the stories, with routing fields from the export.

```json
{"requiresOpenaiAuth":true,"userId":"user-a","account":{"type":"chatgpt","email":"fixture@example.invalid","planType":"pro"},"workspaceRouting":{"backendOrigin":"https://example.invalid","accountRoutingOverride":"NO_CONSTRAINT","chatgptAccountId":"workspace-a"}}
```

Use four startups and two turns by default, sufficient time and cost, one
requested implementation edit and one usable native observation per turn.
Vary each field independently. With no separate cap, omit max_startups.
Use barriers at named boundaries for races. Never use the answer key to
construct a peer response. Compare the public calls and both private ledgers.

## Stories

| ID | Input and action |
|---|---|
| A1 | Use branch A with two turns. Restart on B with a new one-turn ledger. Run with and without separate startup limits, then swap installed providers between processes. |
| A2 | Restart on A with fresh capacity. Repeat with the original exhausted ledger. |
| A3 | Start from a complete workflow receipt. Then run an unmeasured selection with capture disabled. |
| B1 | Race two fresh processes on an empty combination. Suspend the first after discovery until the second connects. Release both within deadline. |
| B2 | Hold the producer past the other deadline. Repeat without max_startups. |
| B3 | Kill first at pending discovery. Separately kill it after marking production, after turn start and after durable success before publication. Restart from the other ledger. |
| B4 | Vary terminal failure, missing native header, zero observations, usage issues and an attempted qualification write separately. |
| B5 | Replace stored data separately with malformed JSON, duplicate fields, wrong types, wrong generation, a damaged tag, a symlink, hard link, foreign owner or permissive mode. |
| B6 | Clear A before the next dispatch, including during a waiting hit. Repeat after completed work, while a producer is outstanding and against a second model. |
| B7 | Try a bare manual implementation with shared evidence only. Resume a v1 qualified ledger on its own route, then change its checkout. Try to import its success into a new ledger. |
| C1 | Hold email fixed. Change user, workspace, version or model independently on a fresh authorized route. Return to the original tuple. |
| C2 | Remove each identifier or return null, blank, a wrong type or ambiguous routing. Swap identity after discovery and separately before publication. |
| C3 | Change approved binary contents at equal version, policy, plan type or routing. Separately change packaging only, reorder the inventory, break the protocol, change the binary mid-launch or enable network. |
| C4 | With a verified A, introduce B with a different safe inventory. Allow three startups, one work turn and requalification spend. Switch back to A. |
| C5 | Repeat C4 without spare startups, without retry scope and with changing inventory during retry. Restart after the first refusal and after the authorized retry. |
| D1 | Deny admission, discovery or checkout separately. Then authorize discovery and work only against an empty store with a single startup. Repeat with the default combined cap. |
| D2 | With a hit, revoke authority, change branch or file ownership after admission, before submission and at replacement. Change the session in the stopped journal. |
| D3 | Supply pending work, a truncated ledger or a mismatched recovery. Separately exhaust each budget and switch the approved work after admission. |
| D4 | Use a fresh roadmap worker and a milestone worker, then a repair. Deny the controller debit and separately fail preparation. |
| E1 | Call plain inspect before and after a hit. Execute the Desktop example. Inject private sentinel values into an invalid account response and a failing host. |
| E2 | Remove each installed provider in isolation or replace its lookup with unconditional success. Run the paired behavior probe. |

## Before implementation

At 6b2e6d10d1a1eb844d97d38b2d6c21c9fad86c12 on beast-3 the following baseline
command exited 0. See [the output](baseline.txt).

```sh
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_progress.py::test_desktop_route_guide_example tests/test_usage_progress.py::test_progress_admission_before_any_effect tests/test_usage_progress.py::test_desktop_preflight_retry tests/test_usage_controller.py::test_t05_route_bound_qualification tests/test_usage_controller.py::test_truncated_ledger_cannot_reset_cap
```

The proposed O1 command below [exited 4](first-result.txt) because the node
does not exist. The checkout path is redacted. This establishes a missing
test only. After approval, demonstrate an actual behavior failure against
unchanged installed code before implementing the repair.

```sh
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_progress.py::test_qualification_reuse
```

The [schema observation](account-schema.txt) is a projection of checked-in
exports. No live account or service was queried.
