# Roadmap preview format v1

Read `<planning_dir>/roadmaps/NAME.json` at the observing checkout's HEAD. The default root is `.planning`.
Resolve the milestone workflow for the current client. A third checkout can read both topics from local Git objects.

## Manifest

Use UTF-8 JSON with unique keys. The top-level fields are integer `version`
equal to 1, a nonempty ordered `milestones` array, and `outputs` and `inputs`
arrays. Each object has exactly the fields shown for its form. This complete
manifest previews a single phase and its close:

```json
{
  "version": 1,
  "milestones": [{
    "slug": "catalog", "ref": "refs/heads/topic/catalog",
    "base": {"ref": "refs/heads/main"},
    "writes": {"phase-1": ["catalog/"], "close": ["exports/catalog.json"]}
  }],
  "outputs": [{"id":"catalog-data","from":"catalog","unit":"close","path":"exports/catalog.json","proof":"digest"}],
  "inputs": []
}
```

- Use lowercase ASCII slug segments separated by hyphens for names and IDs.
  Each milestone has a unique slug and distinct full local topic branch ref.
  A starting base is a full local branch ref or an object such as
  `{"output":"catalog-data"}` naming a `base` input to its first phase.
- Declare a nonempty write array for each numbered phase and for `close`.
  Use literal repository-relative paths. End directory scopes with a slash.
  Units may share scopes. Metadata paths, traversal, symlinks, ambiguous refs
  and path aliases are invalid. Path comparisons use NFC and case folding.
- Each output ID names one producer, unit, regular file within that unit's
  writes and proof predicate. `digest` verifies SHA-256. `qualified` also
  requires JSON `{"decision":"qualified"}`. `decision` requires
  `{"decision":"supported"}` or `{"decision":"refused","reason":"unsupported operator"}`
  with a nonblank reason. An absent result or failed job supplies no decision.
- A base input has the form
  `{"to":"reader","phase":"phase-1","output":"catalog-data","mode":"base"}`.
  Its bytes and producer ancestry must be present on the consumer base.
  An artifact input uses `"mode":"artifact"` and adds a distinct `dest`
  inside the receiving unit's writes. Check source bytes and destination
  compatibility in place. Output paths and artifact destinations must be
  distinct, including parent/child overlaps.
- Build predecessor edges in effective plan order, including final phase to
  close, and one edge per named input. Reject unknown units, outputs, duplicate
  edges, self-dependencies and cycles across the entire graph. Selection only
  changes which rows can become eligible. Supply each selected slug once.

In the [six-milestone example](../examples/derivation-backends.json), a verified
DuckDB result can unblock the first phase of `rule-backends`. Its third phase
still needs both the PyRel and Soufflé decisions and its own predecessor.
To run eligible work, use an explicit worker limit and separate authorization.
See the [dispatch contract](dispatch.md).

## What counts as evidence

Pin each ref once per observation, including HEAD, and recheck before reporting.
Use the committed plan's `dvt-close` phase order when declared, otherwise use its phase headings.
A ready topic with an unverified starting ref waits for reconciliation. With a missing plan, show the
declared phases in numeric order and hold the milestone. A confirmed new
topic may read its plan and gates at its declared base. An absent producer
cannot supply an output. Uncertain history or a moving ref requires rechecking.

For a phase with a committed native approval history, preview replays the stable
installed milestone reader on the declared topic revision. Its plan binding,
approved branch and completion record must agree. The isolated reader rechecks the selected Light receipt and its private bundle.
It sends committed prerequisite facts through a pipe to the installed judge
with GND on the host path. The checkout cannot select a judge or command.
A missing reader or a contract
that needs live verification holds the phase. Ordinary verifier callbacks cover
ordinary decisions and close. Native completion also requires the roadmap record
and its committed inputs before the phase or any scheduled output earns credit.
A completed artifact input needs matching bytes at its destination at the record revision.

Bind each verified fact to `project` (the unique root commit), `slug`, `unit`, `tip` and `plan_sha256`.
The verifier supplies `review` and `ruling` pins with `path` and `sha256`. For a phase, `spec_ruling` also
binds `spec_sha256`. Its optional `record` pin identifies the accepted record. Credit a contiguous prefix. Each
record pin identifies a revision, path and SHA-256. At that revision, read the
regular blob at the cited path and verify its digest and ancestry. The record's
`dvt-roadmap-record` JSON line pins an input history file by path and SHA-256
and maps output IDs to path and SHA-256. The history binds project, slug, unit,
plan digest, starting base, predecessor record and ordered input links. Each
link identifies its output, producer ref and record pin, path, digest, mode
and destination. Follow these proofs through the producer's own inputs. A
rewritten record, changed plan or changed blob holds the dependent claim.

## Replacing an ordinary proof

The first `dvt-roadmap-record` line has exactly `inputs` and `outputs`. On the
declared topic, commit a new, higher-numbered record for the same unit. Its
line adds exactly one field, `supersedes`, with three members.

| Member | Required value |
|---|---|
| `record` | The immediately prior verified record pin with its exact `revision`, `path` and `sha256`. |
| `check` | A blob pin (`path`, `sha256`) for JSON containing exactly `project`, `slug`, `unit`, `prior`, `plan_sha256`, `inputs` and `outputs`. Set `prior` to the old record pin. Copy `inputs` and `outputs` from the new marker. |
| `ruling` | A blob pin for JSON containing exactly `check` (the fresh check pin) and `"decision":"approved"`. |

Write the refreshed input manifest, check and ruling at new paths under the
milestone’s `evidence/<unit>/` within its declared writes. Preserve earlier
records and evidence for replay. At both the new record revision and the
current topic tip, `verify(slug, unit, tip)` must return the new record pin
and matching `supersedes` alongside the ordinary verified decision. Replacing
a close or following up after close also requires owner authority recorded
as `"followup":true` in the verifier fact.

A gap, fork, rewritten history or missing ruling blocks the proof. A phase
with native approval history still requires native verification.

## Trusted observations

Standalone CLI calls have no live observer. Expect `live=unavailable free=?`
and `worker=?`. An ordinary project decision that needs an unavailable
verifier yields `verify` and `next=verify-decision`. Report both the decision
and live waits where applicable. Current capacity alone cannot settle a ruling.

A trusted Python host can use the same entry from the project root. Run the
host with bytecode disabled. In this adapter the caller has already verified
the delivery, captured the public live summary and bound its workflow verifier
to this project. The callback takes `(slug, unit, tip)` and returns a verified
decision for that exact revision, or `None` if unavailable.

```python
import runpy

def report(release, verify, free, active, paths):
    api = runpy.run_path(str(release / "skills/process-roadmap/scripts/roadmap.py"))
    live = dict(status="current", free=free, active=list(active), paths=list(paths))
    return api["main"](["derivation-backends", "preview", "--harness", "codex"],
                       observer={"verify": verify, "live": live})
```

Pass current observations only for the generation actually observed. A stale
host supplies `{"status":"stale"}`. Only a trusted host can attest that a topic
has never existed via `new`, a sequence of milestone slugs. Keep private
journals and tokens outside the report. Manifest fields cannot select a
verifier, import a module or issue a command.

## Output and exits

Exit 0 prints the complete preview, including legitimate waits, with empty
stderr. The header gives the roadmap name, live status, free slots and
`authority=unchecked`. Each milestone row follows manifest order. Read its
selection, first unfinished unit, last verified unit, worker, ordered phase
states, verified input IDs, immediate waits and next action. A dash denotes
an empty list or absent unit. Close appears under current or last.

Only a selected current phase with satisfied dependencies, gates and live
constraints can become eligible. Confirmed activity remains visible during
a recheck. Wait reasons list the immediate predecessor first, missing inputs
in declaration order, then current gates and resource restrictions. A valid
preview reads evidence without launching workers, copying artifacts or
granting authority. A malformed request, route conflict or unsupported
operation exits 2 with a single diagnostic on stderr and empty stdout.

## Selected roadmap phases

Use `phases=17.2,17.3 preview` or `phases=17.2,17.3 status` explicitly with the phase workflow.
The CLI takes `--phases LIST [preview|status] --harness codex|claude`. Preview is the default.
Without a run ID, status recomputes the same offline report. Omit NAME and `--select`.
For run, resume or status with `--run-id ID`, use the [host contract](dispatch.md#selected-roadmap-phases).
The snapshot rules below apply to preview and unbound status.
Use the enabled provider bound to this client. Bind one first if both plugins are enabled.
Use its `bin/dvt-python` and `skills/process-roadmap/scripts/roadmap.py` with its own
`skills/process-roadmap-phase/scripts/phase_tool.py`. Never switch providers on refusal.

For sync, map `skills/milestone/process-roadmap`, `skills/workflow-routing` and
`skills/phase/process-phase` into one client skills directory under their final names.
Keep the model with the skill. Set `planning_dir` and `process_skill` in
`phase_tool.settings.json` in the synced `process-phase/scripts/` directory.
For a routing marker, map only
`skills/milestone/process-phase/references/routing-planning-root.md` to
`process-phase/references/routing-planning-root.md` with the same `planning_dir` value.
Use Python 3.11+ for sync. For Codex with the usual sync paths, run from the
project root. For Claude Code use `.claude/skills` and `--harness claude`.

```sh
python3 -I -B .agents/skills/process-roadmap/scripts/roadmap.py --phases 17.2,17.3 status --harness codex
```

Read committed `ROADMAP.md` and `STATE.md` at HEAD in the configured planning folder.
Use one to four ASCII decimal segments per ID. Supply each canonical ID once, including
all unfinished prerequisites. Use `none` or comma-separated IDs for `Depends on`.
Only explicit dependencies count. A completed prerequisite can supply evidence outside
the selection. Every selected phase and transitive prerequisite needs a heading.
Unrelated historical IDs in `completed_phases` need none. If unfinished 17.2 feeds
17.3, selecting 17.3 alone exits 2 with `error missing-prerequisite`. Unknown IDs
in that closure, cycles, contradictory records, repeated ref movement and workflow
or provider conflicts also exit 2 with a single stderr diagnostic
and empty stdout. The separate workflow selector exits 1 on a saved workflow conflict.

Exit 0 includes waits. The header gives the operation, ordered `phases`, full `head`,
`live` (current, stale or unavailable), `free` count and `authority=unchecked`.
Read only the selected rows in roadmap order. Lists use commas, `-` means empty or
unallocated and `?` means unknown.

- `state` gives recorded status. `graph` is complete, waiting or eligible. Compare
  `recorded` predecessors with `verified` entries (`ID@REV`). `waiting` lists unfinished
  dependencies. An eligible row can still lack proof of usable outputs.
- `scope` lists write paths. `conflict` names `OWNER:PATH`. Paths percent-encode whitespace,
  commas, percent and colons. `slot` gives a provisional ordinal in roadmap order.
  `worker` is active, held, idle or unknown. Completed phases consume no slot.
- `holds` lists dependency, proof, gate, scope, conflict, worker and capacity in that order
  when applicable. `next` addresses the first hold, requests authority or reports done.

Approved plans include writes from both `files` and `unit_tests`. A human verification
or decision checkpoint may omit files. Validate each entire pattern and reserve the
literal directory before its first wildcard component. Both `src/p1/*.py` and
`src/p1/mod*/test.py` reserve all of `src/p1/`. Unsafe patterns, patterns without a
literal parent and empty overall scopes hold the phase. If the host supplies a
scope, its literal paths must match the widened set exactly.

Supply `live.paths` as a flat list of all occupied paths, in any order and number.
Include all active and held owners. A single owner accounts for all paths. With
multiple owners, only a unique match in their explicit `scopes` identifies the
owner. Otherwise `?:PATH` still blocks overlapping writes. All owner scopes also
block conflicts. Without paths, every owner needs a known scope or slots stay unknown.

Only a trusted in-process host can supply current observations and verified decisions
bound to this project and revision. Native completions require replay. Standalone calls
show `live=unavailable free=?` and `worker=?`. Missing gate or worker holds give no
clearance. Neither operation reads private holds or exposes private diagnostics.
Success and refusal leave Git, the checkout and host unchanged. Neither takes a lock,
reserves capacity, grants authority, writes a journal or launches a worker.

An ordinary completion needs host approval bound to the project root, phase,
transition and current tip. The transition must record the phase as complete.
Compare a merge with its first parent. A merge cannot renew an existing completion.
A root commit can establish completion but cannot prove a deletion. A topic commit
can also supply the transition if the phase stays complete along every ancestry
path to the tip, including merges. Reopening and restoring invalidates the earlier
proof. Check the roadmap digest at the transition and output pins there and at the tip.

The installed model supplies each operation's conjunction. A schema guard rejects
a missing safety input with `invalid-model`. If an additional slot requirement
alone blocks a phase with free capacity, preview reports `holds=model next=inspect-model`.
