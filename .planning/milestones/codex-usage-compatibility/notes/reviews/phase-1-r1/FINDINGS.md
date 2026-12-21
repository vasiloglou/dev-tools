# Findings ledger: phase-1-r1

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
| F1 | Git-managed runtime prefixes lose Node | yes | blocking | fixed | f74aa1af | test_probe_runtime_prefix reproduced P6 with a trusted external runtime and a checkout decoy. The probe exposes only Node from a Git-managed prefix via its private directory. |
| F2 | Equivalent tags, enums, non-null evidence and unused local references fail | yes | blocking | fixed | f74aa1af | Eight test_protocol_equivalents variants reproduced the refusals. The projection accepts disjoint string alternatives and tighter inbound evidence. Outbound pagination still needs null. Duplicate methods, external references and unknown server requests still refuse. |
| F3 | Group cleanup can mask a refusal | yes | hardening | fixed | f74aa1af | test_probe_cleanup_preserves_refusal injected Darwin's group signal error during excess output. The original P9 survives and a remaining direct child is stopped. Installed P8 also exercises the deadline. |
| F4 | A pre-connect refusal consumes a drift retry | yes | blocking | fixed | f74aa1af | test_route_refusal_preserves_retry failed on both installations with insufficient startups. A known pre-connect refusal retains its startup charge and pending work hash. Restoration allows exactly one requalification and the original work. Budget and controller deadlines at that boundary no longer report a probe timeout. |
| F5 | Projection provenance, linked mutations and installed timeout coverage | yes | completeness | fixed | f74aa1af | test_codex_protocol_exports checks independent content hashes for both projections and changes linked fields together. test_inspect_codex_protocol now includes P8 on both sides. The phase evidence reproduces both projections from the full real exports. The release parity probe consumes only the newer fixture, so its three protected inputs remain unchanged. |
| F6 | Decision ownership and literal branches | yes | hardening | deferred | none | Both binary comparisons now use the same generated decision via require_stable at f74aa1af. The adapter still constructs typed observations from the host contract tables. Owner to consider finer model granularity and portability of the temporary root at the next controller milestone. No extra model operation was approved for this phase. |

One reviewer is one reviewer. Claude Code requested changes against 630216e7.
The repairs in 7d36e95f and f74aa1af have focused execution evidence and no
second independent opinion. There are three blocking findings, two hardening
findings and one completeness finding. None is attributed to an earlier diff
repair round.
