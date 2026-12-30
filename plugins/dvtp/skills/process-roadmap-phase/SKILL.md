---
name: process-roadmap-phase
description: Runs one roadmap phase through the .planning/ contract, test first. Steps are Orient, Discuss, Specify, Plan, Implement with focused red/green tests, Verify with one regression at integration, and Close. Explicit auto=true delegates routine approvals for the named phase. Manual runs use the human gates. Reuse valid test results; no repeated replay or evidence-review loops. phase_tool.py owns every status transition. Use when the user explicitly invokes /process-phase to start, resume or advance a phase, or asks what comes next on the roadmap. Explicit invocation only. Not for ad-hoc fixes outside the roadmap or for amending MANIFESTO.md outside a phase close.
argument-hint: "[NN|next] [--step discuss|specify|plan|implement|verify|close] [--mode guided|fast] [auto=true|auto=false]"
disable-model-invocation: true
allowed-tools: Read Grep Glob Edit Write Bash(git status *) Bash(git diff *) Bash(git log *) Bash(git add *) Bash(git commit *) Bash(git switch *) Bash(git merge *) Bash(git stash *) Bash(git worktree *) Bash(${CLAUDE_PLUGIN_ROOT}/bin/dvt-python ${CLAUDE_PLUGIN_ROOT}/skills/process-phase/scripts/phase_tool.py *) Bash(${CLAUDE_PLUGIN_ROOT}/bin/dvt-python ${CLAUDE_PLUGIN_ROOT}/skills/process-phase/scripts/codex_gate.py *) Bash(${CLAUDE_PLUGIN_ROOT}/bin/dvt-python ${CLAUDE_PLUGIN_ROOT}/skills/process-phase/scripts/coder_pool.py *) Bash(${CLAUDE_PLUGIN_ROOT}/bin/dvt-python ${CLAUDE_PLUGIN_ROOT}/skills/components/scripts/components_index.py *) Bash(${CLAUDE_PLUGIN_ROOT}/bin/dvt-python ${CLAUDE_PLUGIN_ROOT}/skills/components/scripts/rules_check.py *) Bash(.venv/bin/pytest *) Bash(.venv/bin/python -m pytest *) Bash(codex exec *) Bash(codex --version) Bash(agy *) Bash(claude -p *) Bash(claude --version) Bash(git checkout -- *)
---

> **Installed from the `dvtp` plugin.** This copy is shared by every project, so the project's own files live in the project: its rules for these skills in `.devtools/project.md`, and each script's settings in `.devtools/<script>.settings.json` (the same keys a synced copy keeps beside the script; a missing file means the defaults). The scripts are under `${CLAUDE_PLUGIN_ROOT}/skills/` and are run from the project root. `${CLAUDE_PLUGIN_ROOT}` is the plugin's folder, two levels above this file (`<plugin>/skills/<skill>/SKILL.md`): Claude Code fills it in, Codex leaves it empty, so under Codex write that folder's path in its place. The planning folder is `.planning`.

Run this read-only check from the project root before any protocol activity,
including intake, admission, capture or writes. Replace HARNESS with `claude`
or `codex` for the current client. Keep the original arguments verbatim.

```sh
"${CLAUDE_PLUGIN_ROOT}/bin/dvt-python" "${CLAUDE_PLUGIN_ROOT}/skills/workflow-routing/scripts/setup.py" resolve --project . --harness HARNESS --requested phase
```

Continue only on exit 0 with output `phase`. Otherwise report the conflict
or error and stop without writing. Keep all invocation restrictions and owner gates.

Surface any readiness action on stderr from the workflow selector even when
SessionStart is disabled. For synced routing run the trusted external source's
`skills/workflow-routing/scripts/setup.py` with
`resolve --project . --harness HARNESS --requested phase`
with Python 3.11+ at entry. Use the current client and stop on a conflict.
Verify the selected provider before work. If monitoring is off or permission
is missing, ask the developer to confirm enablement without inspecting private
settings. Stop if unresolved. Silence grants no authority or exemption from fresh evidence.

When `.devtools/governed-completion.json` is committed, follow the commit-checks governed completion protocol. Require `governed.py enter` before implementation, on resume and after takeover. Supply `--harness HARNESS` to advance to plan_approved, wave-start and complete, plus `--hook-decision DEC-NNN` only for the approved scoped exception. For required capture the launcher supplies `DVT_CURRENT_TURN` and private `--usage-stdin` entry fields, adding the completed ID only after measured stop. Arm with milestone roadmap.NN and phase phase-NN using the first numeric segment. Retain the base_branch. Record completed_phases as a comma-separated scalar and use canonical phase paths such as 01.1 for phase 1.1. Reserve regression for a separate final command and report one result per distinct command. Commit NN-DVT-COMPLETION.json with the verified STATE.md transition. A synced procedural project uses `governed.py attest` before that commit.

For an authorized routine, reversible edit outside a phase, use the fast lane when project rules allow it. Make the edit and run focused checks without
starting a phase. Governed entry still applies. Keep requested and active phases under their existing gates.

Before a roadmap wave, the owner can explicitly request the optional [dependency preview](../dependency-exposure/SKILL.md). A plan may own the
directory behind a read even when the file names differ. On a separate request, compare the first assembled candidate with the preview before
repairs obscure the result. Neither check runs automatically. Keep the usual manual checks and gates. In an explicitly requested
[shadow experiment](../dependency-exposure/references/forecast.md), leave both the preview and forecasts with the independent operator.

For a project using native milestone progress, the optional `dvt-execution` contract belongs to the installed milestone phase guide. Its `milestone
wave-start` reads a committed spec and checkpoint. Keep the following roadmap commands, trial registrations and approvals with their own history.

For an explicit plugin upgrade, finish in-flight commands on their original release. At the next compatible boundary use the selected root for the launcher,
instructions and phase tool. Pass `--expect-plugin PROVIDER@VERSION` before the phase command, including on resume. Confirm a real status or work command
returns `ok: true` and the requested `plugin` before reporting activation. Keep embedded project verifiers pinned and report any compatibility hold.

## Optional installed completion checks

At entry and resume, read `phase_tool.py status --phase NN --format json`.
If `usage.action` is `continue_unmeasured`, offer capture setup before edits.
If measurement is requested, obtain the scoped owner decision and check fresh
entry. For `resolve_policy`, rerun status from the target checkout with the
installed or synced tool. For governed sync or source use, first set
`DVT_GOVERNANCE_RELEASE` to the canonical absolute path of the matching
trusted full release outside the checkout. Check the planning directory,
committed settings and state. Follow the recovery guidance below.
For `arrange_capture` or `check_entry`, wait for a matching live check before
edits. Follow the [entry and stop checks](references/verify.md#capture-at-entry-and-resume).

When public pipeline behavior changes, require the [driver handoff check](references/verify.md#driver-handoff)
in the approved context and verification selection. Include defaults, decision
waits, recovery, dependent work and external effects in the applicability check.
Block completion if applicable coverage is missing, even when reachability succeeds.

Both plugins include review and capture tools. Their presence grants no
permission. Ordinary roadmaps keep their existing verification policy.
To require additional checks, use the owner's scoped decision and commit
`NN-DVT-VERIFICATION.json` in the planning root. See the
[selection fields](references/verify.md#installed-selection). Keep the
usual report and final regression. Commit `NN-EVIDENCE/verification.json`
and the selected review. Run `complete --phase NN --harness HARNESS`
on a clean branch. Only for explicitly selected capture add
`--usage-stdin` with the private completed check. Commit the returned
attestation with the ordinary state changes. Later `evidence-check --phase NN`
checks that public record without accessing the driver journal.

From a Desktop chat, use the installed hand-off before measured edits. In a synced or source layout, open the selected provider's coders skill and find **From Codex Desktop**. Call `advance` once for the saved phase. It qualifies Codex on first use and reuses compatible evidence across sessions and branches. Each phase still requires its own grants and measured entry. Declining optional capture starts no controller. Required work waits for fresh driver entry, including governed entry where applicable. [From Codex Desktop](https://github.com/vasiloglou/dev-tools/blob/main/skills/coders/SKILL.md#from-codex-desktop)

For one explicitly requested unattended roadmap, the ongoing trusted supervisor calls the installed coders `advance(route, selection, supervisor)` with roadmap scope. Restore the saved verification choices and the full padded phase ID. Without capture run ordinary implementation. Complete the final regression and local close, then return to the supervisor.

# process-phase

## Component verification through completion

Run the original setup or init command before briefing or planning. Both check
the index in every ownership mode, including projects without a policy. Setup
uses workflow `phase` and target `phase-roadmap`. Init uses `phase` and the
normalized phase ID, for example `01.2`. On resume or upgrade, run the selected
components reader’s `workflow-check --workflow phase --target NN` before work.
Recheck after each source change. Activation, advance and completion also check
the current files. Keep the strict comparison against the original phase base.

On `INDEX_REQUIRED`, read `data.index` from the JSON envelope. Follow the
workflow entry contract in `${CLAUDE_PLUGIN_ROOT}/skills/components/references/build.md`.
Recheck both selectors and compare the entire request before automatically
running Build or Update on exit 3. Report Blocked or a mismatch and hold.
After verification retry the original command. On `CLEAN_REQUIRED`, report
`data.clean.paths` and its recovery. Wait for authorized recovery before retrying.
Keep policy changes and commits under their existing owner gates.

## Ontology admission

Commit `.devtools/ontology-policy.json` to opt a repository into ontology admission.
The phase tool checks admission when explicitly setting up, initializing, activating,
or starting work on a phase in an opted-in repository. Completing a verified
phase can select the next roadmap entry as `not_started` and leaves admission
to the next explicit action. A pending request from an older release alone does
not opt a repository in.

The committed policy selects required, advisory or disabled ownership checks.
An advisory warning on stderr identifies an ownership gap. Continue on exit 0
and apply the ordinary phase and owner gates in every mode. Only verified
ownership supplies a current snapshot for exact lookups.

For a pending setup or init, retain the request ID from the phase command.
Repair the committed inputs and retry that command with the same phase.
For other opted-in phase starts, inspect the direct request with
`ontology_admission.py --root . status --kind phase --target NN`.


## While checks run

Use `prepare` from plan approval as soon as the plan is committed. On resume
check `status --brief --phase NN --format json`. For an authorized automatic selection, start preparing the
first independent `prepare` candidate during implementation. Reuse its
worktree on resume. Otherwise create a linked worktree at that commit with
branch `codex/dvt-prepare-ID` (normalized successor ID). In that worktree
only, use `activate --phase ID --prepare-from FULL_SHA --dec DEC-NNN` with
the existing decision. Run the normal discussion, test lock and plan gates
there. Never substitute an unverified input for required evidence. Stop at
plan approval. A clean `prepared_revision` identifies a candidate for the
driver to validate against the grant, test lock, scope and current inputs.
Keep the original phase state and dependency intact.

Start long verification and close commands in the background. In a direct
automatic run, consume `downstream` from the implemented and verified
transitions before the first wait. On resume use the same brief status.
If a project defers tests until close, identify that hold during preparation.
Use an isolated test-first exception only with explicit owner authority.
These are dependency
candidates only. Leave supervised launches to the roadmap dispatcher.

Use the project interpreter for verification and put its environment's
bin directory first on PATH so GND and the probes see the same dependencies.
For a direct driver with an authorized worker, call the installed roadmap
dispatcher’s `direct_verification` immediately after starting the check,
before waiting. Supply the check process, producer root, phase and exact
revision, selected plugin, auto grant and approved successor mapping
(`ID: (preparation checkout, approved revision)`). Its `launch` callback
must reserve once, verify the MVP, scope and grant, and start the coder
in a separate private draft. Keep the worker handle. On a hold or missing
host, report the reason and continue verification. A status hint or a
worker launch alone does not demonstrate a product edit.

With a successful MVP on the pinned commit, an explicit successor grant,
approved scope and satisfied project gates, start the first independent
implementation edit now in a private worktree at that commit. Use the
existing wave plan, coder pool limits and required capture route. When
direct coding is authorized, the driver can do the edit itself while the
check runs. Never start a second copy. Otherwise prepare missing inputs
within authority and recheck on progress. Keep drafts private, revalidate
inputs and reuse the edit through ordinary admission after close. Never
advance a successor beyond planning, bypass a test lock or merge from this overlap.

## Phase approval

An explicit `auto=true` delegates routine Discuss, Specify (initial test lock),
Plan and local Close decisions for one roadmap phase. Resolve `next` to its phase
ID first. This is a skill argument; use the normal `phase_tool.py` commands.
A fresh invocation without delegation is manual. `--mode fast` only batches
questions. Explicit `auto=false` or revocation returns control to the owner.

Record the owner's instruction, exact phase and any external permissions in
`NN-DISCUSSION-LOG.md`. Pass this scope to `phase-tests`. On resume, including
after a manual gate, reuse an explicit grant for this phase that you can trace
to the owner's instruction. Prior progress or an agent-written note alone grants
no authority. At each routine gate inspect the required artifacts and checks,
record **delegated approval** with the artifact revision or digest in the log.
At the Plan gate, complete the independent source comparison and commit the structured
decision below before advancing. Advance without a confirmation prompt once
the gate requirements are met. These rules govern routine approval
wording in the step references and checklists. Honor stricter project rules.

Settle any outstanding external choices together at entry. Use only the actions,
resources and limits the owner authorized. Skip unselected optional actions.
If a required human decision, external permission or technical prerequisite is
missing, report the blocked gate and continue independent work. Keep explicit
human acceptance, changes to a locked test or contract, overrides, and
manifesto amendments subject to their usual rules. Local Close means phase
bookkeeping; merge, push, PR and release each require their own authorization.

## Coder maintenance

In auto mode skip optional coder maintenance unless it was selected. If it was
selected, follow the agreed limits without asking again; an unselected update
stays pending. In manual mode, when the project takes the `coders` skill, run
`${CLAUDE_PLUGIN_ROOT}/bin/dvt-python ${CLAUDE_PLUGIN_ROOT}/skills/coders/scripts/coders_tool.py versions --due --driver TOOL`,
substituting the current driving tool. Exit 0 continues silently. On exit 3 show
the table and ask the owner whether to update, keep the current agents, or ask
again later. Record the owner's response with `versions --answered update|keep|later`.
Run an update only with the owner's explicit choice of tool and command. A probe
error is reported and work continues. A nested phase uses the same answer stamp.

Run one approved roadmap phase through `.planning/`, with tests first. Use
`phase_tool.py` for all status transitions; never hand-edit phase status fields.
Explicit invocation only; ad-hoc fixes do not start a roadmap phase.

## Reachability evidence for enabled projects

Use the project's commit-checks companion when the cumulative base enables `.devtools/reachability.json`. At phase entry, record the target and starting revisions with `${CLAUDE_PLUGIN_ROOT}/bin/dvt-python <commit-checks>/scripts/reach_gate.py begin --target <target-ref> --state <phase-notes>/reach-start.json`. Retain this file and its phase-specific Git ref under `refs/devtools/reach-start/` through merges and rebases. The ref follows the phase path across branch renames. On hand-off transfer the original ref from the originating checkout. Each independent phase uses its own state path. Before recording completion, stage the proposed changes and run `${CLAUDE_PLUGIN_ROOT}/bin/dvt-python <commit-checks>/scripts/reach_gate.py phase --target <target-ref> --state <phase-notes>/reach-start.json`. Record its exit and retain its investigation report with phase evidence. The phase-state workflow's first advance and complete commands perform these checks automatically with the numbered phase anchor.

A growing existing function requires head evidence at the configured threshold (30 added code lines by default). Investigate deleted definitions, modules and changed function arms at base. Supply a disposition and behavioral replay for each required relationship. Use the verifier's returned obligation IDs. Missing or stale evidence refuses phase completion. Reachability gaps and dead-code candidates inform the owner's decision. The standalone PR uses the same cumulative obligations; phase-local removals also need the recorded phase-start comparison.

## Validation policy

This policy supersedes older execution requirements for repeated replays,
independent evidence reviews, fresh-context re-verification and duplicate suite
runs, including those in existing plans. Product acceptance criteria, locked
tests, data safety and approval boundaries remain in force.

1. **TDD:** write or identify a focused test that fails for the actual defect,
   make the smallest fix, then run that test and directly affected tests.
2. **Reuse results:** record the command, result and tested revision/diff. A
   handoff, reviewer, report, status transition or commit containing only those
   same tested bytes does not justify another run. Unrelated edits do not
   invalidate focused results.
3. **One regression at integration.** For a supervised group, default to an
   approved `integrated_regression` schedule. Use focused checks and an
   affected regression in each phase marker. Run the combined command once
   on the integrated candidate. For a standalone phase or a stricter project,
   keep the required final suite in Verify. Never repeat valid results at
   handoff, on resume or at Close.
   Check generated files, architecture and dependencies before expensive runs.
4. **No replay/review loops:** replay fixtures may be ordinary tests. Express
   required end-to-end outcomes as tests and run only the relevant tests for a
   fix. Do not start separate before/after full-model replays, oracle-validation
   campaigns, evidence packets or independent rerun rounds unless the user
   explicitly requests them. Code review is optional, not a new validation gate.
5. **If final regression fails:** diagnose with focused tests and report actual
   failures. Do not automatically repeat the whole suite. A source change that
   invalidates the final result must be disclosed; do not claim that the old run
   validates the new code. A second full run requires the user's instruction.
6. **Minimal record:** retain useful red/green output and one final regression
   log. Write a short final summary of commands, results and remaining failures.
   `evidence-check` only checks cited paths; it does not start an evidence review.

Always run from `.venv`. In a worktree without one, use the repository venv's
Python with worktree `src` first on PYTHONPATH, for example
`PYTHONPATH=src /path/to/.venv/bin/python -m pytest <test>`.

The commands here and in the references are for a Python project with pytest.
In a project in another language, `.devtools/project.md` in the project names the test command, how one phase's tests are run, and what a
failing run looks like. The rest holds as written: the acceptance tests of
phase NN live under the phase's acceptance folder, and the test lock hashes
whatever files that folder holds.

## Status and artifacts

| Step | Requires | Leaves with | Gate |
|---|---|---|---|
| 0 Orient | any | unchanged | only unresolved scope/access choices |
| 1 Discuss | not_started | context_approved | CONTEXT with goals/targets and `prove.md` (prototype verdicts) |
| 2 Specify | context_approved | tests_approved | tests, red result and TESTLOCK |
| 3 Plan | tests_approved or gaps_found | plan_approved | implementation plan |
| 4 Implement | plan_approved | implemented | explicit checkpoint tasks only |
| 5 Verify | implemented | verified or gaps_found | only actual human acceptance criteria |
| 6 Close | verified | complete | manifesto amendment, merge or release |

`phase_tool.py status --phase NN --format json` gives the current step, missing
artifacts and applicable check IDs. The PG ids in `scripts/gates.json` remain for
compatibility; `references/gates.md` defines how existing results satisfy them without reruns.
For an explicit list, pass the complete comma list as `--phases LIST` on the first
`activate` or `advance`, or on `complete` for an existing run. Resume from
`requested_phases` in STATE.md. Stop at `SELECTION_COMPLETE`. A different list
requires explicit activation with its decision. Selection grants no approval.

Keep the requested phase fixed through every transition. If it is inactive, use the existing authorized activation path before advancing. Use `advance --phase NN --to <status>` and `complete --phase NN` for transitions. `advance`
refuses a transition while a file the step should have produced is missing, or
while the phase depends on one that is not complete.

A project with no `.planning/` yet starts with `phase_tool.py setup`, which writes
the starter planning files (`references/artifact-formats.md`).

Phase IDs have one to four numeric segments, such as `06`, `06.1`, `12.5.5` or `11.9.5.1`.
Acceptance packages use underscores, for example `tests/acceptance/p12_5_5_<slug>/`.
Test selection and locks belong to the exact phase ID.

## Step 0 — Orient

Phase status and wave admission report the active hook and configured checks.
The first advance requires an effective hook or an owner decision for this phase.
For an exception, put a visible, uncrossed `hook-exception NN` in the Decision cell of the owner-approved
row in `DECISIONS.md`, using the exact phase ID, and pass `--allow-missing-hook DEC-NNN`.
For example, write “Proceed without a hook (`hook-exception 01`).” in the Decision cell.
An existing phase can continue to its next wave with this diagnostic and still
supplies its ordinary wave evidence.

- Read status, the ROADMAP block, STATE lessons and only relevant requirements,
  decisions, risks and prior results. Honor prerequisites and explicit blockers.
- If `.devtools/project.md` exists in this skill's `references/` directory, read it. The project
  owns it; it lists the project's invariants, extra gates and tool commands, and
  it governs project-specific matters.
- Work on the phase branch, never the base/release branch. Preserve unrelated
  changes and resume known work without discarding it.
- Reuse an existing baseline/CI log if available. Do not run a new full baseline
  suite. Establish any uncertain pre-existing failure with a focused base-revision
  test only when needed; otherwise report that the baseline is unknown.

Details: `references/orient.md`.

## Step 1 — Discuss

Put one unfenced `dvt-objectives` line in `NN-CONTEXT.md` at column one. Record the source revision and verbatim nonblank clauses. Map every clause to at least one outcome with a unique stable ID. Use `phase-1` for `01` and `phase-1.1` for `01.1`. Use exactly the fields shown.

```text
dvt-objectives {"version":1,"revision":"owner-request-1","clauses":{"c2":"Parallelize comparisons"},"outcomes":[{"id":"comparisons","clause":"c2","phase":"phase-1","behavior":"Run comparisons concurrently","kind":"live-overlap","observations":["stage","work-ids","nonempty","intervals","common-clock","positive-overlap","outputs"]}]}
```

The [offline benchmark](https://github.com/vasiloglou/dev-tools/issues/323) timed comparisons without showing overlap. Give proposals and comparisons separate outcomes if both must run in parallel. Use `live-overlap` with all seven observations above for each such stage. For a real write use `live-effect` with `effect` and `outputs`. Require readback and exact contents even when a dry run exits 0.

Agree on measurable targets and take a baseline on a frozen real asset.
Register each suggested trial under the home in CONTEXT using
`phase_tool.py trial --new`. Run zero-cost trials with a default two-hour
timebox per trial and one measurement each. A paid trial needs an existing
DEC. Give each goal a Go/Pivot/Kill verdict and cite the kept trial that
supports its method. CONTEXT with `evidence_gate: required` needs a prove
report. When no real asset exists, record the owner's DEC waiver. Record the
goals and decisions in CONTEXT, approve it with `prove.md`, then advance to
`context_approved`.

Details: `references/discuss.md`.

## Step 2 — Specify

Use [selective discovery](${CLAUDE_PLUGIN_ROOT}/skills/components/references/rules.md#selective-discovery)
to identify affected decisions before locking the tests. Keep the result in the
existing reuse or premise evidence.

Before the test lock, check the `dvt-premises` dependencies in CONTEXT
against authorized `dvt-observations` in `prove.md`. Reuse matching
evidence from a proof or oracle. Never run commands from a declaration.
If evidence is unavailable, hold the lock or explain a design that removes
the dependency. A test for future behavior can still go red.

Give `phase-tests` the phase ID and approval mode. Use it to lock the targets
that held (`prove.md` §5) and every retained exit criterion; Killed goals and
deferrals get no locked test, and one that removes or changes an exit criterion
needs a user-approved DEC amending CONTEXT and ROADMAP first. Helpers cite the
`prove.md` §4 oracle cases. Run them red
for the right reason, record traceability in `NN-TESTS.md`, and lock the tests and
fixtures with `testlock --phase NN --write --fixture ...` after the initial
contract ruling. Check the lock, then advance to `tests_approved`. Tests and expected outputs must not be weakened
to hide a product defect.

Details: `references/specify.md`.

## Step 3 — Plan

At a real design choice, prefer the simplest approach that meets the locked
tests and project requirements. [Compare before review](references/plan.md#5-plan-review-and-gate).

Reuse existing capabilities: search the component index (`components`
skill) with `--workflow phase --target NN` for every capability a task builds, including the project's dependencies, and record
the result in each plan's `## Reuse` section. Plan `NN-01` automates the `prove.md` prototype on
the same asset and metric; other non-leaf plans start once it is green. Map tasks
to acceptance tests, list affected files
and focused verification commands, and keep only work needed for the approved
outcome. Plan independent tracks where useful. Plans do not add replay, review
or repeated-full-suite requirements contrary to the validation policy above.
For phases initialized with `mvp_version: 1`, run `check --plans NN` before
approval, including gap plans. The first plan's `mvp_case` names one exact
locked contract test.

Even in Legacy mode, objective coverage requires pinned GND on `PATH` for every new roadmap plan approval, including reapproval after gaps. If your release reports a different pin, use the install command in its refusal.

```bash
uv tool install --python 3.11 "get-nick-done[synth] @ git+https://github.com/vasiloglou/gnd-public@cec8cc3673df6e32307e6969930f3cd453db62a5"
```

In each `NN-*-PLAN.md` that owns outcomes put one unfenced `dvt-proof` line at column one. Across the set cover each outcome exactly once. Match ID, phase and kind. Mirror the exact observation set in any order without duplicates. Only if the original clause permits a serial dependency, add `dependency-allowed` to both `live-overlap` lists alongside the seven required observations. Use only the fields shown. The same plan must list the requirement in `requirements`, cover the repository-relative path in task `files` and give the exact command in task `verify`. In `verify`, list plain commands one per line or join backticked commands with ` and ` or `, then `. Each line may start with a bullet. A quoted sequence may end with a period outside the quotes. See [proof commands](references/plan.md) for exact syntax.

```text
dvt-proof {"version":1,"rows":[{"id":"comparisons","phase":"phase-1","kind":"live-overlap","path":"src/scan.py","requirement":"REQ-CORE-001","command":"python tests/check_stages.py","observations":["stage","work-ids","nonempty","intervals","common-clock","positive-overlap","outputs"]}]}
```

Require two distinct nonempty work items per stage, start and finish times on one clock, positive overlap and checked outputs. The gate checks declared intent only. Refer ambiguities to the owner. Report missing outcomes or proof.

Delegated approval and migration of an approved legacy set require independent plan review. Legacy completion requires committed approval history (Step 6). Have the independent reviewer compare the verbatim excerpts with the original at the recorded revision and check each requested stage against its outcome and proof. For every delegated plan approval, including after gaps, preserve prior notes and append this unfenced line at column one in `NN-DISCUSSION-LOG.md` before advancing. Use the actual unpadded phase ID.

```text
dvt-decision {"phase":"phase-1","scope":"plan","decision":"delegated (auto=true) approved","auto":true}
```

Only a manual gate with no required, selected or prior review and no structured delegation for this phase may use the owner's explicit confirmation. For the first approval and every reapproval, follow the [selection, log and DEC procedure](references/plan.md#5-plan-review-and-gate). Preserve earlier notes and rows. End the log with a six-field `objective-source` decision. For `plans_sha256`, map every current `NN-*-PLAN.md` filename to the SHA-256 hex digest of its raw bytes. Hash the UTF-8 bytes of `json.dumps(files, sort_keys=True)` with SHA-256 using default separators. At every manual approval, including after gaps, recompute the digest and check all six fields. If nothing changed and the gate remains eligible, reuse is allowed only for an exact confirmation still on the last nonblank line. If the plan set changes, obtain renewed explicit owner confirmation and append a new final decision after all other notes. Never reuse confirmation for delegation or review. Reuse the DEC row if the objective declaration is unchanged. Commit both the decision and the matching latest DEC row before the gate.

Delegation requires independent review even if the owner personally confirmed the earlier set. Commit the discussion log before advancing. Hold the gate if authority is missing. `auto=true` authorizes neither reviewer launch nor spending. Keep `dvt-plan-review` and evidence for any selected or required review through gaps. Approve the whole set, then advance to `plan_approved`. Commit the resulting `STATE.md` with its `objective_bindings` and plan hashes. Preserve the first approved declaration byte for byte through gaps and wave starts. Leave completed history intact.

Treat delegated groups and ranges as requiring independent source comparison.
Manual `objective-source` confirmation cannot change owner intent. At
`gaps_found`, obtain a separate explicit owner ruling per changed outcome.
Before reapproval commit one unique `DEC-NNN` row per change in the planning
root's `DECISIONS.md`. Use successive plan-set SHA-256 digests for OLD and
NEW, including any bound prerequisite selection. Copy exact behavior text,
using `absent` for an addition's old value or `removed` for a deletion.

`| DEC-009 | 2026-12-30 | objective-change comparisons OLD NEW | old: Run comparisons concurrently -> new: removed | owner approved |`

Keep the original approval and each intervening row intact. Reapprove the
whole set and require current proof and results before deferrals. At auto
intake include all required phase reviews and retries in one request for
missing permissions. Within the grant and budget, repair missing evidence,
reverify and repeat required reviews through local close without another
owner prompt or wait. No grant or review exception changes the request.

Give each plan a `dvt-estimate` and stable `dvt-obligation` IDs. At each
draft, review and amendment use `phase_tool.py status --planning --phase NN --format json`.
Check the whole set. Hold outside scope for the owner. Treat growth as advice.

Details: `references/plan.md`; template: `templates/PLAN.md`.

## Step 4 — Implement

Apply **GND-first** in `${CLAUDE_PLUGIN_ROOT}/skills/components/references/rules.md`.
Before coding or dispatch, bind approved decisions to rules or explain the
procedural scope. Reconcile the final diff and require verification of the
named consumers before acceptance. Keep the approved scope on resume.

For a phase whose CONTEXT selects `dvt-prerequisites`, use
`phase_tool.py check --prerequisites --phase NN` to inspect a refusal before
accepting or adopting a wave. Restore the approved evidence or return a
changed plan for approval. Check the prototype proof and execution permission.

For version 1, accept wave 1 with `wave-accept NN 1 --candidate FULL_SHA --run-pytest`
only with permission to execute project tests. Show the result at the first
checkpoint. If it fails, hold later product work and recover the prototype.
On success, retain the receipt and the original case through each addition.

Use the first locked case on real input to measure the public result.
Report expected and observed output through existing supervisor progress.
If only helper tests succeed, fix the first end-to-end blocker before expanding.

Implement each task through focused red → green → refactor. The supervisor
coordinates existing coder tooling, checks scope and commits; code review or
delegation is not a mandatory extra round. Reuse trustworthy results rather than
having every role rerun them. After a merge, run tests for changed integration
seams, not entire earlier phases by default. Do not run the full suite here.

Before repeating checks or resuming, use the installed
`process-phase/references/verification-selection.md#verification-during-repairs`.
For a standalone roadmap sync, start with the failing case and affected
callers. Reuse unchanged diagnostic evidence only within its proven inputs.
Keep the attempt history and review stops in the private log at
`git rev-parse --git-path devtools/roadmap/PHASE-attempts.md`. Restore
before resuming. Stop optional work on gaps or at the limit unless the
owner explicitly extends it, even in auto mode. For a selected native
single review use `review_tool.py status ROUND --finding-ids` before repairs.
Keep every required fresh gate and review on its selected revision.

If handwritten changes grow materially or the owner asks to simplify, look
for what can be removed. If a repair introduces a blocker or the same faulty
decision recurs, [reconsider the method](references/implement.md#24-corrective-work)
before patching again, even on a different input. Normal corrective work
within approved scope does not need permission because of a write-round count.
Escalate a repeated unresolved cause or an actual scope/contract/safety decision.
Locked test changes still require the user's approval, a DEC, a re-lock and a
separate test commit. Project invariants (`.devtools/project.md`, Step 0) still apply; no
silent paid calls.

Use the same planning command with `--base BASE --candidate TIP` for
committed work. Include the original estimate, revisions, actuals and
cost questions in the summary. Narrow the next addition within the grant.

Keep a concise task/plan summary, check the lock, and advance to `implemented`
when required focused/acceptance tests pass.

Where the project takes the `coders` skill, stamp counted commits and check their attribution. Specify names the test writer, Implement names each task coder, and Close checks the phase range.

Details: `references/implement.md`; template: `templates/SUMMARY.md`.

## Step 5 — Verify

For active objectives, [record objective results](references/plan.md#record-objective-results) in `NN-EVIDENCE/objective-results.json`. Commit the index and verified state before the final objective run. Bind each live stage or effect to that tested commit. Keep actual output for independent comparison.

Use the current session, or hand off the existing results without making a fresh
verifier mandatory. Follow the approved regression schedule above.
Reuse focused/acceptance results and default-suite coverage; run only required
tests not yet covered, including relevant slow tests, before that final run.
Complete remaining cheap static checks once and record a concise result in
`NN-VERIFICATION.md`. No duplicate replay, code-review or evidence-review phase.

A gap is an actual failing required test, unmet exit criterion or blocking check,
not a missing reviewer ritual. Report known baseline failures honestly. Do not
mark changed code verified with stale results. Run the mechanical path check,
then advance to `verified` or `gaps_found`.

Details: `references/verify.md`, `references/gates.md`; template:
`templates/VERIFICATION.md`.

## Step 6 — Close

Only for an active objective binding, run `phase_tool.py check --objective-evidence --phase NN` on the clean evidence commit. Completion checks the report before deferrals even without optional verification. Keep missing outcomes pending.
Skip the standalone check for unbound legacy work. Completion requires committed `STATE.md` showing this phase active under its pre-upgrade approval (`plan_approved` with the matching pointer for a plan set). Restore the original history or migrate through independent plan review and commit the new approval.
Use `complete --phase NN` with the completed results. Record concise lessons and commit the
bookkeeping. Keep the component index current (assign new modules, update changed
subsystem flows, regenerate, the strict check and the `changed` check clean). Manifesto changes, merge to the base branch and release to main
retain their existing explicit human gates. Push/PR only when authorized.

Details: `references/close.md`.

## Useful checks

- `check --all`: planning, skill and test-lock consistency; template citations
  (`prove.md §N` exists and the words after it match its heading) and a DEC for
  any process-phase rule-text change in the working tree against the base
  branch, renames and untracked files included.
- `check --testlock NN`: locked tests and fixtures match their approved bytes.
- `golden-diff`: golden changes are declared.
- `migration-check`: no imports of modules marked deleted.
- `req-coverage`: requirements remain mapped.
- `evidence-check --phase NN`: cited result paths exist; no reviewer or rerun.
- `check --plans NN` (required at version 1 plan approval) lists a contract test in the Traceability table that no plan task turns green, plan requirements that are not the phase's, a `depends_on` that cannot hold, and two plans of one wave that name the same file.
- `check --scope NN` (advisory, no step requires it): lists a changed file that is in no plan task's `files` and no summary's Deviations table, and a new component no plan declared.

These are bookkeeping checks, not triggers for another validation cycle.

At Plan, follow the capability evidence format in `references/plan.md`. The tests_approved transition pins the source revision for checking proposed additions.

Implementation starts with `wave-start NN W`. Use the admitted integration branch for solo or parallel work. Check each plan and combined wave as described in `references/implement.md`, then use `wave-accept` before starting another wave.
