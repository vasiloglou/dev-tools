# Phase 1 — Vocabulary and baseline

Status: awaiting owner review.

## Provenance

Drafted against checkout `314499028d90`, from sections 0–4 and 9 of the [milestone plan](architecture-ontology-plan.md). This evidence phase produces the fixed inputs for extraction and retrieval.

## Obligations

| Source | Obligation | Discharge |
|---|---|---|
| Plan §§0–2, component-index close | Distinguish responsibility, component, observation and candidate | Vocabulary examples and baseline key |
| Plan §§3–4 | Decide the GND integration surface and runtime cost | Bounded extraction trial |
| Gate A, inherited semantic-review boundary | Establish independent labels, a comparator, negatives and a reproducible denominator | Tests A1–A4 |
| Plan §§5, 6, 8 | Preserve existing delivery and record limits | Read-only inputs, trial record and owner gate |

## Standing design rules

One home per responsibility and provenance per edge apply to the fixture dictionary. Unsupported facts remain unknown. Human adjudication owns semantic claims. Stable component IDs come from the index.

*A script change comes with a test*, *The plugins are rebuilt, and released under a new version*, *Both agents read the same file*, *Captures on the site are real output* and *The page that describes it is updated too* have no product change in this evidence phase. *A wording change says what prompted it* applies to the trial's vocabulary definitions, each grounded in a case. *Shared skills stay general* places local example terms in this pilot only.

## Goal

Produce a replayable 12-case baseline and a go/amend decision on the GND bridge. Gate A exits 0 only after each input and expected outcome can be accounted for.

## Design

| Capability | Search and evidence | Decision |
|---|---|---|
| Retrieve a named responsibility | Index searches “find existing capability” and “component graph” returned components.index | Reuse its unmodified search as comparator |
| Map structural evidence | Searches “guarded join” and “reachability evidence” surfaced components.rules and components.reach | Reuse typed facts and record gaps |
| Record consultation | Searches “reuse decision” and “plan component” identified existing receipt and plan surfaces | Adapt in later phases only |

Create milestone-local `notes/pilot/` with questions, a separate adjudicated answer key, raw baseline output, a vocabulary crosswalk and the extraction trial record. Pin Git tree, component catalogue, GND revision, extractor/instructions and invocation. Select two families from canonical components and an explicit relation witness from source. Record aliases, boundary examples and competing assignments. An example case has fields `id, question, kind, expected_component_ids, evidence`. Empty expected IDs mean unsupported. Rank distinct component hits in printed order. Preserve raw output when there are no hits. Key authors label from source before inspecting retrieval results. Retain pre-adjudication disagreement and a frozen digest for the questions and key. Development examples must be separate from the frozen evaluation prompts.

Use the same pilot slice for a minimal GND extraction and index fact export. Record whether GND requires an agent, its runtime and input boundaries, which assertions can be replayed locally, and what needs maintainer judgment. Phase 2 extends this pilot across changes. A proposal must name both endpoints and cite evidence before admission to the authored vocabulary.

## Decisions

| ID | Owner ruling requested | Consequence |
|---|---|---|
| D1 | Adopt 4 ownership, 4 related, 4 unsupported cases across at least two families | A tiny directional trial. Broader coverage costs extra adjudication. |
| D2 | Admit proposals through explicit review, with automated structural checks | Adds review effort and avoids automatic identity decisions. |
| D3 | Trial the available GND workflow with bounded local inputs | If execution requires an unselected external runner, pause that trial for authorization and retain the baseline. |

## Tests

A1: rerun existing component search at the pinned inputs for all 12 questions. Compare distinct component order and complete output with the saved baseline. A2: inspect the frozen key for exactly four cases of each kind, two families and source references for all positive labels. A3: check that all retained assertion endpoints resolve and an intentionally dangling endpoint fails validation. A4: independently replay the GND trial or its deterministic retained output, recording what was replayed. Positive comparisons exit 0 and the deliberately malformed fixture exits nonzero. Exact comparison commands are due in the pilot record before phase 2. Missing GND evidence blocks its integration decision.

## Out of scope

Product code, dependency installation for adopters, changing skill text, tuning retrieval and asserting that observed overlap warrants consolidation.

## Size

Estimated zero product or test-code lines. Twelve labelled cases, one crosswalk and a trial record. Record observed time and actual artifact sizes.

## Approval instrument

Owner gates on this spec and the phase-1 trial scope. The independently keyed corpus is the output. Execution awaits the plan and spec rulings.
