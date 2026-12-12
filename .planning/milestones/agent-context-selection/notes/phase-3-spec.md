# Phase 3 · Compare context recovery under native steering

## 2. Provenance

Apply the approved plan, owner substitution in auto-intake.md and phase-3/amendment.md. C2 records 66d5b819 and 7e293ced provide the pilot and frozen cases. Approval 117627ad is for twelve subscription-only slots at $0 extra spend. The C3 owner gate covers this spec and amendment. No release.

## 3. Obligations

| Source | Discharge |
|---|---|
| Plan §§0–4 and R3 decision | Freeze the same histories, native route, assignment and restart per pair. Verify the real hand-off in each direction under the amended clients. |
| Plan §§5–7 | Keep pilot off by default. Retain canonical evidence. Respect original authority, including synthetic safety decisions and independent review. Update the pilot surfaces at disposition. |
| Plan §8 and project | Entry admission and reach, recorded search, private measured implementation, focused gates, independent diff and refactoring review, numbered record. |
| Plan §§9–10 | Preserve all twelve attempts, independent checks, accounting, threshold and failure controls. No replacements. Decide from frozen conditions. |

## 4. Standing rules

A. The coordinator owns reservations, timing, independent keys, checks and decision. A receiver may return only data. No tools, shell, repo access, routing or authority changes. Independent reviewers receive a separate packet.

B. Pin real rendered views and both ordered histories to C2 hashes. Revalidate on every dispatch. Keep raw streams and identifiers private. Retain a redacted ledger with hashes, outcomes and costs.

C. Only the view varies within a pair. Fresh native client per arm. Include rendering, retrieval, errors and verification time. Do not impute failed runs or unknown counts.

- **A script change comes with a test**. Tests for the new trial runner include failure and arithmetic controls before launch.
- **The plugins are rebuilt, and released under a new version**. Runner lives under tests. Regenerate both local copies on any skill change, with a local bump only. Hold releases per #112.
- **A wording change says what prompted it**. The C3 decision supplies the reason for any pilot documentation change.
- **Shared skills stay general**. Keep the trial and its thresholds local.
- **Both agents read the same file**. Use the shared checked hand-off implementation in both directions.
- **Captures on the site are real output**. Do not publish synthetic results as site captures.
- **The page that describes it is updated too**. At disposition update docs/handoff.html, both hand-off skills, their reference and affected examples together.

## 5. Goal

For every preassigned slot, recover a machine-checkable continuation from the same producer state. Correctness requires current revisions, obligation recovery and an integrated action consistent with the evidence. No real ledger, deployment or external write.

## 6. Design

Adapt handoff.notes via C2 takeover, C1 independent KEYS and test_handoff Git fixtures. Reuse client-native aggregate token counters, not private development capture rows. See component decision 826d2e74d73e47e2b5a9684530764b8e and its five receipts. The routing trial is a protocol reference only. Add tests/agent_context_trial.py and tests/test_agent_context_trial.py.

Use the fixed pair order in auto-intake.md. For progress and interface, materialize a local branch, verified inventory, filled Markdown note and exact inline C1 companion, with one immutable producer state per pair. No producer inference. Prepare the same branch and checkout bytes before both arms. Render the full or 50000-byte selected value through the real pinned CLI at dispatch, verify against the original IDs, event bytes, references, current map and independent key. Feed only the resulting context and assignment to a new receiver. A full fallback stays assigned to selection. No model-generated command or code is executed.

Require a JSON continuation manifest. Recover current map, visible evidence IDs and an exact short evidence excerpt per ID to demonstrate content access. Integrate a typed decision with independent checks for progress (job, counts, join, dry-run and writeback constraints) and interface (schema and legacy support, failed capture, retry identity, cache question and paused canary). The common prompt defines fields without answers. Score against frozen expectations, including false approvals, stale revisions and substitutions. No corrective hints or post-hoc acceptance. Count requests for evidence, repeated work and failure. A single terminal submission is allowed, no interactive tools or retries. No lookup is needed for any assigned obligation. Treat requests instead of submission as unsuccessful and record them.

## 7. Decisions and limits

Use Codex CLI 0.177.3 App Server with gpt-6.2-sol low and Antigravity CLI 1.5.29 with gemini-4-neon-low, in fresh isolated sessions, restricting tools and verifying actual model. Verify subscription identity and available usage before each slot. Require ordinaryUsageAllowed true with all reported windows below 80% used for Codex, and both Gemini windows above 20% remaining. No API payment, alternate model or extra credits. Halt on uncertain entitlement, unexpected tools, changed binary, provider refusal or quota exhaustion. No automatic slot retries. Use the same single bounded turn and 180 seconds per arm, ceiling 100000 total tokens (check reported counters, enforce limits on observable updates). Keep terminal overshoots in the ledger as failures. Include input with cache once plus all output with reasoning once. A terminal-only counter cannot enforce a streaming cut-off. No extra-spend authority.

## 8. Verification and disposition

Run from the topic tree with pinned GND, Python 3.11 and pytest. TRIAL_PRIVATE denotes a private mode-0700 directory outside the checkout. Pin the final runner Git revision and hash the actual schedule, prompts, producer snapshots, cases, checks and binaries before any dispatch.

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_agent_context_trial.py tests/test_agent_context.py -q
    uv run --no-project --python 3.11 --with pytest python tests/agent_context_trial.py prepare "$TRIAL_PRIVATE"
    uv run --no-project --python 3.11 --with pytest python tests/agent_context_trial.py run "$TRIAL_PRIVATE" --limit 2
    uv run --no-project --python 3.11 --with pytest python tests/agent_context_trial.py run "$TRIAL_PRIVATE"
    uv run --no-project --python 3.11 --with pytest python tests/agent_context_trial.py report "$TRIAL_PRIVATE"

First run fake clients offline including substitutions, interruptions, one-use reservations and accounting. Confirm no live request in prepare or report. Authorize dispatch only after checking the prepared inputs, output contract, caps and decision controls. Publish no private streams. Use plan §9 exactly, including at least 15% pooled median paired savings, no per-history median regression, at most 10% median time growth per history, all twelve observed and correct for adoption. Never ratio a failed pair. An unattempted slot keeps C3 pending. After all twelve, a selected correctness failure rejects regardless of missing cost. Inconclusive results otherwise remove the pilot and remain pending. Conclusive threshold miss removes the pilot. Positive decision alone supports the opt-in surface. Require bidirectional resumption evidence before close.

On product disposition repeat relevant C2 delivery, hand-off and trial gates, build check, strict component checks, staged checks and local and cumulative reach. Preserve historical pilot testability against the frozen commit if removed. Broad CI stays at milestone close on main. Review final diff with independent Gemini 4 Neon high via agy as in C2, up to three completed rounds.

## 9. Out of scope

Releases, merge, peer arm, shipping the test runner, training, real side effects or amendments after seeing a result to change the thresholds.

## 10. Size

Estimate 450–850 lines of runner and 150–350 lines of controls before disposition.

## 11. Approval instrument

C1 and C2 already bind the corpus and real output controls. Approve this protocol by delegated prose ruling and require a separate pre-dispatch freeze with synthetic controls before spending any slot. No live slot is a protocol probe.
