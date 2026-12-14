# Phase 1 review round 1

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | Hidden headings override visible sections and hidden tables earn credit | yes | blocking | fixed | 76b7b7dee9128011993b1fded1bd700dfa8b1dd1 | test_claim_controls_markdown reproduced three false refusals and two hidden tables accepted at d668165f. All five exit as expected after the repair. |

Gemini 4 Neon High requested changes. One reviewer is one reviewer. The packet was truncated after the diff. The first round saw the diff and could not inspect the entire spec and surrounding sources. This review does not satisfy the released verifier's Claude requirement.

Budget for this diff is two rounds. Stop after the repair review, or earlier if more than half the findings concern the preceding repair or the same reviewer gives flat or rising counts twice with declining severity. Round 1 has one finding and no prior repair.
