---
milestone: structured-prove-parsing
station: milestone close
skill: process-milestone
scope: close
date: 2026-12-15
gates:
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
    output: |
      No generated differences.
  - command: "bash devtools/ci_local.sh parity"
    exit: 0
    output: |
      plugin parity: 8 solo, 12 dual, 196 paths, 56 executable pairs, 0 skipped, sha256=7298e86b2b8b16b93059036ac81eaddebf21b752380fbe7baba9f27908a2bd79
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: |
      No index differences.
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_phase_trials.py -k prove_parser_contract -q"
    exit: 0
    output: |
      6 passed, 395 deselected in 2.54s
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_phase_trials.py tests/test_phase_trial_rules.py -q"
    exit: 0
    output: |
      407 passed in 76.63s
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_tools.py::test_wave_accept_alternate_review_receipt_override_and_replay -q"
    exit: 0
    output: |
      1 passed in 26.66s
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_tools.py::test_mvp_roadmap_inherited_link tests/test_tools.py::test_mvp_roadmap_snapshot_links_and_legacy_layout -q"
    exit: 0
    output: |
      4 passed in 13.87s
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_sync.py::test_parity_upgrade_sync tests/test_tools.py::test_pre_trial_sync_upgrades_and_runs_a_plain_trial_without_gnd -q"
    exit: 0
    output: |
      14 passed in 86.98s
  - command: "uv run --no-project --python 3.14 --with pytest python -m pytest tests/test_tools.py::test_phase_numbers_above_99_work_like_any_other tests/test_tools.py::test_plain_pytest_leaves_out_phases_that_are_not_complete tests/test_workflow_routing_rehearsal.py::test_fresh_native_file_provenance -q --tb=short"
    exit: 0
    output: |
      17 passed in 7.52s
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base \"$(git merge-base origin/main HEAD)\""
    exit: 0
    output: |
      No merge-base export regression.
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base origin/main --strict"
    exit: 0
    output: |
      312 file(s) differ, 0 to fix, 0 warnings, 0 to reread
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range origin/main..HEAD"
    exit: 0
    output: |
      86 commits, 25 cumulative reach obligations and zero missing.
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py tests/test_release_plugins.py -q"
    exit: 0
    output: |
      323 passed in 1322.11s
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_ci_local.py -q"
    exit: 0
    output: |
      32 passed in 782.54s
  - command: "uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest tests -n 8 -q -rfs --tb=short -p no:cacheprovider"
    exit: 0
    output: |
      6434 passed, 4 skipped in 3901.33s. Of 6438 items, three non-UTF-8 names unsupported on macOS and one opt-in live synthetic node were skipped.
  - command: "xcrun --find git && uv run --no-project --python 3.14 --with pytest python -m pytest -q --tb=short tests/test_milestone_grants.py::test_mac_shared_xcode_git tests/test_milestone_grants.py::test_repair_mac_launcher_is_not_git tests/test_milestone_grants.py::test_t1_exact_checkout_and_attached_ref_pairs tests/test_capture_upgrade.py::test_u1_inherited_or_local_quoted_source tests/test_plugin_parity.py::test_parity_shared_python_cache"
    exit: 0
    output: |
      11 passed in 40.21s on the remote Mac.
evidence:
  - path: .planning/milestones/structured-prove-parsing/001-plan.md
    sha256: 237c276ea65397e5d31042efb5b948904a85371367020ed9bd9db636a894ac0e
  - path: .planning/milestones/structured-prove-parsing/002-review-ruling.md
    sha256: 79f6bf7479052bb1e86f3cb3f5618d828ffaa7ad9f866b298cb150fefeaf278e
  - path: .planning/milestones/structured-prove-parsing/003-phase-1.md
    sha256: 91a92d9fe3e0005f62197dc794e48e44883a0040f94b8e9a67da61d89a69d9df
  - path: .planning/milestones/structured-prove-parsing/004-phase-2.md
    sha256: b6a2b7bf9f927bd265ece33a72cb491bd65ff993a2ce3ceed1de4ea72931a713
  - path: .planning/milestones/structured-prove-parsing/005-phase-3.md
    sha256: 594ce87715d6cda7b2265b4192b35f1202abccf53768234e285179b4612a777b
  - path: .planning/milestones/structured-prove-parsing/evidence/close/layouts.txt
    sha256: 99f82ebd6612769f794d4efb718ab6c227c80fdf521a7d3e726bbc3fcefac107
  - path: .planning/milestones/structured-prove-parsing/evidence/close/lending.txt
    sha256: 701e9c39ce3f4a3d6ce4fdfdcf6aa8f306aaea0c653e028fd37fd550082d8f3b
  - path: .planning/milestones/structured-prove-parsing/evidence/close/verification.json
    sha256: a26856adf598d23ce5cd6a78e097b33bdfd398223ebed65a15588e0b8fd6cf46
  - path: .planning/milestones/structured-prove-parsing/notes/close-ruling.md
    sha256: 5590c5d01cef30e95b6310f8f2cbee8b00dc23fbdfb0c62db1b499502e8b518a
  - path: .planning/milestones/structured-prove-parsing/notes/reviews/close-r1/BRIEF.md
    sha256: 2ff0bc3bb13453321ebcaee98a16df1ebb5f5b7322b8fd9d77e54ddf5f62a4af
  - path: .planning/milestones/structured-prove-parsing/notes/reviews/close-r1/FINDINGS.md
    sha256: 89e4771bb3d82a11537a733dbdcf2ec3d0a2f37ee24c82253f18efdfd0a56285
  - path: .planning/milestones/structured-prove-parsing/notes/reviews/close-r1/brief.json
    sha256: 90ed43607e0321b7561b43974d1fd17d470bc8b1bba88b21d88a79f1482cb400
  - path: .planning/milestones/structured-prove-parsing/notes/reviews/close-r1/review.md
    sha256: bf4751492b920aa04ed288a1bde31e5211bfda2ad3e1f28c4a59659241d63284
  - path: .planning/milestones/structured-prove-parsing/notes/reviews/close-r1/run.json
    sha256: eecf101e76365cc64aacef03502fcc842dd19fbba0989efed411b2ec4519ef5a
  - path: .planning/milestones/structured-prove-parsing/notes/reviews/close-r2/BRIEF.md
    sha256: 656d8adb8b0194f8043455dec9a4b9ce03af1aa23b21f4e6f93279aed6970ef6
  - path: .planning/milestones/structured-prove-parsing/notes/reviews/close-r2/FINDINGS.md
    sha256: d511d2f42c1db31dd00523d9c0f23f53a17643dc799edf768d7c455fe8a8e702
  - path: .planning/milestones/structured-prove-parsing/notes/reviews/close-r2/brief.json
    sha256: 0c23ec6b0c6500d4bf3a43723b7588509984f2ca4f1ccdcbb1c3ca9f0816aeb0
  - path: .planning/milestones/structured-prove-parsing/notes/reviews/close-r2/review.md
    sha256: c71abd95f0493639a559c62fef4d626ccd873b48faf4cebe847edca3e4071ce8
  - path: .planning/milestones/structured-prove-parsing/notes/reviews/close-r2/run.json
    sha256: be0b75ad1b48dba9b3800379d06f415db42e0a45b071f610eca0b50c7f9a7f0d
  - path: .planning/milestones/structured-prove-parsing/notes/structured-prove-parsing-plan.md
    sha256: 39ece888c937e9a3ed93caf806715a8c1947a8422f186dd9e2f8e75f1b495b6b
---

# Close — Structured Prove parsing

## Decision

Closed under the [delegated ruling](notes/close-ruling.md) and [Gemini evidence ruling](002-review-ruling.md). All three phases are complete in the evidence lane. Plan SHA-256 39ece888c937e9a3ed93caf806715a8c1947a8422f186dd9e2f8e75f1b495b6b. No phase requested a plan amendment. Candidate 9e78fc7512db540da17c39caca233e0a20601024 includes main 32954655. The later commits bind evidence only.

## Results

[003](003-phase-1.md) covers settings and trial pins. [004](004-phase-2.md) covers visible evidence and competing tables. [005](005-phase-3.md) covers validation and distribution. The final integration adopted the GND 0.7.4 pin and the roadmap snapshot fix. Plugin version 0.2.45 is proposed. No tag, release or PR merge.

The [verification report](evidence/close/verification.json) binds the exact commands, denominators, layout transcript, fictional lending output and question sweep to the integrated candidate. Only the designated remote Mac ran local CI. Both clients retained inadequate measurement with 6/7 withheld. The empty and unsupported variants remain uncovered.

## Review and refactoring

Gemini 4 Neon High reviewed the close via agy. The [first round](notes/reviews/close-r1/FINDINGS.md) identified four gaps. Commit 8813c7c9 adds integrated suite and release results, repeatable probe evidence and hosted check status. The ledger now references that repair by commit. The [second round](notes/reviews/close-r2/review.md) confirmed all seven inputs and both end markers, reported no findings and approved. Status exited 0 for close-r2. It exited 1 for close-r1 on the amended report and for both plan and all phase rounds on later changes. Those earlier reviews concern their pinned inputs. Refactoring was completed in the phases. No outstanding parser repair.

## Question sweep

Supported formatting cannot hide required methods in the tested grammar. Both trial facts and checking use visible methods. The Prove grammar and delegated scalar validators use explicit parsers. The audit covers the production readers and lending identifier syntax, excluding general planning and library internals. Both independent provider mutations now fail as intended. The owner can revisit verifier support in a future workflow review. The six detailed dispositions are in the verification report.

## Platform results and residuals

The initial pre-integration job was stopped during parity when main advanced. On 6eca41ab, devtools/ci_local.sh exited 1 on macOS 3.14 with 6426 passes, four failures and four skips. Two nested pytest summaries inherited parallel flags and two routing commands lacked rg. All 17 cases in the affected selections exited 0 with a clean environment and rg on that clone and on the final integrated revision. The full integrated Python 3.11 run exited 0. No single green macOS 3.14 matrix run or local Linux result is claimed. The remote Mac had no container runtime. The Linux and macOS platform matrix runs on main after merge.

At the candidate check, GitHub phase checks succeeded and grants remained queued. The hosted status is independent of the local grant cases. The owner retains the merge decision. The owner waived phase-specific usage gates for phases 2 and 3. No totals are inferred for those phases. No native milestone attestation.

## Open questions

None.

## Refuted premises

A correct verdict alone does not establish the score or advisory behavior. A complete suite on a prior integration cannot establish the final revision's result. Passing parallel settings through the environment changes nested pytest summaries.
