# Would another warning help?

Use this optional shadow experiment only on explicit request. A correct
direction at integration and an accurately anticipated repair answer
different questions. Test both before proposing any visible comparison.
Synthetic cases test the measurement. Model benefit remains unproven.

## Register before observing

1. The owner retains the decision. No live calls or spend are authorized
   here. For a future trial get separate approval and name the consenting
   projects, operator, independent evaluator, access policy, model, fixed
   prompt and method version. Register an input limit per call, price
   ceiling and total currency cap before any transfer. Stop on a privacy
   or budget breach. Never retry a failed call.
2. Preselect the next ten eligible multi-plan roadmap waves in those
   projects. Keep a stable project alias. Count only the first working
   admission per project, phase and wave. Record exclusions, restarts and
   the original attempt even when it fails. Take at most three independent
   no-tool calls per wave, 30 total. Keep all three slots. Do not replace
   an incomplete wave with a convenient result.
3. Before dispatch the operator checks the [preview](../SKILL.md) against
   the admission and freezes the packet, rule witnesses and their possible
   repair keys. Keep both preview and forecasts hidden from the supervisor
   and workers throughout. They use the usual checks. An independent
   custodian keeps the ordered packet register and all pins in restricted
   storage separate from submissions. Use separate access controls for
   outcomes, private forecasts and cost logs. Keep them outside Git.
4. Register the response format below with the fixed question. Give each
   forecaster just the approved packet and its call number.
   No tools, prior answers, later plans, keys, outcomes or review findings.
   Screen every field for disclosure first. An allowlist cannot detect a
   clue or secret in a file name. Keep call metadata, failures, tokens,
   elapsed time, actual charges and review minutes separately, even for
   abstentions. Never publish raw submissions or infer savings.
5. Preserve the first assembled candidate and labeled tips before repairs.
   Run the [comparison](../SKILL.md#compare-the-first-candidate-or-a-repair)
   on that attempt. Pin the first outcome separately. Save later changes,
   reader tests and findings as independent evidence. Before revealing
   predictions freeze the event key and witness mapping. Have an evaluator
   blind to the arm check shuffled claims against documented amendments,
   duplication findings, refusals, gaps or reader failures. A second
   adjudicator resolves disputes. Pin the resulting repair ledger before
   scoring. Keep evidence, ties and unresolved cases for inspection.

These are manual controls. SHA-256 checks integrity only. It cannot hide
answers, establish authorship or chronology, verify consent or prove that
a projection, adjudication or first-attempt label was truthful. Never
recompute a missing pin from a submission at evaluation time.

## Run locally

In Claude Code select `/dvtp:dependency-exposure` or
`/dvtm:dependency-exposure` for the saved provider. In Codex use the
skill picker to select `dependency-exposure` from that provider.
Keep the skill's roadmap
guard and current harness. For sync, select the delivered skill by name
and find its directory by source in `.devtools-receipt.json` after a
rename. Confirm the roadmap preview works with that delivery. A conflict
or saved milestone ends this experiment. The standalone helper reads
only stdin and does not check project settings or grant permissions.

Set `skill` to the directory containing this skill's SKILL.md. In Claude
Code with a plugin use `skill="${CLAUDE_PLUGIN_ROOT}/skills/dependency-exposure"`.
In Codex substitute the actual installed directory. Use Python 3.11 or newer.
Each command takes one JSON object and prints one JSON object. Run each in
the corresponding operator or evaluator environment with private inputs.

```sh
tool="$skill/scripts/partition_forecast.py"
python3 -I -S -B "$tool" packet < registration.json
python3 -I -S -B "$tool" seal < one-call.json
python3 -I -S -B "$tool" score < attempt.json
python3 -I -S -B "$tool" decision < sample.json
```

Exit 0 includes abstention, recorded loss, an inconclusive result and a
stop decision. Exit 2 means invalid or unbound input. Fix the source or
report missing evidence. Never substitute a later candidate. All fields
below are required. Reject extra or duplicate keys. Use lowercase hex.
To pin any object, hash its sorted Python JSON with two-space indentation,
default ASCII escaping and one final newline. This also matches preview
`input_id`. For example, hash a private snapshot object alone with

```sh
python3 -I -S -B -c 'import hashlib,json,sys; print(hashlib.sha256((json.dumps(json.load(sys.stdin),sort_keys=True,indent=2)+"\n").encode()).hexdigest())' < snapshot.json
```

## Packet and calls

- **packet** takes `snapshot` and its independent `snapshot_sha256`.
  In the snapshot set `source` to `synthetic` or `live`, `project` to the
  stable alias, `attempt` to the integration branch, `first_attempt` to
  a boolean, and `input_id` to the preview digest. For `binding` copy
  only `repository`, `base`, `phase`, `wave`, `source_root` and `plans`
  from preview data in their original meaning. Each ordered plan contains
  only `id`, `path` and `sha256`. Use the original repository digest, full
  40 or 64 digit commit ID, phase string, positive integer wave, relative
  source directory or `.`, and unique IDs and plan paths. In `files` map
  exactly those IDs to nonempty arrays of approved relative write scopes.
  Use no raw plan text. Check these manually against the plans.
  For instance, a one-plan map can be `{"02-01":["src/io/"]}`.
  If a plan has no safe context, log the exclusion.
- Save the returned `packet_sha256` and `packet`. The packet contains only
  `snapshot`, `slots` [1, 2, 3], `method` partition-v1 and the fixed `question`.
  Keep the question unchanged across calls.

> Which plans may need a shared primitive, or which role is missing? Suggest a grouping or order with a falsifiable reason. Use no tools. Give at most two risks or abstain.

- **seal** takes both output fields plus `submission`. A successful
  abstention is `{"call":1,"status":"ok","risks":[]}`. Use integer
  slots 1 through 3. For `failed` or `missing` keep the slot with an
  empty array. For `ok` include at most two statements like this one.

```json
{"pair":["02-01","02-02"],"interface":"src/format.py","role":"parser",
 "mechanism":"type_change","reason":"The parser will reject a string ID.",
 "partition":"Agree on the type before splitting the work."}
```

Use two distinct original IDs in producer-to-consumer order or null for
a missing role. Use nonempty printable text without surrounding spaces.
Project aliases, phases and plan IDs start with an ASCII letter or digit
and may also contain dots, dashes and underscores. An attempt also allows
slashes between components. Exclude double dots from attempts. Reject
absolute paths, empty components, dot components, parent traversal,
`.git`, backslashes and colons in paths. A directory scope may end in
a slash. The returned
`sha256` binds the call object containing only `packet_sha256` and
`submission`. Keep its digest separately, indexed by slot.

## Score an attempt

Supply `packet`, `calls` (three call objects in order), `rules`, `first`,
`repairs` and `pins`. The pins object has the other five names with their
independent digests, including a three-element digest array for `calls`.
Each evidence object includes `packet_sha256` and `coverage` (`complete`
or `partial`). Include the following additional fields.

| Object | Fields and meaning |
| --- | --- |
| rules | `prerequisites` and `overlap` are arrays of original plan pairs. Keep only in-roster prerequisites. Overlap expands both ways. In `witnesses` give each preview site's `kind` (read, symbol or import), directed `pair`, `interface` (read path or target), `role` and `mechanism`. Set the last two to null together unless that specific relation supports the anticipated failure. Retain original sites separately. |
| first | `stage` must be first. Give `candidate`, `tracks` mapping every original ID to its tip, and `pairs` from tracked first links. Use full IDs of the base's length. A solo tip is the candidate. With `unknown` coverage use null for all three. |
| repairs | `stage` must be repair. In `events` give `pair`, `interface`, `role`, `mechanism`, a unique `evidence` SHA-256 of the documented event, `verdict` (verified, unverified or disputed) and `second` (null unless a disputed case gets a verified or unverified ruling). Keep one row per exact key. With `unknown` coverage use null for events. |

Read `statuses` and `coverage` first. In `methods`, compare the two
baselines, each rule, their three-rule union, each call, the forecast
vote and the union with that vote. Count each ordered pair once. A vote
needs two different calls. Missing roles add no pairs. Compare hits,
extra alerts and misses with the first integration only. Precision divides
hits by alerts and recall by observed links. Null means unavailable,
including zero denominators. Partial results are confirmed counts only.
Keep missing or failed slots out of any claim of a complete sample.

In `ledger`, find each statement by call and position. Duplicates count
toward statement precision. Event credit requires an exact interface,
role, mechanism and pair (or null) match. Count each verified event once
per method per wave. For forecast credit require two distinct calls
matching that same event, even in the individual call event counts.
An unresolved dispute leaves the attempt incomplete. Unmatched statements
are unknown while repair coverage is incomplete. Subtract the rule union's events for
`incremental_events`. A shared pair alone never verifies a repair.

## Decide without dispatch

Supply `source`, the ordered `packets` array of registered packet hashes,
`waves` containing the corresponding score **inputs**, and booleans
`privacy_breach` and `budget_breach`. Either breach means `stop`. The
helper rechecks all inputs. Use empty arrays for an immediate stop.
Anything short of ten distinct complete eligible waves is `inconclusive`.
Read `issues` for sample_size, repeat, solo, restart or incomplete.
The `calls` counts retain failed and missing slots. Unresolved disputes,
missing evidence and failed calls cannot qualify. For a `measured`
result use the combined counts.

- Revise the rules if the union flags more than half of possible ordered
  pairs or verifies no repairs. Otherwise retain them.
- Drop the model arm below two incremental voted repairs, below one
  third of all statements verified, or with no statements. Equality
  meets the relevant threshold. A `consider` result is advisory.
- Synthetic evidence always leaves benefit unproven. Only a qualifying
  live sample can suggest `seek_owner_review` for a separately approved
  visible comparison. There is no automatic promotion or scheduling.
