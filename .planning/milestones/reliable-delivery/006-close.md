---
milestone: reliable-delivery
station: close
skill: dvtm:process-milestone
scope: close
date: 2026-12-23
gates:
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_capture.py::test_claude_delivery_diagnostic"
    exit: 0
    output: "2 passed in 6.56s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_review_tool.py::test_pr_review_session_choice"
    exit: 0
    output: "1 passed in 3.60s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugins.py::test_decision_manifest_parity"
    exit: 0
    output: "1 passed in 6.87s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_review_tool.py::test_panel_harness_routes"
    exit: 0
    output: "18 passed in 2.68s"
  - command: "uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -q --tb=short -n 4 tests/test_usage_capture.py"
    exit: 0
    output: "332 passed, 2 subtests passed in 249.74s (0:04:09)"
  - command: "uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -q --tb=short -n 5 tests/test_review_tool.py"
    exit: 1
    output: "24 failed, 420 passed, 1 skipped in 258.56s (0:04:18)"
  - command: "uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -q --tb=short -n 4 tests/test_plugins.py"
    exit: 1
    output: "9 failed, 270 passed in 87.22s (0:01:27)"
  - command: "uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -q --tb=short -n 6 tests/test_release_plugins.py"
    exit: 0
    output: "40 passed in 491.75s (0:08:11)"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range origin/main..HEAD"
    exit: 0
    output: ""
  - command: "reach_gate.py pr --target origin/main"
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base \"$(git merge-base origin/main HEAD)\""
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 python skills/coders/scripts/coders_tool.py check --base origin/main"
    exit: 1
    output: "check: 19 commit(s) checked after origin/main, 1 refused"
  - command: "ruling: delegated (auto=true) approved .planning/milestones/reliable-delivery/notes/close-ruling.md sha256=ea47ca2e174d91dc7db452b4ff7a50e6674cc3cbd975ba50810f4f52f3a60fe8"
    exit: 0
    output: ""
slow_gate:
  command: "bash devtools/ci_local.sh parity"
  exit: 0
  output: "plugin parity: 8 solo, 12 dual, 208 paths, 61 executable pairs, 0 skipped, sha256=cd1007d6e57d676735d2b37dd1366e53ecffe4e3e686370188c646e10739435b"
evidence:
  - path: .planning/milestones/reliable-delivery/001-plan.md
    sha256: 937b7e2b6f7f845fa8edac2afb4ebc5dd1159b87761ef75aebfbe83be9e59721
  - path: .planning/milestones/reliable-delivery/002-phase-1.md
    sha256: 5fb1cae871f8a69cf2fd71ef213768c90cbd3e096368ea400062ca23bad90b96
  - path: .planning/milestones/reliable-delivery/003-phase-2.md
    sha256: d1f372313f86ef1f782864a046eefe467ea353c4be28c8ddd91122ce683364f5
  - path: .planning/milestones/reliable-delivery/004-phase-3.md
    sha256: 1242825f45333216ddf8b638b11ca1b807d0c0f8fd4a174b2697139e4c5c5fa4
  - path: .planning/milestones/reliable-delivery/005-phase-4.md
    sha256: 38f75162cb237a8826329477cfb62383ca3005b1a1f586d91369e75571494933
  - path: .planning/milestones/reliable-delivery/evidence/close/verification.json
    sha256: 4bf3f2be527a640e5f2d2bd8cde9042747da5d6d6d0aa8f12beacac646cdcc47
  - path: .planning/milestones/reliable-delivery/evidence/close/failures.txt
    sha256: 98c6e7a4ce068011a56ac9f4c61d815001b9e810b558e73be5ad20160c9110c6
  - path: .planning/milestones/reliable-delivery/evidence/close/repairs.patch
    sha256: ad67e2232d90e199fb4f0503d72ae445bdb45c4fbc577881ef52e705011e2914
  - path: .planning/milestones/reliable-delivery/notes/reliable-delivery-plan.md
    sha256: 710c892bf22f550965336520837eb0289d60bc562e706227aed44569cc4e4448
  - path: .planning/milestones/reliable-delivery/notes/study-decisions.md
    sha256: 3ed01bfcbf34796e7250407cf9505dd5df4f8aca4f92fb5d39221cde183fa4fd
  - path: .planning/milestones/reliable-delivery/notes/study-rulings.md
    sha256: 088231624f8d5de60c7e2c163e6a9f5c6bff33600f4e40a7a3cb77ce2fb6ecd5
  - path: .planning/milestones/reliable-delivery/notes/scope-approvals.md
    sha256: fed03b5a37737afaa9c3ca486b4374b45b7058f1b9e5c48fd126e2f0f47d8e94
  - path: .planning/milestones/reliable-delivery/notes/close-ruling.md
    sha256: ea47ca2e174d91dc7db452b4ff7a50e6674cc3cbd975ba50810f4f52f3a60fe8
  - path: .planning/milestones/reliable-delivery/notes/reviews/close-r1/BRIEF.md
    sha256: 0ff63131007245381848ed971c9880897f2185ff89c7bce12a1e271417c0eefe
  - path: .planning/milestones/reliable-delivery/notes/reviews/close-r1/brief.json
    sha256: 4ec033548f8d943253c32eb67f68239539ccce7b1fe5d6c0ff89fbf73f3b8c1e
  - path: .planning/milestones/reliable-delivery/notes/reviews/close-r1/review.md
    sha256: 542bc094521f3578c3a0b94c91a7c9a3230c094c6861aff66e608d6ba5ed31cf
  - path: .planning/milestones/reliable-delivery/notes/reviews/close-r1/run.json
    sha256: 7d42b322dc93ab6d20c0ffc48d0b43970eee0e6dc885df55517fa37523bd0da4
  - path: .planning/milestones/reliable-delivery/notes/reviews/close-r1/FINDINGS.md
    sha256: 073a34abccb30d2bac1686aee15780e7d951127f77c0f106364d3e11f6c96455
---

# Claim

Reliable delivery meets its four exit requirements offline in both plugins, at version 0.3.4 with main 4f7c290b merged.

| Phase | Result | Record |
|---|---|---|
| 1 | A failed submit check says whether an event arrived, went elsewhere or matched | [002](002-phase-1.md) |
| 2 | A pull request review states its three session choices and what each reuses | [003](003-phase-2.md) |
| 3 | Plugins build only from a verified decision manifest | [004](004-phase-3.md) |
| 4 | A project panel refuses a seat without a verified coding assistant | [005](005-phase-4.md) |

## Gate output (verbatim)

Commands, exits and summaries are in the front matter. All ran on beast-3 except the range, reach and attribution
checks, which ran in this checkout. Two test files exit 1 with the [33 tests](evidence/close/failures.txt) that also fail
on main. The attribution check exits 1 on a2376d26, which has no Coded-By line. The full suite was not run.

## Boundary -- what this result did NOT establish

No live client, panel seat or reviewer route was qualified. Installed behavior was tested from the built plugins and
not from a release. The failures on beast-3 were compared with main and not investigated. The whole plugin parity
test file was not verified on this branch.

## Question sweep

| Question | Answer | Disposition | Owner |
|---|---|---|---|
| What can a failed submit prove without a live client? | Only which of three offline outcomes occurred: no event, an event for another session or checkout, or a matching event. It cannot prove that a current client delivers the prompt text. Evidence: 002-phase-1.md and test_claude_delivery_diagnostic. | Residual: Live delivery is unverified for both clients | the maintainer |
| Which panel routes have live evidence? | None from this milestone. All 16 CLI routes were described offline and 12 chat API routes are refused. Evidence: 005-phase-4.md. | Residual: No live seat is qualified | the maintainer |
| #288 · Does a measured wait justify an overlap trial, and who owns the decision? | No measured wait exists. The owner ruled hold on 2026-12-23. Evidence: notes/study-rulings.md. Issue 288. Gap: commit aa1d0bb1 and its review are in no reachable copy and no wait was measured. | Deferred to #288, after a recorded wait with two approved plans and an approved trial plan with its findings settled | the maintainer |
| #209 · Should the timing pilot remain paused, and who owns any renewed budget? | Yes. The owner ruled keep paused on 2026-12-23 and owns any budget. Evidence: notes/study-rulings.md. Issue 209. Its latest comment reports zero complete pairs. Gap: amendment d0441bf6 is in no reachable copy. | Deferred to #209, after a ruling on the amendment, a revised spec, frozen inputs and a budget | the maintainer |
| #221 · Is there explicit authority to start the CLI study, and who owns the hold? | No. The owner ruled hold on 2026-12-23 and owns it. Evidence: notes/study-rulings.md. Issue 221. Gap: no setup or trial has run, so there are no observations. | Deferred to #221, after an explicit start, within two engineering days and with no paid prompts | the maintainer |
| Does a current Claude Code or Codex client deliver the prompt text unchanged in the `prompt` field of a submit? | Unknown. No live client was qualified. A client that changes it gives the no-event outcome. Evidence: 002-phase-1.md. | Residual: The same live gap as the first question | the maintainer |
| Who repairs the 65 wave and branch tests and the one workflow test that fail on main on beast-3? | The maintainer. 002-phase-1.md reports them on unchanged main, but no file lists the test names, so that comparison cannot be rechecked from the evidence. | Deferred to a separate change | the maintainer |
| Should the helper refuse or warn when an agy packet exceeds what the client delivers? | It should at least warn. Gemini's packets were truncated in phases 1 to 4. Evidence: their review.md files. | Deferred to the next change to the review helper | the maintainer |
| Who repairs the 24 native review tests that fail on main on beast-3? | The maintainer. They fail on unchanged main. | Deferred to a separate change | the maintainer |
| Who repairs the nine plugin tests that fail on main on beast-3? | The maintainer. They fail on unchanged main. | Deferred to a separate change | the maintainer |
| Should the panel's activation also refuse an API pin, or is the refusal at launch enough? | The refusal at launch is enough. test_panel_harness_routes activates API pins and shows that a project panel launches nothing. | Residual: An owner can activate pins that a project panel then refuses | the maintainer |

## Independent review

Gemini, gemini-4-neon-high, returned CHANGES_REQUESTED ([review](notes/reviews/close-r1/review.md)). It read all four
earlier repairs and found no defect in them. Its five [findings](notes/reviews/close-r1/FINDINGS.md) concern the close
evidence. They are repaired, with one part of F5 rejected. The six approved launches are used, so no reviewer has
read the repaired evidence. One reviewer is one reviewer.

## Plan repairs

The plan cites commits aa1d0bb1 and d0441bf6. They are in no copy we can reach. The premise is retired here and the
plan keeps its approved bytes.

## Decision

The [delegated close ruling](notes/close-ruling.md) approves the close. The owner's own
[study rulings](notes/study-rulings.md) keep #288, #209 and #221 on hold. Merge and release stay with the owner.

## Refuted premises

- One review per phase and one for the close fits one session. A lost launch in phase 1 needed a sixth.
- Checks can run side by side without limit. An overloaded host made parity and five release tests fail once.

## Open questions

None.
