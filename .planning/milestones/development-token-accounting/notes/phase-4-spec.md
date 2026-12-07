# Phase 4 specification — Report cost and ship

**Status:** Delegated approval (auto=true) after the corpus gate. Phase 3 closed at b954d41.

## Obligations

| Source | Obligation | Proof |
|---|---|---|
| C4 and §9 | Reconcile project, milestone and phase token rollups, including unassigned and unknown buckets | Independently keyed mixed-provider and multi-phase fixture |
| C4 and Q6 | Date the API-equivalent pricing scenario, verify each direct vendor's arithmetic, and expose rates or fields that are missing | Official pinned provider rate tables and executable synthetic arithmetic controls |
| Plan §§0, 2, 3, 5 and 6 | Read private normalized snapshot independently of expired raw traces. Preserve original digest, coverage and disjoint quantities. Give no billing claim. | Exact replay of the Phase 2 report and safe standalone scope |
| C5 | Document adoption and migration. Test generated copies in a disposable project using the public entry point. | Both builds, component index and installation or disposable-product checks |
| Close | Independent close review, recorded close decision, question sweep and configured milestone-close gates | Separate close record after all required phase records |

## Proposed public contract

Extend the shared history command with report --snapshot FILE [--sha256 DIGEST] [--rollups] [--prices RATES]. A replay without rollups or prices reproduces the capture's historical JSON bytes for the Phase 2 private snapshot. The report reader validates canonical versioned JSON and checks the optional digest before emitting output. It projects safe report fields and keeps per-event identities private. Rollups have project, grouped milestones, grouped phases and unassigned scope. Phase numbers are scoped to their milestone. Unknown counts remain explicit. Role and model provenance stay available in relevant groups. Entry points function from both generated plugin copies.

The date-stamped price scenario is USD per million tokens. The pricing input names the model/provider/tier, public authority, snapshot date and context assumption. Use exact decimal math. Exclude reasoning from a second cost calculation when already nested in output. Scope the official examples to standard short context. Require measured provider and model or an explicit qualifying observed model basis. A missing context tier, timer, model, rate or count gives a visible unpriced status. A nonzero cache write uses its exact TTL and provider rate. Show priced subtotal and unpriced coverage separately. Unknown historical amounts never become zero or an actual cash amount.

As of December 6, 2026, the official OpenAI standard short-context GPT-6.2 Sol rates used for the synthetic control are $2 input, $0.10 cached read, $2.50 30-minute cache write and $10 output per million. The official Claude Opus 4.8 standard direct rates are $5 input, $0.50 cache read, $6.25 5-minute cache write and $25 output per million. Keep the effective-as-of date and source links in the fixture and product report. The OpenAI fixture has 100 fresh, 40 read, 10 write and 20 output. Its estimated subtotal is $0.000429. The Claude fixture has 50 fresh, 40 read, 10 write and 10 output. Its estimated subtotal is $0.0005825. The two total $0.0010115. Reasoning detail is nested. Real holdout rows lacking complete attestation remain unpriced.

- OpenAI official API schedule https://developers.openai.com/api/docs/pricing?latest-pricing=standard
- Anthropic official API schedule https://platform.claude.com/docs/en/about-claude/pricing

## Verification selection

Run the focused pricing and report fixture first, then the directly affected historical, journal, review and plugin tests. The report replay compares exact Phase 2 aggregate bytes against the selected private snapshot. Disclose native-source extraction scope and retain public raw-shape tests. The installed-copy test uses only synthetic evidence in a disposable project. The project’s configured milestone-close matrix remains at close and the close reviewer gets synthetic proof and sanitized committed output only.

## Design and standing rules

Both component queries identified coders.usage as the canonical read and report path. Reuse its serializer, digest, counter representation, model validation and token aggregation. The module and both plugin copies share the same report entry. The historical report without modifiers remains byte-replayable. The project rollup contains totals across all rows, and milestone and phase scopes reconcile those rows into groups. Report the unassigned rows and each group's role/model breakdown. When prices are provided, report the priced subtotal and unpriced coverage for project and rolled-up scopes using the same dated scenario. Exact amount math uses decimal rather than binary float.

Each provider amount consumes the normalized disjoint fresh, cache-read, cache-write and output fields. Reasoning remains nested. Private observations and scope evidence stay local, and unattributed or unpriceable evidence stays explicit. The replay validator checks both known schema shapes and count families without adding a raw-trace dependency. Run tests for every changed script entry. Bump and rebuild both shared plugins. The public coders page documents the reproducible versioned inputs and adoption path. The displayed pricing arithmetic is generated from the approved synthetic corpus. Shared behavior is independent of dev-tools' own file locations and works without a developer checkout from either generated plugin.

The acceptance corpus tests/test_usage_reporting.py owns the independent expected amounts, coverage cases and installed-copy replay. The rate-card example examples/token-accounting-api-rates.json carries both direct-provider public references. The application reads a private snapshot supplied by the owner and uses the recorded date and exact data bytes for every report. No live price lookup is needed for replay.

The reviewed local commands are python3.12 -m unittest discover -s tests -p test_usage_reporting.py -v, the focused pytest importer/capture/report and generated-artifact tests, the exact private Phase 2 replay comparison, build and strict component checks, staged verification and the applicable reachability gate. Reserving the repository-wide default suite for the milestone close preserves the configured cadence.
