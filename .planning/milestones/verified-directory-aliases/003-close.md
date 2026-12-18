---
milestone: verified-directory-aliases
station: close
skill: dvtm:process-milestone
scope: close
date: 2026-12-17
gates:
  - command: "\"$P/bin/dvt-python\" \"$S/process-phase/scripts/review_tool.py\" status \"$D/notes/reviews/plan-r1\""
    exit: 1
    output: "unreviewed: .planning/milestones/verified-directory-aliases/notes/verified-directory-aliases-plan.md (changed since .planning/milestones/verified-directory-aliases/notes/reviews/plan-r1 read 5b4557e8f631)"
  - command: "env DVT_GND_ALIAS_TREE=../gnd-193 uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py::test_pinned_gnd_alias_replay"
    exit: 0
    output: "1 passed in 7.68s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py::test_workflow_directory_alias"
    exit: 0
    output: "2 passed in 6.24s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k 'workflow_directory_alias or workflow_index_verification'"
    exit: 0
    output: "51 passed, 1165 deselected in 38.44s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_workflow_routing_setup.py -k 'required_index_delivery or directory_alias'"
    exit: 0
    output: "8 passed, 376 deselected in 34.88s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_sync.py -k required_index_relocated"
    exit: 0
    output: "4 passed, 189 deselected in 20.13s"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base \"$(git merge-base origin/main HEAD)\""
    exit: 0
    output: "No output."
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: "No output."
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py workflow-check --workflow milestone --target verified-directory-aliases/phase-01"
    exit: 0
    output: "{\"action\":\"Ready\",\"catalog\":\".devtools/components/COMPONENTS.md\",\"cause\":\"verified\",\"recovery\":\"\",\"target\":\"verified-directory-aliases/phase-01\",\"version\":1,\"workflow\":\"milestone\"}"
  - command: "python skills/commit-checks/scripts/check.py --staged"
    exit: 0
    output: "changed against fbc9277284ec8eed2aa132bc895447dc73502689 (fbc9277): 0 file(s) differ; 0 to fix, 0 warning(s), 0 to reread"
  - command: "python skills/commit-checks/scripts/reach_gate.py pr --target origin/main --head HEAD --summary"
    exit: 0
    output: "enforced cumulative: 3 obligations, 0 missing"
  - command: "python skills/commit-checks/scripts/check.py --range f6dc290e462ccdedb75d22c48c797b658b30ca1c..HEAD"
    exit: 0
    output: "enforced cumulative: 0 obligations, 0 missing"
  - command: "\"$P/bin/dvt-python\" \"$S/process-phase/scripts/review_tool.py\" status .planning/milestones/verified-directory-aliases/notes/reviews/close-r1"
    exit: 0
    output: ".planning/milestones/verified-directory-aliases/notes/reviews/close-r1: close review by agy (gemini-4-neon-high), done, 0 finding(s) in the ledger"
  - command: "\"$P/bin/dvt-python\" \"$S/coders/scripts/coders_tool.py\" check --base 1762dff9e7bc2dc0a018dd855e52decc7e66ac02 --pending ../close.txt"
    exit: 0
    output: "check: 3 commit(s) checked after 1762dff9e7bc2dc0a018dd855e52decc7e66ac02, 0 refused"
  - command: "ruling: delegated (auto=true) approved .planning/milestones/verified-directory-aliases/notes/close-ruling.md sha256 3e33c3a93bfa281c1b9641cdb60d785257f0df723c35f79158d61db730de097a"
    exit: "n/a -- ruling"
    output: "2026-12-17 · Delegated approval under the owner's instruction “process the milestone for 193 auto=true and use Gemini for reviews” and the milestone-only procedural exception. Close the single phase locally. Accept the GND companion mismatch as a separate residual with the GND maintainer. Leave publication and GitHub issue disposition with the owner."
slow_gate:
  command: "bash devtools/ci_local.sh parity"
  exit: 0
  output: "plugin parity: 8 solo, 12 dual, 207 paths, 61 executable pairs, 0 skipped, sha256=246e2ca693941cb360afbc0a4d729244cf0f037f7890a80a06f792d939a2e543"
evidence:
  - path: .planning/milestones/verified-directory-aliases/001-plan.md
    sha256: 011d896e5d522da7d3eed40a84e9fbbf6e18baf299799214dded298a1325e97c
  - path: .planning/milestones/verified-directory-aliases/002-phase-1.md
    sha256: e408e455ad95002a9b856a7db2c81be019ca1ec9268d449236a7415e4479bf02
  - path: .planning/milestones/verified-directory-aliases/notes/verified-directory-aliases-plan.md
    sha256: ec78749f48d5e8401b91dd842b887988a24c2b2548857baba2c20f754625fb1c
  - path: .planning/milestones/verified-directory-aliases/notes/auto-intake.md
    sha256: 6dc12c6ea1beff476b954a734621aa4574e431cfef30176d562a425540cf05ed
  - path: .planning/milestones/verified-directory-aliases/notes/phase-1-spec.md
    sha256: a58015c6e9a10f94e2710f72aecd6cca6c99f49abf6f80a3171405878d197ccd
  - path: .planning/milestones/verified-directory-aliases/evidence/phase-1/observations.md
    sha256: db3aa2a70079f3c9a086a75646971054cb4560359fe609b8d087306e55612269
  - path: .planning/milestones/verified-directory-aliases/evidence/phase-1/verification.json
    sha256: 19a48ed3f3d842686aff184d5abdda5ddd54e0459675a8ae5336cd4949d5c3af
  - path: .planning/milestones/verified-directory-aliases/evidence/close/verification.json
    sha256: 4c1b6093bb8a76d41cac5c4316a167023aaf62f55c5448ffcbbc255c5fec7cf6
  - path: .planning/milestones/verified-directory-aliases/notes/reviews/close-r1/BRIEF.md
    sha256: 500ebc890f809e7f2bb2acb336e03bc92f8cf066d4bb64e96143e72c71c89849
  - path: .planning/milestones/verified-directory-aliases/notes/reviews/close-r1/brief.json
    sha256: e20a853eb41e6dd9a8132265b6eb9dbc71bab1b64894aeabaf0acfb77bfcf918
  - path: .planning/milestones/verified-directory-aliases/notes/reviews/close-r1/FINDINGS.md
    sha256: cbda01078636d9fdbe07ea02bcdd7d2aa2c6d46e9b4b36d9bfa90e4b5293a47c
  - path: .planning/milestones/verified-directory-aliases/notes/reviews/close-r1/review.md
    sha256: d59819d05aa9797d60d42dd1391b153645e6f75b4d1b9843c928e1764f3a92ed
  - path: .planning/milestones/verified-directory-aliases/notes/reviews/close-r1/run.json
    sha256: 297d57d93bf086c610b8617080fdcbe3d1e25050b3a505385e240ad7f4f94dc6
  - path: .planning/milestones/verified-directory-aliases/notes/close-evidence.md
    sha256: 21716d3d9069504d6e06c8956597d98097328a8e90f4ca0d872d30642ccea5b1
  - path: .planning/milestones/verified-directory-aliases/notes/close-delegation.md
    sha256: bb761145c42fc8990dacf333c613a04351c479a5ca3eac3cd8863289bf591426
  - path: .planning/milestones/verified-directory-aliases/notes/close-ruling.md
    sha256: 3e33c3a93bfa281c1b9641cdb60d785257f0df723c35f79158d61db730de097a
  - path: .planning/milestones/verified-directory-aliases/notes/reviews/phase-1-r1/FINDINGS.md
    sha256: 9afaaf3646a010b5d3c59d82b46f8a8f7faa3cc31abb293b89da579d95dcc97f
  - path: .planning/milestones/verified-directory-aliases/notes/reviews/phase-1-r2/FINDINGS.md
    sha256: 5af1e26a1cb2adfdd9446fd8fde2dd51f24c84ed50aea3af0df515376aaa75d2
  - path: .planning/milestones/verified-directory-aliases/notes/reviews/phase-1-r3/transport/review.md
    sha256: 0416d5bff681cc639966ba56557799af5145890b87c49bb8d4b77185ccbea6b0
---

# Claim

The four plan selectors and offline parity exited 0 on beast-3. The
delegated ruling closes the one-phase milestone locally.

## Gate output (verbatim)

    1 passed in 7.68s
    2 passed in 6.24s
    51 passed, 1165 deselected in 38.44s
    8 passed, 376 deselected in 34.88s
    4 passed, 189 deselected in 20.13s
    enforced cumulative: 3 obligations, 0 missing
    plugin parity: 8 solo, 12 dual, 207 paths, 61 executable pairs, 0 skipped, sha256=246e2ca693941cb360afbc0a4d729244cf0f037f7890a80a06f792d939a2e543

> 2026-12-17 · Delegated approval under the owner's instruction “process the milestone for 193 auto=true and use Gemini for reviews” and the milestone-only procedural exception. Close the single phase locally. Accept the GND companion mismatch as a separate residual with the GND maintainer. Leave publication and GitHub issue disposition with the owner.

## Delivery and review

[Phase 1](002-phase-1.md) completes O1–O5. The final product commit
is e3c940ea. The source and generated readers use the same decision.
Both packages are built at 0.2.82. No release was published.

Gemini requested changes to the first phase patch and its first repair.
The ledgers record [two boundary findings](notes/reviews/phase-1-r1/FINDINGS.md)
and [one suffix finding](notes/reviews/phase-1-r2/FINDINGS.md).
The [third round](notes/reviews/phase-1-r3/transport/review.md) confirmed
the repairs and returned APPROVE. The original plan review status exits 1
because the owner gate covers the amended plan. [001](001-plan.md) keeps
the reviewed and approved digests separate.

The [independent close review](notes/reviews/close-r1/review.md)
assessed the approved plan, both numbered records, verification, authority,
spec, observations and final phase opinion. It returned APPROVE with no
findings. The [procedural evidence](notes/close-evidence.md) supplies
the exact link check and confirms no product difference between the last
reviewed phase revision and the close inputs.

## Open-questions sweep

| Raised by | Question and disposition |
|---|---|
| Plan §10 and [001](001-plan.md) | Which aliases and blockers? [002](002-phase-1.md) closes this with 36 Claude links, 36 Codex links and one planning link to 37 real directories. All three target checks next refused the synced python_reach.py. |
| Plan §10 and 001 | Did delivery and Git views preserve coverage and freshness? [002](002-phase-1.md) closes this for the tested cases. Both installed and relocated readers preserve the census. Staged and historical views ignore live changes. A retarget requires renewed proof. |
| [002](002-phase-1.md) | Who owns the companion mismatch? Accept it as a residual for the GND maintainer to reconcile before retrying the three branches. |

## Refuted premises

A blanket refusal conflated tracked discovery links with hidden source.
The [paired reproduction](evidence/phase-1/observations.md) records the
change from exit 2 in both readers to verified lookup. The same evidence
keeps the separate companion refusal visible. No plan repair remains.

## Refactoring review

None needed. The phase kept one census, one link decision, one inventory
and the existing snapshot mechanism. No deferred refactor was recorded.

## Boundary

This close is local and procedural. See [the evidence](notes/close-evidence.md)
and [delegation](notes/close-delegation.md). No native completion receipt,
driver usage or cost measurement is claimed. The checks cover the selected
cases on beast-3. No full suite, PR, tag, push, main change, GitHub close
of #193 or GND update took place.

## Open questions

None.
