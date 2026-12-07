# Phase 3 — Record a narrowly scoped wave override

**Status — delegated approval (auto=true), December 6, 2026 (ET).**

## Provenance and obligations

The Reliable phase checks plan assigns #90, P3.1 and finding F4 to this phase. It consumes the completed [phase 2 record](../003-phase-2.md) and inherits Phase 2 readiness reporting, the existing admitted-wave identifiers, and the evidence from the duplication-audit milestone. This phase covers the supervised acceptance path. The close sweep names the plugin maintainer as the owner of earlier manually advanced branches without receipts.

| Source | Obligation | Proof |
|---|---|---|
| Plan §§4, 6 and 9, #90 | Default refusal leaves the registered branch fixed. A valid owner decision can retain those findings in accepted evidence, and the next wave can admit normally. | W1–W3 |
| Plan §§4, 6, 10 | Bind the actual candidate, track identities, audits and the decision. Preserve protected planning inputs and the compare-and-swap. | W2–W5 |
| Plan §7 and F4 | Carry retrospective recovery to the named plugin maintainer without synthesizing historic acceptance receipts. | Record and close sweep |
| Project standing rules | Test normal interfaces. Update workflow references and public documentation, component index and both generated distributions. | W1–W5 and release checks |

## Standing rules

**A script change comes with a test** through the wave regression corpus. **The plugins are rebuilt, and released under a new version** through the release bump and build check. **A wording change says what prompted it** by citing #90. **Shared skills stay general** because the exception is bound to the project's existing DEC and immutable wave inputs. **Both agents read the same file** through the existing phase tool delivery. **Captures on the site are real output** when the phase guide uses a command example. **The page that describes it is updated too** through the phase guide and wave instructions.

## Design

Adapt phase.state's `wave_audits`, `audit_check`, `wave_previous`, `require_dec` and `wave_apply`. Component searches 44e7d6a045f34c5bb7cba484737079f3 and a945122ceb0a47368f0c02863675be59 identify phase.state. Adapt its existing immutable Git-path and decision-row checks. Preserve the old non-override receipt and ordinary fast-forward.

- `wave-accept NN W --candidate SHA --override --dec DEC-NNN` selects the scoped path. Both flags are required together. The owner decision exists in the admitted base or as one new decision row in the exact candidate. The candidate preserves the original rows. The branch still advances through the existing compare-and-swap.
- The planning-path exception applies only to an exact regular Markdown rename inside a single other phase folder, away from dedup and other protected evidence. Preserve the old and new paths and the refusal in the receipt. A candidate that otherwise changes protected planning state continues to refuse.
- A verified review can carry explicit unresolved duplicate/parallel-path IDs under the same owner decision. An unrun, stale, malformed or incomplete review, missing admission or track, unclear candidate ancestry and unsafe ref movement remain failures.
- The override receipt retains the existing phase/wave/ref/base/candidate/tracks/audits fields. An additional `override` object contains the decision ID, exact row SHA-256 and the reproducible findings. Require at least one eligible finding. The reader re-derives the findings and decision for the saved candidate, then compares the result. Earlier ordinary receipts remain readable. Subsequent waves keep their own audit prerequisites.

## Delegated decisions

Use a corpus-first fixture for receipt verification and command exits. Retain the no-receipt recovery follow-up. Treat a recorded scope exception as explicit authority for the reproducible finding only.

## Verification

| Case | Expected outcome |
|---|---|
| W1 | An exact other-phase rename refuses an ordinary acceptance and leaves the ref and acceptance path unchanged. |
| W2 | The same candidate with its complete audit and matching decision succeeds. The acceptance receipt has the correct candidate, decision and findings. Repeating it leaves the same bytes and ref. |
| W3 | The second wave starts and then refuses without its own audit, even with an override for its predecessor. Supplying its audit allows normal acceptance. |
| W4 | Invalid DEC, unrelated protected change, missing or stale review, and moved ref continue to refuse. An unresolved duplicate may be waived only when the review evidence itself is complete and bound. |
| W5 | A modified decision or acceptance record refuses replay. Ordinary saved receipts still validate. |

Use the focused two-wave fixtures in tests/test_tools.py, the related phase branch tests if their inputs change, the generated plugin check, component index, staged and reachability gates. Independent review follows the milestone intake.

The [entry report](phase-3-readiness.json) exited 0. Its hook was selected with a command-scoped Git configuration for this isolated worktree. Every product commit uses the same hook through its command-scoped configuration.
