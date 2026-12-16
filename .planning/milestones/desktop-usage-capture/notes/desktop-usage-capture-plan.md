# Desktop usage capture for dev-tools

**Goal.** A roadmap owner starting in Codex Desktop can tell whether the main turn will be measured, choose a supported path before editing and collect the observed numbers later.

**Review status.** Gemini via agy requested changes on SHA-256 `4a84c6c201f6395e3fbbd12ab693a9ce601e1fc36ccdc8e7604d73f5672f1cb4`. This revision addresses [F1–F4](reviews/plan-r1/FINDINGS.md). Only the numbered plan gate establishes approval. No phase has started.

**Done when** both installed plugins demonstrate the three outcomes below in isolated projects, the owner can reproduce a private subtotal after restart, and the close review and question sweep account for all gaps.

dvt-mvp {"version":1,"outcome":"Explain a missing Desktop turn binding independently of Git readiness","core":["phase-1"],"requirement":"ENTRY","command":"uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_tools.py::test_desktop_usage_status -q","expected":"An active managed Git hook coexists with optional capture and a missing binding. The command reads no journal and prints no IDs.","checkpoint":"First focused run within 45 minutes of approved implementation entry"}
dvt-plan-review {"driver":"codex"}
dvt-close {"phases":["phase-1","phase-2","phase-3"],"questions":["Which Desktop and supervised paths have direct evidence?","Which counts can a new process recover and which gaps remain?"],"requirements":{"exit":"bash devtools/ci_local.sh parity","build":"uv run --no-project --python 3.11 python devtools/build_plugins.py --check"},"slow":{"command":"devtools/ci_local.sh","trigger":"milestone close on beast-3","reason":"one full matrix at close"}}

## 0. Binding design rules

Keep live entry independent of recorded events. Never substitute the thread ID, a clock, the latest open run or a persistent shell export. Separate Git enforcement, capture policy, live evidence and accounting coverage. Keep passive checks read-only and free of private lookups. Preserve the seven standing design rules in `.devtools/project.md` and the paired installation rule in `CONTRIBUTING.md` §Every feature ships in both plugins. Each spec discharges them by name.

## 1. Scope, sources and authority

The owner requested this evidence-lane milestone with `auto=true` for [#172](https://github.com/vasiloglou/dev-tools/issues/172) on 2026-12-15. Planning, local planning commits and one independent plan review are authorized. Use Claude Code first, Gemini via agy if Claude is unavailable. Delegated rulings apply only to this milestone. Execution, private collection and publication have separate authority.

Baseline at `31a88c74`, dvtp 0.2.45 and Codex CLI 0.177.4. The Desktop shell presence check returned absent. The issue reports two helper events and an unknown main turn. Neither observation establishes whether native hooks ran. The 27 focused synthetic checks from the investigation exited 0 on beast-3. They exercise existing mechanisms only. No original trace was inspected.

| ID | Source and evidence | Obligation | Phase and gate |
|---|---|---|---|
| O1 | #172 Observed and Reproduction. `phase.state` in phase_tool.py, cmd_status. `commits.check` in install.py, readiness_report and capture_setup | Show policy and binding separately from Git and passive unknown setup | phase-1 ENTRY |
| O2 | #172 Requested outcome. `coders.capture` in usage_capture.py, check_phase. consumer-readiness/005-phase-4.md on missed events | Distinguish an unverified candidate from matched entry and observed completion. Preserve stale-run refusal | phase-1 ENTRY and phase-2 ROUTE |
| O3 | ask-phase-capture-hooks/003-close.md §Open questions. unattended-phase-progress/006-close.md and notes/close-question-sweep.md item 12. `coders.controller` in usage_controller.py, drive and advance | Offer a qualified route with explicit consent. Preserve refusal on configuration drift | phase-2 ROUTE |
| O4 | Owner's collection question and #172 helper events. development-token-accounting plan §Risks. `coders.usage` in usage_accounting.py, import and rollup | Reproduce private observed counts after restart and disclose incomplete coverage | phase-3 COUNTS |
| O5 | #172 privacy and test requirements. CONTRIBUTING.md §Installed behavior and `plugins.parity` | Synthetic positive and negative cases, updated guidance and no private output | each phase and close |

## 2. Contract proposal and product behavior

Run `phase_tool.py status --phase 01 --format json` in a disposable ordinary roadmap with a managed Git hook, no selection and no turn variable. Expect active Git readiness alongside the first row below. Show the same four fields in full Markdown and JSON (`data.usage`). Keep brief output unchanged. Passive status retains its exit codes, including 0 for a successful diagnosis even when implementation must wait.

| Evidence at passive status | policy | binding | verification | action |
|---|---|---|---|---|
| No requirement, absent variable | optional | missing | unverified | continue_unmeasured |
| No requirement, nonempty variable | optional | present | unverified | continue_unmeasured |
| Selected or governed requirement, absent variable | required | missing | unverified | arrange_capture |
| Selected or governed requirement, nonempty variable | required | present | unverified | check_entry |
| Unresolved, invalid, conflicting or removed choice | pending | missing or present by presence only | unverified | resolve_policy |

Use committed project evidence. Governed enablement or selected capture requires measurement. A valid false selection without another requirement stays optional. Check history before treating absence as optional. Reuse scope and owner decision digest checks applicable at entry. Keep phase_verification.py roadmap_selection's verified-state prerequisite at completion.

In either optional row offer setup before edits. A request to measure requires scoped approval and fresh entry even if a variable exists. Never silently downgrade a failed attempt. Pending policy blocks implementation until resolved. In the authorized workflow show binding, verification and action as follows. Preserve the private check's existing results behind the public summary.

| Live evidence | binding | verification | action | Check exit |
|---|---|---|---|---|
| Missing or stale on an open run | missing or mismatch | unverified | arrange_capture | 1 |
| Matching fresh entry | bound | pending | implement | 0 |
| Matching measured implementation stop | bound | verified | report | 0 |
| Interrupted or child-only completion | bound | unverified | reverify | 1 |

Only report bound after actual entry. For other entry failures retain the specific private diagnosis and show unverified with setup pending. A verified driver establishes no whole-phase coverage.

## 3. Dependencies and artifact homes

Use shared sources under `skills/phase/process-phase/`, `skills/coders/` and the existing commit checks. Keep installed scripts independent of a dev-tools checkout. Phase 1 supplies the public decision for phase 2. Phase 3 consumes the role and evidence distinctions proved by phase 2. No new journal, background service or project scaffold is needed. Keep private state outside all worktrees. Each declaration names the producer and **first** consumer once. Phase 2 consumes O1 and O2 again, proves completion under O3 and applies O5 to ROUTE. Phase 3 uses O3's isolated driver evidence and applies O5 to COUNTS. Close rechecks O5 across all phases. Keep specs, evidence references and reviews under this milestone, and numbered records at its root.

## 4. Phases, deliverables and residuals

### Phase 1 — Explain readiness at entry

dvt-obligation {"id":"O1","producer":"phase-1","consumer":"phase-1"}
dvt-obligation {"id":"O2","producer":"phase-1","consumer":"phase-1"}
dvt-obligation {"id":"O5","producer":"phase-1","consumer":"phase-1"}

Own the missed-stop plus missed-submit regression under ENTRY. Start with the §2 example in a disposable phase 01 project. Demonstrate the public output before expanding cases. Keep the status command diagnostic. At skill entry and resume, route required capture to the existing live check before edits. A missing or stale binding leaves required work pending. Preserve existing Git exceptions and completion gates. Test a valid selection, a removed selection, an invalid decision, governed capture, a matching live turn and a stale one. Assert no private file opens or identifiers in passive output. Reapply O5 in each addition.

### Phase 2 — Start a measured driver from a Desktop request

dvt-obligation {"id":"O3","producer":"phase-2","consumer":"phase-2"}

Depends on phase-1 ENTRY. Provide an actionable hand-off in the installed roadmap and coders guides. Native submit and stop receive event JSON. Ordinary Desktop skill invocation has no shipped exporter of `DVT_CURRENT_TURN`. A trusted external launcher can supply the fresh value to the check process. The bundled controller takes the App Server turn/start response directly as `current_turn` and checks the terminal event. The Desktop conversation stays separate.

Deliver skill guidance, runnable examples and installed tests using the existing adapter. For optional opt-in obtain the owner's scoped selection in `NN-DVT-VERIFICATION.json` and matching decision per roadmap references/verify.md §Installed selection. Obtain separate launch and data consent. From the target root use the installed coders script `usage_controller.py inspect --repo "$CHECKOUT" --client codex`. Exit 0 leaves qualification pending. Follow [the supervisor integration](../../../../skills/coders/SKILL.md#drive-one-measured-codex-turn) with CLI 0.177.4. The external host calls `drive` for qualification then `advance(route, selection, supervisor)` with roadmap scope, one selected phase and capture enabled. Offer no automatic Desktop launch. Keep governed entry pending wherever the host cannot also satisfy governed.py enter and attestation.

ROUTE owns mixed-producer refusal, interruption, child-only refusal and launch limits. Require disabled native observers on the controller route. Document required supervisor inputs, authorization, no-edit qualification, selected one-phase advance, measured entry before writes and completion after stop. Preserve the approved checkout, branch and provider, padded scope including 01.1, private state and trace roots, launch limits and revocation. Skip leaves required work pending. With no supervisor offer setup guidance and never claim a launch. Exercise the real installed adapter with a synthetic peer and supervisor. Prove a permitted edit and completion, then deny edits on unqualified, mismatched or revoked routes. Keep the owner’s live Desktop hook qualification and inventory drift investigation as existing residuals. Record any live evidence separately.

### Phase 3 — Collect counts and show what is missing

dvt-obligation {"id":"O4","producer":"phase-3","consumer":"phase-3"}

Depends on phase-2 ROUTE. Use the existing opted-in capture and import paths. Document the private journal default, controller-specific journal, bounded historical import from retained compatible sessions, snapshot digest and report replay. Explain that ephemeral helpers leave no session file. Retain their supported usage at launch through an authorized existing producer or declare the gap. Never promise recovery from an absent source.

COUNTS owns journal separation, duplicate suppression and report privacy. Never add helper rows to the controller ledger. Only the qualified supervisor writes its implementation.json. Exclude qualification.json. Use the retained private state location after restart. Separately arm the approved review worktree and supply `review_tool.py run ROUND --usage-journal FILE` for supported independent review sessions. The ordinary default is `~/.local/state/dev-tools-usage/journal.json`. Retain the selected path privately. Arbitrary ephemeral commands without an authorized collector stay gaps.

From the approved checkout use the installed accounting script with one authorized journal per private snapshot, an inclusive start and exclusive end in UTC. Retain the returned snapshot_sha256 as DIGEST. Supply the corresponding private file and digest in the new process. Never sum reports across journals. Report them separately as partial. Only include a trace root with explicit consent. Historical token_count snapshots alone supply no per-turn observations.

```sh
"$PYTHON" "$CODERS/usage_accounting.py" import --repo . --start "$START" --end "$END" --journal "$JOURNAL" --snapshot "$SNAPSHOT"
"$PYTHON" "$CODERS/usage_accounting.py" report --snapshot "$SNAPSHOT" --sha256 "$DIGEST" --rollups
```

From a second process replay two distinct captured review launches with one helper observation each of 10 and 20 input tokens with zero output. Show 30 observed input tokens, two helpers in this fixture, coverage `partial`, driver unverified and phase total unavailable. Preserve existing observed buckets and distinguish unknown from zero. Count unique supported identities once, avoid adding cached or reasoning subsets twice, and leave unbound history unassigned. Test duplicate observations, missing source, wrong scope, measured driver with a known gap and historical-only evidence. Never upgrade historical rows to verified entry. No claim of complete phase totals from an open-ended inventory.

## 5. Documentation, skills and compatibility

Each phase updates its behavior, tests and relevant pages together. Phase 1 owns roadmap entry guidance and status examples. Phase 2 owns the launcher comparison and setup in the coders and roadmap skills and `docs/coders.html`. Phase 3 owns collection and report examples there. Audit both installed skill paths, synced layouts and the milestone capture instructions. Preserve existing flags, defaults, schemas and exit codes through additive reporting. Use real command output from disposable fixtures for site captures.

## 6. Risks and required controls

Require private inputs only in authorized operations. Default diagnostics must not inspect client settings, sessions or journals, launch a model, arm capture or modify trust. Use canaries in synthetic tests for leaks in stdout, stderr and public artifacts. No raw event, prompt, journal path, turn or session identifier in reports. Retain restricted setup guidance and existing private check interfaces. Never mix native and controller producers in a session. Include missed submit after missed stop, child-only completion and interrupted runs in regression coverage.

## 7. Out of scope

Changing Codex Desktop, installing handlers automatically, building a new supervisor, backfilling the original run without consent, billing estimates and broad trace discovery. No reopening a closed milestone. No public posting, push, merge or tag.

## 8. Execution, approval and review protocol

Use released dvtm. One independent plan round with review_tool.py, high effort ceiling, then a delegated plan ruling on exact bytes. Classify before repair. Preserve reviewed and ruled digests. One core phase and two required additions keep entry usable before introducing any authorized launch or accounting input.

Execution requires a separate request. For each phase harvest, bind a spec and its owner gate, select the driver and focused gates, obtain separate capture consent, arm the exact checkout and verify fresh live entry before implementation. Require measured completion before accepting the numbered record. Use an already qualified released route to avoid depending on this change for its own proof. Without one leave implementation pending. Test first, verify, review the diff independently, perform refactoring review and record. Preserve decision history on amendment. No live launches budgeted by this plan. Check the first example at 45 minutes and record elapsed time or a blocker before widening scope. Reassess later budgets at each spec gate.

## 9. Verification and close

Run focused gates on beast-3 with a project environment. Proposed targets below belong to their phases. Capture actual commands, exit codes and evidence in the corresponding record.

| Gate | Command or test target | Acceptance |
|---|---|---|
| ENTRY | Exact dvt-mvp command above plus tests/test_usage_capture.py and tests/test_governed_completion.py | Assert the public decision matrix and stale-entry refusal |
| ROUTE | tests/test_usage_controller.py and tests/test_usage_progress.py | Ordered synthetic qualification, entry, edit and stop. Zero edits on refusal and zero launches when optional and skipped |
| COUNTS | tests/test_usage_reporting.py and tests/test_usage_accounting.py with tests/test_usage_capture.py | A fresh process reproduces the subtotal and cannot certify a missing driver |
| Each product change | .devtools/project.md §Gates | Search before adding code, refresh the index, bump and rebuild changed skills, check strict index and merge-base parity, stage checks and paired success and refusal in both installations |

For ENTRY run the declared example and both additional files. For ROUTE and COUNTS run all listed files. Use `uv run --no-project --python 3.11 --with pytest python -m pytest FILES -q` replacing FILES with the paths under tests/. Apply all §2 and phase-specific assertions including 01.1 scope, cap exhaustion and revocation in ROUTE, and tampered digest refusal, wrong scope and missing evidence in COUNTS. In every phase run `bash devtools/ci_local.sh parity` with corresponding independent cases for dvtp alone and dvtm alone in disposable projects. Require the expected result and a refusal or absence for each, plus no §6 canaries in either output stream or public artifacts. A missing installation case fails its gate.

Use Python 3.11 and the pinned GND for applicable gates. Review inventory, independent parity cases and all callers together. At close run the declared exit checks, review the integrated result independently, sweep every question and residual and record the delegated ruling. Keep the full local matrix on beast-3 at close and track the required GitHub checks when triggered.

## 10. Owner decisions and open questions

The proposed boundary is a supported hand-off to the existing controller, with a clear pending state where that route is unavailable. Keep ordinary roadmap capture optional. Do not infer permission to collect from `auto=true`. At close answer both questions in the declaration with evidence or identify a residual, owner and destination. Leave native Desktop firing unverified unless separately demonstrated.
