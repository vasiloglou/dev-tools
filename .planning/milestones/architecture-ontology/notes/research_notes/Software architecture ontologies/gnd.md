# Architecture evidence in GND and dev-tools

## What code recovery provides

### Takeaway

The GND revision pinned by dev-tools already offers a bounded way to recover architecture claims, retain the evidence behind each claim, expose ambiguity and verify the result. Ongoing reconciliation belongs in the dev-tools workflow.

### Cited Findings

- The CI installation selects GND commit `391db8dea8f0fd488d1e07fce7fae34d3579bb52`. At that revision the canonical skill is `gnd-model`, whose code route dispatches to `gnd-model-from-code`. [CI pin](https://github.com/vasiloglou/dev-tools/blob/314499028d906e3ef41633959ef3b7af95fc7f5d/.github/workflows/gates.yml) · [Pinned GND router](https://github.com/vasiloglou/gnd-public/blob/391db8dea8f0fd488d1e07fce7fae34d3579bb52/src/gnd/skills/gnd-model/SKILL.md)
- The actual executable interfaces are `gnd recovery inventory ROOT --source PATH --out inventory.json` and `gnd recovery verify BUNDLE_ROOT model.recovery.json`. Inventory accepts explicit source, tests, docs, config and schema selections, with a disposition for each selected path. Between the two commands an author prepares a model, whole-model verbalization and recovery report. The verifier checks current bytes, locators, model pointers and census. Source interpretation can remain an immutable proposal. [Pinned procedure](https://github.com/vasiloglou/gnd-public/blob/391db8dea8f0fd488d1e07fce7fae34d3579bb52/src/gnd/skills/gnd-model-from-code/SKILL.md) · [Recovery contract](https://github.com/vasiloglou/gnd-public/blob/391db8dea8f0fd488d1e07fce7fae34d3579bb52/src/gnd/skills/gnd-model-from-code/references/recovery-contract.md)
- The upstream procedure is one-time. GND also has consolidation, model changes and an ontology workflow for a sequence of training documents. The latter uses digests, proposal review and frozen held-out measurements. [Ontology workflow](https://github.com/vasiloglou/gnd-public/blob/391db8dea8f0fd488d1e07fce7fae34d3579bb52/src/gnd/skills/gnd-ontology/SKILL.md)

### Inferences

- Prototype the bootstrap on one explicitly selected subsystem. Keep recovered project concepts separate from the stable vocabulary used to describe architecture, and keep a reproducible link from accepted mappings to the evidence reviewed.
- Make change-triggered reconciliation and consultation explicit in dev-tools. Evaluate GND change/consolidation operations for reviewed vocabulary evolution separately from deterministic population updates.

### Gaps

- This investigation checked source at the pinned revision. Recovery quality, time and incremental invalidation costs on the chosen subsystem still need a measured trial.

## What the component tools already know

### Takeaway

The existing architecture representation already includes typed facts. The addition the owner needs is a shared vocabulary for comparable responsibilities and decisions over the mappings.

### Cited Findings

- A read-only execution of `components_index.py facts --modules` on checkout HEAD `314499028` emitted 17 component listings, 24 component-module memberships, 27 component-test relations, seven subsystem memberships, 24 component-run edges and zero component-import edges. `devtools-facts/1` includes evidence for imports and loads and distinguishes stated runs. [Producer and schema](https://github.com/vasiloglou/dev-tools/blob/314499028d906e3ef41633959ef3b7af95fc7f5d/skills/components/scripts/components_index.py#L2289)
- The index already has verbs, component IDs, a duplicate status, explicit distinctions and a reuse decision flow. The Python reachability worker reports possible paths, gaps, and qualified absences with scoped witnesses. [Index](https://github.com/vasiloglou/dev-tools/blob/314499028d906e3ef41633959ef3b7af95fc7f5d/.devtools/components/COMPONENTS.md) · [Reachability contract](https://github.com/vasiloglou/dev-tools/blob/314499028d906e3ef41633959ef3b7af95fc7f5d/skills/components/references/reach.md)
- Existing GND rules translate the indexed facts into checked propositions. [Rules consumer](https://github.com/vasiloglou/dev-tools/blob/314499028d906e3ef41633959ef3b7af95fc7f5d/skills/components/scripts/rules_check.py)

### Inferences

- Retain stable component IDs, named capabilities and aliases, direction and kind of dependencies, origin and evidence, lifecycle and explicit exceptions. Present candidate reuse, adaptation and deliberate separation with an explanation trace.
- Bind the claim to the relevant contents. The current fact export identifies HEAD even when the working tree contributes changed bytes.

### Gaps

- The observed counts describe this checkout and its configured scope. Portability and default runtime costs require another project or downstream fixture.

## What can demonstrate the value

### Takeaway

The repository contains both an adjudicated duplicate and an example where distinct components share part of an implementation. Their difference can exercise the ontology’s ability to guide design.

### Cited Findings

- The downstream rehearsal retained a reviewer’s finding that a synthetic queue's `schedule` duplicated `enqueue`. [Rehearsal evidence](https://github.com/vasiloglou/dev-tools/blob/314499028d906e3ef41633959ef3b7af95fc7f5d/.planning/milestones/duplication-audit/notes/rehearsal/README.md)
- The catalog declares `sync.copies` distinct from `migrate.from_gsd`. Its sync notes describe a repeated scan, although the current migration function delegates the scan to sync and adapts its result. [Catalog](https://github.com/vasiloglou/dev-tools/blob/314499028d906e3ef41633959ef3b7af95fc7f5d/.devtools/components/COMPONENTS.md#L432) · [Migration adapter](https://github.com/vasiloglou/dev-tools/blob/314499028d906e3ef41633959ef3b7af95fc7f5d/devtools/from_gsd.py#L493) · [Shared implementation](https://github.com/vasiloglou/dev-tools/blob/314499028d906e3ef41633959ef3b7af95fc7f5d/devtools/sync.py#L870)

### Inferences

- In an architecture query, both records should surface as relevant to detecting another planning tool. A reviewer should be able to discover the shared implementation, preserve the explicit distinction between migration and sync, and identify the stale rationale.
- Use these public examples for development. Freeze separate unseen decisions for comparison with current search, including cases where the correct outcome is to add a new capability.

### Gaps

- Neither example measures repository-wide prevalence or establishes the precision of an automated overlap detector.
