---
milestone: structured-prove-parsing
station: phase-2
skill: process-milestone-phase
scope: phase-2
date: 2026-12-15
gates:
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_phase_trials.py tests/test_phase_trial_rules.py -q"
    exit: 0
    output: |
      402 passed in 82.20s
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_phase_trials.py -k prove_parser_contract -q"
    exit: 0
    output: |
      1 passed, 395 deselected
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
    output: |
      No generated differences.
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: |
      No index differences.
  - command: "bash devtools/ci_local.sh parity"
    exit: 0
    output: |
      plugin parity: 8 solo, 12 dual, 196 paths, 56 executable pairs, 0 skipped, sha256=9ac93244651daa415df97f1139556e18a678f55087c0e04186aaa944eec01a26
  - command: "python -I skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/structured-prove-parsing/notes/phase-2-REACH-START.json --summary"
    exit: 0
    output: |
      enforced cumulative: 19 obligations, 0 missing
      enforced local: 35 obligations, 0 missing
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base 7e51258837016379b8aa1011532a1fc233e77572 --strict"
    exit: 0
    output: |
      24 file(s) differ, 0 to fix, 0 warnings, 3 to reread
evidence:
  - path: .planning/milestones/structured-prove-parsing/notes/phase-2-REACH-START.json
    sha256: 4df0dad4f7abd8e682ee83de5c67a293c617ebdd63f21497f8f50dc9f3fb4056
  - path: .planning/milestones/structured-prove-parsing/notes/phase-2-readiness.json
    sha256: e40bc8d8d5bf8dafb44a70faa9cb69a1873ff2749b8f6401969a88ee7f6e26ab
  - path: .planning/milestones/structured-prove-parsing/notes/phase-2-ruling.md
    sha256: 1b69502a65f0a6930796ca7bb680973ac4d9f0e8785e25a0ca5a8fccf6cd4375
  - path: .planning/milestones/structured-prove-parsing/notes/phase-2-spec.md
    sha256: 91ba5db28c8fe3ba45ddcc6d8f1a5c17ad5ae1e82e2ebfcd1867321cf7e800b8
  - path: .planning/milestones/structured-prove-parsing/notes/reviews/phase-2-r1/BRIEF.md
    sha256: d4db9c684c9bee011e1465d9f0cbb6db97de96337d52da1d8d295a07e42df509
  - path: .planning/milestones/structured-prove-parsing/notes/reviews/phase-2-r1/FINDINGS.md
    sha256: a3716ad8c3aba893bfa00991e95db5be1f3c810c3f9dfc05f2dbacad16e3893d
  - path: .planning/milestones/structured-prove-parsing/notes/reviews/phase-2-r1/brief.json
    sha256: 76590298a4e0235134a331f39532b0efeed5878d69ed20eaf01f1de1c6913fa0
  - path: .planning/milestones/structured-prove-parsing/notes/reviews/phase-2-r1/diff.patch
    sha256: 5c1ca11240b1901f65f20b4b45d489881d86b1c5b32736efb5e4191c9b898353
  - path: .planning/milestones/structured-prove-parsing/notes/reviews/phase-2-r1/review.md
    sha256: 3b8ee58037a80e3c4b6fdf80265871b92673058d49522f946fa9b28e69c1ecf6
  - path: .planning/milestones/structured-prove-parsing/notes/reviews/phase-2-r1/run.json
    sha256: 11aaebc153c718df963336686388b7a14f789a27331703377e985d1a441c315f
  - path: .planning/milestones/structured-prove-parsing/notes/reviews/phase-2-r2/BRIEF.md
    sha256: 21c6dea9490a942f09e3214c0879faecb8e3776b2750411ec6eaa8296deedf5a
  - path: .planning/milestones/structured-prove-parsing/notes/reviews/phase-2-r2/FINDINGS.md
    sha256: 9d1240c230089aa3e99d48deebf2df892eb0648aa57f4dbb12e3a7fda91a7d11
  - path: .planning/milestones/structured-prove-parsing/notes/reviews/phase-2-r2/brief.json
    sha256: 1da65d78bc2b9f4fadfbc707e791483c6f2c4c90ea8dc9bbcd607d70123efe94
  - path: .planning/milestones/structured-prove-parsing/notes/reviews/phase-2-r2/diff.patch
    sha256: dfd523352c5ebf44ebe2698a800e3398c318ab8c08d48a166a5553dc8ef26107
  - path: .planning/milestones/structured-prove-parsing/notes/reviews/phase-2-r2/review.md
    sha256: bded86f57378f3abafc5f48f294e64b2af6b003fec1a8e0da43bd38ab2db3745
  - path: .planning/milestones/structured-prove-parsing/notes/reviews/phase-2-r2/run.json
    sha256: 98d142a4be6a624374835192dd3f62ef7a1216a03a75845946cd4b8c90719069
---

# Phase 2 — Visible evidence

## Outcome

The proof and context readers now preserve visible sections, row boundaries and physical locations. Method selection is shared between checking and facts. The four public regressions failed before implementation. The source matrix ran 40 cases and each generated provider and layout ran all 40. The two synced clients ran three representative cases each. Additional tests cover hidden methods after the visible one and malformed headings. The templates and discuss and specify references remain compatible. The phase added 302 script lines and 164 test lines against estimates of 300–450 and 220–350. Shared fixtures kept the test addition smaller. Version 0.2.41 is proposed locally.

## Review and measurement

Gemini 4 Neon High reviewed 1181c08c and c75568df through agy. The focused packets put canonical changes first. The larger generated diff exceeds the packet window. Use the reviewed inventories and the installed checks for generated copies. Round one produced seven repairs including coverage and the fence note. Six behavioral regressions failed before repair. Round two produced two repairs with three failing examples. The two ledgers explain the rejected reports. Final repairs at 46e16389 received executable verification at the two-round limit. One intermediate run read a partial transfer and was discarded. The final staged tree on the remote machine matched the local Git tree. No coverage claim for every possible truncation or every lock path. No phase-specific usage gates or totals under the owner's waiver. The review ruling permits evidence only. No native attestation.

## Refactoring review

Refactors EXECUTED. Separate selection from format 2 judgment and reuse the document and table readers. The planning prose literal helper and the generic table parser lack the cell and visibility contract. Rules hand-off validation is unrelated to paired claim controls. The build replay checks packaging. The focused tests exercise the altered branches. Catalog and runner pins changed for documentation only. Probe logic remains unchanged.

## Boundary

Preserve legacy unselected drafts and the distinction between advisory notes and a refusal. No changes to GND, lock policy, generic Markdown readers or release state. Phase 3 owns delegated scalar checks and the installed measurement probes.

## Open questions

Can the installed probes detect a changed numeric score and an omitted advisory inheritance result independently?

## Refuted premises

A nested heading can repeat its parent label. Removing inline comments before reading the heading marker can create a false section. An error in a delimiter must stop evidence selection even when the document scanner completed normally.
