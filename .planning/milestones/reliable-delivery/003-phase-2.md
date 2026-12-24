---
milestone: reliable-delivery
station: phase-2
skill: dvtm:process-milestone-phase
scope: phase-2
date: 2026-12-23
gates:
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q --tb=short tests/test_review_tool.py::test_pr_review_session_choice"
    exit: 1
    output: "1 failed in 11.78s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q --tb=short tests/test_review_tool.py::test_pr_review_session_choice"
    exit: 0
    output: "1 passed in 4.17s"
  - command: "uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -q --tb=no -n 8 tests/test_review_tool.py"
    exit: 1
    output: "24 failed, 401 passed, 1 skipped in 130.59s (0:02:10)"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range origin/main..HEAD"
    exit: 0
    output: "regex review exited 0, cumulative reachability exited 0, component index exited 0, component search exited 0"
  - command: "$P/bin/dvt-python $P/skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/reliable-delivery/notes/reach-start-phase-2.json"
    exit: 0
    output: ""
  - command: "$P/bin/dvt-python $P/skills/coders/scripts/coders_tool.py check --base origin/main"
    exit: 1
    output: "fail: a2376d268109 docs(phase-1): Record the review ledger and the moved lock checks — no Coded-By trailer ('.devtools/reach-evidence.json')"
  - command: "$P/bin/dvt-python $P/skills/coders/scripts/usage_capture.py check --repo . --milestone reliable-delivery --phase phase-2 --harness claude --session REDACTED --completed REDACTED"
    exit: 0
    output: "18 observations"
slow_gate:
  command: "bash devtools/ci_local.sh parity"
  exit: 0
  output: "plugin parity: 8 solo, 12 dual, 208 paths, 61 executable pairs, 0 skipped, sha256=de3abe9aaf0e01faca925f5acdf5fb067696cca19b795410676e50d0a9ac8107"
evidence:
  - path: .planning/milestones/reliable-delivery/evidence/phase-2/reach.json
    sha256: 15fc85007f7b009deaa6a7b9881108138c86808ab3feaebc86c4ac3a4a7f8700
  - path: .planning/milestones/reliable-delivery/evidence/phase-2/main-failures.txt
    sha256: 5d6998f54bf5e8a0eecab1b792d958d24b139a23692c63a779cef995c70a13ac
  - path: .planning/milestones/reliable-delivery/notes/phase-2-spec.md
    sha256: 71e854e461536f056280b9d3361f33e7d995df1fbf861d12ee0318a1bbf03dbc
  - path: .planning/milestones/reliable-delivery/notes/phase-2-gate.md
    sha256: b66f7c9aed51b727fb41f6fadf21db088a4085a996962b5777002955c0816fad
  - path: .planning/milestones/reliable-delivery/notes/reach-start-phase-2.json
    sha256: dfca81962aab38bb4dd1e3d63f73ff1c951fb010bf3cd614a7148ff27ec620e4
  - path: .planning/milestones/reliable-delivery/002-phase-1.md
    sha256: 5fb1cae871f8a69cf2fd71ef213768c90cbd3e096368ea400062ca23bad90b96
  - path: .planning/milestones/reliable-delivery/notes/reviews/phase-2-r1/BRIEF.md
    sha256: 932ea6b19041cb07191a61de98c8a0457a593f3326dc21be1d68f23a079a66f7
  - path: .planning/milestones/reliable-delivery/notes/reviews/phase-2-r1/brief.json
    sha256: 0f1e57af82c1ac662e5ecc873bbde98717120e99b9ff4964448be01b636513f8
  - path: .planning/milestones/reliable-delivery/notes/reviews/phase-2-r1/diff.patch
    sha256: eb643e03033082abe0061d3fbf5b18eb017b6d63ff7b798bbeff46ed8f3f25bb
  - path: .planning/milestones/reliable-delivery/notes/reviews/phase-2-r1/review.md
    sha256: 829063182e47c6ff7b95d753e048c6d1e6aad51705cac5f98bd50c59eb6ac436
  - path: .planning/milestones/reliable-delivery/notes/reviews/phase-2-r1/run.json
    sha256: 8f48e62a5302fd4e439ef8119645726fef42d6d255628328a741035f27063d27
  - path: .planning/milestones/reliable-delivery/notes/reviews/phase-2-r1/FINDINGS.md
    sha256: 516df3fe57d0ecde6f55206e761443169270fa45a3a55707a550e67c2ea5be2c
---
# Claim

At one PR revision the owner can reuse an approval, ask the same reviewer again or get a second opinion. The
skill, the helper reference and the guide name the option for each in both plugins. The helper is unchanged.

## Gate output (verbatim)

Commands, exits and summaries are in the front matter. The first run is the plan's test before the wording
changed. The three session choices already worked. The missing guidance failed. The final runs used the product
files of d084a2e3 on beast-3.

`tests/test_review_tool.py` exits 1 with 24 failures. The [same 24](evidence/phase-2/main-failures.txt) fail on
unchanged main 52127c17. The attribution check exits 1 on a phase 1 commit, explained below.

## Boundary -- what this result did NOT establish

No live reviewer was asked to resume or start fresh. The test uses a simulated Codex. The wording checks compare
text and cannot show that a driver follows it. No reviewer has read the repairs. The close review will.

## Obligations

| ID | Evidence |
|---|---|
| `continuity` | `test_pr_review_session_choice`: reuse launches nothing, plain run and `--reuse-session` resume, `--no-reuse-session` starts fresh, refused continuity launches nothing, each round has its own brief and none posts. |

## What shipped

- The choice and missing evidence tables in `review-pr`, the full Approval condition, and the driver as keeper of the ledger.
- The same choice in the milestone guide, which no longer gives the ledger to the reviewer.

## Decision

[The delegated ruling](notes/phase-2-gate.md) approved the spec under `auto=true`. No decision rule was added
or changed, so there is no model.

## Independent review

Gemini, gemini-4-neon-high, returned CHANGES_REQUESTED on d0b0c9bf ([review](notes/reviews/phase-2-r1/review.md)).
All five [findings](notes/reviews/phase-2-r1/FINDINGS.md) were reproduced and repaired in d084a2e3. F1 was
blocking: the new table let a driver reuse an approval after a regression. For F3 and F4 the broken wording
exited 0 before the repair and 1 after it. One reviewer is one reviewer. Its packet was truncated. It read the
whole diff but not the full skill, the test file or the spec.

## Refactoring review

The test uses the existing project fixture and simulated reviewer. The tables sit in the skill, and the guide
repeats only the choice. No duplicate helper was added.

## Measured cost

The spec estimated 25 to 60 source, 50 to 100 test and 50 to 130 generated lines. The diff added 24, 78 and 48. The measured turn that
implemented the phase completed with 18 observations. Coder trials were skipped. This driver is not an eligible primary.

## Correction to the phase 1 record

[002](002-phase-1.md), SHA-256 5fb1cae871f8a69cf2fd71ef213768c90cbd3e096368ea400062ca23bad90b96, has no Boundary section. It should say this. The probe was shown with
synthetic events only. It does not show that a live client delivers a submit, that either desktop app loads the
hook, or that a match proves token recording. No reviewer had read the phase 1 repairs.

Its commit a2376d26 changed a counted file without a Coded-By line. The coder was claude/claude-opus-5-6. The
line was not added later because records cite that commit.

## Refuted premises

- Gemini reads about the first 285 KB of a packet. Files named with `--file` come last and can be lost. The brief for this phase put the obligations in the question.
- Reachability dispositions do not survive a plugin rebuild. Their IDs include the packaged inputs, so each phase re-keys them.

## Open questions

- Should the helper refuse or warn when an agy packet exceeds what the client delivers?
- Who repairs the 24 native review tests that fail on main on beast-3?
