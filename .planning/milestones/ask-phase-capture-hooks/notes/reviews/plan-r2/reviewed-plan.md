# Ask for phase capture hook setup

Plan draft, awaiting independent plan review. The owner selected the evidence lane and delegated this milestone's plan and spec gates with `auto=true` on 2026-12-08. Completion requires the released `dvtm` phase workflow to ask for a concrete capture event source when none is verified, and to keep phase completion blocked until a real measured turn is observed.

## 0. Binding design rules

The phase spec must discharge the seven rules in `.devtools/project.md` by name. Keep trace access and the usage journal private. A missing hook is a setup question, not evidence that capture is working.

## 1. Scope, sources and authority

The owner asked whether installing dvtm creates hooks, then asked to modify the skills to ask for hook setup. The released 0.1.76 `process-phase` skill says to configure a submit/stop event source but gives no explicit owner question or setup proposal. `coders` documents stream wiring and says native terminal hooks still need verification. PR #106 merged the capture gate; its review ledgers and `003-phase-1-review-repair.md` leave live native hook verification open. A separate close record is being prepared on another branch and is not a main-branch prerequisite for planning this milestone. This milestone owns the reusable skill behavior; it does not change this repository's project-specific rules.

## 2. Contract proposal and product behavior

At the first numbered phase that needs capture, inspect the current client's event source. If a verified source already exists for this checkout and harness, reuse it without asking again. Otherwise prepare a concrete setup proposal: native submit/stop hook definitions or supported stream controller, paths and commands, private journal and trace root, what the source reads and writes, the client's required trust action, and the verification turn. Ask the owner to authorize that setup before changing client configuration or starting a controller. If the owner declines or trust is unavailable, report the missing source, continue independent work, and refuse measured phase completion. After setup, run a real turn and check observed usage. Do not equate a written hook file with a firing hook.

The agent should make the question easy to answer, including a local-only/no-setup choice. Do not claim that plugin installation itself writes hook configuration. The question is about the currently selected client and repo, not a blanket grant across projects.

## 3. Dependencies and artifact homes

Reuse `skills/coders/scripts/usage_capture.py` arm, hook and check, the existing default private journal, and the coders skill's stream guidance. Edit shared source under `skills/milestone/process-phase/`, `skills/milestone/process-milestone/` only if coordination needs it, and `skills/coders/` for setup guidance. Generated plugin copies come from `devtools/release_plugins.py bump`. Update `docs/coders.html` and `docs/token-accounting.html` if their setup story changes. No new hook installer or config schema is required for the request to ask.

## 4. Phases, deliverables and residuals

Phase 1 owns the setup question, recovery path, public instructions, plugin bump and focused verification. Criteria:

1. An unverified event source triggers a concrete owner question before the agent writes native hook settings or launches a stream controller.
2. An already verified source is reused without repeated setup questions; phase arming and completed-turn checks remain required.
3. A decline, unsupported client, missing trust action or absent observed turn leaves phase completion refused with the exact next action.
4. The same source guidance works for Codex and Claude without claiming native hook support that has not been tested.
5. The published plugin and site describe the same behavior.

Inherited limits remain visible: native Claude Code and interactive Codex hook firing under 0.1.76 and an end-to-end phase under released text have not been observed. This phase can verify the question and a local synthetic or real turn, but does not certify every client.

## 5. Documentation, skill and compatibility surfaces

The source skills define the workflow; generated `dvtm`/`dvtp` copies match them. Existing journals, explicit journal paths and stream integrations remain valid. Public pages distinguish asking for setup, configuring it, client trust and an observed turn. Do not present a screenshot or output as real unless captured from a run.

## 6. Risks and controls

A vague question leaves users unable to act. Require an exact proposal. A hook file may not be trusted or may never fire. Require a real observed turn before claiming capture. Hook commands may read local traces. Name the authorized trace root and keep raw data out of Git and reviews. A requested setup does not authorize writing user-level client configuration without approval.

## 7. Out of scope

Automatic hook installation at plugin install time, a universal native hook schema, broader token adapter support, automatic phase gate execution, and historical backfill are separate work.

## 8. Execution, approval and review protocol

One numbered phase under the released `dvtm` workflow. The owner chose evidence lane and `auto=true` for plan and spec gates. Independent plan, diff and close reviews use the project's selected reviewer only after their payload and destination are authorized. Review and test evidence is bound to exact bytes. Commits remain on a topic branch; push, PR, merge and release tag retain separate owner authorization.

## 9. Verification

Inspect the resulting skill text for all four branches: verified source, no source, declined setup and configured but unobserved source. Use focused tests only if a script changes; run the plugin build check, strict component index check and staged commit check. Validate source and generated skills match after bump. Exercise the owner question in a realistic phase setup before claiming behavior. The full suite runs at milestone close when its numbered record reaches main.

## 10. Owner decisions and open questions

The owner selected the evidence lane and delegated plan and spec gates on 2026-12-08. External reviewer payload authorization remains separate and pending. The owner has not selected a particular native hook format for every client; the phase should ask with the concrete format supported by the active client.
