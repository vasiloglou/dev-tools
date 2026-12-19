## Summary

The independent review of #227 (the fix for #226) found two cases in which `review_tool.py` still can't judge a plan ledger's obligations. #227 deferred both. They are recorded in `.planning/reviews/pr-227-r3/FINDINGS.md` (F2) and `.planning/reviews/pr-227-r5/FINDINGS.md` (F3).

Observed at `c51c98a4`. Both were traced in the source and reproduced in the review rounds. Neither has a regression test yet.

## 1. A moved, marker-selected plan draft makes `status` skip the plan checks

`cmd_status` runs the plan ledger checks only when `plan_subject(root, out, brief)` recognizes the round (`skills/milestone/process-phase/scripts/review_tool.py:4131`). For a draft outside the `notes/*-plan.md` and `reviews/` layout, `plan_subject` (`:3630`) recognizes it only by reading the file on disk: its `dvt-plan-review` line, or `selected_in_history` on that path. Once the file has moved, neither check can run.

Steps:

1. Select `design/draft.md` for plan review with its `dvt-plan-review` line, and complete a plan round on it.
2. Move or delete `design/draft.md`, keeping the brief's head commit.
3. Classify a finding as `add`, citing an obligation the reviewed draft never declared.
4. Run `review_tool.py status <round>`.

Result: the path appears in coverage, but the round's plan ledger checks are skipped. There is no `cite an authorized obligation` problem, and no `cannot verify obligations` either, even though the reviewed blob is still at the brief's head. The plan gate reads history, so `status` and the gate disagree here.

This predates #227. On `58a3fd25`, `plan_subject` needed the file on disk too.

Possible fix: when the file is missing, recognize the plan subject from the reviewed bytes, meaning the head blob whose digest the brief recorded.

## 2. An obligation ID containing a line break can never be cited

`dvt-obligation {"id":"export\ncsv","defer":"later"}`, written on one line with the JSON escape, is accepted by `phase_tool.obligation_map` and by `declared_obligations` (`:3515`). The ID decodes to two lines. A ledger cell can't hold it: writing `export\ncsv` leaves a literal backslash-n after `split_row` (`:3236`), and writing the decoded ID splits the row. An `add` row can't cite it, which reproduces #226 for this ID.

The same applies to any ID that a Markdown table cell can't hold, such as one containing `|`.

Possible fix, as #226's second suggestion: have the planning check (`status --planning`, `check --prerequisites`) refuse obligation IDs that a ledger cell can't represent, before the first review, while the plan can still change.

