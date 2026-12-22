# Issue 256 close review

**Hold the close.** Claude Code requested changes at 2419a866 on 2026-12-21.
The [review](../../notes/reviews/close-r1/review.md) and [ledger](../../notes/reviews/close-r1/FINDINGS.md)
cover six findings. There is no owner close ruling. The reviewed files remain
unchanged. This summary adds the findings and later reproductions.

## Decision evidence

The [ten declared commands and sweep](verification.json) and the
[parity, inspection and supplemental results](observations.json) describe
only those checks. All ten commands and parity exited 0. The declared checks
missed two incorrect admissions. The gate totals alone cannot support close.

| Check | Result | Evidence |
|---|---|---|
| Four real installed inspections | Both plugins inspected 0.177.4 and 0.179.0 with exit 0, pending qualification. No live turn. | [Observations](observations.json), [replay procedure](../phase-1/README.md) |
| Eight synthetic installed inspections | Four wrong admissions, two expected admissions and two expected refusals | [Inputs and independent payload validation](controls.md), [results](controls.json) |
| Direct drive with the same three variants | Two reached synthetic qualification. Pagination refused before launch. | [Dispatch check](dispatch.md) |
| Missing completion properties and a second checkout on PATH | Both reproduced the reported behavior | [Follow-up checks](follow-up.md) |

The protocol checks cannot establish that any upgrade is qualified. The
supervisor still requests an authorized measured turn. The only cited live
pilot used 0.177.4 in the earlier milestone. Driver capture for this phase
had an explicit exception in [the phase note](../../notes/phase-1-capture.md).

## Scope and integration

The beast-3 checkout had origin/main frozen at 80cd27ce. On that base the
untagged release diagnostic exited 1 as expected. The local tracking ref at
b5a90938 already names 0.2.111. Thirteen paths overlap, including release
pins, parity cases and generated evidence. No integration, bump, approval
change, PR, tag or publication was made for this review.

The approval digest in verification.json binds the approved plan. The seven
sweep entries cover the two plan questions and five lines from record 002.
The released reader validated the sweep and the retained records. This
procedural review supplies no native attestation. The phase did not use
native progress. The two late dispatch checks and F4–F5 reproductions were
outside the 21-file brief. They are the implementer's observations.
