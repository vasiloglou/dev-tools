# Findings ledger for phase-1-refactoring

[Antigravity answer](review.md) · [Reviewed patch](../../../evidence/phase-1/refactoring-input.patch)

The reviewer confirmed the last fixture hunk and no truncation. The source and test diff ends at `43fa3c03`. Probes ran on beast-3 at `163f16b8`, which adds only reach evidence. Each started from the disposable greeting project in [test_tools.py](../../../../../../tests/test_tools.py). The verdict is CHANGES_REQUESTED.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| 1 | Delivery classification counts an unrecognized origin as a shipped file. | yes | blocking | fixed | 7404bc85 | A vendor Python file with a matching local sync row and receipt yielded Ready, exit 0. Without the receipt the same file gave ambiguous_scope, exit 2. Require evidence of actual delivery. |
| 2 | A newly added capability can make an unchanged component's control impossible to retain. | yes | blocking | fixed | 7404bc85 | After verification, adding “rotate bitmap” to the second component gave stale_proof 3. Keeping the original negative gave probe_failed 2. Changing it gave invalid_probes 2. Section 6 explicitly requires retention for unchanged source. The [D2 ruling](../../phase-1-ruling.md) permits a change only for the failing probe and a demonstrated collision. |
| 3 | The installed reader rejects path aliases above the plugin. | yes | blocking | fixed | 7404bc85 | A directory alias produced missing_reader 2. The canonical path produced missing_proof 3. The [live retry](../../../evidence/phase-1/walkthroughs.md) also isolated parent segments. Preserve checks on actual reader and in-tree redirects. |
| 4 | Roadmap entry has two execution paths and malformed replies escape. | yes | blocking | fixed | 7404bc85 | With a simulated failed child, plain text raised JSONDecodeError. An empty index or missing clean guidance raised KeyError. The ungoverned branch changes process import state and the receipt reader omits duplicate-key checks. Use a single isolated child call. |
| 5 | A draft marker check rejects legitimate lowercase prose. | yes | blocking | fixed | 7404bc85 | “manage todo items” survived write, then inspection gave entry_gap 3 and verification invalid_entry 2. The built-in validator already checks draft markers. |
| 6 | English error text controls the dependency decision. | yes | blocking | fixed | 7404bc85 | A missing module named “distribution not installed.py” produced missing_dependency 2 for a nonexistent external.toml. Separate dependency errors from local validation. |
| 7 | Embedded repository contents remain invisible. | yes | hardening | fixed | 7404bc85 | An untracked nested repository containing a Python file outside the host root gave Ready 0. Reproduced the embedded case only. Flag uncertain boundaries without traversing other repositories. |
| 8 | Single multiline approval and CLI error context. | yes | blocking | fixed | 7404bc85 | Pretty-printing the one valid approval produced ambiguous_scope 2. A malformed command took the target after the option terminator. Repeated workflow flags reported the first value. Bare search returned workflow JSON. All three exited 2. |
| 9 | Settings receipt, diagnostics, file types, proof permissions and routing origins. | yes | hardening | fixed | 7404bc85 | A directory at COMPONENTS.md gave invalid_settings 2. A newline in a path produced two diagnostic lines. The empty-row predicate and origin list differ by inspection. A private temporary proof mode alone violates no stated requirement. |

The review supports the single canonical reviewer source, Git base handling, sorted exclusion roots and idempotent proof writes. Keep independently synced commands self-contained. The most useful reduction is removing the second roadmap execution path and duplicate draft check.

## Repairs at 7404bc85

The new regression selection exited 1 with 12 failures before the changes. After repair all 17 cases exited 0. The [follow-up](../phase-1-r2/review.md) examined the nine changes. Numbers here refer to the original cases. Newly identified boundaries in argv handling, directory types and partially formed child output remain separate in [round 2](../phase-1-r2/FINDINGS.md).

The reader now checks known delivery origins and repository boundaries. It replays the prior query before allowing a D2 collision repair. It relies on the existing draft validator and uses typed dependency diagnostics. Both roadmap paths use the same isolated process. The old import-path manipulation and hand-written option scan are gone.
