---
milestone: review-panel
station: close
skill: n/a -- post-merge CI repair
scope: close
date: 2026-12-08
gates:
  - command: 'GitHub Actions gates on merge commit 2e40466'
    exit: 1
  - command: "DVT_REQUIRE_PANEL_BOUNDARY=1 pytest tests/test_review_tool.py -q -k '(review_panel or panel_cli_boundary or panel_hold) and not live_synthetic'"
    exit: 0
---

# Post-merge CI follow-up

## Claim

The macOS Python 3.14 matrix job failed its reviewer-timeout test. Both Linux jobs exited successfully. The test now returns a modeled reviewer timeout directly so that it verifies the six retained results without competing with a 600 ms round deadline.

## Gate output

The original macOS run reported `1 failed, 1782 passed, 7 skipped`. The only failure was `test_review_panel_late_timeout_keeps_earlier_results`, which observed an interrupted round when it expected an eligible one. The focused repair run reported `13 passed, 106 deselected in 5.11s`.

[Original matrix](https://github.com/vasiloglou/dev-tools/actions/runs/48131738461)

## Boundary

The fix changes the test fixture only. Saved Light and Full evidence remains in records 004 and 005. The full replacement matrix runs on main when this addendum merges.

## Open questions

Verify the replacement matrix after merge.
