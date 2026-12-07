# Phase 1 specification — Establish evidence contracts

**Status:** Planning draft. After the milestone plan ruling, pin exact commands, expected results, pilot bounds and evidence witnesses before submitting this spec to the phase 1 owner gate.

## Provenance

Drafted 2026-12-06 from the [milestone plan](development-token-accounting-plan.md), sections 0–4, 6 and 9, the [research and local pilot](research.md), and [agent-quality close Q6](../../agent-quality/008-close.md). Claude Opus reviewed the prior draft alongside the plan. This draft incorporates its findings and was reviewed with the revised plan by Claude Fable 5.2. This amendment addresses [the Fable findings](reviews/plan-r3/FINDINGS.md) and has no independent review opinion.

## Obligations

| Source | Obligation | Discharge |
|---|---|---|
| Plan C1 and section 9 | Identify source/version semantics for both assistants and prove feasibility with evidence | Design source matrix and checks F1–F5 |
| Plan C1 and C3 dependency | Verify interactive and automated capture candidates on both assistants, including request/model identity, phase crossing, failure and resume | F9 and the source matrix |
| Plan section 0 | Preserve source identity, normalized buckets, evidence grades and privacy | Design fixture record, F1–F8 |
| Plan section 6 | Expose malformed, interrupted, copied and missing evidence | F2–F5 and F7 |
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

Add `notes/phase-1-corpus/verify.py` as an evidence-only runner. It consumes the supplied synthetic inputs, compares generated rows with the independently written answer key, exits 0 for a match and exits 1 for an intentional mismatch. Exercise F1–F4 and F6 against that entry point. Calculate the key by hand before writing the runner. The negative control keeps the key fixed and mutates input usage and attribution independently. Phase 2 owns the production importer.

Put the pilot's fixed selection rules and aggregate observations in `notes/phase-1-pilot.md`. Treat the December exploratory results in the research note as prior evidence. Before examining the formal sample, pin a separate holdout or a future bounded observation window and its rules. Record a safe manifest with scope and content fingerprints. Begin with authorized read-only dev-tools metadata and synthetic controls, with no new paid model run required for acceptance. Include attempted sources, distinct observed identities, identities with usable counters, known runs with missing traces, model provenance and phase attribution coverage. Codex and Claude Code each need one real schema witness or a documented local access limitation plus a versioned public witness. Use retained versioned evidence for F9 where available. Otherwise run a bounded live witness only if authorized at the phase 1 owner gate. Record missing evidence as a block on the affected C3 path unless the owner amends the requirement.

## Decisions

| ID | Pending owner ruling | Proposed |
|---|---|---|
| D1 | Require real paid evidence or accept local and public witnesses with stated limits | Use the bounded local pilot and versioned public witnesses. Mark unsupported paths. |
| D2 | Assign all worktree traces to a phase or require independent phase evidence | Require independent phase evidence. Keep other events at project or unknown scope. |
| D3 | Freeze monetary precision here or establish source semantics first | Establish disjoint token buckets and pricing basis. Phase 4 owns the rate table and computed output. |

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

## Out of scope for this phase

Production importer, collector, CLI, live integration, billing reconciliation service, and public-site changes.

## Size

Estimated 3 planning artifacts with roughly 140–240 lines of prose and expected values, plus 8–12 small synthetic fixture files. Estimate 80–140 lines for the evidence runner. No production source or product test lines.

## Approval instrument

The owner gates on this spec after the plan gate. The fixture corpus has a distinct input entry point and an independent answer key. That corpus and the pilot's sampling rules are recorded before phase verification.
