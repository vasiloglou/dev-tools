# Phase 3 retrieval and adjudication draft

This draft uses the canonical architecture ontology plan, amendment A1, the Phase 1 reserve receipt and the Phase 2 committed-tree reconciliation prototype. Phase 2 completion is the implementation prerequisite.

## Obligations and interface

- Accept the existing component search query. When a verified snapshot is configured and matches the requested view, expose candidates from active reviewed responsibilities and typed relations. Keep the existing query path available to callers that have no snapshot.
- Rank exact stable IDs and reviewed aliases ahead of term matches. De-duplicate component endpoints with deterministic ordering. Attach source locators and the exact assertion/ruling to each ontology hit. Show each endpoint's responsibility separately when reporting delegation.
- An ontology query with no supported match abstains. Stale mappings and unresolved inputs provide coverage diagnostics. Surface same-name ambiguity and retain ownership and relation as separate evidence. Any comparison with the existing endpoint projection follows the Phase 1 convention.
- Use the existing reuse decision receipt. Bind a consulted snapshot digest and referenced mapping IDs when the enhanced path is used. Verify that old receipts remain readable and that changing the snapshot invalidates only the corresponding enhanced evidence.
- Build vocabulary from the public catalogue and source-grounded reviewed assertions. Freeze the vocabulary and search implementation before the custodian runs the reserve queries. No sealed input is required to implement this draft.

## Verification

Test exact ID, alias, collision, ordered relation, unknown coverage, abstention, stale exclusion, deterministic tie behavior and old receipt reading on public development inputs. Verify retained evidence against the exact snapshot used by the query. Gate C requires the owner-approved frozen reserve and the separate blinded decision reader. Report ownership top one and top three, related endpoints and typed explanations, unsupported abstention, and paired decisions. The reserve baseline is 9/12 ownership top-three hits. Reaching the plan threshold requires at least 11/12 and retaining every baseline hit. Phase 4 depends on a Gate C result or the plan's express miss disposition.

## Reuse and design boundaries

Extend existing search and receipt entry points. Keep responsibility and component IDs stable and preserve the component index as authority on membership. Retain provenance, unknowns and the existing ruling boundary for semantic equivalence. Use focused script tests and rebuild/release if delivery changes. Keep shared behavior project-neutral, the public captures sourced from actual runs, Claude Code and Codex delivery in sync, and update the existing component documentation with user-visible changes.

## Delegated approval

2026-12-08, auto=true under the owner's milestone continuation and “go on” instruction. Phase 2 closed in aa22b23. Approved scope is a local optional ontology search path, compatible reuse receipts and a public fixture run before sealed evaluation. The default comparator retains its output and ranking. Existing review and custodian boundaries still apply. Include only catalogue declarations and current input-bound mapping/edge evidence. When no reviewed assertion matches, a labelled catalogue declaration can support discovery without being treated as a semantic equivalence ruling. The implementation and vocabulary are frozen before any reserve evaluation. Working public tests cover exact and descriptive queries, directional evidence, ordering, abstention, stale evidence and legacy receipts.

## Frozen candidate

2026-12-08, before the first reserve evaluation. The digest manifest is pilot/phase-3-candidate.sha256. Its SHA-256 is b16c77d5d406348234de2971735cd72d8aabc4c4a328935d8511df15ca247072. It pins the delivered CLI, release marker, catalogue bytes and Phase 2 public snapshot. The catalogue is from 314499028d906e3ef41633959ef3b7af95fc7f5d. Release 0.1.77 was built locally.

Pre-freeze checks reproduced the review's direction and receipt concerns on public inputs. After repair, 28 focused tests passed and 307 were deselected. The default search path remained available. The custodian receives the exact frozen candidate and returns aggregate results only.

## Owner-approved fallback

Amendment A2 supersedes only the Phase 3 completion criteria described above. Ship explicit lookup for exact reviewed responsibility IDs, assertion IDs or component IDs, with source locators and snapshot-bound receipts. Continue using the original component search for free-text discovery. Retain the initial frozen candidate and aggregate miss. Exercise the replacement on public inputs without rerunning the reserve.
