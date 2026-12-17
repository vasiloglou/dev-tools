# PR 179 · AGY round 1

AGY requested changes on 334e6c3c. Its display cut off inside an archived phase patch. The retained GitHub diff is complete at 771858 bytes. The supplemental reviews use named, digest-bound product packets and a separate copy of the close ruling. They are scoped reviews, not a claim that AGY inspected every historical artifact.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | Truncated review before shipped files | yes | blocking | fixed | abfc72ed | The reported cutoff is in an archived patch. Round 2 explicitly verified all four files including the final attestation, reported no truncation and found issues in the updated source. The inputs preserve product changes and hash duplicate exports. The AGY client limit remains external. |
| F2 | Missing claim 7 result | yes | blocking | fixed | abfc72ed | Shell quoting stripped the word closed. The focused packet includes the close ruling and attestation. The corrected round 2 claim specifies closed with the separate AGY build. Replay on beast-3 returned closed on 334e6c3c and d04e30f7 with record digest fc3fd80fc4e8115f3b256905c1e1a7c6924b73ce0be90e96bda893b5c29b0d88. |
| F3 | Plain numbered steps and numerical prose break explicit IDs or empty approvals | yes | blocking | fixed | adc89b29 | Reproduced on the installed helper, including 2**31, 0 **errors** and a numbered empty approval. test_plan_triage_numbered_findings_prose and both installed probes cover the repair. |
| F4 | Thematic breaks and unsupported title layouts | yes | hardening | fixed | adc89b29 | Spaced hyphens and asterisks reproduced as competing bullets. The prose tests now exercise separators. The other examples reproduced but fall outside the contract. The reference and site now specify single-line titles and unnumbered report headings. Numbered bold headings still require ledger rows under APPROVE to prevent silently dropping findings. |
