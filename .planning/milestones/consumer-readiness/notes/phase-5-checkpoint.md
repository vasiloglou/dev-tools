# Phase 5 · Isolated verification at d11ed8d2

**2026-12-14 · G5 pending live activation.** The owner disabled client hooks. No Codex or Claude Code client was launched to qualify startup. T8 requires separate authority and evidence of firing in each trusted client or an explicit amendment. Do not start Phase 6 on this checkpoint alone. No new policy or settings were applied to dev-tools.

## Scope and observations

The [spec](phase-5-spec.md) and [ruling](phase-5-ruling.md) govern T1–T7. The initial controls at e4ff2e26 gave five failures and one successful legacy control. Candidate 0.2.24 at c5e964a7 added opt-in readiness setup, an owner preview, separate developer permission, a SessionStart handler, explicit entry and sync upgrade guidance. Two initial parity mutations lost the route label. Restoring the precise label resolved both before that commit.

The [Gemini review](reviews/phase-5-r1/review.md) requested changes. The [ledger](reviews/phase-5-r1/FINDINGS.md) explains six blocking and one hardening repair and three rejected rows. One reviewer is one reviewer. The named-file brief covered the spec and authored changes, excluding generated copies, component metadata, reach evidence and unchanged dependencies. Review controls at 677ca27b gave 17 failures and 28 successes. Eleven review calls used overall. Five remain subject to the two-call ceiling per gate. The repaired bytes have no independent opinion.

The repaired candidate at d11ed8d2 preserves prior handler ownership, accounts for duplicate and unknown inherited producers, binds the reviewed facts to approval, recognizes synced entry without a saved route and preserves permission diagnostics. It uses 11 Git launches and three hook compilations in the profiled linked fixture, down from 20 and nine. Settings and policy are reread on each event. Tests use matching audit readers for new evidence. The older mismatched fixture caused 65 failures across 124 cases. Current refusal and historical 0.2.19 replay of the 0.2.17 inspector are both tested. No change to the frozen Phase 2 observations.

The final diff adds 656 shared Python and sync lines. Test and fixture additions total 1,406 lines, above the 1,100 estimate due to the review, performance and historical reader controls. Both rebuilt plugins are local 0.2.26 candidates.

## Synthetic timings

On the local Apple M5 Max, macOS 26.6.2 arm64, Python 3.11.15, run the following with a fresh output path.

    uv run --no-project --python 3.11 --with pytest python tests/test_consumer_startup.py --output "$file"

The harness uses installed handler commands in disposable fixtures. Each scenario records a separate cold process, five warmups and 100 fresh measured processes. Client startup is excluded. For each row the 95th sample after sorting must be at most 300 ms. In [the final run](../evidence/phase-5/timing.json) all 1,060 processes exited 0 and had the required line counts. The table gives milliseconds. The two fixture paths are dvtp roadmap with Codex and dvtm milestone with Claude Code.

| Scenario | Codex cold | Codex p95 | Claude cold | Claude p95 | Lines |
|---|---:|---:|---:|---:|---:|
| Healthy | 144.37 | 148.44 | 160.27 | 158.27 | 0 |
| Drift | 149.32 | 159.15 | 154.95 | 157.65 | 1 |
| Local refusal | 38.82 | 40.40 | 38.66 | 38.74 | 0 |
| Inheritance unresolved | 80.64 | 82.33 | 80.98 | 82.48 | 1 |
| Inheritance resolved | 148.15 | 151.94 | 156.99 | 162.91 | 0 |

[0.2.24](../evidence/phase-5/timing-0.2.24.json) exited 0 with maximum p95 258.21 ms. The [intermediate 0.2.25 build](../evidence/phase-5/timing-0.2.25.json) at preview tree 89f7ffcc2244aab2698bddeea2269e0a07e55d81 exited 1 at 303.82 ms for linked Claude with resolved inheritance. The final 0.2.26 run exited 0 with the same timing harness and threshold. None verifies a client event.

## Verification

V1–V11 from the approved spec exited 0 in the isolated beast-3 checkout. V1 covered 90 startup cases, V2 covered 550 routing and choice cases and V3 covered 92 packaging cases. Parity reported 8 solo, 12 dual, 180 paths, 45 executable pairs and zero skips. The staged and final trees matched their local counterparts. V10 skipped unconfigured project rules and the absent phase branch checker. Attribution checked 22 commits after origin/main and refused zero. Additional selections exited 0 on 220 caller cases and 126 audit cases.

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_workflow_routing_guard.py tests/test_sync.py tests/test_commit_install.py tests/test_tools.py -k 'sync_noop or unit_report or doctor or prompt_hook or workflow_routing or feature_corpus or adopt' -q
    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_consumer_audit.py tests/test_consumer_audit_bounds.py -q

Local strict comparison against 2e8174a5 exited 0 with no fixes, warnings or rereads. The [reach result](../evidence/phase-5/reach.json) bound to d11ed8d2's tree had 169 cumulative obligations and 23 local, zero missing. The supervised driver resumed with hooks disabled. Entry and matching measured completion exited 0 on turns 32–41 with 21, 111, 24, 18, 8, 64, 60, 66, 31 and 30 observations respectively and no trace issues. No public identifiers or private journals are required to read this checkpoint.
