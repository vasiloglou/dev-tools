# Dispatch authorized roadmap work

## Selected roadmap phases

Keep the saved phase workflow. Use the selected plugin's `skills/process-roadmap`
or the [phase sync mappings](preview.md#selected-roadmap-phases) plus `skills/coders`
as sibling `coders`. Keep the complete matching `process-phase/scripts` including
`phase_tool.py`, `milestone_state.py` and `milestone_execution.py` in every checkout.
Sync uses provider `dvtp`. Both clients can preview. Execution requires a qualified
measured Codex host. Claude Code and standalone launch requests exit 2.

From the coordinator, load the same delivery with isolated Python and bytecode disabled.
`execute_phases` constructs a `PhaseContext` for the shared coordinator and returns
`(code, report)`. In this example the host launches `phase_child` in each ticket's checkout.

```python
import runpy
from types import SimpleNamespace

dispatch = SimpleNamespace(**runpy.run_path(str(skill / "scripts/dispatch.py")))
code, report = dispatch.execute_phases(root, "17.2,17.3", harness="codex", operation="run",
                                       workers=2, auto=True, supervisor=host)

def phase_child(skill, ticket, host):
    worker = SimpleNamespace(**runpy.run_path(str(skill / "scripts/worker.py")))
    binding = host.binding(ticket["phase"])
    return worker.advance_worker(ticket, route=binding["route"],
                                 selection=binding["selection"], supervisor=host)
```

- `run_grant()` returns fresh approval for `workflow="phase"`, `project` (root commit),
  `common_sha256`, provider, harness, base, roadmap-ordered `selected`, workers, auto,
  `run_id`, `integration_ref`, `graph_sha256` and `schedule`. Use `dispatch.fingerprint`
  on ordered (ID, dependencies) pairs and separately on each ID's
  `{"requirements": commands, "regression": command}` for the schedule map.
  Start the unoccupied local integration branch at the protected base. Keep HEAD and base fixed.
- By default, when policy permits, pin the authorized combined command
  `integrated_regression` in the grant. Each phase still runs a distinct affected
  regression in its marker. Claim only that coverage. Use the existing review
  selection and limits. For routine work choose zero optional reviews. For high
  risk allow one scoped review and verify fixes directly. Preserve required gates.
  Before a phase regression and the final combined run, `preflight(ticket, revision)`
  must confirm generators (including new files), dependencies and architecture
  on that revision. Reuse cheap results. Keep `verify_integration` focused.
  On the last unpublished merge, `integrated_regression(request, replay=...)`
  runs once and retains the exact `{run_id, revision, command, exit: 0}` receipt.
  Reuse it on retries. With replay true only read it. Never substitute a topic
  result. Omit the grant field when each phase requires a full suite.
- For either workflow supply `poll_workers(handles, timeout_seconds)` returning
  the next wait event or None within 30 seconds. Return None promptly on
  verification entry so the dispatcher can use short windows. `progress(handle)` reports stage,
  elapsed_seconds, idle_seconds since meaningful progress (ignore log noise),
  including progress by child tools. For local process handles expose `pid`
  so the dispatcher can observe preparation CPU time. Report
  implementation_seconds and the committed `revision` while waiting in
  verification, regression, local-close, close, review, dependency or decision. Omit the revision
  when the input is unsuitable for downstream use. Include the existing MVP
  observation as `mvp` with `case`, `expected` and `observed` for that revision.
  Use the locked `mvp_case` or `dvt-mvp` real example. For a count target,
  compare the first required result and report the total separately. A miss
  or missing result blocks speculation. On `mvp-miss` or `mvp-missing`, use
  `intervene` to resolve the first blocker within scope and rerun just that case.
  Preserve deadlines, worker limits and independent tracks.
  `intervene(ticket, reason, progress)` diagnoses once per attempt and reason.
  For provisional work supply `prepare_draft(source, slug, unit, revision)`,
  `retain_draft(ticket, keep)`, `saved_draft(slug, unit)` and `completion(ticket)`.
  At admission, `revision=None` requests only nonblocking, read-only preparation
  of independent inputs. Use the existing component search or fixture lookup.
  Return promptly. Never reserve, edit or launch on this notification. A
  later concrete revision still requires the normal MVP and capacity checks.
  At a concrete pin, use the numbered phase skill's isolated
  `activate --prepare-from` when an authorized successor needs preparation.
  A clean `prepared_revision` is a locator only. Validate the committed plan
  and lock independently before binding any writes. Preserve the dependency.
  Prepare only authorized prerequisites. Return `"pending"` while setup runs.
  Repeated calls for that pin must poll the same setup. False declines that
  pin. A different verified MVP revision can be offered again.
  Return True only when an unused
  successor checkout, private storage, automatic assignment and budget are
  available. Existing worktrees stay untouched. Use the normal setup and
  launch callbacks with the draft ref and restricted paths. Create the two
  `ticket["draft"]["storage"]` directories privately (0700). Keep cumulative
  spending and idempotent charges across draft and ordinary workers.

  Supply trusted `checks` on the binding (or direct supervisor), optionally
  keyed by unit. Managed projects and drafts require them. Supply a reuse
  query in `query`, focused `test` argv, expected `red` text and nonempty
  `test_files`. Use the real example as the focused command and include the
  locked `mvp_case` node when applicable. On direct resume supply the original
  `base`. Single-ledger milestone budgets use ordinary development only.
  Reserve two launches for ordinary fallback in addition to
  two for the draft. Incorporate `stage("reuse", unit, matches)` in the
  brief. The controller checks that brief, expected failure and green result.
  Never commit or accept a private draft.

  Supply approved `adoption` arguments including rule bindings for GND
  verification or the `procedural` rationale for work without a decision.
  Supply `dedup` for a required plan or wave audit. The controller checks
  the committed range with the existing commit checker. Supply `ontology`
  as [snapshot path, concept ID] when using the graph. In `skip`, give
  `reason` and `risk` for omitted ontology, broader-tests and extra-review.
  Acknowledge `stage("tools", unit, results)` and reflect on those choices
  in the existing response. Project requirements always take precedence.

  For a model with multiple inputs or relationships, replace both Boolean
  arguments and the procedural rationale with one trusted `application`
  binding. For example, for a milestone with two phases:

  ```json
  {"permit":"first","prerequisites_sha256":"<approved declaration digest>","coverage":{"phase-1":["row-complete"],"phase-2":["joint-witness"]}}
  ```

  Use the exact digest returned by the installed prerequisite reader for
  the selected scope. Use `first`, `extend` or `new` as approved. Cover every
  decision in the plan and list each decision once per applicable phase.
  For a numbered phase use only that phase ID. Authorize the `application`
  stage and supply `verify_application(request)` on the trusted host. Bind
  the same assignments across phases. Leave provisional drafts off for
  these units. Inspection uses `--route-only` and proves no behavior.

  Before completion the controller repeats inspection on the clean commit.
  The request binds `subject`, `unit`, `revision`, `nonce`, `prerequisites_sha256`,
  `route` and the assigned `decisions`. Verify the actual consumer at that
  commit using the application skill. Keep independently derived expected
  verdicts and raw observations privately. Return exactly `request_sha256`
  (SHA-256 of the delivery's `usage_accounting.serialize(request)`) and
  `observations`, keyed by the assigned decision IDs. For each ID return
  `baseline`, `changed_input` and `changed_model`. Each has four SHA-256
  hex strings named `input_sha256`, `model_sha256`, `expected_sha256` and
  `actual_sha256`. Hash the verdict in a stable representation, excluding
  timestamps and input identity. Change only the named variable from the
  baseline. Both controls must change the verdict and each result must
  match its own expectation. Refuse stale results or missing observations.
  Never use an untrusted project report as the host verifier.

  Persist completion privately before reporting stop. Retain by stable
  attempt and acknowledge True. The coordinator parks the stopped draft
  worktree before normal admission. Preserve that ref through the run.
  Return the retained (parked ticket, completion) pair from `saved_draft`
  or None. Only compatible, measured edits transfer at the approved checkout
  path. Normal gates and authorized repairs still apply. On restart attach
  live handles and settle stopped jobs once. For a detached regression
  save detached=True and reattach through attach. Release only on confirmed stop.
  At ten idle minutes, twenty minutes preparing, or verification over twice
  implementation time, remove redundant work and resume within existing authority.
  Only cancel an obsolete regression with prior authority, after rechecking the
  job identity and revision. Keep the slot until confirmed stop. Use the existing
  restart callback for a settled checkpoint. After intervention, a worker still
  idle at twenty minutes is held without releasing its slot. Legacy hosts retain blocking wait.
- `binding(id)` binds `project`, `common_sha256`, `run_id`, `phase`, `agent`, `account`,
  `ref`, `checkout`, `create`, product `paths`, phase `folder`, optional `catalog` paths,
  `enforce_paths=True` and `limits` for capture, controller, repair, review and commit. Give each agent a distinct
  registered phase branch and full controller `route` with separate checkout, state and trace directories.
  Run the existing authorized Codex protocol inspection once per distinct executable
  and version before supplying bindings. The dispatcher checks the executable path only.
  Include affected shared repo-relative SHA256 manifests in `catalog`. Regenerate
  them before regression and on the merged tree. The dispatcher checks committed
  entries. The host checks generator completeness, including new source paths.
  Use `selection` with provider, harness, `scope="roadmap"`, `phase=id`, `phases=[id]`,
  `milestone=None` and `verification` with native and capture true and saved review
  and refactoring flags. Use the full ID for controller callbacks and debits.
- Reuse `reserve`, `setup`, `launch`, `wait`, `stopped`, `release` and the controller
  callbacks below, omitting milestone record handling. The book represents 17.2
  with `slug="roadmap-phase-17-2"` and `unit="phase-1"`.
  `replay(ticket, history, live)` checks each `{parent, revision, paths}` and the live
  path list against authorized stages, including reverted edits and untracked files.
  For detached regression jobs supply `regression_stopped(ticket)` and confirm all jobs stopped before release.
  Return True only on agreement. Preserve the protected comparison and separately
  review the delta from `ticket["tip"]` to the tested revision.
- Failed regressions still hold. For a focused comparison, return
  `{revision, environment, failures}` from the regression stage with stable
  failure fingerprints by test ID. Share a run-local `baseline_cache` and serialize
  comparisons. `focused_baseline(base, environment, ids)` replays only authorized
  IDs and returns `{revision, environment, results}` with a fingerprint or null
  per ID. Combine `report_failures(unit, report)` by base for one owner decision.
- `completion(ticket)` returns the native proof with `kind="native"`, tested `revision`,
  its direct child `transition`, attestation `report_sha256` and `outputs` mapping each
  product change to [mode, blob ID] or null for deletion. A clean unchanged topic
  may return `dict(attempt=ticket["attempt"], settled=True, result="wait", reason=reason)`.
  On takeover the same receipt can settle an unused new topic only with a confirmed
  stopped and settled operation, matching authority, and both checkout and ref absent.
  Partial setup stays held. Settlement does not relaunch the worker.
- `phase_observation(head)` supplies `head`, `gates` (`clear` to proceed), `scopes`,
  `live` (status, free, active, held, paths) and phase maps `proofs` and `accepted`.
  Preview escapes a colon as `%3A` and reports a scope hold because the reservation
  book cannot represent that path.
  Persist each candidate's
  `{merge, proof, pins, start, attempt}` before publication. Copy pins, tip (as start)
  and attempt from the ticket. Match proof to completion. `verify(id, transition, tip)`
  returns project, phase, transition, tip and decision `approved` for ordinary proof
  or `replayed` with matching report digest for native proof.
- `prepare_integration(ticket, parent, completion)` returns an unpublished merge ID
  with parents in order, current integration then topic. Use the numbered worker ticket's `dec` for its verification row and marker.
  The coordinator reserves DEC-000 through DEC-9999 under the worker lock,
  reusing committed assignments. Preserve existing rows during integration.
  Combine proved completions in ROADMAP.md and STATE.md, recompute the next phase and
  REQUIREMENTS.md, preserve DECISIONS.md and regenerate the catalog. Hold conflicts.
  `verify_integration(ticket, parent, topic, merge)` returns True only after independent
  replay of shared changes, governed checks, pinned inputs and exact test receipts.
  Only the coordinator advances the ref against the expected tip.
  Reserve shared files through publication and check existing writer pins. Pin only
  exclusive changes in the book. Regenerate shared files against each live tip.
  A definite rejection before publication frees the shared paths only if the tips
  and reservation still match. Keep the worker's own paths and charge held.
  After an interrupted ref update, replay the published merge without publishing again.

For `operation="status"` or `"resume"` pass the same list and `run_id` instead of
workers and auto. Status reads `saved_run(run_id)["grant"]` without opening the book.
For resume `saved_run(run_id)` must return the original grant, `exclusive=True` and
`operations` covering every reservation. Include ticket, slot, state (live, stopped or
unknown), settled and, if already released, `released=True`. Reconcile published merges
first. Reattach verified live workers with `attach(ticket)`, settle confirmed stops once
and retain unknown charges. Changed inputs hold descendants.
Recheck active work and seek an owner ruling before reopening a stale completion.

A trusted host without `saved_run` can supply that same authenticated mapping as
`takeover=` to `execute_phases` on resume. Only live operations need `attach`.
For a held, stopped and settled partial commit, set `restart_at` to the approved
topic SHA only after confirming the worker stopped. Require `regression_stopped(ticket)`
to confirm detached jobs drained. If the binding changed, include `previous_binding`.
The current grant may revise limits and append required shared SHA256 manifests to
`catalog`. Replay the entire clean history under the original scope first.
`save_restart(ticket)` must durably retain both generations and return True before
exchange. Use the generation matching the book. Reuse `launch(ticket)` with fresh
logs and the same checkout, slot, attempt and cumulative debits. Reconcile prior
preparation at the checkpoint. Regenerate shared files before regression. For
older portable hooks, run the component check with the matching trusted release
and project environment. Keep the selected provider and existing proof checks.

## Named milestones

Bare NAME and NAME preview read the committed roadmap. To request execution use
`/dvtm:process-roadmap NAME run workers=3` or
`/dvtp:process-roadmap NAME run workers=3`. With sync, invoke
`process-roadmap` explicitly. Supply an optional `select=a,b` once. The skill
maps these arguments to `NAME run --workers 3 --select a,b --harness codex`.
The positive worker limit is required even for a single milestone.

## Host entry

Run from the canonical coordinator checkout using isolated Python with bytecode
disabled. Resolve the reader in the selected installation. Claude Code exposes
the plugin directory through `${CLAUDE_PLUGIN_ROOT}`. Codex uses its resolved
plugin directory. For sync use the process-roadmap directory in the receipt.
For a synced run deliver coders, workflow-routing, milestone/process-phase and
milestone/process-roadmap under the same client skills directory. The worker
also needs the version-matched native wave and lock helpers. For example, add
the following scripts-only mapping to a Codex milestone sync. For Claude Code
use the corresponding `.claude/skills` destination. Keep the saved workflow
set to milestone.

```toml
[[sync]]
source = "plugins/dvtm/skills/process-roadmap-phase/scripts"
dest = ".agents/skills/process-roadmap-phase/scripts"
```

The measured worker currently requires a qualified Codex route with one
controller producer. Preview is available to either harness.

```python
import runpy

def dispatch_selected(skill, supervisor):
    main = runpy.run_path(str(skill / "scripts/roadmap.py"))["main"]
    return main(["derivation-backends", "run", "--workers", "3",
                 "--select", "rule-backends", "--harness", "codex"],
                supervisor=supervisor)
```

The application supplies the qualified external supervisor. A standalone shell
has no supervisor. An application with an explicit coordinator directory can
load `scripts/dispatch.py` from the same skill and call
`run(root, name, harness="codex", selected=["rule-backends"], workers=3, supervisor=host)`
to receive the exit code and public report. Keep private grants, account
credentials, journals and transcripts outside all checkouts. The manifest
describes refs, scopes and proofs. Resolve executables and credentials through
the trusted host.

## Admission and settlement

1. Validate the saved workflow, manifest and full selection. Obtain fresh run
   authority for the root commit, canonical Git common directory digest,
   provider, manifest digest, selected slugs in manifest order and maximum
   workers. Obtain a separate grant for each milestone. Retain manual plan,
   spec and close gates except where the owner delegated the named milestone.
2. Read the contiguous verified prefix at current topic tips. Find the first
   unfinished phase or close and check each predecessor. Fenced example
   headings can make the fallback order ambiguous. Obtain an explicit plan
   order before running that milestone. Unselected producers can supply proofs.
   Scan past waiting candidates to find work that fits.
3. Compare the current refs and reservation generation under the shared Git
   progress lock. Reserve the milestone, checkout and all unit write paths.
   Check native waves in both directions, including directory, case and
   Unicode aliases. Reserve account capacity before setup or launch. A new
   topic requires an explicit creation grant at the pinned base. Recheck the
   checkout after setup. Launch a distinct process in that checkout and keep
   the coordinator in its original directory.
4. Recheck authority before every effect and on acceptance. Exchange paths
   only after replaying the committed receipt. Check close admission even
   when the run begins with all phase receipts. When a successor shares a
   previous writer's path, verify the accepted revision in its ancestry and
   the accepted blob or deletion in the checkout. A stale sibling waits for
   a separately authorized refresh and fresh comparisons. A verified successor
   can advance a writer pin when its recorded history includes that writer,
   the path belongs to the same unit and the checkout matches the successor.
   An ordinary descendant commit alone cannot advance the pin.
5. Reconsider eligible work on verified events. Confirm a process stop against
   its handle and replay a completed close before releasing ownership and
   capacity. Duplicate events earn no additional credit. Retain the charge
   and reservation when launch, stop or effects remain uncertain.

A qualified DuckDB close can release the first phase of rule-backends while
PyRel and Soufflé are still working. Its third phase needs the preceding phase
receipt and both verified support decisions. A recorded refusal with the
declared proof can satisfy a decision input. Silence leaves the phase waiting.

### Native milestone checkpoints

For an installed native milestone approval the worker requires a linear
sequence of separately authorized and charged commits. At `prepare`, start
the phase and commit progress, optional anchors and reserved inputs. At
`gates` commit the tested implementation. Commit any measured repair at
`affected-gates`. At `attest` commit the phase evidence including
`verification.json`, then obtain the live attestation on that clean head.
Leave the attestation pending for `commit`, which adds only the numbered
record and attestation. Each step advances the previous tip by one parent.
The worker audits every intermediate write and replays the native proof
before publishing a receipt. A failed transition retains the reservation.
Ordinary rulings still require a single direct child.

## Supervisor operations

| Operation | Host responsibility |
|---|---|
| `run_grant()` | Return the current verified binding with `project`, `common_sha256`, `provider`, `manifest_sha256`, `selected` and `workers`. Reauthorize a changed tuple. |
| `binding(slug)` | Return a fresh milestone binding with project and common digest, slug, full topic ref, canonical checkout, creation permission, plan digest, auto decision, route, selection, account, limits and `enforce_paths=True`. Enforce the paths before any write and permit independent audit afterward. |
| `verify(slug, unit, tip)` | Return the verified ruling and record pins for this exact revision using the preview proof format, or no decision. |
| `reserve(ticket)`, `release(slot)` | Atomically debit shared capacity across projects. Return an opaque slot or `None` on exhaustion. Release the corresponding slot once on confirmed settlement. |
| `setup(ticket)`, `launch(ticket)` | Create only the approved topic and checkout if requested. Confirm setup with `True`. Launch an isolated checkout child and return its private process handle. |
| `wait(handles)`, `stopped(handle)` | Return a mapping with `attempt` for an active handle. Wake on changed input refs as well as worker events so the coordinator can send steering notices. Confirm process termination independently of messages from the child. |

In the child call the installed worker from the **same** delivery using the
ticket received at launch and freshly verified route and selection.

```python
def run_child(skill, ticket, host):
    binding = host.binding(ticket["slug"])
    advance = runpy.run_path(str(skill / "scripts/worker.py"))["advance_worker"]
    return advance(ticket, route=binding["route"], selection=binding["selection"],
                   supervisor=host)
```

Bind the branch and canonical checkout in the full qualified controller
route. Use `scope="milestone"`, the slug, `phase=None`, all ordered phases,
the selected provider and four enabled verification checks for native
receipts, capture, review and refactoring. Keep one private measurement
directory and trace root per worker. Retain the controller's model, executable,
version, timeout and turn cap. Limit capture, controller, repair, review and
commit effects separately. Account for independent reviews before launch.

For automatic qualification, supply `preview_work(unit, stage)` before input
creation and `qualification_status(outcome, reason)` for public notices. Keep
`reconcile(unit)` read-only. Authorize work-intent and discovery separately.
On a miss reserve capture and controller capacity for both the no-edit
qualification and work. On a hit reserve only the work attempt. Never reuse
a different worker's grant, receipt or journal.

The child needs fresh access to the run grant, binding and verifier. Supply
the ordinary controller callbacks `state()`, `receipt(unit)`,
`reconcile(unit)`, `work(unit, stage)`, `stage(stage, unit, proof)` and
`review(stage, unit)`. Use `None` for close. Report the exact completed prefix
and the closed, repair and recovery flags. Use
`authorize(route, selection, unit, stage, work=None)` to check current action
grants, including milestone intake and gate rulings. Return `True` only for an
authorized effect. Implement `debit(attempt, unit, action, key)` as an atomic,
idempotent charge against the remaining limit. Implement `record_path(unit)`
with a reserved, new numbered record path for that unit.

The worker verifies entry and stopped usage for each coding turn. It checks
base ancestry and exact input bytes and copies verified artifact blobs to
distinct reserved destinations. Each unit commits its input manifest, even
with no inputs. Its numbered record binds the manifest digest and outputs
in one `dvt-roadmap-record` line. Replay the committed chain from the coordinator
before acceptance. Audit actual writes including additions, deletions and both
ends of renames. A child disposition alone cannot establish a receipt.

## When an input changes

Optional `host.steer(attempt, message)` tells an affected active worker the
artifact path, old and new record revisions, comparison to rerun and base or
destination to refresh. Delivery and acknowledgement are advisory. Admission
and final receipt acceptance recheck the pins under the shared lock.

With refresh authority, integrate the verified producer revision and matching
bytes for a base input, or copy the exact blob to the reserved artifact
destination. Recheck shared writer paths. Rerun affected comparisons in
dependency order and commit a receipt binding the current predecessor and
input links. For an already recorded unit, use the [successor proof format](preview.md#replacing-an-ordinary-proof).
Stale receipts keep dependents waiting. An amended plan needs its own current
ruling and renewed grant. Prior charges still count.

## Recover an interrupted run

Call the installed `roadmap.resume(root, name, harness="codex", supervisor=host)` for the exit code and public report. Supply the ordinary dispatch callbacks plus these recovery operations.

| Call | Required result |
|---|---|
| `saved_run(name)` | Authenticate and return `{"grant": original_grant, "exclusive": True, "operations": operations}`. Attest sole coordinator ownership. Cross-machine takeover requires verified transfer and exclusion of the original writer. |
| `attach(ticket)` | Verify the latest ticket and return the original live process handle. Continue through ordinary wait and stop confirmation without launching or charging again. |

Return every unreleased operation in a list. Each entry carries `ticket` (latest private ticket), `slot` (raw reservation token), `state` (`live`, `stopped` or `unknown`) and `settled` (boolean). `settled=True` attests final charges and accounts for all external effects. Keep this inventory durable outside Git. A PID, missing heartbeat or empty local book cannot establish takeover.

For separate processes, set `checkpoint_exchange: true` in the authenticated
milestone binding and implement `checkpoint_exchange(ticket)` in the child host.
Persist the latest ticket privately for that same attempt and return `True`
before the next unit starts. Hosts that already track the current ticket
independently can keep that mechanism. If a checkpoint races recovery, retain
the uncertain slot and reconcile other matched owners. Retry with the latest
authenticated inventory. Never reconstruct private authority from the shared
reservation or its advisory input coordinates.

Match the original grant to fresh run authority and recheck each milestone binding. Reconcile attempts, slots, generations, units, checkouts and refs against shared owners. Retain ambiguous reservations. Before retrying a stopped attempt, require settlement, a clean checkout and verified history. Replay a phase or close committed before checkpoint and restore its writer pins. After cache loss, if 27 replaces contract A with B, hold 31 until 28 verifies its successor against B and 31’s base is refreshed. An edit or fork leaves the dependency unresolved.

From the dev-tools checkout, exercise both isolated plugin installations with synthetic grants and local Git worktrees. Live unattended execution requires separate route qualification.

```sh
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_process_roadmap.py::test_resume_journey -q
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_process_roadmap.py -k resume -q
```

## Retrying a stopped native milestone phase

Use this only for a held, stopped and independently settled native attempt
with no phase receipt. Keep all charges, deadlines, journals and original
approval pins. The supervisor may include `native_retry` on that private
operation. Bind it to the original saved attempt and verified work reports
before resume. Never derive authority from the shared book or a dirty tree.

- `checkpoints` lists exact commit IDs in order from the native start through
  the last available implementation or repair. Omit the original approval tip.
- `files` maps each outstanding regular file to a pair of Git mode string and
  SHA-256 of its actual bytes. An empty map means a clean tree. Staged changes,
  deletions, unbound files and changes to the prepared inputs keep the hold.
- `checkout` and `ref` name an unused absolute archive worktree path and a
  fresh private branch under `refs/heads/` outside the roadmap.

After replay the dispatcher calls `archive_native(ticket, native_retry)`.
Preserve the original worktree with its files and full history at the archive
location and branch. Provide a clean checkout at the original location and
ref on the approved ticket tip. Return True only after both are durable.
A failed move requires reconciliation. Recheck exclusive ownership before
any further operation. The dispatcher checks both trees and the reservation
again and requires True from release. It grants no writer credit, review or
phase acceptance. Normal admission determines the next attempt.

## Blocked runs

Exit 0 reports completion or an ordinary wait with the missing proof, authority
or resource. Exit 1 holds unresolved effects for reconciliation. Exit 2 reports
an invalid request or missing integration. A standalone request with an
explicit positive worker limit exits 2 with supervisor setup guidance and
leaves the checkout untouched. Keep preview available while arranging a
qualified host. The offline delivery probes replay a completed phase and
exercise the installed worker through close in a linked checkout using
synthetic authority and local Git effects. Live route qualification belongs
to the application.
