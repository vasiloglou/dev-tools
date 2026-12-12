# Phase 2 · Opt-in hand-off context

Owner-decided by delegated approval (auto=true), 2026-12-11. See phase-2-gate.md.

## 2. Provenance

Plan §§0–10 as ruled in ../001-plan.md. C1 record ../002-phase-1.md at 88f97e9f7585c7c1470ea7254ff2fc61b1f3853c is the starting revision. The reach anchor also records the target's move to 365052c6. No separate spec review. C1 review phase-1-r5 only concerns C1 bytes.

## 3. Obligations

| Source | Requirement | Discharge |
|---|---|---|
| §§0–3 | Authority, immutable evidence, same route and assignment, opt-in only. Preserve the note and inventory, current bindings and every mandatory item. | §§4 and 6 |
| §4 C2 | Produce a bounded read-only view, coalesce safely, permit authorized history lookup, recompute at takeover. | §§6–8 |
| §9 C2 | “Extend the phase 1 tests through the normal pilot entry point, covering the §6 failure paths. The view is deterministic. Legacy notes, invalid references and excess mandatory content recover through the full checked hand-off or stop on invalid source.” | §8 CLI, fallback and integrity cases |
| §§5–7 | Same-change pilot documentation and build. Keep ambiguity, contradictions, jobs, rulings, unresolved failures and prior revisions. Recheck retrieval. No deletion or new transport. | §§4, 6, 9 |
| §§8–10 | Driver capture and diff review. Freeze C1 histories, route-independent rendering cases and expected controls at C2 completion. Defer R3, live costs and adoption. | §§7–11 |
| C1 open question | Require explicit informational predecessor and successor. Reject unsafe path spellings. | §§6, 8 |

## 4. Standing rules

- **A. Authority**. An operator supplies a trusted companion digest independently. No authority comes from a self-declared status, no change to the normal readiness report. No review input is used as worker history.
- **B. Evidence**. Bind note bytes, branch, full checkout HEAD, event identifiers and exact evidence bytes on every selection and lookup. Reject invalid sources.
- **C. Comparison**. Use the same fixtures and renderer for full and selected. No savings claim. Retain private capture.
- **A script change comes with a test**. Exercise handoff.py main and its new checking, selection, rendering and lookup helpers via tests/test_agent_context.py and legacy coverage in tests/test_handoff.py.
- **The plugins are rebuilt, and released under a new version**. Run release_plugins.py bump 0.1.93 (origin/main already contains 0.1.92), build check and component regeneration. No tag.
- **A wording change says what prompted it**. The #112 experiment and C1 loss cases require explaining digest provenance, budget fallback and status-only omission.
- **Shared skills stay general**. No project thresholds or synthetic cases in the shipped skills.
- **Both agents read the same file**. Update skills/dev-handoff/SKILL.md, its references/handoff.md and skills/dev-takeover/SKILL.md. Use existing launcher and tool spellings. Check plugin and sync delivery.
- **Captures on the site are real output**. Add explanatory prose and invocation syntax only. No fabricated captures.
- **The page that describes it is updated too**. Update docs/handoff.html with opt-in limits, lookup and fallback in this change.

## 5. Goal

The focused commands exit 0 with both C1 histories accepted through real takeover, every refusal observable and no default behavior change.

## 6. Design

| Capability | Evidence | Decision |
|---|---|---|
| Checkout and inventory validation | handoff takeover cb280e68ccde47dc867eb067cfae58b3, resume inventory d9c1c83ca19c499d80036c1cff5419a4 | Adapt handoff.notes in place. Reuse takeover, note_path, current_branch, _git and _redact. Its rules and passive doctor still apply. |
| Verify evidence | verify digest 1d750023a2c4494c8432926e00dc0358, review packet c19dd26953ba489dbb6ad8ad8d364e73 | Apply digest binding locally. review.rounds and coders.usage are separate delivery units and cannot be dependencies. |
| Select typed history | context selection 9439002806424d29b39d662c457d4635, superseded status 5cd2e349060c414986dfab8baee0f7b9 | No external modules indexed. git grep found no takeover context selector. Decision 9d52d692b5ac4887814533e1a1ea49c6. Keep C1 separate. |

Extend skills/dev-handoff/scripts/handoff.py in place. The single public contract lives in skills/dev-handoff/references/handoff.md. Use a new helper after takeover, leaving the existing interface and defaults intact.

- `takeover --context-sha256 HEX [--context-bytes N | --context-id ID]` selects a read-only pilot. Omit both optional flags for the full verified history. A nonnegative integer requests the bounded view. An ID requests one authorized event. Reject invalid combinations, unknown IDs and pilot flags on other commands. Without pilot flags make no companion reads and leave output unchanged. A legacy note without a companion follows the default path. An explicitly requested but missing companion is an integrity error.
- Pilot only. Read the branch note and adjacent `<note-stem>.context.json` as regular files in the checkout. Refuse symlinks and escapes. Verify trusted lowercase SHA-256 of the companion bytes before use. Never follow paths supplied in event data. Reject duplicate JSON keys, malformed fields or text, unexpected versions, mismatched note SHA-256, branch or full HEAD, and stale bindings at lookup. Keep ordinary readiness failures blocking. No partial view on error. Diagnostics must not echo sensitive values. Reuse existing secret protections, including for fallback and lookup.
- Companion shape `{"version":1,"branch":"<branch>","head":"<full HEAD>","note_sha256":"<hex>","entries":[{"id":"<id>","scope":"<scope>","kind":"status","stream":"<stream>","informational":true,"path":"evidence/event.txt","digest":"<hex>","text":"<exact UTF-8 text>"}],"current":{"<scope>":"<revision id>"}}`. Use C1 kinds and optional supersedes. Path is a portable logical label, never read from disk. Inline evidence text hashes to digest. Require unique nonempty IDs and logical paths, exact schemas and types, valid predecessor order and a unique latest revision for each revision-bearing scope, with no missing or extra current bindings. Reject ambiguous revision forks. A typed status chain may hide only an earlier status along a backward link between two explicitly informational statuses of the same scope and stream. Keep ambiguous or competing observations and all other kinds. Reject malformed links. Preserve source order. Retain the complete note and inventory including unclassified prose.
- Define `_context_view(root: Path, report: dict, expected: str, budget: int | None, lookup: str | None) -> dict`. It may delegate to small private helpers. The normal takeover report gains a context field for a successful pilot. Full and selected payloads include note, visible event text by ID, ordered ids, current, and references for every ID (path and digest). ID lookup returns the checked event and reference. Render the context value deterministically as compact sorted-key UTF-8 JSON with literal Unicode in both text and JSON modes. Count the complete serialized context including mode and references. The independent existing readiness report and terminal newline are outside this budget. If selected exceeds N, return the complete checked full payload marked with an overflow reason even when it exceeds N. If invalid, exit nonzero without printing unverified contents. Default invocations preserve their original exits. Document how a sender can construct and pin the companion without changing the canonical note.

## 7. Decisions

| ID | Delegated ruling on 2026-12-11 | Cost |
|---|---|---|
| D1 | Use inline event evidence in a separately pinned companion. | More bytes on disk, no new file-reading authority. |
| D2 | Treat invalid references as source failure. | A valid new full hand-off is needed before retrying. |
| D3 | A byte cap applies to the whole context value. | Tiny budgets fall back in full. A correct outcome can have zero savings. |

## 8. Tests and verification selection

All named cases run in tests/test_agent_context.py. Require exit 0 from pytest, success 0 and invalid pilot nonzero from the CLI. Prove the absent feature red before implementation. Use isolated real Git notes and inventories. Check all of the following.

1. Pass both C1 histories through main or subprocess in full and selected modes, converting the actual returned IDs, current and references for the independent scorer. Assert all visible evidence text, canonical note, readiness, unchanged files and deterministic output, repeated invocation, old revision and both failures. Restore omitted content by ID. Test a different valid input with Unicode and different scope and stream labels.
2. Cover exact UTF-8 boundary, one byte under and zero, including references and a positive full control. Check both text and JSON rendering. Exercise non-informational successor and predecessor, ambiguous and contradictory entries, no elision across streams or scopes and repeated status without links.
3. Refuse bad hashes, stale note/branch/HEAD, source changed before lookup, invalid types, duplicate keys/IDs, invalid paths including dot and backslash, symlinks, missing files, forged links, stale or ambiguous revisions, secret exposure, unknown ID and conflicting flags. Recompute with a valid new binding. Confirm a failed inventory or readiness check cannot yield a trusted view. Retain legacy defaults with no companion and with a bad companion present.

| Obligation | Disposition and gate (exit 0) | Inputs and invalidation |
|---|---|---|
| C2, C1 and legacy and delivery | Run `uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_agent_context.py tests/test_handoff.py tests/test_sync.py::test_both_examples_deliver_the_handoff_skills_with_the_script_they_share tests/test_plugins.py::test_the_plugins_are_what_a_build_writes tests/test_plugins.py::test_no_text_points_into_a_synced_copy -q` | Recheck on edits to code, tests, fixtures, instructions, delivery or environment. No other production importer. |
| Distribution | Run `uv run --no-project --python 3.11 python devtools/build_plugins.py --check`, same prefix with `plugins/dvtm/skills/components/scripts/components_index.py --check --strict` and `changed --base origin/main` | Recheck on source, generated, target or index changes. Inspect both generated skill paths. |
| Staging and reach | Run `uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged` and released `reach_gate.py phase --target origin/main --state .planning/milestones/agent-context-selection/notes/phase-2/reach-start.json --output .planning/milestones/agent-context-selection/notes/phase-2/reach-report.json --summary` | Recheck on staged runtime changes. No safety config. Preserve existing takeover ownership evidence, verify touched component and any affected lines. |
| Broad tests | Cadence only at main milestone-close CI | No historical replay or inherited result. Reconsider if new consumers appear. |

## 9. Out of scope

New transport, learned inference, changing the ordinary note, authority changes, live trials and publication. No automatic assignment of status types to free prose.

## 10. Size

Estimate 170–280 product lines, 220–360 test lines and 60–100 prose lines before generated copies.

## 11. Approval instrument

Delegated prose approval with C1's committed control corpus and independent key already in place. This extends a pilot over existing controls. A second frozen corpus would duplicate the C1 source. Write CLI assertions red first, keep original meanings and add successor cases. No extra spec review. The instrument for the independent diff is Gemini 4 Neon high via agy with frozen packets, within three completed rounds. Include refactoring review. Scope covers the listed code, tests, prose, generated plugins, marketplaces, version, index and search evidence, specs, reviews, reach and capture evidence and phase record.
