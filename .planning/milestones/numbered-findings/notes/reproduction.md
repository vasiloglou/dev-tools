# Issue 178 reproduction on beast-3

2026-12-16. Source e218f4fb8d8854fc47954e4c18044f1fd2a58fbd. Python 3.11.18 virtual environment. Used the existing tests/test_review_tool.py project fixture, plan_brief and fake Codex CLI with FAKE_REVIEW set to the issue example. No live AGY request.

    1. **First finding**
    2. **Second finding**

    VERDICT: CHANGES_REQUESTED

The fixture committed the plan. The brief and review_tool.py run notes/reviews/plan-r1 --wait each exited 0. Wrote the existing plan_ledger(plan_row(), plan_row(fid="F2")) to FINDINGS.md. The review_tool.py status notes/reviews/plan-r1 command exited 1.

    notes/reviews/plan-r1: plan review by codex (codex default), done, 2 finding(s) in the ledger
      problem: codex: require unique finding IDs and one terminal verdict
      problem: codex/F1: unexpected or repeated finding
      problem: codex/F2: unexpected or repeated finding
    reviewed: notes/plan.md (notes/reviews/plan-r1)

The SHA-256 of review.md still equaled run.json's review_sha256 after status. In a separate check_ledger call with the agy seat, replacing only the two numeric markers with F1. and F2. removed all three ID errors. The open disposition and missing reproduction evidence diagnostics remained. The defect is independent of reviewer transport.
