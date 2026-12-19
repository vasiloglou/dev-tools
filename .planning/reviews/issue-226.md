## Summary

A new milestone plan whose obligations use word IDs can never pass the native plan gate once its first review round returns a finding repaired by an addition. `phase_tool.py milestone setup` fails with `PLAN_REVIEW: <seat>/F1: cite an authorized obligation`, and no later commit can clear it.

Observed with `dvtm` 0.2.93.

## Why it happens

The `start-milestone` skill asks for "a stable ID" per obligation, and its own example uses word IDs:

```text
dvt-obligation {"id":"list","producer":"phase-1","consumer":"phase-1"}
dvt-obligation {"id":"csv","defer":"export milestone"}
```

The plan gate accepts something narrower. In `skills/process-phase/scripts/review_tool.py`:

- `plan_obligations` collects only IDs that match `O\d+[a-z]?` at the start of a line in the reviewed plan bytes.
- `plan_rows` rejects a ledger row with Action `add` whose Obligation is not in that set.
- `verify_rows` checks the first classification commit, and refuses any later change to the Action or Obligation columns ("classification changed after review").

So a plan that follows the skill's example has an empty obligation set. Every `add` row fails, at the classification commit, permanently.

## Reproduce

1. Write a milestone plan with `dvt-obligation {"id":"list",...}` and a matching table row named `list`. Commit it.
2. Run one plan review round that returns at least one finding.
3. Classify the finding in `FINDINGS.md` with Action `add` and Obligation `list`. Commit before repair, as the skill requires.
4. Repair the plan, record the repair commit, write the plan ruling.
5. Run `phase_tool.py milestone setup --name NAME --phase phase-1 --harness claude --format json`.

Result: `PLAN_REVIEW ... cite an authorized obligation`.

Also observed: `review_tool.py status <round>` resolves obligations against the current plan, not the reviewed bytes. After the plan is renumbered to `O1`… and the ledger is updated, `status` is clean while `milestone setup` still fails. The two commands disagree.

## What does not recover it

- Renumbering obligations in a later draft: the gate reads the reviewed bytes.
- Editing the ledger's Obligation or Action column: refused as a changed classification.
- A second review round: the gate re-verifies round 1 first.

The only route left is rewriting the classification commit, which the workflow should not require.

## Suggested fixes

Either would do:

1. Have `plan_obligations` also accept the IDs declared by `dvt-obligation` lines in the reviewed plan, so the ledger can cite what the plan declares.
2. Or make the skill and its example require `O`-numbered IDs, and have the planning check (`status --planning` or `check --prerequisites`) refuse other IDs before the first review, while the plan can still be changed.

Separately, `review_tool.py status` and the gate should resolve obligations against the same bytes.

A recovery path for plans already caught would help too, for example an owner-ruled ledger correction recorded as its own commit.

