# Ask for phase capture hook setup

Draft amended on 2026-12-08 after [plan round two](reviews/plan-r2/review.md). The owner selected the evidence lane and delegated this milestone's plan, spec and close rulings with `auto=true`. The close evaluates the generated dvtm candidate. Publication remains a separate owner action after merge.

## 0. Binding design rules

Discharge the seven rules in `.devtools/project.md` by name. Keep trace access and the usage journal private. Treat configuration, a submit witness and an observed completed run as distinct evidence.

## 1. Scope, sources and authority

The owner asked whether installing dvtm creates hooks and requested that the skills ask for hook setup. dvtm 0.1.76 says to configure the event source without specifying an owner question. The PR #106 review rounds leave live native hook verification open. This milestone changes the shared workflow and its public instructions.

## 2. Contract proposal and product behavior

1. At numbered phase entry, inspect the active client, worktree and any authorized event source. If an existing source could work, keep its journal, arm the same worktree, and check from a fresh driver prompt. An entry check that exits 0 for that binding and driver witnesses submit and lets the phase proceed without a setup question. A previous phase's run or the presence of a configuration file supplies no current evidence. Native drivers pause at the prompt boundary; an authorized existing controller can supply the turn.
2. If no usable source is configured, or the check still shows missing submit evidence after the fresh prompt and worktree/journal cross-check, ask about a concrete setup before editing client configuration or launching a controller. The proposal gives the client and version, exact project/local file, event definitions and quoted command, private journal and allowed trace root, access and retention, trust or reload action, and verification turn. Offer an existing supported stream controller only if it is actually available. If no supported path can be proposed, name the missing capability and report the gate blocked.
3. Request explicit consent for the selected setup and scope, including in auto mode. Bundle it in auto intake when the need and proposal are known, or ask once when evidence identifies the need. Honor prior consent for matching scope and definitions. A decline or unavailable trust keeps Phase 1 open while independent preparation continues. Keep hook settings out of the deliverable unless separately requested.
4. After authorized setup, verify that the hook event cwd and the checker resolve to the same linked worktree, then require a fresh entry check and a completed check with an observed implementation row. If setup exists and the stop did not produce usage, report the failing check and the relevant remedy (trust, worktree/journal, stop event, trace root or writer). Preserve the phase-completion refusal until a valid turn is observed.

## 3. Dependencies and artifact homes

Reuse `usage_capture.py arm`, `hook`, `check`, and `check --completed` in `coders.capture`. The decision lives in `skills/milestone/process-phase/SKILL.md`. Its milestone coordinator names the setup consent exception and delegates the detailed decision. `skills/coders/SKILL.md` gives a small command-hook shape for each supported native client, linked to the client documentation. Propose a resolved compatible executable and script path in the actual installation, check it at upgrade and ask again before changing an existing hook definition. Use one producer per driver and journal. Update `docs/coders.html`, `docs/token-accounting.html` and `docs/milestone.html`. Build generated copies via `devtools/release_plugins.py bump`.

## 4. Phase, criteria and residuals

Phase 1 owns the source decision, owner question, recovery behavior, public instructions, version bump and verification.

1. A missing or unusable event source produces an actionable owner question before native settings writes or a controller launch. The setup choice is separate from delegated milestone rulings.
2. A fresh successful entry check in the current binding reuses the source and avoids a setup prompt. The completed-turn check remains mandatory.
3. A decline, unsupported client, unavailable trust or absent observed turn leaves phase completion refused and states the next action.
4. The same decision works for Codex and Claude with client-specific paths and trust, within what the docs or a live run establish.
5. The source skills, generated plugin candidate and three affected public pages describe the same behavior.

Inherited limit: the PR #106 reviews did not observe native Claude Code and interactive Codex hook firing under 0.1.76 or an end-to-end measured phase under that text. Phase 1 must produce its own live measured implementation turn for its chosen driver. The other client's firing stays unverified unless exercised. A simulated case exercises the workflow decision and does not certify native client firing.

## 5. Documentation, skill and compatibility surfaces

Pin the capture section and auto-mode consent language in process-phase, the intake reference in process-milestone, and the native setup and verification guidance in coders. Build and check both generated distributions. Preserve current command signatures, existing journals, explicit paths and stream integrations. Distinguish site prose from captures.

## 6. Risks and controls

Test ambiguity between setup and delegated approval, stale paths or settings, mismatched hook and checker cwd, an open run without observed usage, and either client lacking a compatible event source. Retain redacted status and command evidence only. Keep prompts, raw traces, credentials and journals out of Git and review packets.

## 7. Out of scope

A hook installer, plugin-install hook creation, a new capture runtime or controller, universal client support, token parsing changes, automatic gate execution and historical backfill.

## 8. Execution and review protocol

One numbered phase under the released workflow with the owner-delegated plan, spec and close rulings. The owner authorized read-only Claude Code review of the plan, phase diff and close evidence at the configured model and effort on 2026-12-08. Review and test evidence binds to exact bytes. Round three is the first review of the repaired packet. If it identifies a blocker, reproduce it, repair it and repeat only if required under the review convergence rules. Commits stay on the topic branch. Push, PR, merge and release tag require their own authority.

## 9. Verification

Use a scenario ledger over the changed skill text with concrete Codex and Claude cases: missing source in auto mode, a configured source with live submit evidence, declined setup, unavailable trust or support, and a missing observed stop. Run the existing focused capture tests as controls for phase binding and entry/completed exits. Use the authorized phase reviewer to replay the missing-source scenario against the generated candidate in read-only mode and retain the proposed question. For this milestone's own phase, use the owner's selected event source in the milestone worktree, arm before a fresh implementation turn, require an entry check before edits and a completed observed check afterward. Retain the diagnostics if native reload, trust or the linked worktree boundary fails. Run the plugin build check, strict component index check, staged commit check and the applicable reachability gate. Check source, generated text and site correspondence. The full suite runs at milestone close per the project cadence.

## 10. Owner decisions and open questions

The owner selected evidence lane, delegated plan, spec and close rulings, and authorized the independent review payloads. Review consent and hook setup consent are separate. This run found an existing Codex configuration pointing to dvtm 0.1.67, whose adapter predates phase activation evidence. Its presence supplies no 0.1.76 capture witness for the milestone worktree. Worktree-local setup and verification remain conditional on explicit owner authorization and client trust. Record the selected capability, effective checkout and observed result in the phase evidence.
