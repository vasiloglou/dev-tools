---
milestone: structured-prove-parsing
station: review-ruling
skill: process-milestone
scope: review-ruling
date: 2026-12-15
gate:
  command: "ruling: owner selected Gemini-only evidence records for this milestone"
  exit: "n/a -- ruling"
evidence:
  - path: .planning/milestones/structured-prove-parsing/notes/phase-1-approval.json
    sha256: 3c25771b262ccf347947b9373808b02ca47e2ae47ac92d620ccd045c07972534
---

# Review and completion ruling

On 2026-12-15 the owner selected “Authorize Gemini-only evidence records for this milestone, with no native attestation claim” in response to the disclosed reviewer restriction in released dvtm 0.2.14.

## Decision

Use the evidence lane for structured-prove-parsing, including its phases and close. Retain the approved plan, the phase 1 spec, the original delegated ruling and the active checkpoint. Leave those inputs unchanged. The numbered records will identify the actual Gemini review rounds, their coverage, findings and repairs, checks and refactoring decisions. Later phases depend on those records. Use the existing agy subscription and Gemini 4 Neon High. No added spend or other reviewer is authorized.

## Boundary

The installed phase verifier selects Claude for a Codex driver and requires its corresponding command and model in the receipt. A Gemini run cannot meet that condition. Do not submit a substitute receipt or represent these records as native verification, completion or close. The owner retains merge and release. Keep the private submit and completion checks, independent reviews, test requirements and the existing limits on publication. This ruling leaves the prior milestone untouched.

## Open questions

Carry forward whether a future released verifier can accept the actual approved reviewer. This milestone does not change the verifier.

## Refuted premises

Support for a reviewer in the review helper does not guarantee that the phase verifier accepts that reviewer.
