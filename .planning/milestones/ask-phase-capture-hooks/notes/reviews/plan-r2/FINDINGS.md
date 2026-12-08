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
| F1 | No evidence path for reusing a source | yes | blocking | fixed | 4227dac | Repair at plan §2 and spec B1. Focused capture tests exited 0 and include a fresh entry success and cross-activation refusal. |
| F2 | Auto setup consent is ambiguous | yes | blocking | fixed | 4227dac | Repair at plan §2 and spec D1. Explicit separate authorization, bundled when known, applies even with auto delegation. |
| F3 | This phase's capture path was missing | yes | blocking | fixed | 4227dac | Repair at plan §9 and spec V6. Current activation is absent. Real arm, entry and completed checks are explicit gates and remain pending. |
| F4 | Bare scenario labels omit instrument and coverage | yes | blocking | fixed | 4227dac | Repair at spec V1–V8. Added a scenario evidence file, focused controls, generated-candidate reviewer replay and actual capture checks. |
| F5 | Unavailable controller and stale native paths | yes | hardening | fixed | 4227dac | Repair at plan §§2–3 and spec B2. Require an available controller, refer to client docs and check the resolved adapter path and scope. The local adapter path illustrates the version mismatch. |
| F6 | Milestone page omitted | yes | blocking | fixed | 4227dac | Repair at plan §3 and spec V7. The existing capture paragraph and auto guidance on that page were confirmed. A prospective merge conflict remains a coordination risk. |
| F7 | Decline implies optional measurement | yes | blocking | fixed | 4227dac | Repair at plan §§2, 4 and spec B3–B5. All completion requires an observed turn. Independent work can continue. |
| F8 | Boundary section missing | yes | completeness | fixed | 4227dac | Repair at spec Boundary. Retained the unresolved native-client limit and the distinction from fixture evidence. |
| F9 | Local close cannot establish owner publication | yes | blocking | fixed | 4227dac | Repair at plan opening and §4.5. The predicate applies to generated candidate bytes. |
| F10 | Inconsistent size estimate and source attribution | yes | completeness | fixed | 4227dac | Repair at plan §1 and spec Size. Consolidated the estimate and attributed the limits to PR #106 reviews. |

Repaired packet reviewed by round three: plan SHA-256 `d9b7b3317967916a6290f9bf381fb0244beb47f991bec53ce0a9f013bc7ffd2a`, spec SHA-256 `c7804221732840ba293975093090ff66cf3454c0978bd072863c3533285c04c3`. This ledger records repairs in those draft bytes. The changes carry no independent review opinion until the next round finishes.

The amended plan and the spec bytes reviewed in round three are committed at `4227dac`.
