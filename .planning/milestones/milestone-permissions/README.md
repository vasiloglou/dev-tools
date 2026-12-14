# Milestone permissions

[Issue #144](https://github.com/vasiloglou/dev-tools/issues/144) · December 13, 2026 · **[Plan approved by the owner](001-plan.md)** · No phase started

The owner approved five phases to let users remember limited permissions across auto milestones in one repository. The current workflow is unchanged.

## Owner reading order

1. [Approved plan](notes/milestone-permissions-plan.md) · SHA-256 `e8e910ee0b36137e3ddc96b8ee866629fec6a1173a8f22ffce4c2efac5fd4513`. The plan record supersedes the draft status in these exact bytes.
2. [Claude Code review](notes/reviews/plan-r1/review.md) and [findings ledger](notes/reviews/plan-r1/FINDINGS.md). The authorized review requested changes on `d2350ce85bb4f5337afe60f06dadcdadd42be35690bcbcd37184391fdcbb3a26`. The [reverse patch](notes/reviews/plan-r1/plan-to-reviewed.patch) reproduces those bytes. The approved plan includes local revisions for all nine findings. They remain open without committed repairs. The review helper reports the revision as unreviewed.
3. [Phase 1 draft spec](notes/phase-1-spec.md), [16 owner cases](notes/phase-1-corpus/README.md) and [answer key](notes/phase-1-answers.md). These belong to a later, separate phase owner gate.

## What the owner approved

- **Scope.** Keep one-time consent as default. Remember only explicitly approved actions and worktree and branch combinations. A new checkout needs its own addition.
- **Trust.** Use a separate owner signature for enrollment and increases. Keep counters and denials private. A joint restore of both protected stores is outside the proposed rollback guarantee.
- **Spend.** Require an enforceable per-milestone and cumulative bound. No launch route has yet demonstrated that guarantee. If none qualifies, the reviewer reuse criterion stays open.
- **Evidence.** Judge the installed workflow through offline scenarios in both clients and plugins. Keep real measured turns mandatory for implementation and identify any unobserved native behavior.

## Readiness

| Phase | Outcome | Prerequisite |
|---|---|---|
| 1 | Compare action scopes | Phase admission, search evidence and a separate spec gate |
| 2 | Enroll, inspect and revoke | Phase 1 and trusted owner verification |
| 3 | Diagnose and migrate capture hooks | Phase 2 and explicit setup boundaries |
| 4 | Enforce launch and commit limits | Phase 3 and a demonstrably bounded launch route |
| 5 | Integrate and exercise two consecutive milestones | Phases 1–4 |
| Close | Reconcile all four acceptance cases and outstanding questions | All records, independent close review and owner ruling |

Phase 1 is next when the owner selects execution. Its spec remains a draft. The plan ruling grants no authority for additional reviews, implementation, commits or publication.
