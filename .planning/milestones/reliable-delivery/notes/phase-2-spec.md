# Phase 2 — Clarify when a review resumes

## 1. Status

awaiting the delegated ruling (auto=true)

## 2. Provenance

[Plan](reliable-delivery-plan.md) §4 phase 2, SHA-256 710c892bf22f550965336520837eb0289d60bc562e706227aed44569cc4e4448,
approved in [001](../001-plan.md). Source ticket [#296](https://github.com/vasiloglou/dev-tools/issues/296) F2 and F3.
Delegation: [intake](auto-intake.md). No independent reviewer has read this spec.

## 3. Obligations

| Source | Requirement | Discharged in |
|---|---|---|
| §4, `continuity` | Unchanged revisions, three choices: reuse the approval, a new round that resumes, an independent replacement | §6.1, T1 |
| §4 | Verify invocation arguments and the review budget | T1 |
| §4 | The reviewer supplies findings. The driver keeps the ledger | §6.2, T1 |
| §4 | The short approval summary uses the head, base, target branch and live tip | §6.2, T1 |
| §4 | Without the old patch or target evidence name the comparison that cannot be made | §6.3, T1 |
| §4 | Posting authority stays separate | §6.1, T1 |
| §5 | Align the PR skill, helper reference and milestone guide | §6 |
| #296 F3 | Check the published guide and both packaged copies | T1, T2 |

dvt-obligation {"id":"continuity","producer":"phase-2","consumer":"phase-2"}

## 4. Standing rules

- **A script change comes with a test.** No script changes. The new test pins existing helper behavior.
- **The plugins are rebuilt, and released under a new version.** The branch already raises the version to 0.3.2, unreleased. Rebuild both plugins and run `build_plugins.py --check`.
- **A wording change says what prompted it.** #296: at unchanged revisions a second round resumed the first reviewer's session where an independent opinion was wanted, and the guide gave the ledger to the reviewer.
- **Shared skills stay general.** The text names no project, account or reviewer model.
- **Both agents read the same file.** One source for both clients. `--no-reuse-session` works for Codex, Claude Code and agy.
- **Captures on the site are real output.** No capture changes.
- **The page that describes it is updated too.** `docs/milestone.html`.
- **Both plugins.** T1 reads both exports. No provider-only difference is added.
- **GND-first, Incremental.** Session selection stays as shipped. No decision rule is added or changed, so there is no model.

## 5. Goal

`tests/test_review_tool.py::test_pr_review_session_choice` exits 0. At one PR revision it shows no launch
for reuse, a resumed session with a new brief for the second round and an unresumed session with its own
brief for the replacement.

## 6. Design

| Capability | Component searches | Decision |
|---|---|---|
| Choose a review session | `independent review session reuse` | reuse `review.rounds` (`review_tool.py run`, `--no-reuse-session`, `--reuse-session`) unchanged |

A new `--independent` alias was rejected. The existing option already does it and #296 asks to document it.

### 6.1 Choice table in `review-pr`, section 1

| The owner wants | What to do | Reviewer context |
|---|---|---|
| The current approval | Reuse it when all four values match. Launch nothing | None used |
| Another look by the same reviewer | New round with a new brief, then `run <dir> --reuse-session` | Remembers the earlier round |
| A second opinion | New round with a new brief, then `run <dir> --no-reuse-session` | Starts without it |

Both new rounds need the owner's authorization and each counts once against the review budget. Plain
`run` in a numbered series resumes when the previous round saved a session. Neither choice permits posting.

### 6.2 Roles and the approval summary

The guide's "The reviewer may link an existing issue" becomes the driver. The helper reference says the
driver fills the ledger and the reviewer supplies findings. The skill's short Approval bullet ends the
review for the four recorded values, not only the head and base.

### 6.3 Missing evidence

| Missing or unverifiable | Comparison that cannot be made |
|---|---|
| The approved round's `diff.patch` | What changed in the PR since that round |
| Its `-target.json` | Whether the target branch or its tip moved since that round |

The affected review covers the full current diff, or integration, and assumes nothing is unchanged.

## 7. Decisions

| Id | Question | Readings and cost | Ruling |
|---|---|---|---|
| D1 | Approval instrument | Corpus-first would repeat argument checks the test already makes. Prose first is enough for guidance | open |
| D2 | Recommend explicit flags or the default | Explicit flags show the choice in the command. The default hides it, which caused #296 | open |

## 8. Tests

| Id | Case | Can fail |
|---|---|---|
| T1 | `test_pr_review_session_choice`: simulated reviewer, one PR revision, three choices, then the wording in the source, the guide and both exports | a wrong session, a reused brief, an extra launch, a drifted copy |
| T2 | the existing follow-up and PR cases in `tests/test_review_tool.py` | changed helper behavior |

```sh
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_review_tool.py::test_pr_review_session_choice
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_review_tool.py -k "follow_up or reuse or pr_"
uv run --no-project --python 3.11 python devtools/build_plugins.py --check
```

The obligation runs command 1. Neighbouring cases run command 2 because they use the same helper. Installed
parity runs separately as the slow command.

dvt-verification {"driver":"claude","slow":{"command":"bash devtools/ci_local.sh parity","trigger":"after changes to installed behavior and at close on beast-3","reason":"Verify both packaged installations offline"}}

## 9. Out of scope

Helper behavior, review budgets, posting, reviewer selection and live reviews.

## 10. Size

dvt-estimate {"source":[25,60],"tests":[50,100],"fixtures":[0,6],"generated":[50,130]}

## 11. Approval instrument

This prose (D1).
