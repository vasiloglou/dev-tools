# Phase 1 specification

Owner-directed behavior, 2026-12-10. The local implementation candidate and this
specification are awaiting the configured independent review. This note records
the candidate's contract and the owner's request.

## Provenance and obligations

| Source | Obligation | Evidence |
|---|---|---|
| #120 | Record retrospective adoption and retain truthful audit status | 13.5 regression, adoption receipt |
| Owner ruling | Remove ontology signature verification | Unsigned admission and zero-source tests |
| Project rules | Reuse components, test the commands, rebuild and document | Component decisions, generated files and site pages |

## Standing rules

**A script change comes with a test.** Test the unsigned admission, DEC
marker and exact-commit checks through the shipped entry points.
**The plugins are rebuilt, and released under a new version.** Both manifests
and generated scripts target 0.1.86.
**A wording change says what prompted it.** Issue #120 and the owner ruling
prompted the implementation and ontology edits.
**Shared skills stay general.** Phase and reviewer identities come from the
repository and its decisions.
**Both agents read the same file.** The builder ships the same policy verifier
to both plugins. The phase workflow is shipped by dvtp.
**Captures on the site are real output.** The edited pages provide commands
without adding captured output.
**The page that describes it is updated too.** Update phase, ontology and
adoption documentation.

## Design and decisions

Adapt `components.ontology` to bind the committed ruling's digest to its
mapping and enforce the authorized reviewer and date window, independent of
SSH. `zero_source_review.paths` equals the sorted Git census.

Adapt `phase.state`: `wave-adopt NN --propose` returns a marker from the phase
ID, registered ref, reviewed commit and approved plan-set digest.
`wave-adopt NN --head FULL_SHA --dec DEC-NNN` requires an exact marker in the
committed DEC's Decision cell. The only tree difference between that SHA and
the approved tip may be the nominated new decision row. The immutable
receipt records the ref, both commits, plan-set digest, marker, decision ID,
decision-row digest and `audits_run: false`. `advance --to implemented` replays
those bindings and preserves other phase gates.

## Tests and boundaries

Test the reproduced 13.5 workflow, refusal controls, ordinary wave workflow,
committed ownership ruling integrity, exact empty census and the delivered
plugins. Do not mutate the consumer's live phase or claim to have audited its
implementation.

## Approval instrument and size

This note and the attached regression tests describe the owner's requested
behavior. The code change targets the two existing Python scripts and their
related tests and reference pages.
