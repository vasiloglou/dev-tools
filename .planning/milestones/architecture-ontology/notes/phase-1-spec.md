# Phase 1 — Vocabulary and baseline

Status: awaiting owner review.

## Provenance

Fable 5.2 reviewed the [earlier spec](reviews/plan-r1/reviewed-spec.md), SHA-256 `1e714af096c569709fcc3fab64d99c09a590e2dd3c0f9e4f520829acd7ef4a28`. This revision incorporates F1–F10 and the owner amendment reflected in phases 4–6. The GND panel reviewed the milestone plan in round 2. This spec incorporates its Gate A and custody findings. Round 3 reviewed the earlier plan alone. This amendment binds phase 1 to its findings on pilot failure, independent families, role appointments and cold-build cost. Round 4 again reviews the plan. Drafted against checkout `314499028d90`, from sections 0–4 and 9 of the [milestone plan](architecture-ontology-plan.md). This evidence phase produces the fixed inputs for extraction and retrieval.

## Obligations

| Source | Obligation | Discharge |
|---|---|---|
| Plan §§0–2, component-index close | Distinguish responsibility, component, observation and candidate | Vocabulary examples and baseline key |
| Plan §§3–4 | Decide the GND integration surface and runtime cost | Bounded extraction trial |
| Gate A, inherited semantic-review boundary | Establish independent labels, a comparator, negatives and a reproducible denominator | Tests A1–A5 |
| Plan §§5, 6, 8 | Preserve existing delivery and record limits | Read-only inputs, trial record and owner gate |

## Standing design rules

One home per responsibility and provenance per edge apply to the fixture dictionary. Unsupported facts remain unknown. Human adjudication owns semantic claims. Stable component IDs come from the index.

*A script change comes with a test*, *The plugins are rebuilt, and released under a new version*, *Both agents read the same file*, *Captures on the site are real output* and *The page that describes it is updated too* have no product change in this evidence phase. *A wording change says what prompted it* applies to the trial's vocabulary definitions, each grounded in a case. *Shared skills stay general* places local example terms in this pilot only.

## Goal

Produce a replayable 20-case baseline and an adopt/reject/escalate decision on the GND bridge. Record the command exits and the two readers’ manual determinations separately.

## Design

| Capability | Search and evidence | Decision |
|---|---|---|
| Retrieve a named responsibility | Index searches “find existing capability” and “component graph” returned components.index | Reuse its unmodified search as comparator |
| Map structural evidence | Searches “guarded join” and “reachability evidence” surfaced components.rules and components.reach | Reuse typed facts and record gaps |
| Record consultation | Searches “reuse decision” and “plan component” identified existing receipt and plan surfaces | Adapt in later phases only |

Keep the vocabulary crosswalk, public development cases, custody manifest and extraction trial record in milestone-local `notes/pilot/`. Before candidate freeze the custodian alone stores the sealed questions, adjudicated key and revealing baseline outputs outside the shared checkout and outside implementer sessions. Publish digests only. Pin Git tree, component catalogue, GND revision, extractor/instructions and invocation. Select two families from canonical components and an explicit relation witness from source. Record aliases, boundary examples and competing assignments. Record `id, question, kind, expected_component_ids, related_pair, expected_relation, expected_disposition, evidence` per case. Off-scope cases must share a real project term and have no valid owner. Use `reuse, extend, keep_distinct, new` as the disposition vocabulary. Keep the exact prompts and answer key in access-controlled pilot custody until the candidate search and vocabulary are frozen. Publish their digests in the pilot record and retain the sealed corpus for replay after unsealing. Record later vocabulary changes. A repeat on disclosed cases is a development result.

Proposed readers are the owner as source labeller and custodian and a separate authorized reader independent of vocabulary and ranking development. Neither sees retrieval results before labelling. Record names, prior exposure, original labels and reasons. At the phase 1 spec gate the owner names the custodian, independent label reader, blinded decision reader and excluded implementers. Freeze requires all appointments. The owner resolves disagreements with a source citation. Keep every disagreement in the denominator. If readers cannot agree on a supported expected answer, block freeze. Record a custody log naming the vocabulary author, ranking implementer, custodian, independent label reader and blinded decision reader and their access. The custodian grants each reader only the material needed for that role. Both implementation roles work from public development cases only. Before unsealing, record separate vocabulary and search implementation digests. The custodian then runs one evaluation against those exact bytes and records the unsealing event. Exposure before freeze invalidates the held-out result; retain the incident and return to the owner. Phase 3 uses a blinded decision reader, hiding tool identity and key, with results presented separately in counterbalanced order. Record that repeat exposure limits inference.

Run in a clean detached checkout of the selected source commit. Capture the tree ID, SHA-256 of catalogue, settings, search implementation and counted sources in a manifest outside that checkout. Save the exact interpreter version. The command gate for a clean input is `test -z "$(git status --porcelain --untracked-files=all)"`. Before replay compare the recorded digests with `shasum -a 256 -c INPUTS.sha256`. Run from the pinned repo root, with the manifest supplied by absolute path. Per prompt run `python3 plugins/dvtm/skills/components/scripts/components_index.py search --limit 20 "$question"`. Count explicit component hits and module hits mapped to their indexed component, deduplicate preserving first occurrence, keep three. A symbol belongs to its enclosing module hit. Retain subsystem results in raw output and exclude them from the component-owner comparison. Apply the same endpoint projection to candidate output. Score relationship and abstention on all relevant cases, marking unavailable relationship explanations in the baseline.

Before execution freeze the development fixture manifest. Use the sync and migration components (`devtools/sync.py` and `devtools/from_gsd.py`) and the plugin release and build components (`devtools/release_plugins.py` and `devtools/build_plugins.py`). Key one mapping in each family and one directed delegation from a source witness before recovery. Include a declared unsupported input case with its expected census disposition. Before tuning, the custodian freezes a family key covering all development components, including the queue control, and selects at least two different scored families. Compare the sets of family IDs for all expected owners and related endpoints and require an empty intersection. Check unsupported prompts against known public examples. A family collision holds freeze until the sealed set is repaired; retain the collision in the custody log. Record path, digest, exact command and elapsed authoring and review minutes for each operation. Use the documented CI pin for the trial. Inventory explicit source paths, retain `model.orm.yaml`, `model.verbalization.txt` and `model.recovery.json`, then run `gnd recovery verify BUNDLE_ROOT model.recovery.json`. Pair resolved mappings with their component IDs from `components_index.py facts --modules`. Use the public sync/migration and queue examples as development controls. Record wall time, input files, accepted/proposed/unresolved claims, and review minutes. Apply the Gate A pilot ceiling in plan section 9. The Gate A 60-minute pilot ceiling covers the two-family experiment. The Gate E full-bootstrap trial starts without an ontology or mappings and includes wait and resume time. Phase 1 records the reference Git census, component and module counts, tool prerequisites and timing fields needed for that later trial. Only phase 5 measures full-bootstrap performance against its separate limits.

Use the same pilot slice for a minimal GND extraction and index fact export. Record whether GND requires an agent, its runtime and input boundaries, which assertions can be replayed locally, and what needs maintainer judgment. Phase 2 extends this pilot across changes. Record which inventory and accepted-mapping evidence can support the phase 5 bootstrap check. Mark the two-family pilot scope explicitly so its bundle cannot be mistaken for a repository-wide verified build. A proposal must name both endpoints and cite evidence before admission to the authored vocabulary.

## Decisions

| ID | Owner ruling requested | Consequence |
|---|---|---|
| D1 | Adopt 12 ownership, 4 related, 4 unsupported cases across at least two families | A tiny directional trial. Broader coverage costs extra adjudication. |
| D2 | Admit proposals through explicit review, with automated structural checks | Adds review effort and avoids automatic identity decisions. |
| D3 | Trial the available GND workflow with bounded local inputs | If execution requires an unselected external runner, pause that trial for authorization and retain the baseline. |

## Tests

- A1. Run the clean-input, digest and search commands above. Compare the saved and repeated raw outputs per prompt with `cmp BASELINE REPLAY` (exit 0). Retain independent readers’ ranking projections alongside the transcripts.
- A2. The custodian manually checks the sealed set contains 12 ownership, four related and four unsupported cases across at least two families. Both readers record their evidence, disagreements and dispositions. This inspection produces a signed checklist with the appointments, sealed manifests, family-disjointness result and exposure log.
- A3. The two readers manually resolve each expected endpoint against the pinned component index. Include one deliberately dangling endpoint in a separate development fixture. Record its rejection and the missing ID. The automated endpoint refusal belongs to Gate B.
- A4. Record a successful inventory and authored bundle for the selected pilot. Run `gnd recovery verify BUNDLE_ROOT model.recovery.json` twice against the retained bundle (expected exit 0), then against a disposable copy with a changed evidence file (expected nonzero). Record the reason for refusal. An unavailable GND route records escalate and holds phase 2.

- A5. Apply Gate A’s decision table in plan section 9 to the saved results. Record coverage by family, witnessed relation, evidence resolution, unsupported-input disposition, verifier exits, measured effort, pin and prerequisite or recovery steps. Adopt admits the GND-backed phase 2. A reject or escalate holds phase 2 under the current plan. Record the unmet predicates and present the owner with the pause, bounded repair or scope-amendment options in plan section 9. A fallback needs its own approved criteria and the Gate B evidence. The phase 2 fixture must distinguish active from historical assertions; the phase 4 adopter can be seeded using that verified phase 2 build. Later admission rehearsals own upgrade, language coverage and publication.

## Out of scope

Product code, dependency installation for adopters, changing skill text, tuning retrieval and asserting that observed overlap warrants consolidation.

## Size

Estimated zero product or test-code lines. Twenty labelled cases, one crosswalk and a trial record. Record observed time and actual artifact sizes.

## Approval instrument

Owner gates on this spec and the phase-1 trial scope. The independently keyed corpus is the output. Execution awaits the plan and spec rulings.
