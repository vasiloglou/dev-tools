# Resolve the turn

## 1. Status
owner-decided (2026-12-28)

## 2. Basis
Plan §§0–10 at 49bfd118, approved by 001-plan.md after amendments. Fable reviewed the draft c97caaa0d36c5bf84accb6c8f161bdf2d5a22dd51e80df0be71ddff3fd3eeb80. The approved plan 841d32942bf4fb89826e1a955cd577f7b180309fbbf78e86ddbe578239adcdba and this spec have no independent opinion. PR head 3702285b supplies the existing hook. No prior phase.

## 3. Obligations
|Source|Requirement|Discharge|
|---|---|---|
|§4 F1, §0 MVP|routing|§8 named turn and §6 grammar|
|§4 D1 and D2, §6, §9|branch|§6 eligibility and §8 isolation|
|§4 F4, F7, F1 variants, §2|planning|§6 settings and refusals|
|§0, §4 F8, §9|model|§4 reversed rules|
|§4 F5, §§5 and 9|guidance|§4 both exports and pages|
|§3 desktop-usage-capture and enforce-phase-token-tracking|branch|§8 no driver or delivery inference|
|§§7–10|all|§8 evidence and §9 boundaries|

## 4. Standing rules
- A script change comes with a test. Exercise usage_capture.py selection and hook through test_usage_capture.py in §8.
- The plugins are rebuilt, and released under a new version. Run release_plugins.py bump, build_plugins.py --check and parity on beast-3. Publication remains separate.
- A wording change says what prompted it. F1, F4, F5 and F7 explain the command and fallback guidance.
- Shared skills stay general. Only the shared accounting protocol goes in skills/coders/SKILL.md.
- Both agents read the same file. Check both packaged skills, both prefixes and harness payloads, inventory and case coverage with no transitional exceptions.
- Captures on the site are real output. Add prose only.
- The page that describes it is updated too. Update docs/coders.html and docs/token-accounting.html together.

Incremental extension of .devtools/automatic-usage/model.orm.yaml. Define planning_root over layout, path safety and agreement, invocation_scope over request identity and evidence, branch_eligible over approval identity, progress, digests and terminal state before implementation. Keep attribute_milestone and attribute_phase over distinct counts. Use typed JSON checks for files and an exact parser for prompts. The sole decision owner is the model. Project operation requirements into the paired hook's self-contained SCOPE_RULES and consume those verdicts at submit. No external predicates. Audit shipped tables against the model with pinned GND 0.8.0, reverse each rule in isolation, observe the wrong result through the public CLI, restore and repeat. §8 defines independent expected results before the consumer.

## 5. Goal
Within 60 minutes of first implementation run routing first and report outcome. Require all five focused commands to exit 0 with nonempty assertions.

## 6. Design
|Capability|Index queries|Decision|
|---|---|---|
|Scope|workflow command prompt / phase approval branch|Adapt coders.capture and phase.state. git grep found workflow-routing prompt.py whose dispatch needs the provider. Hooks ship alone with usage.py.|
|Replay|measure tokens from a live trace / usage journal report unassigned phase|Reuse coders.usage and coders.capture.|
|Distribution and rule projection|installed plugin parity / GND rule decisions|Reuse plugins.build and adapt existing model table found by git grep SCOPE_RULES.|

Plan §2 governs precedence independently of historical behavior. In skills/coders/scripts/usage_capture.py (about 190 lines) preserve automatic_scope(worktree, prompt) returning (milestone or None, phase or None), branch_scopes(home, branch, plan) yielding eligible pairs and unique_scope(candidates) selecting the one supported breakdown. Freeze the result at submit. No prompt retention. Bound reads and refuse unsafe traversal.

1. Read .devtools/phase_tool.settings.json and applicable verified synced process-phase/scripts/phase_tool.settings.json. Accept a safe relative planning_dir string, require agreement, use .planning for missing settings or key. Invalid metadata, escapes and symlinks yield project only.
2. Accept exact process-milestone NAME or process-phase / process-milestone-phase NUMBER NAME with optional phase- prefix, slash, dollar, at-sign or bare, either shipped namespace or unqualified and optional auto, auto=true or auto=false. Require an open plan. A named phase requires a spec to earn phase credit. A completed target gets no assignment. Unrecognized workflow invocations, extra instructions and malformed requests never fall through.
3. Only ordinary prose uses canonical refs/heads/ identity. Ignore known unrelated progress. Unknown relevance or broken relevant progress prevents branch attribution. Require valid approval, current plan and spec hashes, no pause or terminal record. Select only a unique supported milestone and then only a unique phase. Missing evidence cannot confer driver authority.

## 7. Decisions
|ID|Question and cost|Ruling|
|---|---|---|
|D1|Require full branch identity. Abbreviations can credit another milestone after a tag collision. | delegated (auto=true) approved 2026-12-28 |
|D2|Filter known foreign approvals before progress. Unknown relevance loses breakdown to prevent false credit. | delegated (auto=true) approved 2026-12-28 |
|D3|Retain only milestone before a spec. Guessing the phase overstates implementation. | delegated (auto=true) approved 2026-12-28 |
|D4|Require settings agreement. A fallback scan risks a different project. | delegated (auto=true) approved 2026-12-28 |
|D5|Preserve unknown Claude transcript output under plan §2. Reporting 5 would change the accounting contract. See phase-1-first-replay.md.| Owner approved 2026-12-28 |

## 8. Tests
Use notes/inputs/turn.json unchanged in disposable repositories on beast-3. Run each command below expecting exit 0. Routing requires only other/phase-2 with 30 fresh and 10 cached in both clients, 5 known output and zero unknown output rows for Codex, zero known output and exactly one unknown output row for Claude Code (owner amendment 2026-12-28), no reader or driver observation, in each independent Codex and Claude replay for dvtm and dvtp. Branch covers tag creation and deletion, detached HEAD, unrelated vs relevant corruption, competing phases or milestones, stale digests, pauses and completion, concurrent submits, same turn across sessions, branch switch and re-arm before repeated stop. Assert no prompt, credentials or transcript text in accounting, distinct phase rollups for same-label phases in different milestones and label-only coverage. Planning exercises every §6 grammar and path branch including start-milestone, process-roadmap-phase and review-pr. Model requires every reversal and restoration in §4. Guidance checks opt-in, fallback and driver limits on both pages and in both packages.

```sh
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_capture.py::test_automatic_turn_routing
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_capture.py::test_automatic_attribution_branch
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_capture.py::test_automatic_attribution_planning
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_capture.py::test_automatic_attribution_model
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugins.py::test_automatic_attribution_guidance
```

dvt-verification {"driver":"codex","slow":{"command":"bash devtools/ci_local.sh parity","trigger":"after installed behavior changes and at close on beast-3","reason":"Focused offline parity for the two installed packages"}}

Run focused package parity after rebuilding, strict index and workflow verification, staged and range replay and phase and cumulative reachability. Packaging replay alone does not establish behavior. Require independent diff and refactoring review.

## 9. Out of scope
No legacy journal migration, manual restoration, review binding changes, pipeline decisions, release, live hook changes, historical relabeling or native delivery claims.

## 10. Size
dvt-estimate {"source":[160,460],"tests":[240,640],"fixtures":[2,80],"generated":[300,1000]}

## 11. Approval instrument
Gate on this prose with the immutable example and independent outcomes in §8. No comparison trials configured.
