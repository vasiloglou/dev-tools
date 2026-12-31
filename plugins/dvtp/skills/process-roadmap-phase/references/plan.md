# Step 3 — Plan (reference)

Plan runs after the acceptance tests are locked. It turns the red tests into an ordered set of tasks, where every task names the tests it turns green. It needs `phase_status: tests_approved`, or `gaps_found` when writing gap-closure plans.

## 1. Research, only where the plan depends on an unknown

Spawn `dvtp:phase-researcher` subagents (read-only), one topic each. Good topics:

| Topic | Where to look |
|---|---|
| Current behaviour to reuse | The project's source package: the modules listed in **Reuses** and the component index hits |
| Dependency APIs and behaviour | The dependency's source and docs at the pinned version; `docs/components/external/` |

Synthesize the results in `NN-RESEARCH.md` (`templates/RESEARCH.md`): findings with sources (file paths, doc URLs), options, a recommendation, baseline measurements, and open questions marked resolved or deferred. Do not cite academic papers; describe ideas plainly.

## 2. Spikes

Spikes whose verdict changes what the acceptance tests assert already ran in Discuss; their verdicts are LOCKED CX items and Plan does not reopen them. Every other RISKS row this phase owns gets a spike here before the plan relies on it.

- The spike code lives in `.planning/phases/NN-<slug>/spikes/<rk-id>/`, is timeboxed, and is never imported by `src/`.
- The verdict is recorded in NN-RESEARCH.md as **Go**, **Pivot** (with the changed approach) or **Kill** (with evidence).
- A Kill stops the step. Propose a ROADMAP amendment, such as moving the capability or inserting a phase, at a human gate.

## 3. Write the plans

`NN-MM-PLAN.md` from `templates/PLAN.md`. MM is two digits, and plans are ordered by `wave`.

Reuse before build: follow the `components` skill's Consult steps for every capability a task builds. Search the component index by capability (`.venv/bin/python ${CLAUDE_PLUGIN_ROOT}/skills/components/scripts/components_index.py search <verbs>`), read the matching `docs/components/COMPONENTS.md` entries and `docs/components/external/` (the project's dependencies), then any capability list the project keeps (`.devtools/project.md`), and `git grep` on earlier phase branches (`git grep <pattern> <branch> -- <paths>`). Every plan needs a `## Reuse` section with a `searched:` line (queries and sources), an `external:` line (dependency names checked), and a `reuse:` line naming existing component ids or a `new_component: <id> because <reason>` line. `check --plan` enforces this section; `check --all` does not recheck historical plans. `reuse:` may also name a `subsystem.*` id when the plan extends a whole flow. For every component a plan changes, read its `used_by:` (and `graph.md`): those callers go into `read_first`, and their tests into the task's focused test run. A plan that adds a module also adds or extends its component entry (`components` Update); a plan that changes the order of an end-to-end flow also updates that subsystem's `flow:`.

**The prove round wins over reuse.** When `prove.md` holds a proven method for a step, the plan implements that method. Existing code is reused only when it does the same thing at about the same cost and time. A same-named, heavier step is not reuse. Every plan task, wave track and coder brief names the `prove.md` section it automates, plus that run's measured cost, time and agent turns as its budget. A plan that automates a step carries `prove_method: <goal id>` and `budget_basis: same-asset | scaled from <goal id> (<formula>)` in its frontmatter: a method-record row measured on a smaller asset is a per-unit rate, never a budget for the larger one. Content the proven run had and the plan drops (an input, a tool, an instruction clause) is listed with a reason. For every plan that carries `prove_method`, write `NN-EVIDENCE/parity/<goal id>.md` before the step's first run, paid or not: inputs, tools, instruction clauses and budget of the proven run and of the automated step side by side, with a reason for every difference; `advance --to implemented` checks that the file exists. A $0 parity check is neither a replay nor a redesign. A wave plan made outside this step still applies this rule before any coder brief goes out.

Required frontmatter keys:
- `phase`, `plan`, `wave`, `depends_on`;
- `requirements[]` (non-empty REQ ids);
- `turns_green[]`: the union of the test ids its tasks claim;
- `manifesto_refs[]` (T ids);
- `skills[]`;
- `migration{shims_added, modules_frozen, modules_deleted}`;
- `golden_impact: none | regenerate(<reason>)`;
- `metrics_expected{}` (mandatory for data phases and numeric exits);
- `llm_dependency: none|fake|replay`;
- `gap_closure: false|true`.

Each task in `<tasks>` has:

| Field | Content |
|---|---|
| `id` | `NN-MM-T<k>` |
| `turns_green` | Locked acceptance test ids, e.g. `tests/acceptance/p01_<slug>/test_<capability>.py::<test>` |
| `unit_tests` | New unit test files written first, e.g. `tests/unit/<package>/test_<topic>.py` |
| `files` | Files created or modified |
| `read_first` | Files to read before editing |
| `action` | What to do, concretely |
| `verify` | A command, e.g. `.venv/bin/pytest tests/unit/<package> -q && .venv/bin/pytest --phase 01 -k <capability>` |
| `acceptance` | Checkable statements (grep-able or test-backed) |
| `type` | `auto`, `checkpoint:decision` or `checkpoint:human-verify` |

### Objective declarations and proof

Put one unfenced `dvt-objectives` line in `NN-CONTEXT.md` at column one. Record the source revision and verbatim nonblank clauses. Map every clause to at least one outcome with a unique stable ID. Use `phase-1` for `01` and `phase-1.1` for `01.1`. Use exactly the fields shown.

```text
dvt-objectives {"version":1,"revision":"owner-request-1","clauses":{"c2":"Parallelize comparisons"},"outcomes":[{"id":"comparisons","clause":"c2","phase":"phase-1","behavior":"Run comparisons concurrently","kind":"live-overlap","observations":["stage","work-ids","nonempty","intervals","common-clock","positive-overlap","outputs"]}]}
```

The [offline benchmark](https://github.com/vasiloglou/dev-tools/issues/323) timed comparisons without showing overlap. Give proposals and comparisons separate outcomes if both must run in parallel. Use `live-overlap` with all seven observations above for each such stage. For a real write use `live-effect` with `effect` and `outputs`. Require readback and exact contents even when a dry run exits 0.

**Proof commands.** Put one unfenced `dvt-proof` line at column one in each
plan owning outcomes. Use version 2 with one row per assigned outcome
across the set. Copy `id`, `phase`, `kind` and `observations` from the approved
`dvt-objectives` version 1. Add the plan's `requirement`, implementation
`path`, Python `entry` and exact task `verify` command as `command`.
Use only the fields shown. List the requirement in the same plan's
`requirements` and cover the repository-relative path in task `files`.
Match the [observation sets](#record-objective-results) in any order without
duplicates. Use `dependency-allowed` only if the clause permits serial work.

```text
dvt-proof {"version":2,"rows":[{"id":"comparisons","phase":"phase-1","kind":"live-overlap","path":"src/scan.py","entry":"comparisons","requirement":"REQ-CORE-001","command":"python tests/check_stages.py","observations":["stage","work-ids","nonempty","intervals","common-clock","positive-overlap","outputs"]}]}
```

For overlap, require two distinct nonempty work items per stage, start and
finish times on one clock, positive overlap and checked outputs. The plan
gate checks declared intent only. Report missing outcomes or proof and
refer ambiguities to the owner.

In [#323](https://github.com/vasiloglou/dev-tools/issues/323) simulated
comparisons labeled live could satisfy a timer. Choose the qualified name
of the function doing the work in that file, such as `comparisons` in
`src/scan.py` or `Scanner.comparisons` for a method. A wrapper taking the
operation as an argument is wrong because it also runs substitutes.
Have the independent reviewer compare the entry with the requested behavior.

Match the command in the same plan. Trim outer spaces and tabs per line and remove one optional
bullet (`-`, `*` or `+` followed by spaces or tabs). A nonempty line without
backticks binds as a whole. Otherwise wrap each nonempty command in one or
two matching backticks with no internal backticks. Each quoted command may
start with `Run ` outside the quotes. Join commands with ` and ` or `, then `.
After the final closing backtick, stop or add either a period or
` and expect ` followed by nonempty output text. Use spaces or tabs for
separators and keep the literal `and expect`. Other prose invalidates the
quoted sequence.

```text
Run `./scripts/check_stages.sh`, then ``pytest tests/test_stages.py -q`` and expect `2 passed`
```

Keep `./scripts/check_stages.sh` exactly, including `./`. The second command
is `pytest tests/test_stages.py -q`. The quoted `2 passed` is expected output.

**Coverage at approval.** Run `phase_tool.py check --plan PATH` on each plan
and `phase_tool.py check --plans NN` on the full set. A single plan can be
valid while a retained test has no claimant. For `mvp_version: 1`,
`advance --to plan_approved` checks the set again, including after gaps.
Repair every issue before approval. A DEC cannot waive missing coverage.
Unmarked historical phases keep their advisory check.

At gap approval, keep the original prototype if wave 1 has an admission,
acceptance or integration result, including a retry. Restore missing
evidence before continuing. A genuinely unstarted plan can still change.
Put additions after the accepted waves.

Keep one nonempty Traceability table in NN-TESTS.md. Put test IDs in
backticks in the test column. A bare filename uses `test_dir`. Give every
`contract` case a task with a `turns_green` claim, including each parameter
listed in the table. A `guard` needs no task. Check retained criteria against
the table yourself. The command reads declared IDs, requires a task and
phase requirements in every plan, checks requirement coverage and requires
a verification command per task. The following issues also block approval.

- A `depends_on` entry names an unknown plan, forms a loop or points to a later wave.
- A plan lacks a positive integer `wave`.
- The frontmatter `turns_green` differs from the task claims, comparing parameterized tests by name.
- Two plans in one wave name the same file without an ordering dependency.

Two entries name the same file when they are the same path, when one is a folder (ending in `/`) that holds the other, or when a pattern with `*` matches the other. Two patterns, or a pattern and a folder, count when the text before the first `*` of one starts the other's, so a pair that never meets can be listed. A shared generated file is not listed: the component index, the capabilities file, anything under the planning folder, and what the project names in the `shared_files` setting of `phase_tool.settings.json`. To clear a line, name the files more exactly, add the `depends_on` edge, move one plan to a later wave, or put a generated file under `shared_files`. One warning, which fails nothing: a wave with more plans that can start at once than `coder_pool.py show` gives as `effective_tracks` on this machine. A plan's id is the `NN-MM` its file name starts with; `depends_on` may write it in full, as `MM`, or as the file name.

### 3.1 Parallel tracks

Plan for parallelism explicitly. A strictly sequential chain is the most expensive shape a phase can have.
- **Tracks.** Group the work into tracks that touch disjoint files and do not consume each other's outputs. Give each plan a `wave`. Plans in the same wave with no `depends_on` edge between them run in parallel worktrees. `check --plans NN` lists two such plans that name the same file.
- **Split to parallelise.** When a plan mixes a critical-path part with a leaf part, such as a skill, docs, a catalog, or a tool that only needs an earlier plan's data format, split the leaf part into its own plan so it can start earlier.
- **Shared files.** When two tracks must both touch a shared generated file such as a generated index, name the file in both plans and regenerate it after the merge. Do not serialise the tracks for it.
- **Track cap.** A wave never has more parallel tracks than the developer's `effective_tracks` (`implement.md` §1.1; team default 4). Extra independent work goes to the next wave. Implement re-resolves the pool and never runs more tracks than its own cap, so a plan stays valid for any developer.
- **Show the waves.** The plan gate shows the waves and tracks, and the cap they were planned for. Record the owner or delegated ruling on the parallel shape together with the plans. Dispatch still needs the applicable authorization.

### 3.2 Multiscale MVP

- Use `NN-01` in wave 1 for the smallest public result on the asset and metric in `prove.md`. Set one frontmatter field such as `mvp_case: tests/acceptance/p01_scan/test_scan.py::test_lists_files`. Name the exact locked contract node, including any parameter, and claim it in a task of that plan.
- Only independent leaves such as documentation or a catalogue may share wave 1. They have disjoint files, no dependency on the prototype and no product test claims. Keep every later product change in a later wave.
- Show the example at the first checkpoint. On a miss, report the blocker and smallest recovery. Once the case succeeds, choose the smallest ready approved addition and preserve the original example. Keep deferred work and its destination in the plan. Changing a required outcome needs an owner ruling.
- A task should normally land within one to two hours.

Before approving a new plan set, run the delivered `phase_tool.py adoption`
and show the mode and source. GND-first defaults to Native before the first
commit and Incremental thereafter. Legacy requires an explicit selection.
Preview overrides with `adoption --preview incremental` or `--preview native`.
Use the **GND-first** route below for the first example. Review the named
decisions, first consumer, input baseline and application action with the
owner. On resume or gap-plan reapproval, retain the original selection.

For Incremental, Native or a Legacy phase selecting prerequisite checks, put the complete
`dvt-prerequisites` declaration in `NN-CONTEXT.md` using
`${CLAUDE_PLUGIN_ROOT}/skills/components/references/rules.md`. Before approving the plans,
run this check from the project root.

```sh
"${CLAUDE_PLUGIN_ROOT}/bin/dvt-python" "${CLAUDE_PLUGIN_ROOT}/skills/process-phase/scripts/phase_tool.py" check --prerequisites --phase NN
```

Defer an unsupported edge or supply bound evidence and recheck.

### 3.3 Retain a comparison

Give each obligation one stable ID across the phase's plans. Name the
producing phase and first mandatory consumer by phase ID or give a
deferral destination. Mark work outside the grant explicitly.
Give each plan one estimate of added lines using integer [low, high]
ranges. Time budgets and per-round limits stay independent. For example,

```text
dvt-obligation {"id":"list","producer":"01","consumer":"01"}
dvt-obligation {"id":"report","producer":"01","consumer":"02","scope":"outside"}
dvt-obligation {"id":"csv","defer":"phase 03"}
dvt-estimate {"source":[20,40],"tests":[10,30],"fixtures":[0,0],"generated":[0,0]}
```

At each retained draft, review and gap amendment run from the project root

```sh
"${CLAUDE_PLUGIN_ROOT}/bin/dvt-python" "${CLAUDE_PLUGIN_ROOT}/skills/process-phase/scripts/phase_tool.py" status --planning --phase NN --format json
```

Check `ok` even on exit 0. Compare `data.planning_growth.items.plan`
(the whole set) and each filename. Cite `initial` (first retained Git
bytes), `previous` (last distinct version on first-parent history) and
`current` (worktree) by revision and SHA-256. Keep new, empty, missing
or unknown baselines explicit. Count whitespace-separated words including
Markdown, distinct IDs, verify lines and gate table rows including those
under Verification, Validation or Gates. Count each file separately and
sum the results. Include fenced examples in word counts and digests.
Ignore headings, gates and declarations inside backtick or tilde fences.
Start a declaration in column one with `dvt-obligation` or `dvt-estimate`,
a space and one JSON object. Reserve those prefixes for declarations.
Keep IDs unique across files.

Compare `changes` against both baselines for additions, cuts, deferral
targets and transfers. Assigning a deferred ID to a producer counts as a
transfer. Explain each `early` producer or move its work to its first consumer.

Inspect word growth above 25% from a positive baseline and three or more
distinct transfers to a phase. For 200 → 225 → 250 words neither comparison
warns. At 251 only `initial` warns. Record the explanation outside the plans.
`owner_required` flags explicit outside scope. Seek the owner's ruling for
any work beyond the grant regardless of size. Warnings cannot approve or
block work. Retain every existing plan check and review stop.

## 4. Constitution check

Check each plan against the manifesto's theses and the software contract. Fail the plan if any of these holds:

| Violation | Thesis / rule |
|---|---|
| A locked acceptance test is modified | tests are the phase contract |
| A project invariant is broken | `.devtools/project.md` |

Every touched legacy module (see **Reuses**) needs a MIGRATION row and a strategy: keep, shim, freeze or move.

## 5. Plan review and gate

Plan only tasks that serve the MVP direction. Before review,
compare a real choice with the simplest approach that meets the same locked
criteria. Skip the comparison if only one approach fits. Prefer the simpler
one unless a requirement or demonstrated cost rules it out. Explain the
choice at the existing gate within the owner's delegation.

Compare the verbatim clauses in `NN-CONTEXT.md` with the original request at
the recorded revision. Trace each requested stage to an outcome, plan and
proof. Ask the owner to resolve omissions or ambiguity before approval.

Delegated approval and legacy migration require independent plan review.
If the owner has not selected the round or authorized the reviewer, packet
and cost, hold the gate. `auto=true` grants no launch or spending permission.
For a selected round put this unfenced line only in `NN-01-PLAN.md` with
the actual driver. Commit the context and all plans before review. A Codex
driver uses Claude as the independent reviewer and a Claude driver uses Codex.

```text
dvt-plan-review {"driver":"codex","decision":"owner selected","rounds":[1]}
```

Use `review_tool.py brief` with `--subject plan` and one `--file` per plan in
filename order. Have a reviewer independent of the driver compare the brief's
verbatim clauses with the original at that revision and check every requested
stage and its proposed proof. Retain `NN-EVIDENCE/reviews/plan-r1`, including the completed
reply and each seat's classifications before editing. Use the shared plan
round rules in `review-convergence.md`. Retain history through gaps. For a
repair, commit `dvt-plan-delta` in `NN-EVIDENCE/plan-ruling.md` with both
plan-set digests and the owner's reason. Keep that regular file unchanged
in the index and working tree at approval. A Full panel counts once. Even in
auto mode another round requires explicit owner selection, remaining budget,
a stop criterion and sufficient evidence that no stop has fired.

For every delegated plan approval, including after gaps, complete the
independent comparison first. Preserve all prior notes. Alongside the gate
notes in item 4, append this unfenced line at column one in
`NN-DISCUSSION-LOG.md` and commit it before advancing to `plan_approved`.
Use the actual unpadded phase ID. Prose alone cannot record delegation.

```text
dvt-decision {"phase":"phase-1","scope":"plan","decision":"delegated (auto=true) approved","auto":true}
```

For manual approval only, when no review is required, selected or previously
recorded and this phase has no prior delegation, ask the owner to confirm the
comparison explicitly. Record their words and all gate notes first. End
`NN-DISCUSSION-LOG.md` with an unfenced `dvt-decision` at column one on the
last nonblank line. Use exactly six fields for the first approval and every
reapproval. Before the gate, commit both the decision and the matching
`objective-source` row in the planning root's `DECISIONS.md`. Match the
unique DEC ID, unpadded phase and objective digest to the last such row
for this phase in file order. For `objectives_sha256`, hash the exact UTF-8
`dvt-objectives` line including its prefix and excluding its line ending.

For the Discuss example, replace `REPLACE_WITH_PLAN_SET_SHA256` with the
digest printed by the calculation below.

```text
dvt-decision {"phase":"phase-1","scope":"objective-source","decision":"owner approved","objectives_sha256":"21f1d5655fd79908e1345a92b8c60055e27ef40f9e75cc084e30ea58ebf86e67","dec":"DEC-007","plans_sha256":"REPLACE_WITH_PLAN_SET_SHA256"}
```

```text
| DEC-007 | 2026-12-29 | objective-source phase-1 21f1d5655fd79908e1345a92b8c60055e27ef40f9e75cc084e30ea58ebf86e67 | Confirmed comparisons against the request | owner approved |
```

Before first plan approval, if the draft declaration changes, repeat the
comparison and obtain fresh owner confirmation. Keep earlier owner rows
for different digests and all prior notes. Append a new row with a fresh
DEC ID and a matching final note. Never duplicate a phase and digest or
fall back to an earlier match when the latest row is stale.

Compute `plans_sha256` in the phase directory. Replace `01` with the phase
number as written in the filenames. Map every current `NN-*-PLAN.md`
basename to the lowercase SHA-256 hex digest of its raw bytes. Hash only
this map, with sorted keys, Python's default JSON separators and escaping,
and UTF-8 without a trailing newline.

```python
import hashlib
import json
from pathlib import Path

files = {p.name: hashlib.sha256(p.read_bytes()).hexdigest()
         for p in Path(".").glob("01-*-PLAN.md")}
plans_sha256 = hashlib.sha256(json.dumps(files, sort_keys=True).encode()).hexdigest()
print(plans_sha256)
```

At first manual approval and every manual reapproval, including after
`gaps_found`, recompute `plans_sha256` and check all six fields. If nothing
changed and the gate remains eligible for manual confirmation, you may
reuse an exact match still on the last nonblank line. Never reuse it for
delegation or review.

If the plan set changes, including additions, removals or renames before
first approval, have the owner compare the revised set with the request
again. Obtain renewed explicit owner confirmation and append a new final
six-field decision after all other notes. Reuse the DEC row for an
unchanged objective declaration.

An earlier personal confirmation cannot authorize delegated reapproval.
Require independent plan review of the current set under delegation.

Only the owner can confirm. A prior delegated `dvt-decision` for this phase
still requires independent plan review after `auto=false`. Every delegated
DEC row requires that review unless it is an exact recognized tool marker
for another subject (such as `hook-exception 01`) or clearly selects only
other phases. This includes vague or apparently unrelated prose. Preserve
earlier review selections and evidence through gaps.
Preserve the first approved declaration byte for byte through gaps and
wave starts. Leave completed history intact.

Manual `objective-source` confirmation cannot change owner intent. At
`gaps_found`, obtain a separate explicit owner ruling per changed outcome.
Before reapproval commit one unique `DEC-NNN` row per change in the planning
root's `DECISIONS.md`. Use successive plan-set SHA-256 digests for OLD and
NEW, including any bound prerequisite selection. Copy exact behavior text,
using `absent` for an addition's old value or `removed` for a deletion.

`| DEC-009 | 2026-12-30 | objective-change comparisons OLD NEW | old: Run comparisons concurrently -> new: removed | owner approved |`

Keep the original approval and each intervening row intact. Reapprove the
whole set and require current proof and results before deferrals.

Within the auto grant and budget, repair missing evidence, reverify and
repeat required reviews through local close without another owner prompt
or wait. No grant or review exception changes the request.

1. Run `phase_tool.py check --plan <file>` for every plan (deterministic).
2. Check coverage and scope in the current session. Confirm that every contract test has a claimant, that plans sharing a wave keep their work separate and that tasks respect LOCKED CX decisions. List every affected test file in `files`. If the project keeps plan rules (`"about": "plans"` in `rules.json`) and the owner requested the trial check, run `${CLAUDE_PLUGIN_ROOT}/bin/dvt-python ${CLAUDE_PLUGIN_ROOT}/skills/components/scripts/rules_check.py check --phase NN`. It needs GND and prints `skip:` without it. Use focused TDD and one final full regression without repeated evidence reviews.
3. **Gap closure** (`gap_closure: true`): the plan lists every open G-id from NN-VERIFICATION.md with a disposition `fix | DEC | logged`. No code changes while `phase_status` is `gaps_found` until this plan is approved.
4. Show the owner waves, tasks, `turns_green` coverage and prototype verdicts per goal. Wait for manual approval or record delegated approval after independent review. In `NN-DISCUSSION-LOG.md` record the owner's instruction, phase, permissions, current mode and ruling with the plan revision or digest. Record `auto=true` for delegation and append `auto=false` only on an actual return to manual control. Preserve prior entries and keep the decision register consistent. Commit the log and any confirmation row before advancing.

```bash
${CLAUDE_PLUGIN_ROOT}/bin/dvt-python ${CLAUDE_PLUGIN_ROOT}/skills/process-phase/scripts/phase_tool.py advance --phase NN --to plan_approved
git add .planning/phases/NN-<slug>/ .planning/STATE.md .planning/ROADMAP.md
git commit -m "docs(NN): plan phase (M plans)"
```

A relock needed by a plan is its own `test(NN): re-lock …` commit, never bundled into `feat`.

When the component index requires searches, put receipt ids in the plan's `searched:` line, separated by spaces or commas. The plan check looks up each id under the index's receipts directory.

## Checking proposed additions

Declare each new module and substantive function under its task. For example,
`- **adds:** [{"target":"src/jobs.py","symbol":"submit"}]`.
A new Python module under a configured source root also needs a module row
without a symbol. Under `## Reuse`, include one JSON object per capability.

```text
capability: {"task":"01-01-T1","target":"src/jobs.py","symbol":"submit","candidate":"src/queue.py","line":21,"verdict":"reuses"}
capability: {"task":"01-01-T1","target":"src/jobs.py","candidate":null,"search":"queue submit module","verdict":"new because jobs own the scheduling policy"}
```

Use `moves`, `reuses`, or `new because <reason>`. Inspect the definition in the
Git revision saved at tests_approved. A future producer can be named by plan,
task, target and optional symbol in a candidate object if it belongs to a
transitive prerequisite in an earlier wave. Omit line for future producers.

To add a plan after the plan set was approved, run
`phase_tool.py advance --to gaps_found` from `plan_approved`. This transition
can be used before a verification report exists. Keep approved plans in place
and put the new plans in waves after any accepted waves. Register each new
plan against the full reachable commit it will build on, then use the plan
gate above to approve and commit the updated plan set before dispatch.

For a project upgraded at tests_approved run `phase_tool.py dedup-init NN`.
For a legacy phase at gaps_found use `dedup-init NN --approved-rev COMMIT`
with the full reachable commit containing the approved plans. For each new
or changed gap plan run `dedup-init NN --gap-plan NN-MM --base COMMIT`.
Commit the phase contract, plan and acceptance receipts with the planning
state. Run `check --plan PATH` before requesting approval.

## Record objective results

Use this procedure only for active objective bindings. For unbound legacy
work, skip the standalone check. Completion requires committed `STATE.md`
history showing this phase active under its pre-upgrade approval at
`plan_approved`, `implemented` or `verified`. A plan set requires a committed
`plan_approved` with the matching plan-set pointer for the current cycle.
The matching manifest may land later. A local `verified` edit alone cannot
establish approval. If the gate requests committed history, restore the
original approval commits or migrate with `dvt-objectives`, `dvt-proof`,
independent plan review and a new committed plan approval.

Renew active version 1 proofs with version 2 before collecting evidence.
Completed version 1 history replays under its original protocol. Leave its
proofs, reports and approvals intact.

### Choose the tested commit

Use the approved branch and the project's planning root. Keep the pinned
GND executable on PATH. Commit the implementation, tests, index updates
and all other inputs first. Use ordinary tracked files with no links.
Keep the index identical to Git. The worktree may differ only by Git's
configured exact LF-to-CRLF expansion. Retain the plan hashes recorded
from the checkout at approval.
Keep run logs outside the checkout. Keep private traces outside Git.

- Roadmap. Preserve the plan set, manifest and `STATE.md` bindings. Keep
  the approved `NN-CONTEXT.md` bytes intact. You may append wave notes
  and commit them before testing. Later edits require a fresh run.
  The check accepts an active phase at `plan_approved`,
  `implemented` or `verified`. For completion, finish the usual verification
  report and commit the transition to `verified` before the final run.
  Use `phases/NN-slug/NN-EVIDENCE/objective-results.json`.
- Milestone. Use the active `milestone-phase/3` approval after the latest
  start checkpoint and before the numbered phase record. Preserve the plan,
  spec and receipt including both declaration digests. Use
  `milestones/NAME/evidence/phase-N/objective-results.json`.

From the project root run `phase_tool.py observe --phase NN [--milestone NAME] [--timeout SECONDS]`
with the installed launcher. Use the milestone option only for a native
milestone. For example, choose the applicable command below.

```sh
"${CLAUDE_PLUGIN_ROOT}/bin/dvt-python" "${CLAUDE_PLUGIN_ROOT}/skills/process-phase/scripts/phase_tool.py" observe --phase 01
"${CLAUDE_PLUGIN_ROOT}/bin/dvt-python" "${CLAUDE_PLUGIN_ROOT}/skills/process-phase/scripts/phase_tool.py" observe --phase 01 --milestone reader
```

Only `observe` executes the approved objective commands. It runs each distinct
command once without a shell, with a 300-second timeout per command by default.
Use Python 3.11 or newer with `sitecustomize` enabled. Leave the checkout clean.
Save the JSON response outside the project. Check `ok` and use the entire
`data` object as the witness. It contains the full tested commit ID in `head`
and a `commands` array with each command, exit, untrimmed stdout in `output`
and completed calls by path, entry, process, thread, start and finish.
Keep the actual output for independent comparison.
If review applies, have the reviewer inspect the full diff at this clean
commit against the approved base. Keep earlier rounds in order.

### Write the report

Use one UTF-8 JSON object with exactly the fields below. Reject duplicate
keys and extra fields. Use nonblank strings without NUL for names and reasons.
For every `*_sha256` use 64 lowercase hex digits from SHA-256 of the exact
bytes, for example `hashlib.sha256(data).hexdigest()`. Preserve any final
newline in file and payload bytes.

- `version` is the integer `2`. Set `witness` to the saved `data` object
  unchanged and `head` to its tested commit ID.
- `objectives_sha256` hashes the entire approved unfenced `dvt-objectives`
  line in the roadmap context or milestone plan. Include the label and
  every space in UTF-8. Exclude the line ending. Reserializing JSON can
  change this digest. Match the saved objective binding.
- `rows` is an array with one object per outcome assigned to this phase.
  Omit other phases. Order is immaterial. A phase with no assigned outcomes
  can omit the report.

For each row copy only `id`, `phase`, `kind`, `path` and `command` from
the corresponding approved `dvt-proof` row. Keep the exact command and
repository-relative path. Phase `01` uses `phase-1`. Add these fields.

- `stage` equals `id`. Set `mode` to `"live"` only for real execution.
  Record `exit` as integer `0` only if the command exited 0.
- `implementation_sha256` hashes the nonempty Git blob contents at
  `head` for `path`. For example, hash the bytes returned by
  `subprocess.check_output(["git", "cat-file", "blob", f"{head}:{path}"])`.
  The Git object ID and mode must remain unchanged through verification.
- `items` is an array of observations in any order. Each has a `work` ID,
  `input_sha256` for the actual nonempty input, `expected_sha256` for the
  independently expected bytes and `output_sha256` for the actual output.
  Assert equality of expected and actual nonempty bytes for every item
  (`outputs`). Never reuse an item from another outcome.
- For every item, including an effect, set `clock` to `"monotonic_ns"`.
  Take integer `start` and `finish` readings with `time.monotonic_ns()`
  around the operation. Each interval must contain a distinct completed
  call to the approved entry from that command. Exceptions do not count.
  The checker derives `execution` from the witness for `evidence_sufficient`.
  Leave it out of the declared observation lists.

**Live overlap.** For `live-overlap`, collect at least two items in each
`stage`. Use distinct `work` values (`work-ids`) and distinct nonempty
input digests (`nonempty`). On the common clock the witnessed calls must
satisfy `max(starts) < min(finishes)` (`positive-overlap`). Touching
endpoints or overlapping worker intervals alone leave the outcome pending.

For example, run `python tests/check_stages.py` against `src/scan.py`.
Start workers `left` and `right` with bytes `alpha` and `zulu`. Place a
barrier inside each entry so both calls are active together. Check proposals
against `proposal:ALPHA` and `proposal:ZULU`. Repeat with the real comparator
and check `lower` and `higher`. Keep separate rows and intervals for
`proposals` and `comparisons` even when one command exercises both.

**Dependency.** An unconditional request such as “Parallelize comparisons”
requires positive overlap even if one item consumes another's output.
Only use the serial alternative when the original clause explicitly allows
it, for example “Parallelize comparisons unless one comparison must consume
the previous verdict.” Before approval, add `dependency-allowed` to
`observations` in both the `dvt-objectives` outcome and its `dvt-proof` row.
Mirror the exact observation set in both lists, without duplicates or extras.
For `live-overlap` keep `stage`, `work-ids`, `nonempty`, `intervals`,
`common-clock`, `positive-overlap` and `outputs` even with this permission.
For `live-effect` use only `effect` and `outputs`.
Check the wording at review. The checker reads the declarations.

For actual overlap omit `constraint`. For a permitted serial dependency,
record exactly two items and add `constraint` to the result row with
exactly these three fields.

```json
{"reason":"Compare the previous verdict against the pivot","producer":"left","consumer":"right"}
```

Identify both items by distinct `work` IDs. The witnessed producer call must
finish by the consumer call's start. Its `output_sha256` must equal the consumer's
`input_sha256`. For example, compare `zulu` to get `higher`, then compare
`higher` to get `lower`. Check both outputs independently. The ordered
link can satisfy only the overlap requirement for this permitted case.

**Live effect.** For `live-effect` use exactly one item. Add only
`readback_sha256` to the seven common item fields. Exercise the production
path and read back the actual bytes (`effect`). For example, write the report
for `alpha`, reopen the file and compare its contents with `report:alpha`.
The readback, output and expected digests must agree. Require one witnessed
call within the interval and omit `constraint`. A preview cannot prove the effect.

For example, if the approved command emits a JSON object keyed by stage
with these item arrays, assemble the report from its captured output.
Here `proof_rows` contains this phase's approved rows, `source_line` is the exact
declaration without its line ending and `response` is the decoded observe reply.

```python
import hashlib
import json
import subprocess

assert response["ok"]
witness = response["data"]
head = witness["head"]
runs = {run["command"]: run for run in witness["commands"]}
rows = []
for proof in proof_rows:
    row = {k: proof[k] for k in ("id", "phase", "kind", "path", "command")}
    data = subprocess.check_output(["git", "cat-file", "blob", head + ":" + row["path"]])
    run = runs[row["command"]]
    observed = json.loads(run["output"])
    row.update(stage=row["id"], mode="live", exit=run["exit"],
               implementation_sha256=hashlib.sha256(data).hexdigest(),
               items=observed[row["id"]])
    rows.append(row)
report = dict(version=2, head=head, witness=witness, rows=rows,
              objectives_sha256=hashlib.sha256(source_line.encode("utf-8")).hexdigest())
report_path.write_text(json.dumps(report) + "\n", encoding="utf-8")
```

Use this example only for confirmed live execution with no dependency.
Set `report_path` to the appropriate path above as a `pathlib.Path`.

### Commit and check

Without `verification.json`, commit only `objective-results.json` directly
on the tested commit. That commit must be the evidence commit's sole parent.
This suffices for the objective check and for the objective part of roadmap
completion without a verification selection. Omit `verification.json` on
that route. The usual roadmap gates still apply.

Milestone attestation always requires `verification.json` beside the report.
Roadmap completion requires it when the planning root has a committed
`NN-DVT-VERIFICATION.json` selection. Preserve that selection. A report-only
check can run before attestation but cannot discharge selected verification.

- Use the same `head` in both files. Set `approval_sha256` in
  `verification.json` from the committed bytes of `notes/phase-N-approval.json`
  or the roadmap selection. Include every proof command in the selection.
  In `gates` give each distinct selected command once with `command`, integer
  `exit` 0 and nonempty actual `output`. Include the roadmap regression.
  Follow the verification contract for `slow`, `refactoring` and `round`.
- Commit both results and the required final review round together on the
  tested commit. The reader also accepts a linear sequence from that commit
  with each path changed only once. If the report is already committed
  directly on the tested parent, leave it intact when adding verification.
  Only the two results and selected final round files may change. No empty
  commits, merges, unrelated changes or reverts may intervene.
- Keep the latest authorized round under milestone `notes/reviews/phase-N-rK`
  or roadmap `NN-EVIDENCE/reviews/phase-NN-rK`. Retain `brief.json`, `BRIEF.md`,
  `diff.patch`, `review.md`, `FINDINGS.md` and applicable `run.json` or
  `panel-round.json`. Use null for an unselected roadmap round unless policy
  requires a panel. Keep private logs and driver journals out of the report.

From the project root choose one read-only check for the committed evidence.
These examples use phase 01 and milestone `reader`. Use the installed plugin
root for the current client.

```sh
"${CLAUDE_PLUGIN_ROOT}/bin/dvt-python" "${CLAUDE_PLUGIN_ROOT}/skills/process-phase/scripts/phase_tool.py" --format json check --objective-evidence --phase 01
"${CLAUDE_PLUGIN_ROOT}/bin/dvt-python" "${CLAUDE_PLUGIN_ROOT}/skills/process-phase/scripts/phase_tool.py" --format json check --objective-evidence --phase 01 --milestone reader
```

Exit 0 returns all assigned IDs sorted in `data.outcomes`. The sorted subset
in `data.constrained` identifies accepted serial dependencies. Among
`live-overlap` outcomes, only IDs outside that subset showed positive
overlap. A `live-effect` ID says nothing about timing.

**Limits.** Status, check, attest, complete and replay never execute the
objective commands. A committed witness can be edited by hand.
A stub inside the entry still counts as a call. Code that forges the
entry's file path and qualified name also counts. Only the outermost
call to the same entry on a stack counts. If the entry starts a worker
that calls it again, both calls count.

The reporter sets each item's time window. A real call elsewhere in the
same command can fall inside that window and back a simulated item.
Give each objective command only the work it proves.
The independent reviewer checks the entry, item windows, inputs, outputs
and readback. They verify that the command runs only the claimed work.
They can repeat `observe` on the clean tested commit.

On exit 1 with `EVIDENCE`, report the pending outcome and missing proof.
Inspect the named binding or item. Restore any accidental checkout drift.
For changed work, commit repairs and any prior findings ledger before testing
a fresh clean commit. Collect fresh results and obtain the next required
authorized review. Repeat the check. Preserve accepted evidence. A dependency,
review exception or deferral cannot waive scope. Keep changed behavior
pending for an explicit owner ruling.

Roadmap `complete --phase 01` checks objectives before deferrals even without
a selection. For selected verification supply the required harness and any
selected private check. Commit the returned attestation with the state
transition. Use `evidence-check --phase 01` to replay selected verification.

For milestones follow the native `milestone attest` procedure. Cite every
returned evidence path including the report, copy gate results and the
refactoring rationale, and commit the attestation with the numbered record
directly on the verified evidence commit. Run `milestone complete` for that
unit. Replay checks the retained public bytes against the attestation.
Changing a retained report breaks replay.
