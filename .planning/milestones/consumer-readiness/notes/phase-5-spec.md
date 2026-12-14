# Phase 5 · Offer setup and signal upgrades

Delegated approval under auto=true on 2026-12-14 for isolated implementation and verification. Live activation remains a separate owner decision.

## 2. Provenance

Plan bb213bef, #142 proposals 2 and 5, automatic-workflow-routing/006-close.md and reachability-upgrade/006-close.md. Phase 3 provides explicit choices and Phase 4 at 2e8174a5 provides the mandatory fresh-turn gate. Admission under grace and readiness exited 0. The active driver uses the released 0.2.14 procedure with hooks disabled.

## 3. Obligations

| Binding source | Obligation | Verification |
|---|---|---|
| O5, O7, P5A | Preview and apply across both workflows, decisions, ownership, component scope, graph, hooks, CI, capture and trials | T1–T2 |
| P5B, Q4 | Earliest trusted client event, explicit workflow entry and sync upgrade | T3–T4, T8 |
| P5C, R5 | Silence, actionable drift, interruption recovery and idempotence | T2–T5 |
| §4 startup boundary and local choice | Scope consent and saved target, handle disabled clients, linked checkouts and unresolved inheritance | T4–T6 |
| O10, §5, R7 | Both releases, setup instructions and compatibility | T7 |
| G5 | Healthy and drift timing on a named reference machine and separate live evidence for each native path | T5, T7–T8 |

## 4. Standing rules

Separate policy from observation by reporting activation unqualified until a trusted fresh event is evidenced. Preserve existing authority across choices, hook ownership, capture and trials. Keep private evidence local through scoped consent and synthetic events. Reuse the existing verifier for route, feature and protected input checks. Ship both plugins together through shared source and installed mutation tests.

A script change comes with a test for every added path. The plugins are rebuilt, and released under a new version by local bump without publication. A wording change says what prompted it through missed upgrade signals and disabled hooks. Shared skills stay general across workflows and linked projects. Both agents read the same file with client-specific invocation verified. Captures on the site are real output or omitted. The page that describes it is updated too in README, adoption, hooks, capture and upgrade troubleshooting.

## 5. Goal

Let an owner see and approve one bounded setup proposal. Let each developer control automatic inspection for a checkout and client. Never mistake silence for evidence of a measured turn, trusted activation or authority to spend.

## 6. Design

| Searches | Decision |
|---|---|
| workflow hook / session start | Extend routing.setup and routing.prompt. Keep existing routing and guard ownership intact. |
| setup preview / choice apply | Reuse commits.choices, route preview and managed write helpers. |
| sync upgrade / prompt routing | Integrate with sync.copies and the workflow entry instructions. |
| doctor feature / catalog index | Use commits.install and components.index for setup facts. |

Refresh searches before definitions. Deliver one explicit opt-in readiness setup through workflow-routing. Preview all actions and blocked decisions, bind approved application to exact inputs, reject stale proposals and recover interrupted changes without handler duplication. Integrate existing installers or provide concrete guided actions where setup needs its own authority. Do not invent consent. Keep earlier setups working. Never run project code as part of the automatic inspection.

Prefer SessionStart for an explicitly opted-in path. Keep prompt routing intact. Use explicit entry even without a client event. A prompt fallback needs its own ruling before claiming equivalent coverage. Test event payloads directly on isolated projects. Preserve the prior behavior before opt-in. Resolve selected provider, delivery, version, scoped decisions and protected integration reference. HEAD fallback can describe local facts only. Track consent privately, tied to checkout, client and delivery. Expired, missing, changed and revoked authorization must avoid unauthorized reads. Respect a current local refusal silently. Explicit entry still explains monitoring off and enforces mandatory gates.

Separate installation, local permission, resolved readiness and verified firing. Use trusted scoped evidence of inherited handlers for linked checkouts. Bind it to effective definitions, checkout, current session and client. Refuse ambiguous producer additions. Emit at most one actionable drift line with no paths or private data. Never log prompts, secrets or identifiers. Keep a healthy startup quiet even when future work is unarmed and an optional trial is inactive.

## 7. Decisions

Q4 retains the 300 ms threshold. Use the local Apple M5 Max, macOS 26.6.2 arm64 with Python 3.11 as the reference. Keep every client disabled here. G5 remains pending absent separately authorized live evidence or an explicit owner amendment. Do not infer activation from synthetic events. Do not modify this checkout's client settings, the main checkout, or either audit target.

## 8. Tests and verification selection

| Test | Expected contract |
|---|---|
| T1 | Both plugins, both clients and both workflows plus sync and mixed delivery. Preview is read-only and lists the full setup scope. An unvalidated starter catalog cannot claim coverage. |
| T2 | Approved apply, repeat and interrupted restart converge. Stale preview and custom ownership conflicts refuse without losing unrelated hooks or routing. |
| T3 | Replay the startup event through the delivered executable. Exercise workflow entry without a hook and sync upgrade. Detect version and provider drift. |
| T4 | Missing, expired, revoked or mis-scoped permission yields one action without private reads. Current refusal and disabled clients stay silent. Explicit entry identifies local-only, declined and unresolved states. |
| T5 | Measure cold separately, then five warmups and 100 fresh subprocesses per healthy and drift case. Include linked unresolved and resolved inheritance and local refusal separately. Save elapsed samples, nearest-rank p95, status and line count without client startup. Require p95 at most 300 ms per case, zero healthy output and one drift line. |
| T6 | Wrong checkout, client, definitions or session cannot resolve inheritance. Unknown producers block duplicates. Inactive trials and unarmed future work do not trigger false alerts or waive live admission. |
| T7 | Verify release inventory, guarded setup, installed paired refusals, existing hooks, pins, both callers and empty transitional maps. |
| T8 | Retain live activation evidence per supported native client path only with separate authority and observed trust. Otherwise label pending. |

V1–V2 cover functional replay T1–T4 and T6, V3–V6 cover T7. V7–V11 check component coverage, staged bytes, commit history and attribution. Extend affected callers, repeat strict comparison against phase start and retain both reach scopes. Run T5 separately on the reference machine. Hosted matrix stays at close on main.

```bash
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_consumer_startup.py -q
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_workflow_routing_setup.py tests/test_workflow_routing_hooks.py tests/test_feature_choices.py -q
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py tests/test_plugins.py tests/test_release_plugins.py tests/test_ci_local.py -k 'startup or routing or setup or govern or capture or completion or choice or feature_inventory or audit or scripts_are_copied or paired_catalog or parity_behavior or parity_wiring or parity_job or parity_release_refusal' -q
uv run --no-project --python 3.11 python devtools/build_plugins.py --check
uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base "$(git merge-base origin/main HEAD)"
bash devtools/ci_local.sh parity
uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base origin/main --strict
uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged
uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range origin/main..HEAD
uv run --no-project --python 3.11 python plugins/dvtm/skills/coders/scripts/coders_tool.py check --base origin/main
```

## 9. Out of scope

No activation on real clients or consumer changes, trial launches, persistent settings changes, publishing or global inspection. Do not modify prior milestone records.

## 10. Size

Estimate 650–1200 implementation lines, 500–1100 tests and 100–250 guidance and parity lines excluding generated files. Report deviations.

## 11. Approval instrument

Delegation binds isolated T1–T7 before implementation. Leave T8 pending a specific ruling. Start with failing controls. Continue the single supervised session with fresh entry and measured completion. Review through Gemini 4 Neon high within the existing ceilings.
