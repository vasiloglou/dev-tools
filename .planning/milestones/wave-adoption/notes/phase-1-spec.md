# Phase 1 specification

Implementable once the independent review of the repaired candidate is recorded.
The owner's execution instructions of 2026-12-10 authorize the concrete scope
and publication. They did not review an artifact digest in chat. The admission
repair and initial candidate were written before the plan record to recover the
blocked start. The first plan review required changes. Revised prose and repaired
code have no review opinion until independently checked.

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

## Goal

An owner-authorized, untracked historical implementation spanning the 13.5
fixture reaches `implemented`, `verified`, and `complete` with exit 0 while
retaining the adoption receipt. Missing or stale approval still exits 1.
Committed ontology review data can admit the workflow with exit 0 without keys.

## Design and decisions

| Component search | Decision |
|---|---|
| retrospective wave adoption decision | Adapt `phase.state` approved plan sets, decision markers and immutable receipts |
| ontology independent ownership ruling | Adapt `components.ontology` authority and ruling checks |

| Decision | Ruling |
|---|---|
| D1 | Owner instructed removal of all ontology signature verification on 2026-12-10. Git publication and committed rulings supply the trust boundary. |
| D2 | Owner approved DEC-backed, exact-commit wave adoption, separate from ordinary audit acceptance. The receipt survives verification and completion. |
| D3 | Owner authorized the #120 PR, its merge and release. The live consumer phase state remains outside the change. |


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
those bindings and records the receipt digest in STATE. Verify and Complete
require that receipt to be committed and intact.

## Tests and boundaries

| Case | Expected exit |
|---|---|
| `tests/test_tools.py::test_wave_adopt_recovers_phase_13_5_without_wave_audits`, normal advance with no admission or no acceptance | 1 in each case, with distinct diagnostics |
| Same case, missing DEC, struck-through marker, stale head marker, extra product change, changed receipt | 1 for each specific refusal |
| Same case, valid DEC, adoption retry, and advance to implemented | 0, with the same immutable receipt on retry and audit status false |
| Same case, verification before receipt commit and completion after receipt deletion | 1 in each case |
| Same case, verification with committed receipt and completion after restoration | 0 |
| `tests/test_ontology_admission.py::test_verified_start_is_durable_and_refuses_unreviewed_source`, unsigned committed ruling | 0, including the legacy case with ignored key and signature fields |
| Same case, tampered ruling, expired authority or same-harness agent reviewer | 3 in each case |
| `tests/test_ontology_admission.py::test_empty_admission_and_forged_marker`, exact reviewed path list | 0, then 3 after an extra tracked file |
| Builder, strict component index, phase replay and commit range | 0 |

The test fixture uses phase ID 13.5. The work does not mutate or audit the live
consumer project. The initial candidate at `93ccbe13` touched 48 files because
it includes the approved repository policy and 20 committed ownership rulings
as well as the two product scripts, tests, documentation and generated copies.

## Approval instrument and size

This note and the attached regression tests describe the owner's requested
behavior. The code change targets the two existing Python scripts and their
related tests and reference pages.
