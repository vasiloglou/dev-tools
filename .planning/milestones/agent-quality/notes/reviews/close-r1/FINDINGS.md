# Findings ledger for close-r1

All five findings were reproduced. The reviewer requested changes. The revised evidence and rulings are in commit 5bfa9aa.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | Gemini proof scope | yes | completeness | fixed | 5bfa9aa | Compared the documented command with the phase 5 invocation and its CLI exit 124. C6 is partial for Gemini. A proof of the published recipe requires a new owner decision. |
| F2 | Source for the live runner | yes | hardening | fixed | 5bfa9aa | The launch digest matches no available committed runner revision. The trial note and close sweep now distinguish live output, unavailable launch source and offline replay of the committed runner. The source gap remains an accepted residual. |
| F3 | Paid-run authorization | yes | completeness | fixed | 5bfa9aa | The previous README listed commits and subscription reviews. Its execution section now quotes both explicit paid-run authorizations from the owner, dated 2026-11-29. |
| F4 | Disposition of Q3–Q6 | yes | completeness | fixed | 5bfa9aa | Compared the four prior rows with their stated destinations. Each has a delegated ruling and a specific condition to reopen. Q1, Q2 and Q8 also identify the delegated gates. |
| F5 | Status of plan PR 57 | yes | completeness | fixed | 5bfa9aa | A read-only GitHub query returned OPEN for the phase 1 head. The sweep records that observation at close. |

Four of five findings concerned completeness. Under the convergence rule the close used documentary checks and the recorded gate reruns to verify the corrections. No second reviewer opinion was commissioned.
