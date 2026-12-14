# Phase 1 · Proposed answers

These answers await the owner gate. Labels M, N and L refer to the exact diagnostics in [the draft spec](phase-1-spec.md). A successful entry prints the target run ID privately. Every refused CLI call here exits 1 with empty stdout. The unchanged option parser handles malformed syntax separately.

| Case | Required observation |
|---|---|
| C01 | M for each direction and subdirectory. |
| C02 | M. Another unit can explain where submit happened without supplying any evidence for B. |
| C03 | N in both trials. No search for another journal. |
| C04 | N in every trial. Same repository history in X gives no shared worktree registration. |
| C05 | N for each status and role. |
| C06 | N for ineligible or absent foreign evidence. The predicate returns false for a lone non-object row. No CLI claim for a structurally corrupt journal. |
| C07 | N for both ambiguous sets. Never choose a first or last foreign entry. |
| C08 | Exit 0 with B's ID when B has one matching open entry, including when A is also open. After B stops, an entry request with only A open gives M. The existing completed check for B can still succeed. |
| C09 | L for multiple local entries. Preserve the original binding refusal for each missing or changed B binding, and the original session refusal for an empty session. |
| C10 | Listing exits 0 with only B's entries, initially an empty array. A's ID is refused for completion. B's exact observed ID exits 0 with only B's coverage. |
| C11 | Each invalid completion exits 1 with its existing recovery or activation diagnostic. No M, N or L substitution. |
| C12 | Unsafe paths or permissions are refused first. If only the extra registration check fails, return N. No Git error text is exposed. |
| C13 | No private marker in errors, no foreign data in successful output, no edits to journals, lock files, bindings or checkout. Apply this check throughout C01–C12. |
| C14 | A healthy installed gate exits 0. Each mutation makes the behavioral check exit 1, including both copies changed together. Exercise the probe independently when an earlier package consistency check refuses first. |
