---
milestone: parallel-roadmap-phases
station: phase-2
skill: "n/a -- repository development, not a run of a project workflow skill"
scope: phase-2
date: 2026-12-21
gates:
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_process_roadmap.py::test_selected_phase_dispatch --tb=short -x"
    exit: 1
    output: "1 failed in 0.79s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_process_roadmap.py -k 'selected_phase_recovery or selected_phase_ownership_contention or selected_phase_history or selected_phase_regression or selected_phase_stale or selected_phase_delivery_routes or selected_phase_delivery_metadata' --tb=short"
    exit: 1
    output: "1 failed, 10 passed, 413 deselected in 157.68s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_process_roadmap.py::test_selected_phase_regression_worker tests/test_process_roadmap.py::test_selected_phase_delivery_packages --tb=short"
    exit: 1
    output: "1 failed, 3 passed in 65.32s (0:01:05)"
  - command: "GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=maintenance.auto GIT_CONFIG_VALUE_0=false uv run --no-project --python 3.11 --with pytest python -m pytest -q 'tests/test_process_roadmap.py::test_selected_phase_delivery_packages[sync]' --tb=short"
    exit: 0
    output: "1 passed in 7.70s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q 'tests/test_process_roadmap.py::test_selected_phase_delivery_packages[sync]' 'tests/test_process_roadmap.py::test_selected_phase_dispatch[4-None]' tests/test_process_roadmap.py::test_dispatch_r1_report_action --tb=short"
    exit: 0
    output: "8 passed in 12.80s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q ../p2blocking.STRxbyxK/test_review.py --tb=short"
    exit: 1
    output: "3 failed in 27.34s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q ../p2edge.NEwMFXdJ/test_review.py --tb=short"
    exit: 1
    output: "6 failed in 10.26s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q ../p2blocking.STRxbyxK/test_review.py --tb=short"
    exit: 0
    output: "3 passed in 41.42s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q ../p2edge.NEwMFXdJ/test_review.py --tb=short"
    exit: 0
    output: "6 passed in 24.27s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_process_roadmap.py::test_selected_phase_dispatch_bound --tb=short"
    exit: 0
    output: "1 passed in 24.98s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_process_roadmap.py::test_selected_phase_recovery_unused 'tests/test_process_roadmap.py::test_selected_phase_recovery_published[False]' tests/test_process_roadmap.py::test_selected_phase_ownership_contention tests/test_process_roadmap.py::test_selected_phase_delivery_waits --tb=short"
    exit: 0
    output: "4 passed in 24.69s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q ../p2hardening.qGlamEYT/test_review.py --tb=short"
    exit: 0
    output: "4 passed in 26.81s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_process_roadmap.py -k 'selected_phase_dispatch or selected_phase_ownership or selected_phase_history or selected_phase_integration or selected_phase_regression or selected_phase_recovery or selected_phase_stale'"
    exit: 0
    output: "27 passed, 407 deselected in 379.30s (0:06:19)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_process_roadmap.py -k 'selected_phase_preview or selected_phase_delivery or early_duckdb_preview or resume_journey'"
    exit: 0
    output: "15 passed, 419 deselected in 429.40s (0:07:09)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k 'another_phase_can_be_activated_once_the_roadmap_was_finished or progress_roadmap_restart_and_complete'"
    exit: 0
    output: "3 passed, 1216 deselected in 22.02s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugin_parity.py -k selected_phase_probe"
    exit: 0
    output: "4 passed, 365 deselected in 93.02s (0:01:33)"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base origin/main"
    exit: 0
    output: "No output."
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: "No output."
  - command: "\"$P/bin/dvt-python\" \"$C\" changed --base 7f002ac76b1223e7c2f487327e2797c7acae54c8 --strict"
    exit: 0
    output: "changed against 7f002ac76b1223e7c2f487327e2797c7acae54c8 (7f002ac): 44 file(s) differ; 0 to fix, 0 warning(s), 0 to reread"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/commit-checks/scripts/reach_gate.py\" phase --target origin/main --state \"$N/phase-2-REACH-START.json\" --summary"
    exit: 0
    output: "enforced cumulative: 15 obligations, 0 missing"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/coders/scripts/coders_tool.py\" check --base 7f002ac76b1223e7c2f487327e2797c7acae54c8 --pending ../p2-record-message"
    exit: 0
    output: "check: 1 commit(s) checked after 7f002ac76b1223e7c2f487327e2797c7acae54c8, 0 refused"
slow_cadence:
  command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
  trigger: "After each plugin rebuild and at close on beast-3"
  reason: "Verify generated delivery independently of controlled workers"
evidence:
  - path: .planning/milestones/parallel-roadmap-phases/evidence/phase-2/attestation.json
    sha256: 15012c6879047c5493696d6026e8bc0f47051228df9b8bf0e6c47c5e8f0544c1
  - path: .planning/milestones/parallel-roadmap-phases/evidence/phase-2/original-review/BRIEF.md
    sha256: 52f14608d4dcd1d153eb3bd00f36d002d385f0b30037d6065ab76efc9a4ef6bb
  - path: .planning/milestones/parallel-roadmap-phases/evidence/phase-2/original-review/FINDINGS.md
    sha256: bab09696b6264a1bc2cc1d5afaa5c9178c126d5692cb5d3f0c822d39abe0c37f
  - path: .planning/milestones/parallel-roadmap-phases/evidence/phase-2/original-review/blocking.txt
    sha256: 50929bbf42563647a9de954c957997fd0ebae610d186eb9ad6f5da9916ce32d3
  - path: .planning/milestones/parallel-roadmap-phases/evidence/phase-2/original-review/brief.json
    sha256: a5279f5f8db89458ef924d8cfe0c4ee32f65a7bc5cfbcb2e5e4ab383b1c2fb9b
  - path: .planning/milestones/parallel-roadmap-phases/evidence/phase-2/original-review/diff.patch
    sha256: 87e2ba56882f6fd85a63644b10770d005ae375fe90f85aa57ece07a2911774b2
  - path: .planning/milestones/parallel-roadmap-phases/evidence/phase-2/original-review/edge.txt
    sha256: d5b83b4f8a2dbe18ee32cdab958173fee6f6ae5ad9b2f30a7df3cbd2da81fd5d
  - path: .planning/milestones/parallel-roadmap-phases/evidence/phase-2/original-review/review.md
    sha256: 26ba80ee651b9e0b28521131e2b6b5ca6db67df8bb5cc1b8e0c3a02841d56ed2
  - path: .planning/milestones/parallel-roadmap-phases/evidence/phase-2/original-review/run.json
    sha256: 89c2916c6a1752fb4aebff65ce6b1e733c928791bf285995db1b7977c1ddd50d
  - path: .planning/milestones/parallel-roadmap-phases/evidence/phase-2/verification.json
    sha256: 66cf17e660ee2032dc5839e2de2acf0f7361e8d6b605457abeb3f517c280d842
  - path: .planning/milestones/parallel-roadmap-phases/notes/phase-2-REACH-START.json
    sha256: e914d77a238382335ef0abfa4029835e1d50c3661df3a1d10524403841656ac5
  - path: .planning/milestones/parallel-roadmap-phases/notes/phase-2-approval.json
    sha256: 4f67e73ee6d792bd7f88f50eb7b1666f18233bafa783437aaf003884bde425ce
  - path: .planning/milestones/parallel-roadmap-phases/notes/phase-2-progress.json
    sha256: 7c97f9b6f4a128c5ae8ac77174ddc50285dda169b248e6fee770f37808bf8b6e
  - path: .planning/milestones/parallel-roadmap-phases/notes/phase-2-ruling.md
    sha256: 94012f1cf2581c66955d450476200cdf86bef9c29b4029798d166fcbd5f89f8d
  - path: .planning/milestones/parallel-roadmap-phases/notes/phase-2-spec.md
    sha256: ecc44f306a6915401b4530e961f7ee0e504f1e60d7e8256ccf1a803d0322c79f
  - path: .planning/milestones/parallel-roadmap-phases/notes/reviews/phase-2-r1/BRIEF.md
    sha256: cac8f8280dd7cac00d724f00ca9227ff0b56ad59847a9f5ffb7453081448e8a5
  - path: .planning/milestones/parallel-roadmap-phases/notes/reviews/phase-2-r1/FINDINGS.md
    sha256: 7047939d0cab864a242997f9862679ae12362d3397eb676430aeaed37d65d88d
  - path: .planning/milestones/parallel-roadmap-phases/notes/reviews/phase-2-r1/brief.json
    sha256: fb5bb9b8b6bbb5782c46e8ef80e4dcd111b15006ca1352dd4b8ca87414876160
  - path: .planning/milestones/parallel-roadmap-phases/notes/reviews/phase-2-r1/diff.patch
    sha256: df23e3b3cbc2f92bb4ffa90fdb9454e55e4164cfac558d6423814828cb5aaf87
  - path: .planning/milestones/parallel-roadmap-phases/notes/reviews/phase-2-r1/review.md
    sha256: 298529a23544477f72dc82d67a69052549c010cd0e82d48d262ad6736e010483
  - path: .planning/milestones/parallel-roadmap-phases/notes/reviews/phase-2-r1/run.json
    sha256: 19364f5acc041975190217b47fc14774e74595120d48304ea6e4a8790377b388
---

# Claim

The dispatcher in 787f2220020265074619205a31cf1705ec66d079 runs numbered roadmap phases through the existing milestone loop. The owner approved D1–D5 for issue #248. The selected examples exercise O2–O5 and preserve the preview and delivery routes for O6.

The scheduling fixture starts 17.1, 17.2, 17.4 and 17.5 with four slots. It releases 17.2 first and starts 17.3 while siblings are running. Delaying each predecessor in turn holds 17.6. A separate local Git example checks a two-parent publication against the authorized integration ref and rejects reversed parents. The supervisor supplies candidate generation, replay and receipts.

## Gate output (verbatim)

The header retains the first failures and the selected summaries. P denotes the released dvtm root on beast-3, C its components_index.py and N the milestone notes. The installed verifier checked private usage locally and forwarded reachability to the matching isolated checkout on beast-3. The first attestation refused mismatched origin/main tips after main advanced. Synchronizing the isolated tracking ref to 34e4d29a preserved merge base 016de540. Attestation then exited 0.

~~~text
27 passed, 407 deselected in 379.30s (0:06:19)
15 passed, 419 deselected in 429.40s (0:07:09)
3 passed, 1216 deselected in 22.02s
4 passed, 365 deselected in 93.02s (0:01:33)
No output.
No output.
changed against 7f002ac76b1223e7c2f487327e2797c7acae54c8 (7f002ac): 44 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
enforced cumulative: 15 obligations, 0 missing
enforced local: 10 obligations, 0 missing
check: 1 commit(s) checked after 7f002ac76b1223e7c2f487327e2797c7acae54c8, 0 refused
~~~

## Review and repairs

The first independent Claude Code review of ab58a3ca requested changes. The [original ledger](evidence/phase-2/original-review/FINDINGS.md) records all eleven findings and their dispositions. The scripts blocking.txt and edge.txt retain the p2blocking and p2edge reproductions respectively. After the repairs all nine reproductions exited 0. The two-worker bound case held 17.1 open while 17.2 landed and 17.3 started from that merge. It integrated all three outputs and checked the book. P37 also covers the two Phase 1 carryovers on ambiguous headings and metadata keys.

I had listed editable product files as immutable Phase 1 evidence. The milestone status command refused the changed files with BAD_RECORD. The owner authorized a backup branch and replacement of the four local commits. The replacement Phase 1 record cites the same product digests at the original tested revision. The Phase 2 approval cites the corrected record. The spec and owner ruling are unchanged. The released verifier therefore checks the [final Claude review](notes/reviews/phase-2-r1/review.md) against the rebuilt history. Claude approved. Four additional probes confirmed the nonblocking limitations in the [final ledger](notes/reviews/phase-2-r1/FINDINGS.md). The owner assigned them to milestone close.

## Refactoring review

Moved numbered phase checks and stale input handling into PhaseContext. MilestoneDispatch preserves the milestone entry points. Both use coordinate and the v1 reservation book. The worker and coordinator share the controller loader. The four-worker schedule, hold reporting, resume cases and legacy journey exercise these boundaries.

## Measured cost

Base 7f002ac76b1223e7c2f487327e2797c7acae54c8, candidate 787f2220020265074619205a31cf1705ec66d079. The original and applicable spec digests are ecc44f306a6915401b4530e961f7ee0e504f1e60d7e8256ccf1a803d0322c79f and ecc44f306a6915401b4530e961f7ee0e504f1e60d7e8256ccf1a803d0322c79f. The planning report counts the generated copies separately. The numbered fixtures live in the test module.

~~~json
{
  "base": "7f002ac76b1223e7c2f487327e2797c7acae54c8",
  "candidate": "787f2220020265074619205a31cf1705ec66d079",
  "estimate_sha256": "ecc44f306a6915401b4530e961f7ee0e504f1e60d7e8256ccf1a803d0322c79f",
  "original_sha256": "ecc44f306a6915401b4530e961f7ee0e504f1e60d7e8256ccf1a803d0322c79f",
  "approvals": [
    {
      "revision": "7f002ac76b1223e7c2f487327e2797c7acae54c8",
      "sha256": "ecc44f306a6915401b4530e961f7ee0e504f1e60d7e8256ccf1a803d0322c79f",
      "estimates": {
        "source": [
          900,
          1900
        ],
        "tests": [
          850,
          1850
        ],
        "fixtures": [
          40,
          360
        ],
        "generated": [
          1800,
          4900
        ]
      }
    }
  ],
  "categories": {
    "source": {
      "estimate": [
        900,
        1900
      ],
      "original": [
        900,
        1900
      ],
      "paths": {
        ".devtools/components/COMPONENTS.md": 7,
        ".devtools/components/modules/_root.md": 46,
        ".devtools/components/modules/skills.md": 171,
        ".devtools/components/scope-rulings/generated-dvtm.json": 1,
        ".devtools/components/scope-rulings/generated-dvtp.json": 1,
        ".devtools/components/scope.json": 4,
        ".devtools/components/verification.json": 1,
        ".devtools/reach-evidence.json": 425,
        "devtools/PLUGIN_VERSION": 1,
        "devtools/build_plugins.py": 2,
        "docs/coders.html": 6,
        "docs/milestone.html": 7,
        "docs/phase.html": 11,
        "skills/milestone/process-roadmap/SKILL.md": 16,
        "skills/milestone/process-roadmap/references/dispatch.md": 89,
        "skills/milestone/process-roadmap/references/preview.md": 3,
        "skills/milestone/process-roadmap/scripts/dispatch.py": 757,
        "skills/milestone/process-roadmap/scripts/roadmap.py": 60,
        "skills/milestone/process-roadmap/scripts/worker.py": 115
      },
      "added": 1723,
      "ratio": 0.9068421052631579,
      "status": "measured"
    },
    "tests": {
      "estimate": [
        850,
        1850
      ],
      "original": [
        850,
        1850
      ],
      "paths": {
        "tests/test_process_roadmap.py": 738
      },
      "added": 738,
      "ratio": 0.3989189189189189,
      "status": "measured"
    },
    "fixtures": {
      "estimate": [
        40,
        360
      ],
      "original": [
        40,
        360
      ],
      "paths": {},
      "added": 0,
      "ratio": 0.0,
      "status": "measured"
    },
    "generated": {
      "estimate": [
        1800,
        4900
      ],
      "original": [
        1800,
        4900
      ],
      "paths": {
        "plugins/dvtm/.claude-plugin/plugin.json": 1,
        "plugins/dvtm/skills/process-roadmap/SKILL.md": 18,
        "plugins/dvtm/skills/process-roadmap/references/dispatch.md": 89,
        "plugins/dvtm/skills/process-roadmap/references/preview.md": 3,
        "plugins/dvtm/skills/process-roadmap/scripts/dispatch.py": 757,
        "plugins/dvtm/skills/process-roadmap/scripts/roadmap.py": 60,
        "plugins/dvtm/skills/process-roadmap/scripts/worker.py": 115,
        "plugins/dvtp/.claude-plugin/plugin.json": 1,
        "plugins/dvtp/skills/process-roadmap/SKILL.md": 18,
        "plugins/dvtp/skills/process-roadmap/references/dispatch.md": 89,
        "plugins/dvtp/skills/process-roadmap/references/preview.md": 3,
        "plugins/dvtp/skills/process-roadmap/scripts/dispatch.py": 757,
        "plugins/dvtp/skills/process-roadmap/scripts/roadmap.py": 60,
        "plugins/dvtp/skills/process-roadmap/scripts/worker.py": 115
      },
      "added": 2086,
      "ratio": 0.4257142857142857,
      "status": "measured"
    }
  },
  "unknown": [],
  "planning": {
    ".planning/milestones/parallel-roadmap-phases/evidence/phase-2/original-review/BRIEF.md": 132,
    ".planning/milestones/parallel-roadmap-phases/evidence/phase-2/original-review/FINDINGS.md": 25,
    ".planning/milestones/parallel-roadmap-phases/evidence/phase-2/original-review/blocking.txt": 50,
    ".planning/milestones/parallel-roadmap-phases/evidence/phase-2/original-review/brief.json": 173,
    ".planning/milestones/parallel-roadmap-phases/evidence/phase-2/original-review/diff.patch": 5893,
    ".planning/milestones/parallel-roadmap-phases/evidence/phase-2/original-review/edge.txt": 54,
    ".planning/milestones/parallel-roadmap-phases/evidence/phase-2/original-review/review.md": 82,
    ".planning/milestones/parallel-roadmap-phases/evidence/phase-2/original-review/run.json": 37,
    ".planning/milestones/parallel-roadmap-phases/notes/phase-2-REACH-START.json": 1,
    ".planning/milestones/parallel-roadmap-phases/notes/phase-2-progress.json": 10
  },
  "questions": [],
  "reason": null
}
~~~

The approved Codex 0.177.4 controller used gpt-6.3-astra. Two qualifications and five implementation turns completed in the initial allocation. A launch refused tool configuration drift before the turn began. The additional allocation completed a qualification and one implementation turn. The controller checked each implementation turn at entry and after stop with usage_capture.check_phase. Both checks exited 0 with observed usage. The owner approved a separate repair allocation. One qualification and one measured repair completed with the same checks. The latest completion was checked privately with attest --usage-stdin.

## Boundary

The examples use a controlled supervisor and disposable Git repositories. They do not establish live worker throughput or real host operation. The regression schedule uses fixture commands. No live publication, full suite, push, release or milestone close occurred.

## Open questions

Phase 2 final review F1. At milestone close define the evidence required to refresh an exclusive product pin after an external change.

Phase 2 final review F2. At milestone close assess whether the host can prove no side effects after failing to prepare a candidate. Keep uncertain reservations held.

Phase 2 final review F3. At milestone close distinguish stale read-only status from unresolved takeover effects in the exit codes.

Phase 2 final review F4. At milestone close consider callable proxies that supply saved_run via functools.partial. Direct and forwarded methods work.

## Refuted premises

An atomic edit can leave a temporary .dvt- file during a write. The worker now checks the authorized path, branch and pinned prior revision during the edit and audits the checkout before and after it.

Disabling gc.auto alone did not prevent a temporary pack file during the sync fixture’s no-write snapshot. Apple Git 2.54.0 ran background maintenance. The controlled rerun with maintenance.auto=false exited 0. Only the fixture sets this option. These observations do not establish the cause of the older intermittent results in #171.
