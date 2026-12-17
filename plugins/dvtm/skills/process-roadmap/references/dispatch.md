# Dispatch authorized milestones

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
