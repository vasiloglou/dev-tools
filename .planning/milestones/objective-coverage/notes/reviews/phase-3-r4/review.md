All 263 SHA-256 values in the brief match the files I read.

Serial work can still satisfy a live-overlap outcome without a hand-edited witness and without a stub inside the entry, so I am requesting changes. Two findings were confirmed by running the pure `assign` function in memory on `beast-3` (system Python 3.9.6, module hash `8150057c…3775`, nothing written there). Nothing under review ran on this Mac; everything else is by reading.

## Findings

F1: Nested calls on one thread are scored as positive overlap. `skills/phase/process-phase/scripts/objective_witness.py:195-197` and `:211`; `phase_tool.py:2358-2364` and `:2503`.
- **What is wrong:** `assign` and `witnessed_observations` compare only `start` and `finish`. `witness_calls` records `process` and `thread` but uses them only for the duplicate check. An outer call and the inner call it makes are two distinct completed calls with intersecting intervals.
- **Breaking input:** one `live-overlap` row, two items with window 0–100 on `monotonic_ns`, and witness calls `{process 1, thread 1, 1→10}` and `{process 1, thread 1, 2→3}`.
- **Returned (run):** both calls picked, `positive-overlap = True`. The control with serial calls 1→2 and 3→4 returned `False`.
- **Expected:** no positive overlap, because one thread ran the calls one at a time. The spec's §8 asks to refuse "real calls that ran serially inside overlapping reported intervals".
- **How a truthful `observe` produces it (by reading):** `install` keys active calls by frame (`objective_witness.py:87-89`), so a recursive entry records every level. So does re-entry through a caller-supplied argument: the fixture's own `comparisons(value, barrier)` would nest if `barrier.wait` called `comparisons` again.
- **Consequence:** a single serial run of a recursive or re-entrant entry reaches `evidence_sufficient` for a live-overlap outcome.
- **Direction:** in `start`, note whether an active frame of the same target is an ancestor (`f_back` chain) and keep such calls out of overlap pairs. That still admits coroutines, which the spec includes. Otherwise state it as a third limit that the reviewer checks.

F2: The dependency search does not terminate on valid producer-then-consumer evidence. `objective_witness.py:216-227`, with the fault at `:222-223`.
- **What is wrong:** after fixing a separating point, the consumer is restricted with the overlap predicate `start <= point < finish`. That admits a consumer call that began before the point, so the restricted choices can equal the current ones and `search` recurses on itself.
- **Breaking input:** constraint producer `a`, consumer `b`, both windows 0–100, and calls 0→10, 1→2, 3→4.
- **Returned (run):** `RecursionError: maximum recursion depth exceeded`. The same input without the 0→10 call returned 1→2 then 3→4, ordered.
- **Expected:** producer 1→2, consumer 3→4, dependency observed.
- **Scale (run):** 201 of 1,995 random single-group dependency cases with 2 to 5 calls hit the error, and every one had a valid assignment by brute force. The 2,005 overlap cases had no false positive, false negative or recursion.
- **Consequence:** the outcome stays pending with `maximum recursion depth exceeded` (caught at `phase_tool.py:2763`). The message names neither the entry nor a remedy, as the spec requires for pending outcomes. It fails closed.
- **Direction:** restrict the consumer to `start >= point`. Add a case with a third call in flight across the hand-over.

F3: Hardening, by reading. Two more routes pass that the guide's two limits do not name. `objective_witness.py:195-197` and `:82-85`; limits text at `references/plan.md:626-630`, `skills/milestone/process-phase/SKILL.md:236`, `docs/milestone.html:1155`, `docs/phase.html:931`.
- **Reporter-chosen windows:** item windows come from the report, and any call to the entry anywhere in the command can back any item.
  - Input: take the fixture's `simulated` items and widen `start` and `finish` to span the whole run.
  - Result: they match the real parallel `comparisons` calls made earlier in the same command, and `execution` and `positive-overlap` are recorded for simulated items labeled live.
  - The same holds for a live effect when any test in the command calls the entry once.
  - This follows the spec's letter (one distinct witnessed call inside each item's interval), so it is a limit to state, or items should cite call identities instead of windows.
- **Code identity:** a call is attributed by `co_filename` and `co_qualname` alone.
  - Input: `exec(compile("def comparisons(value, barrier=None): ...", "<absolute path of src/scan.py>", "exec"), ns)` in the test file.
  - Result: `ns["comparisons"]` is recorded as the approved entry without touching the committed file or the witness.
  - This is deliberate forgery, comparable in effort to editing the witness.

F4: Completeness, by reading. The `gaps_found` change has no spec clause and no case I could find. `phase_tool.py:8846-8852`.
- **What is wrong:** the spec's three sections do not mention it; only the commit message does. No test in the repair commit reaches that branch with an objectives draft, against the standing rule that a script change comes with a test.
- **Behavior change:** a history whose first qualifying revision is `gaps_found` without a plan-set pointer no longer sets `legacy` and no longer refuses a committed `dvt-objectives` draft.
- **Consumers traced:**
  - `roadmap_objectives` still requires plan review at a gap (`:8903`).
  - The legacy exemption in `roadmap_stage_results` still needs a committed `plan_approved`, `implemented` or `verified`.
  - `check_legacy_stage` still refuses a context that carries objectives.
- **One outcome differs:** a draft committed at `gaps_found` and later withdrawn used to refuse every later replay; the phase can now be reapproved and completed as legacy. I found no bypass of an approved binding.

## What I checked and found true

- **No fallback to the `mode` label.** With an `entry` in the proof, `stage_observations` emits no `intervals` or `positive-overlap` (`phase_tool.py:2481-2483`). Only `witnessed_observations` sets them, and `execution` is added to the required set (`:2540-2541`) and judged through `evidence_sufficient`. The tests reverse that rule in a disposable installation.
- **Witness binding.** `witness_calls` requires the tested head, exactly the approved commands once each, exit 0, approved path and entry per call, sorted unique calls and `start < finish`. Calls are indexed by command, path and entry, so another stage's calls cannot be borrowed. Matching is injective across outcomes sharing an entry, so one call cannot serve two items.
- **Version selection.** One proof version across plans, and `entry` is required on every version 2 row. Live paths pass `current=True` and refuse version 1 (`milestone_state.py:1511-1516`, `:1535`; `phase_tool.py:8897`, `:9101`). Replay at a historical revision keeps the original protocol.
  - A version 1 completion written today by an older installed release still replays; `proof_history` asserts this as the approved contract.
- **Only `observe` runs commands.** `StageSnapshot.observe` is reached only with `observe=True` from `cmd_observe`. It runs without a shell, bounds time, kills the process group, keeps the hook directory outside the project and rechecks cleanliness and branch after each command.
- **Recording.** By reading, the monitoring and profile paths record a call only on a real return. Unwinds, closed generators and frames inherited across a fork are dropped. Child processes inherit the hook through `PYTHONPATH`. An unsupported runtime yields no call files and a refusal.
- **Round 3 repairs.**
  - The delegated-row rule is closed: any delegated DEC row applies unless it fully matches a tool marker or every part parses as a phase or span excluding this one. `Approve all gates through close`, `Delegate all approvals`, `Proceed without asking` and `hook-exception 01 and all gates` refuse; `hook-exception 01` and `Delegate phases 2-4 and 6 gates` pass for phase 01.
  - The checkpoint case exists.
  - A receipt bound to a void ruling stays in the chain, cannot be the latest (`milestone_state.py:1501`) and cannot back a checkpoint (`:1599`).
- **Guide shortening.** Every requirement removed from `skills/phase/process-phase/SKILL.md` is in `references/plan.md`. That covers the declarations and both examples, the #323 explanation, the proof rules, the delegated `dvt-decision`, the six-field confirmation and `plans_sha256`, the per-change DEC rows, byte-for-byte preservation, the auto-grant sentence and the legacy completion rule.
- **Delivery consumers.** `objective_witness` is in `SYNC_SCRIPTS`, `plugin_inventory.json` and the parity additions. The milestone guide's link targets an anchor that already exists at the base. The limits are stated in both guides and both pages.
- **Matchers tried.**
  - `assign` and `matching`: the inputs above, run.
  - Entry syntax at `phase_tool.py:2243`: `Job.work.<locals>.nested` accepted; `<locals>.work`, `work.<locals>` and `a.<locals>.<locals>.b` rejected.
  - `audit_definitions(entries=True)`: `f.<locals>.C.m` gets the runtime name.
  - `roadmap_delegation_applies`: `phase 10`, `phases 1.1`, `phases 2 through 1` and `phase 2 gates; also phase 1` apply or fail closed as expected.
- **Structure.** The overlap and order predicates are each written three times (`stage_observations` or `stage_dependency`, `assign.search`, `witnessed_observations`). Having `assign` return the judged pair would leave one owner and would have exposed the second finding.
- **Style, no finding.**
  - `templates/PLAN.md:38` points to a version 2 example "in SKILL.md under Plan" that now lives in `references/plan.md`.
  - When one outcome in a shared group cannot overlap, the fallback matching can report a sibling that did overlap as missing it.

## What I could not check, and why

- **End-to-end runs.** The brief forbids tests and reviewed code on this Mac. Only `assign` ran, remotely. The capture side of the first finding and both parts of the third are by reading.
- **The motive for the `gaps_found` change.** I found no failing case or record that names it.
- **Generated copies and pins.** I compared hashes of paired copies and did not run `build_plugins.py --check`, the parity runner or the focused selector.
- **Parts read lightly.** The void-ruling logic was read for bypasses, not exhaustively. I did not re-read the workflow, release export, reach scripts or the `.planning/reviews/pr-*` archive.
- **Hosted checks.** None observed.

VERDICT: CHANGES_REQUESTED
