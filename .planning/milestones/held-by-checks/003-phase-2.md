---
milestone: held-by-checks
station: phase-2
skill: process-phase
scope: phase-2
date: 2026-11-29
gates:
  - command: "python3 .planning/milestones/held-by-checks/notes/phase-2-corpus/check.py"
    exit: 1
    output: "Approved corpus on 1ce90b8: write must create topic.inventory.json"
  - command: "python3 .planning/milestones/held-by-checks/notes/phase-2-corpus/check.py"
    exit: 0
    output: "writer and receiver match the corpus"
  - command: "uv run --no-project --with pytest python -m pytest tests -q"
    exit: 1
    output: "Intermediate tree: 1 failed, 635 passed, 3 skipped. The own-index check counted five unrecognized call sites."
  - command: "uv run --no-project --with pytest python -m pytest tests/test_handoff.py -q"
    exit: 0
    output: "127 passed in 62.60s (0:01:02)"
  - command: "uv run --no-project --with pytest python -m pytest tests/test_handoff.py tests/test_ci_local.py tests/test_own_index.py -q"
    exit: 0
    output: "141 passed in 62.99s (0:01:02)"
  - command: "uv run --no-project --with pytest python -m pytest tests -q"
    exit: 0
    output: "642 passed, 3 skipped in 287.21s (0:04:47)"
  - command: "python3 plugins/dvt-phase/skills/components/scripts/rules_check.py test --handoff --require"
    exit: 0
    output: "Three rules, six judged examples."
  - command: "python3 devtools/build_plugins.py --check"
    exit: 0
    output: "(no output)"
  - command: "python3 plugins/dvt-milestone/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: "(no output)"
  - command: "python3 plugins/dvt-milestone/skills/components/scripts/components_index.py changed --base 1ce90b8 --strict"
    exit: 0
    output: "0 to fix, 0 warning(s), 0 to reread"
  - command: "git diff --check"
    exit: 0
    output: "(no output)"
  - command: "git diff --cached --check (including the retained review patch)"
    exit: 2
    output: "126 whitespace diagnostics in the original unified diff."
  - command: "git diff --cached --check -- . ':(exclude)*diff.patch'"
    exit: 0
    output: "(no output)"
  - command: "python3 devtools/release_plugins.py status"
    exit: 1
    output: "0.1.11 is ready: after the merge, run `release_plugins.py tag` on main"
  - command: "review_tool.py run --reviewer claude --wait (original launcher)"
    exit: 1
    output: "No opinion. The CLI did not receive a prompt."
  - command: "review_tool.py run --reviewer claude --wait (argument separator and read-only tools)"
    exit: 0
    output: "VERDICT: CHANGES_REQUESTED"
  - command: "python3 plugins/dvt-milestone/skills/process-phase/scripts/review_tool.py status .planning/milestones/held-by-checks/notes/reviews/phase-2-r1"
    exit: 1
    output: "Nine ledger rows. Repaired files differ from the round's digests."
  - command: "gnd verify handoff.orm.json ABS_POPULATION --artifacts ABS_BUNDLE"
    exit: 0
    output: "Tagged GND 0.5.2; the scratch clone's verified example."
  - command: "handoff.py takeover --json (scratch receiver, verified / edited / no GND)"
    exit: 0
    output: "Each invocation reported 29 missing ordinary paths, 1 missing key, 0 unlisted and ready false."
  - command: "python /opt/trial.py (same Linux container, writer at the original review digest)"
    exit: 1
    output: "Public handoff.py write --base main exited 1."
  - command: "python /opt/trial.py (offline Linux Python 3.11 container, strict UTF-8)"
    exit: 0
    output: "Linux non-UTF-8 path matched Git bytes, escaped in write and takeover, and survived a clone"
evidence:
  - path: .planning/milestones/held-by-checks/notes/phase-2-spec.md
    sha256: c1aaecc556d7450bea040e24c5afb2c7efcf303bcfaa022f3d3e9658f5877459
  - path: .planning/milestones/held-by-checks/notes/phase-2-spec-gate.md
    sha256: 89cae362aa119bc7a76994b4b97093f7976cb557aef3863beb304a4dc99d2e32
  - path: .planning/milestones/held-by-checks/notes/phase-2-corpus/cases.json
    sha256: 93806b24657283195e5fa1ee17934492be985f0d9154df1e7de922cccd1e4731
  - path: .planning/milestones/held-by-checks/notes/phase-2-corpus/inventory.json
    sha256: a704388172a2827ad5aa4af0e8263c9b6b9462f6f22f9446fbafbd8c3546c2fb
  - path: .planning/milestones/held-by-checks/notes/phase-2-corpus/check.py
    sha256: 48304d936814239e09c936f4e21f7d61ae8bdb00e7dfcc77a810c3b024ebc4ac
  - path: .planning/milestones/held-by-checks/notes/reviews/phase-2-r1/BRIEF.md
    sha256: 1a7c6e09a01e22fafd8c9b705a86e4d056704093459a30f922342dc641ecb81c
  - path: .planning/milestones/held-by-checks/notes/reviews/phase-2-r1/brief.json
    sha256: f3d968d30d3af96c0ac3172b5afe684d362418a6bd1cf4953f8582fbddaf9c61
  - path: .planning/milestones/held-by-checks/notes/reviews/phase-2-r1/diff.patch
    sha256: 019674470e24be78b834da3a60170e870f39fb32dbf4b3e89f7d61efddf2994f
  - path: .planning/milestones/held-by-checks/notes/reviews/phase-2-r1/review.md
    sha256: 7dbfeceeb6b401fb92821cb51e45f3cc778e93bdf78326c672607b502bfd3c39
  - path: .planning/milestones/held-by-checks/notes/reviews/phase-2-r1/run.json
    sha256: 3269412d3fc871fe904903e6a8471257e9ce3a35ad7a56f263d2319ecb0e3bcf
  - path: .planning/milestones/held-by-checks/notes/reviews/phase-2-r1/launch-failure.json
    sha256: 3b90d19ab0ceab72223e917459a98d823b8caa9c94251c14169c1d8b55f240b5
  - path: .planning/milestones/held-by-checks/notes/reviews/phase-2-r1/red.txt
    sha256: 58c0115cdd73d2d1b98359927bacb2f10e582ace1e9315fe974684d610f8f25f
  - path: .planning/milestones/held-by-checks/notes/reviews/phase-2-r1/FINDINGS.md
    sha256: 7db61d9b14daee608e0d943570f75b15356f452bcc42c934c2fe30d6d71b6f2b
  - path: .planning/milestones/held-by-checks/notes/reviews/phase-2-spec-r1/FINDINGS.md
    sha256: 89bac148bd43f19cf5a041007df406f31d491405c0646154b7e5c384b5dc69ed
  - path: skills/dev-handoff/scripts/handoff.py
    sha256: 7d315fb5e7acfe68914d47d0b96754a81cc432a306f7b0e1baa7726644a61a66
  - path: skills/dev-handoff/references/handoff.orm.json
    sha256: 1da98a2a95c6e1ca844ba3de19a0399e3df10d80ec7f5050ebc611a39e5b6b99
  - path: skills/components/scripts/rules_check.py
    sha256: 06120fb2aa74f7d70811f50fdcc5e47f0dd61230a7c5642821e7e0fec8be54d6
  - path: skills/components/references/handoff-rules.json
    sha256: 26da6739871846eb779e1f56d52ab02f7f84656e7468ba3364caa95756548a36
  - path: tests/test_handoff.py
    sha256: 41a4790849b9f0752b72e2814f4d1967e2c077fa2b7139c68c64164a7a39236d
  - path: tests/test_own_index.py
    sha256: 02015c86a1441cf1bf4aeae1f9fa7e7e718720a179c5d3a3fc3b06c29330aae6
  - path: tests/test_ci_local.py
    sha256: c45a89e3492c0c0369eb30d6e88beed177d971fe2e420fa7c2875c5f92f5e0d6
  - path: devtools/PLUGIN_VERSION
    sha256: 66d60356172ccafdd334fca9bf33243c8409216a733dcde0d66a24fd70ee8132
---

# Claim

The phase 2 acceptance check exited 1 on the merged phase 1 writer and
exited 0 on the writer and receiver shipped in `f6bf52c`.

## Decision and delivery

The owner continued `held-by-checks` from the PR 56 merge `1ce90b8` with
`auto=true`, authorized local phase 2 commits starting with the failing check,
and selected Claude Code for independent diff review. The executable corpus,
original spec, six spec dispositions and delegated approval were committed in
`a6df0b8`. Its spec digest is in the spec gate. The current spec appends
implementation findings below that reviewed material.

For issue 40, the hand-off writer now binds every selected ignored path, kind
and file count to the note by filename and SHA-256. The receiver compares
paths in that inventory to the receiving checkout. The rendered bullets remain
usable by the reader shipped at `plugins-v0.1.9`. A legacy note or a broken
binding withholds readiness. The report retains an explicitly stated legacy
count and uses null where the count is unknown.

GND v0.5.2, tag commit `9c051d52a970b82b81940a7125b393f41741013d`,
verifies prose against the current document and the shipped model. The separate
rules command judges missing paths, folder counts and waiver references.
All four inventory readiness fields are independent of both optional tools.
The source, generated plugins, CI jobs, component index and public examples
are in the implementation commit. The tree's plugin version is 0.1.11.

## Gate output (verbatim)

    writer and receiver match the corpus
    127 passed in 62.60s (0:01:02)
    141 passed in 62.99s (0:01:02)
    642 passed, 3 skipped in 287.21s (0:04:47)

    listed_present_or_waived: fails example judged
    listed_present_or_waived: passes example judged
    folder_count_matches: fails example judged
    folder_count_matches: passes example judged
    waiver_names_listed: fails example judged
    waiver_names_listed: passes example judged

The clean-clone trial ran the public writer and takeover commands on 30 ignored
paths, including a line break, backtick, comment terminator and a literal
percent. The leaving note named one unnecessary file and one running job.
The tagged extraction workflow supplied the prose population. GND verified it
after rebuilding the projection from the shipped model. Each receiving CLI
invocation exited 0. The rows show ordinary missing paths, missing keys,
unlisted paths, readiness, waived paths and jobs. The final case used the
system Python 3.9. The disposable checkout and extraction bundle are outside
the repository. The corresponding public-CLI and GND regression tests are
in the implementation commit.

    verified 29 1 0 False ['report %.dat'] [{'host': 'worker', 'folder': 'jobs/4'}]
    changed one byte 29 1 0 False [] [] the prose facts do not bind to this note
    no GND; system Python 3.9 29 1 0 False [] [] GND is unavailable to verify the prose GND is unavailable
    Linux non-UTF-8 path matched Git bytes, escaped in write and takeover, and survived a clone

P2.1–P2.7 are covered by the generated filenames, renamed and untracked dirty
paths, edited display, legacy count controls, corrupt companion and the real
older reader on 3 and 30 paths. P2.8–P2.12 are covered by the missing checker,
missing GND and unknown report version on one clone, a waiver from a second
installation, sidecar/projection mismatches, level 3 findings, the three rule
examples judged both ways and the installed checker without a phase tool.

## Independent review of the diff

One reviewer is one reviewer. Claude Code (Opus) returned
`VERDICT: CHANGES_REQUESTED` in round `phase-2-r1`. Its installed CLI consumed
the prompt as an extra directory in the first invocation. The successful
invocation used an explicit argument separator and read-only file tools.
The reviewer read the sources and did not run commands or independently hash
the files. The driver checked the findings and retained the failed regression
controls. The ledger records three blocking, five hardening and one
completeness finding, each fixed in `f6bf52c`. It also identifies the
intentional separate findings on an absent folder and the installed-checker
restriction. The repaired bytes have had the gates above and await any later
independent review. Whitespace checking the staged review evidence reports the
original unified diff's context markers. Its SHA-256 still matches the brief.
The check exits 0 over the authored files.

## Refactoring review

- The writer and reader use the same population builder for the inventory
  header. Git's NUL-delimited path reader also serves status, tracked files,
  ignored files and the receiving checkout's ignore check. This removes the
  former rendered-bullet parser from readiness while preserving legacy output.
- The public rules command shares the existing model builder, judge, diagnostic
  bindings and findings interpreter. The hand-off retains its own installation
  boundary so a machine with Python 3.9 and Git can still receive the inventory.
  No further refactor was needed for this phase.

## Boundary

The clone trial establishes exact path transport, the conditions under which
an extraction remains bound, and the advisory nature of waivers. The accuracy
of an agent's reading of arbitrary prose remains unmeasured (plan Q7).
SHA-256 binds the two artifacts to each other. The check does not authenticate
a person who supplies both. The full suite ran on macOS. The Linux check above
exercised one filename round trip. The pre-push CI matrix remains due at the
owner's pull request gate. Issue 40 closes with the phase 2 merge under D4.

## Open questions

- The close sweep owns Q7 on extraction fidelity.
- A future change to the review launcher can add a CLI argument-boundary
  regression for Claude Code's variadic directory flag. The independent
  verdict for this phase is retained in full.

## Refuted premises

The intermediate full suite found five unread script call sites where the
index contract expected four. The installed checker path is now explicit,
the index reports `handoff.notes` runs `components.rules`, and the own-index
test asserts that edge. The review regression evidence also shows that the
presence of a bound prose waiver and the availability of a rules checker are
independent facts.
