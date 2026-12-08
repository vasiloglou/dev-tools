# Findings

| ID | Class | Disposition |
|---|---|---|
| 1 | blocking | Fixed. Existing output requires itself as previous input. Previous scope and ancestry are checked. The CLI regression expects exit 2 without the previous file. |
| 2 | blocking | Fixed. An omitted prior mapping remains stale until disposition, and verified publication refuses it. The regression checks preservation of the prior bytes. |
| 3 | blocking | Fixed. Historical rulings cannot become current again through reuse. Reviewed replacements require a new ruling identifier. |
| 4 | blocking | Fixed. Unsupported source is retained in the census and cannot support active mappings in this adapter. |
| 5 | blocking | Fixed. Mapping identity and ruling fields must be nonblank strings. The integer-ID regression exited 1 before the fix and 0 after it. |
| 6 | hardening | Fixed for census preservation. Preserve any exported ownership even for out-of-scope, symlink and unsupported paths. Nested gitlink contents remain out of this committed-tree adapter's scope. |
| 7 | blocking | Fixed. Verified publication requires resolved selected Python sources and a nonempty mapping set when the view contains indexed sources. Per-component semantic coverage is an admission criterion for Phase 5. |
| 8 | hardening | Typed delegation rows now include a responsibility ID. Cross-assertion validation and reconciliation of shared implementations belong to maintenance. A destination can be supported by a reviewed delegation locator even when there is no separate ownership assertion. |
| 9 | hardening | The dangling endpoint is now exercised against current evidence. The focused test adds omitted history, withdrawal, unresolved census, reused ruling and unsupported evidence. Broad mutation testing remains outside this phase. |
| 10 | hardening | The replacement flushes and syncs output bytes before rename and refuses output symlinks. Snapshot files are owner-only. Directory sync guarantees across power loss were not measured. |
| 11 | hardening | Replayed all five retained Git revisions and recorded per-step digests. The first census cross-check used git ls-files from the clean pinned checkout. The independent mutation-key appointment and freeze were skipped at the owner's direction. |
| 12 | blocking | Fixed for artifact integrity. Each mapping binds a review artifact by SHA-256 and verification requires the matching bytes. Human identity authentication and validating signed decisions belong to Phase 5. |
| 13 | completeness | Previous JSON lists give a controlled failure. Exact path spellings, repository blob bytes and content-keyed history remain the Phase 2 contract. |
