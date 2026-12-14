# Phase 4 review ruling

December 14, 2026. Delegated approval under auto=true for repairs to 4cf3bd1611d4033e143645713c19dbcfd108ce5f. The [review](reviews/phase-4-r1/review.md) is a static opinion. Preserve the [spec and amendment](phase-4-spec.md), hard spending ceiling and local-only boundary.

- F1. Git 2.54.0 resolved the active worktree-relative directory with `git -c core.hooksPath=.devtools/hooks rev-parse --path-format=absolute --git-path hooks` (exit 0). Reject the premise for this Git. Add an executable local hook control.
- F2, blocking. The all-values test in Transaction.eligible excludes zero on check while dispatch handles it separately. Require matching verified eligibility with calls remaining under both limits. Require failing tests first.
- F3, blocking. The watcher writes on drift before validating the pending start. The done-state branch admits reentry. Require proof before mutation. The older-Python capture fixture already failed with no pending review. Exercise both affected fixtures with genuine starts.
- F4, completeness. Retain the narrow local config subset and document it. A grant does not promise support for every legal Git setup.
- F5, hardening. Accept CRLF without rewriting the answer. Retain the single marker restriction to avoid ambiguity.
- F6, completeness. The installer supplies dvt-python across projects. Document supported executables and directory constraints.

The real synthetic packet produced an incomplete answer at 64 tokens. A separate offline run with the same packet yielded a terminal verdict within 1024 tokens. Approve the higher output cap for local MLX with the same byte, call and spending controls. Recheck the installed adapter with network access denied. Repair the six inventory and invocation failures without dropping historical assertions.

## Review convergence

| Round | Seats | Per-seat counts | Self-inflicted / total | Blocking / total | Severity ceiling | Verdicts |
|---|---|---|---|---|---|---|
| phase-4-r1 | Gemini 4 Neon High | 6 | 0/6 | 2/6 | blocking | CHANGES_REQUESTED |

One follow-up for blocking repairs within the existing ceiling, then stop. Also stop for a majority of completeness findings, a majority caused by prior repairs, or two consecutive flat or rising counts as severity falls. Changed bytes inherit no opinion. The repair uses measured turn 13 of 20 and the follow-up would use launch 8 of 12.
| phase-4-r2 | Gemini 4 Neon High | 0 | 0/0 | 0/0 | none | APPROVE |

Stop at the authorized follow-up. It reviewed the repair diff at 029ebe9c and the bound context. Its formatting question was checked separately. Git 2.54.0 omitted the trailing slash for `git -c core.hooksPath=.githooks/ rev-parse --path-format=absolute --git-path hooks` (exit 0). No general promise about other Git versions follows.
