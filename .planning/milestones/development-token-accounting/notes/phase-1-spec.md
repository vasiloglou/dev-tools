# Phase 1 specification — Establish evidence contracts

**Status:** Delegated approval (auto=true), 2026-12-06. See the [phase gate ruling](phase-1-gate.md). The [milestone plan ruling](../001-plan.md) is in effect. The current spec amends the planning draft and has no independent review opinion.

## Provenance

Drafted 2026-12-06 from the [milestone plan](development-token-accounting-plan.md), sections 0–4, 6 and 9, the [research and local pilot](research.md), and [agent-quality close Q6](../../agent-quality/008-close.md). Claude Opus reviewed the prior draft alongside the plan. This draft incorporates its findings and was reviewed with the revised plan by Claude Fable 5.2. This amendment addresses [the Fable findings](reviews/plan-r3/FINDINGS.md) and has no independent review opinion.

## Obligations

| Source | Obligation | Discharge |
|---|---|---|
| Plan C1 and section 9 | Identify source/version semantics for both assistants and prove feasibility with evidence | Design source matrix and checks F1–F5 |
| Plan C1 and C3 dependency | Verify interactive and automated capture candidates on both assistants, including request/model identity, phase crossing, failure and resume | F9 and the source matrix |
| Plan section 0 | Preserve source identity, normalized buckets, evidence grades and privacy | Design fixture record, F1–F8 |
| Plan section 6 | Expose malformed, interrupted, copied and missing evidence | F2–F5 and F7 |
| Plan §9, phase 1 | “The phase 1 checks establish source feasibility, fixture derivation, privacy and limitations. Before the phase 1 owner gate, the submitted spec pins the commands, scope and expected outcomes, with an independent holdout or future observation window for the formal pilot.” | F1–F9, exact commands and the December 6 UTC holdout below |
| Plan §§3, 5 and 7 | Evidence-only scope, redistributable fixtures, versioned source contracts, no rollout or billing | Corpus, source matrix and out-of-scope section |
| Plan §10, D1–D5 | Two harnesses and all observed roles, Q6 basis, local-only evidence, retained independent plan review | Pilot, F6, F7 and delegated plan ruling |
| Agent-quality close Q6 | Establish defensible measurement and price bases | Source matrix, F6 |
| Research pilot | Reproduce safe findings and state denominator and bounds | F4–F5 and F7 |

## Standing rules

| Rule | Bound to this phase |
|---|---|
| Provider evidence governs consumption | The matrix names which version and field each fixture verifies. F1, F2 and F6 exercise the distinctions. |
| One observation contributes once | F2–F3 include repeated and copied evidence with independent expected totals. |
| Attribution has provenance | F4 checks project assignment independently of phase and model certainty. |
| Evidence stays local | F7 inspects fixture and report fields. Pilot artifacts publish aggregate counts and grades only. |
| Money has a named basis | F6 verifies bucket treatment and a case where the applicable rate is unknown. |
| A script change comes with a test | F8 verifies that the evidence runner exits 1 on a dirty fixture. Product script tests belong to the phases that change product scripts. |
| The plugins are rebuilt, and released under a new version | No skill or agent change is proposed here. |
| A wording change says what prompted it | No shared skill wording change is proposed here. The research note cites the evidence behind the new contract. |
| Shared skills stay general | This phase writes no shared skill rule. |
| Both agents read the same file | One source contract covers the two harnesses and makes their source-specific semantics explicit. |
| Captures on the site are real output | No public site capture is added here. |
| The page that describes it is updated too | This phase makes no change to public product behavior. |

## Goal

Publish a two-harness source matrix, an independently keyed synthetic fixture corpus and a bounded local feasibility report. Each required case F1–F9 must have recorded evidence and the proposed result. Verify F1–F4 with an evidence-only runner and demonstrate its negative control. The phase can complete with quantified unsupported surfaces and explicit conditions on later adapters.

## Design

| Capability | Searches and observations | Decision |
|---|---|---|
| Declared coder role and model | `coder`, `usage`. `coders.attribution` and `phase.coder_pool` name coders and record rounds | Reuse as corroboration. Provider records supply the measured model where available. |
| Human and automated phase linkage | `phase record`, `review helper`, `handoff`. `review.rounds` and `handoff.notes` carry run and checkout evidence | Reuse metadata and report missing bindings. |
| Discover local histories | `session transcript`, `telemetry`. `cleanup.scan` inventories locations and checked file identities | Adapt discovery knowledge in a later spec. Phase 1 uses a bounded local read. |
| Token normalization and reconciliation | `usage`, `telemetry`, and `git grep` for `last_token_usage`, `cache_read_input_tokens`, `turn.completed`, `modelUsage` and `claude_code.api_request` under skills, devtools and tests found no shared importer | New evidence contract and samples. A later phase records the search receipt and decision before writing a new module. |

The component searches were repeated against the milestone checkout using `search 'token usage'`, `search 'session transcript telemetry'` and `search 'review rounds'`. The exact source field search returned no importer. The evidence scripts sit under the milestone's notes, outside the index's counted product directories (`devtools/` and `skills/`). Adapt checkout and session discovery concepts from `cleanup.scan`; use the retained review metadata contract rather than introducing another inventory format for the product.

Use `notes/source-contract.md` as the canonical source/version contract, with one row per input source and version family. Each row names the stable identity or available fallback, measured granularity, total/delta semantics, model provenance, covered token buckets, child/resume behavior, terminality and known blind spots. Include exported and historical sources. Mark documentation-backed, locally observed and unverified behavior independently. A format with known unresolved semantics can be listed as unsupported.

Put synthetic inputs under `notes/phase-1-corpus/inputs/` and expected results in `notes/phase-1-corpus/expected.json`. The corpus README gives the inputs and reproduction steps without the answer key. Expected rows carry this evidence-only shape, which phase 2 can refine before defining its product interface.

```json
{
  "case": "codex-repeated-snapshot",
  "harness": "codex",
  "provider": "openai",
  "source_version": "synthetic-v1",
  "timestamp": "2026-12-06T00:00:00Z",
  "run_id": "run-a",
  "session_id": "session-a",
  "event_id": "event-1",
  "phase_id": "phase-1",
  "evidence_grade": "verified_fixture",
  "issues": [],
  "model": "example-model",
  "model_basis": "reported",
  "scope": "phase",
  "scope_basis": "explicit",
  "usage_basis": "observed",
  "tokens": {
    "fresh_input": 50,
    "cache_read": 40,
    "cache_write": 10,
    "output": 10,
    "reasoning_output": 5
  }
}
```

`model_basis` is `reported`, `declared` or `unknown` for these fixtures. `scope` is `phase`, `project` or `unknown`. `scope_basis` is `explicit`, `corroborated` or `unknown`. `usage_basis` is `observed`, `partial` or `unavailable`. Null represents unavailable detail. Issue entries identify rejected or unallocated events and their reason, including synthetic events, unreconciled resets and conflicting bindings. Key expected rows by fixture identity so swapping equal-sized observations across runs fails. Where input is an inclusive total, derive fresh input only from documented bucket coverage or a source-version rule that entails the value. Where reasoning is included in output it adds zero to the sum. Each control says which fields overlap and which are independently measured.

Add `notes/phase-1-corpus/verify.py` as an evidence-only runner. It consumes the supplied synthetic inputs, compares generated rows with the independently written answer key, exits 0 for a match and exits 1 for an intentional mismatch. Exercise F1–F4 and F6 against that entry point. Calculate the key by hand before writing the runner. The negative control keeps the key fixed and mutates input usage and attribution independently. Phase 2 owns the production importer. The program reads one JSON object per file from `inputs/*.json` with the fields `case`, `harness`, `source_version`, and `events`. It writes `[{case, rows, issues}]` with events sorted by identity. The output key covers actual normalized event content and issue identity. For Claude, group on session, request and message, then choose terminal native counters and exclude inherited events. For Codex, group on stream and event identity, exclude flagged imported history, and reconcile an eligible delta against a contiguous cumulative baseline before adding it. Confirm a reset only with an explicit new segment. Keep event-local bindings and report conflicts. Price only with a complete synthetic rate basis and keep reasoning nested in output. The fixture rate has no relation to a live provider rate.

The runner entry point is `main(argv: list[str] | None = None) -> int` with `--mutate usage|scope` reserved for controls. The allowlist assertion independently rejects unknown pilot report fields, including by injecting a sentinel. The pilot CLI entry point is `main(argv: list[str] | None = None) -> int` with `capture`, `report` and `check` subcommands. A private snapshot retains one row per pseudonymous matched session with source fingerprint, harness, version, counter availability, model evidence, and evidence of explicit phase bindings. The tracked report contains only aggregate measures and a snapshot digest.

Put aggregate observations in `notes/phase-1-pilot.md`. Pin the independent holdout to event times in **[2026-12-06T00:00:00Z, 2026-12-07T00:00:00Z)**, disjoint from the December 3–5 exploratory windows, before examining the outcomes. Limit local sources to the Codex `sessions` date directories for December 5–7 (timestamp filter applied) and Claude project directories corresponding to the main checkout and Git-listed dev-tools worktrees, including their child transcript directories. Use only regular non-symlink files. Match the exact recorded dev-tools checkout or a descendant; use the Claude project directory as scope only when row-level cwd is absent. Sample at most 64 eligible distinct sessions per harness, ordered by safe fingerprint. Read only local structured usage and metadata fields. Preserve the count before capping and declare any filtered, unreadable or malformed rows as coverage limits. Unmatched traces contribute zero. An unknown denominator remains unknown.

Count retained review runs from tracked `run.json` records at the phase base in both planning review locations, by harness and completed/failed/unknown availability. Only an explicit usage join earns matched coverage. Count known Codex ephemeral launches and distinguish their unavailable local usage evidence. Report versions seen, matched sessions, identities with usable counters, model provenance and presence of explicit phase binding. Private scope data and fingerprints remain under the owner-selected replay directory. An exact replay of the projected snapshot produces identical aggregate output. For each harness, require one local schema witness or pair a documented local limitation with a versioned public witness. For F9, document the observed/unsupported capability for each interactive and automated path, including identity, phase crossing, failure and resume. Missing real coverage is a named C3 blocker. This feasibility trial uses retained evidence under the recorded intake.

## Decisions

| ID | Pending owner ruling | Proposed |
|---|---|---|
| D1 | Require real paid evidence or accept local and public witnesses with stated limits | Use the bounded local pilot and versioned public witnesses. Mark unsupported paths. |
| D2 | Assign all worktree traces to a phase or require independent phase evidence | Require independent phase evidence. Keep other events at project or unknown scope. |
| D3 | Freeze monetary precision here or establish source semantics first | Establish disjoint token buckets and pricing basis. Phase 4 owns the rate table and computed output. |

Delegated decisions on 2026-12-06 adopt D1, D2 and D3 as proposed. D1 keeps live model witnesses outside this trial. Missing capability evidence carries an explicit downstream condition.

## Checks

The phase records these checks against the evidence runner, corpus, source matrix and pilot. Before the phase 1 owner gate, include the exact commands, sample bounds and expected results in the submitted spec.

| ID | File and case | Expected result |
|---|---|---|
| F1 | Source contract and corpus, Claude fresh/read/write/output and Codex inclusive input, optional cache writes and nested reasoning | Hand-calculated bucket counts match the key. Missing optional fields stay unknown. |
| F2 | Corpus, Claude streaming placeholders, resume/fork and an interrupted result | Final complete request contributes once. Inherited counts contribute zero to the new segment. Truncated usage is partial or unavailable. |
| F3 | Corpus, Codex repeated snapshots, imported synthetic counts, copied prefixes, counter resets, and active/archive duplicate | Each eligible increment contributes once. Synthetic and unreconciled jumps are flagged. |
| F4 | Corpus, two simultaneous runs and a model switch, plus missing/conflicting phase and model evidence | Explicit phase/model binding is local to the matching event. Unknown model is preserved and ambiguous phase stays unassigned. |
| F5 | Pilot, sampled recent Codex records, Claude project records and retained review metadata | Repeatable in-scope coverage counts for the same source snapshot. Ephemeral or missing evidence has a named status. |
| F6 | Source contract and corpus, applicable rate and missing model, tier or cache-write TTL | Assert that program output matches hand-calculated values and reports the cost basis. Where the missing detail changes price, show a documented range or leave the amount unpriced. |
| F7 | Actual pilot output field allowlist and synthetic content sentinel | Real output contains only schema-approved aggregate fields and values. Synthetic sentinel is absent. |
| F8 | Runner with mutated input and fixed answer key | Runner output changes, exits 1 and identifies the mismatch. |
| F9 | Source matrix and retained or authorized live witnesses for both assistants | Name supported candidates and capabilities for interactive and automated usage. Record any missing witness and name the affected C3 requirement. |

### Gate commands and verification selection

Use Bash from the repository root. Here `notes=.planning/milestones/development-token-accounting/notes` and `private=~/.local/share/dev-tools/development-token-accounting`. The values below refer to those two shell variables. Use the installed Python 3.12 as `python3.12`.

| Obligation | Disposition | Command and expected exit | Input boundary and invalidation |
|---|---|---|---|
| F1–F4 and F6 | run | `python3.12 "$notes/phase-1-corpus/verify.py"` exits 0 for all fixture rows | Runner, fixture inputs and separately keyed expected outcomes. Rerun after changes to any of them. |
| F8 | run | The same command with `--mutate usage` and separately with `--mutate scope` each exits 1 and names the changed identity | Fixed key and in-memory changed input. Rerun after changes to the control or runner. |
| F5, F7 and F9 | run | `python3.12 "$notes/phase-1-pilot.py" capture --snapshot "$private/phase-1-holdout.json" --review-base 7a3b194a9386903ecfbd4d3e97ba9d4b29da4c15` exits 0 on a projected snapshot, then `python3.12 "$notes/phase-1-pilot.py" report --snapshot "$private/phase-1-holdout.json"` twice produces identical aggregate JSON. `python3.12 "$notes/phase-1-pilot.py" check --snapshot "$private/phase-1-holdout.json"` exits 0 only if real output satisfies the allowlist and the injected sentinel is refused. | Pinned date and review baseline, two local trace roots and exact replay bytes. Public and retained F9 witnesses are cited in the source contract. Recheck on source or projection rule changes. |
| Index and enabled commit/reachability gates | run | `python3.12 plugins/dvtm/skills/components/scripts/components_index.py changed --base origin/main --strict`, `python3.12 skills/commit-checks/scripts/check.py --staged`, and installed `reach_gate.py phase --target origin/main --state "$notes/phase-1-reach-start.json"` exit 0 | Staged phase diff, repository settings and phase-start evidence. Rerun on staged change. |
| Full repository matrix | cadence | Configured milestone-close CI | No shipped code or existing consumer changes in this phase. The evidence runner and pilot are exercised directly. |

The serialized rows, deliberate exit 1 and privacy assertion make the corpus the approval instrument. Author the expected outputs independently before implementing the runner. The first execution against an absent runner demonstrates the missing implementation, followed by the fixture match and dirty controls after the code exists. The independent phase-diff review is bounded to two rounds and the selected packet.

## Out of scope for this phase

Production importer, collector, CLI, live integration, billing reconciliation service, and public-site changes.

## Size

Estimated 3 planning artifacts with roughly 140–240 lines of prose and expected values, plus 8–12 small synthetic fixture files. Estimate 80–140 lines for the evidence runner. No production source or product test lines.

## Approval instrument

The delegated gate binds this spec and the fixture corpus under `notes/phase-1-corpus/`. Its README gives the input entry point separately from the answer key. The ruling records exact digests before any runner or pilot code is written.

## Implementation finding and delegated verification amendment

The first capture used only usage-shaped events to establish an eligible identity and its version filter omitted the prerelease suffix on the matching Codex headers. Eligibility now includes identified sessions with any in-scope record inside the same UTC window. Counter availability is counted separately. The version allowlist accepts structured alpha, beta and rc suffixes. The original private snapshot is retained.

Delegated amendment (auto=true), 2026-12-06, under the existing Phase 1 scope. Rerun the same capture, report and check commands against the same holdout and review base, with the amended snapshot name `phase-1-holdout-v2.json`. The pinned fixtures and expected outcome remain applicable.

The duplicate-input negative control exposed a last-file-wins case map. Two files with one case ID could hide conflicting measurements. The runner now rejects a duplicate case ID in either the input directory or answer key. Regression evidence uses an independently copied input directory with one deliberately conflicting case. The original fixture bytes remain pinned.

## Round 1 delegated amendment

Delegated approval (auto=true), 2026-12-06. The original corpus and gate remain in local commit 10b5c75. The revised fixtures include supplied project scope and copy lineage, and key issues at the source event granularity. The pilot now marks unavailable measurements separately and counts source-shape presence. It uses the unchanged UTC bounds and review baseline with phase-1-holdout-v3.json. Earlier snapshots remain private.

Run python3.12 "$notes/phase-1-corpus/review_controls.py" and expect exit 0. The same controls against the round 1 runner exited 1. The verifier's added --mutate codex, --mutate pricing and --mutate issue options each exit 1.
