---
milestone: held-by-checks
station: phase-3
skill: process-phase
scope: phase-3
date: 2026-11-29
gates:
  - command: "python3 .planning/milestones/held-by-checks/notes/phase-3-corpus/check.py (at 7ade622)"
    exit: 1
    output: "unrecognized arguments: --record"
  - command: "python3 .planning/milestones/held-by-checks/notes/phase-3-corpus/check.py"
    exit: 0
    output: "search recorded once; ordinary search remained read-only; unbound brief refused"
  - command: "uv run --no-project --with pytest python -m pytest tests -q -rs (initial implementation)"
    exit: 1
    output: "1 failed, 645 passed, 3 skipped; own-index expected 4 unread calls"
  - command: "uv run --no-project --with pytest python -m pytest tests -q -rs (initial implementation after index repair)"
    exit: 0
    output: "650 passed, 3 skipped in 362.46s (0:06:02)"
  - command: "uv run --no-project --with pytest python -m pytest tests/test_tools.py -q -rs"
    exit: 0
    output: "233 passed, 3 skipped in 326.95s (0:05:26)"
  - command: "uv run --no-project --with pytest python -m pytest tests -q -rs"
    exit: 0
    output: "685 passed, 3 skipped in 586.51s (0:09:46)"
  - command: "python3 plugins/dvt-phase/skills/components/scripts/rules_check.py test --search --require"
    exit: 0
    output: "9 rules, each judged on a positive and negative example"
  - command: "python3 plugins/dvt-phase/skills/components/scripts/rules_check.py test --handoff --require"
    exit: 0
    output: "6 judged examples"
  - command: "python3 devtools/build_plugins.py --check"
    exit: 0
    output: "(no output)"
  - command: "python3 plugins/dvt-milestone/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: "(no output)"
  - command: "python3 plugins/dvt-milestone/skills/components/scripts/components_index.py changed --base 7ade622 --strict"
    exit: 0
    output: "0 to fix, 0 warning(s), 0 to reread"
  - command: "python3 devtools/release_plugins.py status"
    exit: 1
    output: "0.1.12 is ready to tag after merge"
  - command: "components_index.py changed --staged (no decision, scratch)"
    exit: 1
    output: "module_search; prior_search_for_addition"
  - command: "components_index.py changed --staged (late search, scratch)"
    exit: 1
    output: "prior_search_for_addition"
  - command: "components_index.py changed --staged (prior search and decision, scratch)"
    exit: 0
    output: "search rules: no new findings"
  - command: "components_index.py changed --staged (GND off PATH, scratch)"
    exit: 2
    output: "install hint for GND"
  - command: "uv run --no-project --with pytest python -m pytest tests/test_search_requirement.py -q -k agree_on (before F6 repair)"
    exit: 1
    output: "3 failed, 8 deselected"
  - command: "uv run --no-project --with pytest python -m pytest tests/test_search_requirement.py tests/test_search_brief.py tests/test_search_views.py tests/test_search_rules.py -q -rs"
    exit: 0
    output: "43 passed in 87.57s (0:01:27)"
  - command: "python3 plugins/dvt-phase/skills/components/scripts/rules_check.py test --handoff --require (intermediate repair)"
    exit: 2
    output: "hand-off rules: too many values to unpack (expected 3, got 23)"
  - command: "components_index.py changed --staged (warm, opted-in dev-tools clone)"
    exit: 0
    output: "clean warm: 1.221 seconds, exit 0"
  - command: "components_index.py changed --staged (warm, phase 3 implementation staged against 7ade622)"
    exit: 1
    output: "implementation warm: 1.649 seconds, exit 1"
  - command: "review_tool.py status .planning/milestones/held-by-checks/notes/reviews/phase-3-r1"
    exit: 1
    output: "done, 9 finding(s) in the ledger; repaired files changed since review"
evidence:
  - path: .planning/milestones/held-by-checks/notes/phase-3-spec.md
    sha256: 3af9ffa6553379b937322f5d8f0394e85bd0334b1922975b72075b763515c42d
  - path: .planning/milestones/held-by-checks/notes/phase-3-spec-gate.md
    sha256: febf044bbe3892418047b7ea639bad5330636edfcaed89dc013fe04e8f64dbc0
  - path: .planning/milestones/held-by-checks/notes/phase-3-corpus/check.py
    sha256: 5bdb1d2eb2367dbc9f7cbb28ea068361112fe690aa274f19966fc2ad632d457c
  - path: .planning/milestones/held-by-checks/notes/reviews/phase-3-r1/BRIEF.md
    sha256: 589b5061c98a6420df5b096d3cc315c207dce255b6e31d8aeb0c12fcd9aa1c3f
  - path: .planning/milestones/held-by-checks/notes/reviews/phase-3-r1/brief.json
    sha256: 3abb1f8504e28fe44ca4b92ab7d2731fa822613358047c24bea460d839c8d1f3
  - path: .planning/milestones/held-by-checks/notes/reviews/phase-3-r1/diff.patch
    sha256: 908c8988b4114bf9dec878bbddb95db52a081d4285ced70e6d6fa81bd6235581
  - path: .planning/milestones/held-by-checks/notes/reviews/phase-3-r1/review.md
    sha256: 5a4e0a7dbda55612652f501ccca4196062fe9e782e3b39ff6b2d8ef03f87aa67
  - path: .planning/milestones/held-by-checks/notes/reviews/phase-3-r1/run.json
    sha256: eb81dfbaba8594199dc84a14a4662c58744cce604884489fe0ea4c3d8d009686
  - path: .planning/milestones/held-by-checks/notes/reviews/phase-3-r1/FINDINGS.md
    sha256: 398c47666a8074efa3dcc2cdb99d7a70ea5e6a9667b662354f0385df7de7f3a9
  - path: skills/components/scripts/components_index.py
    sha256: 355cf5c971b361002bf03f8f8802ca9d5b0967bcbd9994a7868b098db087fcb9
  - path: skills/components/scripts/rules_check.py
    sha256: c8015989cfb86f37b7ac191f41ab2f07e76c58ed7a1a8a05d34010b1960943b4
  - path: skills/components/references/search-rules.json
    sha256: 2815432525130a16b27c9a01e9d560edec7c7d5a2bd9caa1361ad3792137b8c2
  - path: skills/components/references/rules.md
    sha256: 47180cf25ea4e22b984e2f622b94263908730d375faecd1923b406fb758fe6eb
  - path: skills/phase/process-phase/scripts/phase_tool.py
    sha256: cb0a8c5c4e61e11e7061c06d286c18af3f45bdde7b9c4a14802b6ff4ec91bdcd
  - path: skills/phase/process-phase/references/implement.md
    sha256: 0d2bd9256d865914ea1b03173c7e2eba019c5cdb37c040d030582811a5529ddf
  - path: tests/test_own_index.py
    sha256: 8ce7a78a60e074ed9b2be99edc81523090f2cb5e157a05ea6c11a0bc6e5d5c62
  - path: devtools/PLUGIN_VERSION
    sha256: 0a6c8dc4148eed841498d2c2be544947a62f8f50c381b2e64bcd7ce40461cf34
  - path: tests/test_search_brief.py
    sha256: 46712e56c328416596853870053decdf49720613f999d04ec1b87108dad9c612
  - path: tests/test_search_requirement.py
    sha256: 4a29421d45f395d8196bea8649b4d4ae2117169bc639234e18c75130edeaeaeb
  - path: tests/test_search_rules.py
    sha256: eb2da066a9d41910c8c205933aff367c2f7eddc94fb7a2c81edf106b42f4e345
  - path: tests/test_search_views.py
    sha256: 52613133f998aa07a4ad65bdf9c3f4fcd42d899872ca38c3bdcdd5701bc57e45
---

# Claim

The public phase 3 acceptance check exited 1 at `search --record` on the
merged phase 2 code. The implemented command wrote a receipt, and the same
check exited 0.

## Decision and delivery

The three GitHub gates for PR 58 succeeded at `c48bf63`. The owner authorized
a one-time admin merge at that head, and GitHub reported merge commit
`7ade62258ded4e50bcc2f8ad2ff5960d438e1e2c`. Phase 3 started on a new branch
from that commit. The owner retained `auto=true` and separately authorized
phase 3 local commits. Commit `820d0a9` holds the original approved spec, its
digest, the executable acceptance check and its delegated ruling.

The component index records the actual displayed hits and the module set
observed by a search. A reuse decision names files and receipts. Its receiving
checks read the selected Git index, working tree or commit range, and GND
compares the facts with the baseline for each judgment. A project can change
the rule severity or remedy and see the missing starter ids. A scoped
override reports the reason when it excuses a file. The check of a coder brief
delivers its checked bytes, and the phase plan's reuse field resolves receipt
ids when the requirement is enabled. Issue 54 also assigns work to phase 6.

D26 selected the latest public GND tag at the spec gate. The isolated package
installation recorded tag `v0.6.0` at commit
`4fa91552f34fb5ba1305bd9c3642bc27b76fe86a`. The CI jobs, local matrix and
adoption example pin that tag. Both dev-tools plugins are built at 0.1.12.
The rules reference in `fe6c655` covers antecedent filters and disjunctive
consequents. Its descriptions were checked against the pinned package's
representation-format reference.

## Gate output (verbatim)

    search recorded once; ordinary search remained read-only; unbound brief refused

The final gates on the integrated scripts reported:

    685 passed, 3 skipped in 586.51s (0:09:46)
    43 passed in 87.57s (0:01:27)
    clean cold: 1.411 seconds, exit 0
    clean warm: 1.221 seconds, exit 0
    implementation cold: 1.772 seconds, exit 1
    implementation warm: 1.649 seconds, exit 1

The warm staged checks used an opted-in clone of dev-tools and the real pinned GND executable. The comparison against the phase base correctly found grown modules without receipts. Three filename tests were skipped on the local macOS filesystem, which refused to create their non-UTF-8 names.

An intermediate hand-off rule gate exited 2 after an edit to the example runner. Restoring the hand-off runner's single-report handling made all six examples judge correctly. The search runner judged all eighteen examples.

In a scratch repository, the staged view reported the new module with no
decision, then the receipt taken after it already existed. The prior receipt
and corresponding decision produced exit 0. With GND off PATH, the same
requirement exited 2 and printed the installation hint. The components page
contains the real terminal output. Separate tests change the working tree
after staging, isolate the two parents of a two-commit range and run the
documented coder calls with stand-ins.

## Independent review

Claude Code (Opus) reviewed the captured diff using read and search tools. The owner authorized the payload and the independent review. The round returned CHANGES_REQUESTED with nine findings. All nine were reproduced. Seven repairs landed in `df281ba`. Two requested changes were rejected under P3.9 and P3.11. The new view selectors stay silent when disabled, and projects control the rules they select. The rules reference describes the opt-out behavior. [The findings ledger](notes/reviews/phase-3-r1/FINDINGS.md) records the controls and the disposition of each finding.

The reviewer could not run the gates, verify digests or review the site captures in full. The driver verified all 48 digests from the captured patch, the implementation and the two milestone documents. The review helper names the repaired files as unreviewed. One reviewer is one reviewer. No second round read the repairs.

Three owner-authorized Codex agents implemented and exercised the Git views, rule data and coder-brief controls. They also tested repair of malformed parent evidence, isolated staged settings and JSON coder output. These checks are driver-side verification.

## Refactoring review

- The three view selectors feed comparisons to the same GND model builder,
  baseline judge and findings reader. Search and decision writing share an
  atomic JSON writer. The branch's code and the staged or historical module
  files are read as data for the comparison.
- Brief delivery and rule diagnostics share the installed components checker.
  The phase plan keeps its existing reuse parser and uses the recorded ids
  in its `searched:` field. No general extraction of prose was introduced.

## Boundary

A receipt records the module set at search time. It does not establish that
a person read the results or reveal files removed from the worktree before
searching, or work in a second checkout. No order is asserted for a grown
module. P3.7 is a local timing measurement. Phase 6 owns hook installation,
the PR gate integration for adopters and closure of issue 54. The pre-push
CI matrix runs at the phase 3 publication gate.

## Open questions

Phase 6 will connect these checks to adopter hooks and PR gates and finish issue 54. The next milestone branch starts after the phase 3 pull request merges under D4. Local commits were authorized for phase 3.

## Refuted premises

The first full run found that adding the installed checker call changed the
repo's own expected count of unread script invocations. The catalog and the
own-index regression now state the computed path explicitly and account for
the new edge. The strict index and changed-index gates were rerun.
