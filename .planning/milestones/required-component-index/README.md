# [#177](https://github.com/vasiloglou/dev-tools/issues/177) · Find existing code on the first search

## Phase 1 · Get the first search working

1. **Check the catalog** when a milestone or roadmap starts or a pending request resumes. Read-only commands warn and show the path.
2. **Build or update** at the first writable opportunity. Preserve custom paths and authored entries. Verify coverage and search, then retry the original request. If blocked, explain why and stop.
3. **Test the result.** With ownership disabled and no catalog, “welcome visitor” should find the greeting. “Rotate bitmap” should find nothing. Repeating the request should change no files.

**Fast lane complete locally at `495de0b0`.** All five reproduced [findings](notes/reviews/phase-1-r2/FINDINGS.md) are fixed. See [verification](evidence/phase-1/implementation.md) for the test results and the limits of the earlier evidence lane.

## Phase 2 · Keep it current

Reuse the same check on upgrade, resume and source changes, including the first file in an empty project.

[Approved plan](notes/required-component-index-plan.md) · [Plan gate](002-plan.md) · [Phase 1 decisions](notes/phase-1-ruling.md)
