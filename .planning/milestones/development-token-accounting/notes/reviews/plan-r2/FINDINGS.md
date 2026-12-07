# Findings ledger: plan-r2

One row per finding the review returned, under the reviewer's own id. Fill every cell:

- Reproduced: yes or no. A finding is believed only once it is reproduced against the bytes.
- Class: blocking, hardening or completeness, assigned here, not by the reviewer
  (review-convergence.md).
- Disposition: fixed, deferred, rejected or open.
- Repaired at: for a fixed finding, the commit or tag that holds the repaired bytes. Those
  bytes are unreviewed until a later round reads them; `review_tool.py status` says which.
- Notes: the regression test for a fixed finding, the target for a deferred one, the reason
  for a rejected one.

If the review returned no findings, replace the table with the line: No findings.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | Q6 lacks a comparison unit and rate authority in the plan | yes | blocking | fixed | 492f815 | The agent-quality close requires both choices at a plan gate. The research note links vendor sources, while the plan leaves the choice open. Propose USD API-equivalent under an explicit dated rate scenario using published OpenAI and Anthropic rates. Keep provider token buckets descriptive and require the close to reproduce one priced case per provider and show unpriced coverage. |
| F2 | Phase 1 fixture checks have no executable subject | yes | blocking | fixed | 492f815 | The reviewed spec lists inputs and expected rows with no program that derives them. Add a small evidence-only runner and a deliberate failing control, and keep the production importer in phase 2. |
| F3 | The deadline for pinning the phase 1 trial is ambiguous | yes | hardening | fixed | 492f815 | Plan section 9 and spec Checks both leave timing relative to the owner gate unclear. Require exact commands, scope and expected outcomes in the spec submitted for the phase 1 owner gate. |
| F4 | The phase 1 pilot can reuse a sample with known outcomes | yes | hardening | fixed | 492f815 | The December 3–5 Codex sample and the December 5 Claude subtotal are exploratory results already recorded. Reproduce them separately if useful. Pin an independent holdout or a future bounded observation window before examining its outcomes, and record any unavailable sources. |
| F5 | C2 can label incomplete historical usage as cost-to-date | yes | blocking | fixed | 492f815 | C2 requires neither a complete inventory nor a coverage threshold. Rename the deliverable to observed historical subtotal. Require dates, hosts, sources, scope and known-run counts, and show unknown completeness where the denominator is unavailable. |
| F6 | C3 does not fix which interactive paths must work | yes | blocking | fixed | 492f815 | Require one named interactive path per assistant and an exercise where a single session crosses a phase boundary. Also require the automated reviewer path. Identify any reductions in coverage for an explicit owner ruling. |
| F7 | A project-wide review inventory needs the pull-request rounds | yes | hardening | fixed | 492f815 | The research note's 39 is accurate for milestone reviews. A structured checkout census verified 11 additional tracked PR reviews and no sibling review logs for any of the 50 completed ephemeral Codex runs. Phase 2 should enumerate both review locations, state its tracked/untracked convention and label uncaptured usage. |
| F8 | Historical replay has no durable input contract | yes | blocking | fixed | 492f815 | Plan section 9 calls for replay while no phase defines how to pin inputs before transcript retention or archival changes them. Propose a local private manifest and retained allowlisted normalized observations with source and adapter digests. Reconcile shared aggregates from sanitized evidence and use redistributable fixtures to verify parser behavior independently. |
| F9 | Terminology and naming the review helper as a capture point | no | completeness | rejected | — | The wording difference has no observable effect, and the reviewer marked it as style. The launch point is a candidate for the substantive C3 change under F6. The phase 3 spec can test the mechanism. |
