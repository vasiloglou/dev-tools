---
milestone: mvp-first-planning
station: "phase-4"
skill: "n/a -- repository development, not a run of a project workflow skill"
scope: phase-4
date: 2026-12-14
gates:
  - command: "\"$P/bin/dvt-python\" \"$P/skills/workflow-routing/scripts/setup.py\" resolve --project . --harness codex --requested milestone"
    exit: 0
    output: "milestone"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/components/scripts/ontology_admission.py\" --root . start --kind phase --target mvp-first-planning/phase-04"
    exit: 0
  - command: "\"$P/bin/dvt-python\" \"$P/skills/commit-checks/scripts/install.py\" --phase-readiness --root . --target origin/main"
    exit: 0
  - command: "\"$P/bin/dvt-python\" \"$P/skills/commit-checks/scripts/reach_gate.py\" begin --target origin/main --state \"$N/phase-4/reach-start.json\""
    exit: 0
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k 'progress_native_journey or progress_cross_project_and_plan_gate or verified_native_floor or mvp_first_milestone or mvp_first_increment or mvp_first_amendment or mvp_first_compatibility or mvp_roadmap_listing or mvp_roadmap_coverage or mvp_roadmap_replay_gap or mvp_roadmap_compatibility or plan_triage or approved_phase_gap_wave_after_verification or unadmitted_plan_can_be_amended or nested_phase_status_branch_and_testlocks'"
    exit: 0
    output: "151 passed in 94.94s (0:01:34)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_phase_trials.py tests/test_phase_trial_rules.py tests/test_phase_branches.py -k 'prove or missing_native_trial_metadata'"
    exit: 0
    output: "6 passed in 10.18s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k gate_premise"
    exit: 1
    output: "14 failed in 24.85s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugin_parity.py -k gate_premise"
    exit: 1
    output: "1 failed in 23.90s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k gate_premise"
    exit: 0
    output: "16 passed in 26.22s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k gate_premise"
    exit: 0
    output: "18 passed in 73.08s (0:01:13)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k 'progress_native_journey or progress_cross_project_and_plan_gate or verified_native_floor or mvp_first_milestone or mvp_first_increment or mvp_first_amendment or mvp_first_compatibility or mvp_roadmap_listing or mvp_roadmap_coverage or mvp_roadmap_replay_gap or mvp_roadmap_compatibility or plan_triage or approved_phase_gap_wave_after_verification or unadmitted_plan_can_be_amended or nested_phase_status_branch_and_testlocks'"
    exit: 0
    output: "151 passed in 206.19s (0:03:26)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_phase_trials.py tests/test_phase_trial_rules.py tests/test_phase_branches.py -k 'prove or missing_native_trial_metadata'"
    exit: 0
    output: "6 passed in 11.71s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugin_parity.py tests/test_plugins.py tests/test_sync.py tests/test_release_plugins.py tests/test_ci_local.py -k 'parity or paired or milestone_example'"
    exit: 1
    output: "1 failed, 303 passed in 246.79s (0:04:06)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugin_parity.py tests/test_plugins.py tests/test_sync.py tests/test_release_plugins.py tests/test_ci_local.py -k 'parity or paired or milestone_example'"
    exit: 0
    output: "304 passed in 227.55s (0:03:47)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k 'gate_premise and r1_regression'"
    exit: 1
    output: "12 failed in 78.42s (0:01:18)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k gate_premise"
    exit: 0
    output: "30 passed in 106.67s (0:01:46)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k 'progress_native_journey or progress_cross_project_and_plan_gate or verified_native_floor or mvp_first_milestone or mvp_first_increment or mvp_first_amendment or mvp_first_compatibility or mvp_roadmap_listing or mvp_roadmap_coverage or mvp_roadmap_replay_gap or mvp_roadmap_compatibility or plan_triage or approved_phase_gap_wave_after_verification or unadmitted_plan_can_be_amended or nested_phase_status_branch_and_testlocks'"
    exit: 0
    output: "151 passed in 251.95s (0:04:11)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_phase_trials.py tests/test_phase_trial_rules.py tests/test_phase_branches.py -k 'prove or missing_native_trial_metadata'"
    exit: 0
    output: "6 passed in 80.73s (0:01:20)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_review_tool.py tests/test_tools.py -k 'mvp_first_physical_lines or verified_native_declarations or gate_premise_r1_regression'"
    exit: 0
    output: "16 passed in 54.29s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugin_parity.py tests/test_plugins.py tests/test_sync.py tests/test_release_plugins.py tests/test_ci_local.py -k 'parity or paired or milestone_example'"
    exit: 0
    output: "304 passed in 287.71s (0:04:47)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k gate_premise"
    exit: 0
    output: "30 passed in 96.64s (0:01:36)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k 'progress_native_journey or progress_cross_project_and_plan_gate or verified_native_floor or mvp_first_milestone or mvp_first_increment or mvp_first_amendment or mvp_first_compatibility or mvp_roadmap_listing or mvp_roadmap_coverage or mvp_roadmap_replay_gap or mvp_roadmap_compatibility or plan_triage or approved_phase_gap_wave_after_verification or unadmitted_plan_can_be_amended or nested_phase_status_branch_and_testlocks'"
    exit: 0
    output: "151 passed in 217.09s (0:03:37)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_phase_trials.py tests/test_phase_trial_rules.py tests/test_phase_branches.py -k 'prove or missing_native_trial_metadata'"
    exit: 0
    output: "6 passed in 55.59s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugin_parity.py tests/test_plugins.py tests/test_sync.py tests/test_release_plugins.py tests/test_ci_local.py -k 'parity or paired or milestone_example'"
    exit: 0
    output: "304 passed in 268.10s (0:04:28)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k 'gate_premise and r2_regression'"
    exit: 1
    output: "10 failed in 52.55s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k gate_premise"
    exit: 0
    output: "40 passed in 100.05s (0:01:40)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k 'progress_native_journey or progress_cross_project_and_plan_gate or verified_native_floor or mvp_first_milestone or mvp_first_increment or mvp_first_amendment or mvp_first_compatibility or mvp_roadmap_listing or mvp_roadmap_coverage or mvp_roadmap_replay_gap or mvp_roadmap_compatibility or plan_triage or approved_phase_gap_wave_after_verification or unadmitted_plan_can_be_amended or nested_phase_status_branch_and_testlocks'"
    exit: 0
    output: "151 passed in 220.34s (0:03:40)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_phase_trials.py tests/test_phase_trial_rules.py tests/test_phase_branches.py -k 'prove or missing_native_trial_metadata'"
    exit: 0
    output: "6 passed in 55.33s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugin_parity.py tests/test_plugins.py tests/test_sync.py tests/test_release_plugins.py tests/test_ci_local.py -k 'parity or paired or milestone_example'"
    exit: 0
    output: "304 passed in 279.16s (0:04:39)"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
    output: "WARN `--no-project` was provided, but no project was found"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base \"$(git merge-base origin/main HEAD)\""
    exit: 0
    output: "WARN `--no-project` was provided, but no project was found"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: "WARN `--no-project` was provided, but no project was found"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base 837d813b --strict"
    exit: 0
    output: "changed against 837d813b (837d813): 114 file(s) differ; 0 to fix, 0 warning(s), 0 to reread"
  - command: "bash devtools/ci_local.sh parity"
    exit: 0
    output: "plugin parity: 8 solo, 12 dual, 176 paths, 42 executable pairs, 0 skipped, sha256=fb8b33c8325b0304cbb6117294eb0cf20b6c1a4bd44c689dab085c75abe18059"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/commit-checks/scripts/reach_gate.py\" phase --target origin/main --state \"$N/phase-4/reach-start.json\" --output \"$K/p4-end-obligations.json\" --summary"
    exit: 1
    output: "97f6c8df0a7a8923e6474e6bc0b66a419e748969e85f268c57f41aa188f287c4 skills/phase/process-phase/scripts/phase_tool.py supply a disposition and replay scenario"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/commit-checks/scripts/reach_gate.py\" phase --target origin/main --state \"$N/phase-4/reach-start.json\" --output \"$K/p4-end-reach.json\" --summary"
    exit: 0
    output: "enforced local: 15 obligations, 0 missing"
  - command: "bash devtools/ci_local.sh parity"
    exit: 1
    output: "plugin parity failed or returned incomplete evidence"
  - command: "bash devtools/ci_local.sh parity"
    exit: 0
    output: "plugin parity: 8 solo, 12 dual, 176 paths, 42 executable pairs, 0 skipped, sha256=ef892b2cc41a9a50ee45e1290e423c265f546a2ba75721a29f1059640714f5c0"
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged"
    exit: 0
    output: "component search exited 0"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/process-phase/scripts/review_tool.py\" run \"$N/reviews/phase-4-r1\" --reviewer agy --wait"
    exit: 0
    output: "VERDICT: CHANGES_REQUESTED"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/process-phase/scripts/review_tool.py\" run \"$N/reviews/phase-4-r2\" --reviewer agy --wait"
    exit: 0
    output: "VERDICT: CHANGES_REQUESTED"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/process-phase/scripts/review_tool.py\" status \"$N/reviews/phase-4-r1\" \"$N/reviews/phase-4-r2\""
    exit: 1
    output: "unreviewed: tests/test_tools.py (changed since .planning/milestones/mvp-first-planning/notes/reviews/phase-4-r2 read 50d42f5b3bb8)"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/coders/scripts/coders_tool.py\" check --base 837d813b --pending \"$K/phase-4.message\""
    exit: 0
    output: "check: 6 commit(s) checked after 837d813b, 0 refused"
slow_cadence:
  command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests -q"
  trigger: "Numbered close record reaches main"
  reason: "The project runs the broad matrix at close. Local checks target the affected contracts."
evidence:
  - path: .planning/milestones/mvp-first-planning/001-plan.md
    sha256: 78a83f688cbd421c22d5f8ef4fec00049ccb2e074d6aa791128657a840bae046
  - path: .planning/milestones/mvp-first-planning/notes/mvp-first-planning-plan.md
    sha256: 26c77a290de79842bfb445c02e73c7d7f09f9251b2ed12d9b636c02429d30b89
  - path: .planning/milestones/mvp-first-planning/004-phase-3.md
    sha256: 34d8e87e914db0164501eb0df3333009f949ad56159a9bf3b9a1797ca9e3e1ec
  - path: .planning/milestones/mvp-first-planning/notes/phase-4-spec.md
    sha256: 1c1b270f502e5d4ee9b38359813ae16062f7650d7f92bc52624c352da9cbbfc2
  - path: .planning/milestones/mvp-first-planning/notes/phase-4-gate.md
    sha256: 4b55ed40d46752583ca67efc1ac2f049abab8aaddbf239a4e4d74d5bffa3b59d
  - path: .planning/milestones/mvp-first-planning/notes/phase-4-answers.json
    sha256: 827b416212cca9e8e42b56f71de310bd9c1d88847012438db1e0353f92175599
  - path: .planning/milestones/mvp-first-planning/notes/phase-4-corpus/README.md
    sha256: d48ca1567bdf78b439d89f1f7c62117d980f188a3a6e50fe865bfa5e78a559a1
  - path: .planning/milestones/mvp-first-planning/notes/phase-4/readiness-initial.json
    sha256: e01f66d1b0f66dca7ffc4a23ac7e65d9c80b3fb040d5b9cf282ecefc3af68b37
  - path: .planning/milestones/mvp-first-planning/notes/phase-4/reach-start.json
    sha256: 280b7c5ba2d702d68b98759e68c6b3571944f88e0d7500c3be3ba58dbf2582dc
  - path: .planning/milestones/mvp-first-planning/notes/phase-4/reach-final.json
    sha256: 4161873bd23cab2b683faa3e83c96c6d855167eff31320645ff828f29f01bd48
  - path: .planning/milestones/mvp-first-planning/notes/phase-4/usage.md
    sha256: 18e7d314782047efcbf81b090d190f555651e1f81dc2b4c641b40caf9bb5e10f
  - path: .planning/milestones/mvp-first-planning/notes/phase-4/findings.md
    sha256: f9fb7caebb36245ae124b63c6b2d51f98929a6bd1bd76f325bc982372aadeead
  - path: .planning/milestones/mvp-first-planning/notes/phase-4/verification.md
    sha256: 61dd01f75eb09b592094035dc36c50832dd87829488534939be61cdeb2bc60c8
  - path: .planning/milestones/mvp-first-planning/notes/phase-4/review-status.txt
    sha256: 2ecaf0fb215d79c395ca2bc86a61dc2e9e032a7396143cfd46cd13f7c99f7d77
  - path: skills/phase/process-phase/scripts/phase_tool.py
    sha256: 05ef1e206deca8d56e966bc8da2655c45954d6fe180d3be0eaf015f81efe6d50
  - path: skills/phase/process-phase/scripts/milestone_state.py
    sha256: 9359f64a41e85b32fdfb0203206c26d3e88180fefd6392fc0f3777c9738a8b41
  - path: skills/milestone/process-phase/references/spec-note-contract.md
    sha256: 880d1ad30a635d01f80de0e317e1a305c7356032714f0e7334f77da6fb99bba5
  - path: skills/milestone/process-phase/references/verification-selection.md
    sha256: ae9be1e50073d1eee5c04df84b3afda8063866adca02bfb6539d12adb04160c5
  - path: skills/phase/process-phase/references/discuss.md
    sha256: bd05ac84653358bd48b4baf425bfd244b221d6a01091c78929bb24c7be7425c3
  - path: skills/phase/process-phase/references/specify.md
    sha256: de273176cf4b57ed0e114c94f0fafb5b16b135de054f6f46c42cbfc868c886ed
  - path: skills/phase/process-phase/templates/CONTEXT.md
    sha256: 889776620fbfa71ef672f8b3423112e595c7807f0c01544d5eed7e72f4aacb60
  - path: skills/phase/process-phase/templates/PROVE.md
    sha256: 822a00d5ca600d0556706a00d35a4d839696edbab649fcbf0e1e95eada3d8aba
  - path: skills/phase/phase-tests/SKILL.md
    sha256: e96707ccbcc24c6a805a6bf8e1a5584dd52995e4984ff97f3c533192de400c80
  - path: docs/phase.html
    sha256: 7755b53769da69f527bda7e647791b7f9119c0b479115f92034829e481f3589d
  - path: docs/milestone.html
    sha256: 5ef4de72a47539cfe713ad3865e7f65eae6e4aa229c09699d5878bf34d55d491
  - path: .planning/milestones/mvp-first-planning/notes/phase-4/repair-red.patch
    sha256: cd349d12b20e2ca6ac126d48c4a56ad8496eeb1cd29536aacb78d2e10825c6aa
  - path: .planning/milestones/mvp-first-planning/notes/phase-4/final-red.patch
    sha256: 408107eb86bc22f0b695970ed07659e16bcea931c5dc2f048a6bff332c22680b
  - path: .planning/milestones/mvp-first-planning/notes/reviews/phase-4-r1/review.md
    sha256: a20d8184467763fcc06cea7c9156affa08c65106211875c684b16bb18c45cac3
  - path: .planning/milestones/mvp-first-planning/notes/reviews/phase-4-r1/BRIEF.md
    sha256: 33f79a533a13ccb601d7eb8224e5a2c10ab3b41f8821eee0c0c6bd4738ed4833
  - path: .planning/milestones/mvp-first-planning/notes/reviews/phase-4-r1/brief.json
    sha256: 151f1e1d88a0c8cb49a26fa8a7e483e35e8517f609489ea88c4550b273177769
  - path: .planning/milestones/mvp-first-planning/notes/reviews/phase-4-r1/run.json
    sha256: 4e96d663305c0b1b28210efe784171766fe07f0757a3b7b9684f00c7af89ccda
  - path: .planning/milestones/mvp-first-planning/notes/reviews/phase-4-r1/diff.patch
    sha256: 9549d2efcc02a4bae3f59ac992416a2db0e2d206d526d014144eeb9a2e418309
  - path: .planning/milestones/mvp-first-planning/notes/reviews/phase-4-r1/FINDINGS.md
    sha256: 5a68336847e3204bd2c85385c17836c23a8fb9370b83c10a88a707eedc536fa1
  - path: .planning/milestones/mvp-first-planning/notes/reviews/phase-4-r2/review.md
    sha256: 72a24ee4dd25abf630ae090d4b92a69b408148145375d657c7356eac284213c0
  - path: .planning/milestones/mvp-first-planning/notes/reviews/phase-4-r2/BRIEF.md
    sha256: 7987b45a4193ca74c78ff2b52e278ff3b3c73e43cfbdb412c0658cc57c4f7331
  - path: .planning/milestones/mvp-first-planning/notes/reviews/phase-4-r2/brief.json
    sha256: 2fc83009735672718a4b7f4ad973da61cef1f6354b31256dcb2ae1d5faae884f
  - path: .planning/milestones/mvp-first-planning/notes/reviews/phase-4-r2/run.json
    sha256: 5f32d53975b0b13fb55907cd1837b36de82b6644c922b026285b31e50bc3d961
  - path: .planning/milestones/mvp-first-planning/notes/reviews/phase-4-r2/diff.patch
    sha256: bae60417944bd67e2da700fac2b95bcd2d99bef9b274c48b467b6d9bf4e01ac7
  - path: .planning/milestones/mvp-first-planning/notes/reviews/phase-4-r2/FINDINGS.md
    sha256: a8bb1fa21a66a9b6f1c2b5ec1949fb91680a86407e473397a1d38e344420441c
  - path: devtools/PLUGIN_VERSION
    sha256: 3fa69719d0146f620eac46461ac7f66c9113fcab8daf858dc7ac4a6dcc5f599d
  - path: devtools/plugin_parity.py
    sha256: 91c8543f0ef8107ef58da72b07a129b5705f95ea49809b36406f30ef852d170d
  - path: devtools/ci_local.sh
    sha256: a29298dae596bb25732cc41293a070a06180b6cf05cfa0d9276681465c1f435e
  - path: devtools/release_plugins.py
    sha256: 80f9efda3d32d6873a380aef25e0cca53b3ab8e304cd8337f7a26b42127b60ac
  - path: devtools/plugin_inventory.json
    sha256: 20a1ba206b01df496c7a1cf157b9b8e524f7b7e46e6d585d90c02e90e8955bbd
  - path: tests/fixtures/plugin-parity/cells.json
    sha256: e804c0a1a0d4496a907824c723eaf8f07595113d3585972defa7cd541e97e451
  - path: tests/test_plugin_parity.py
    sha256: 77f7a23de89e36cb6aac1d7fd3d856ea197da94e28e382ec1f8ff04f81cb6890
  - path: tests/test_plugins.py
    sha256: 4715f62bd2a841e8c0376af35fab0b3f4c5031d1f39e3ab5a79ae2ad0188e12a
  - path: tests/test_tools.py
    sha256: fd4e66484544919d52dbc44c59d54c42b2cb4185d2b3219062d67dab57c28dcd
  - path: .devtools/reach-evidence.json
    sha256: 4925d5dcb817286d26c64f32d4e755080a5d25d35019cbcb050d505321bc07eb
  - path: .devtools/components/COMPONENTS.md
    sha256: b1ae274d68c116f3c2ca5338d88cabe3d8267d8b7449c958b1505e8815ef8716
---

# Claim

C6 and O5. Both plugins require an existing measurement for a declared decision dependency at milestone approval and before a roadmap test lock. An independent design proceeds with an unrelated assumption. Both products also retain evidence of the first prototype at gap re-entry under C3.

## What shipped

The [spec](notes/phase-4-spec.md) and [delegated gate](notes/phase-4-gate.md) at b0971187 preceded the failing cases at 3faf6bf5. The first installed milestone reader distinguished an assumption from an independent decision and exact measurement. The broader check still failed on missing proof. The [verification map](notes/phase-4/verification.md) accounts for binding at approval, replay, relock, candidate ancestry and both installed copies at 0.2.18. A marker left by the real sample scanner stayed absent on replay. The reader never ran the command recorded in the note.

Gemini 4 Neon requested changes at 3562dab7 and 1b417512. One reviewer is one reviewer. The [initial ledger](notes/reviews/phase-4-r1/FINDINGS.md) records two findings repaired in 7adae06d. The [second ledger](notes/reviews/phase-4-r2/FINDINGS.md) identifies one incomplete earlier repair. The prior-repair ratio and two-round limit both stop further review. The helper reported both completed reviews and no ledger errors. Status exited 1 because the final change at c7dbdcfc carries executable controls but no independent opinion.

## Gate output (verbatim)

The entries give the commands and verbatim output excerpts. P is the released dvtm 0.2.14 root. N is this milestone’s notes directory. K denotes private scratch storage. The checks retain the default project exclusions. Test workers run in disposable checkouts on beast-3 with Python 3.11 and the pinned GND tool. Client names in tests are harness arguments.

    $ "$P/bin/dvt-python" "$P/skills/workflow-routing/scripts/setup.py" resolve --project . --harness codex --requested milestone
    milestone
    exit 0

    $ "$P/bin/dvt-python" "$P/skills/components/scripts/ontology_admission.py" --root . start --kind phase --target mvp-first-planning/phase-04
    exit 0

    $ "$P/bin/dvt-python" "$P/skills/commit-checks/scripts/install.py" --phase-readiness --root . --target origin/main
    exit 0

    $ "$P/bin/dvt-python" "$P/skills/commit-checks/scripts/reach_gate.py" begin --target origin/main --state "$N/phase-4/reach-start.json"
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k 'progress_native_journey or progress_cross_project_and_plan_gate or verified_native_floor or mvp_first_milestone or mvp_first_increment or mvp_first_amendment or mvp_first_compatibility or mvp_roadmap_listing or mvp_roadmap_coverage or mvp_roadmap_replay_gap or mvp_roadmap_compatibility or plan_triage or approved_phase_gap_wave_after_verification or unadmitted_plan_can_be_amended or nested_phase_status_branch_and_testlocks'
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 47%]
    ........................................................................ [ 95%]
    .......                                                                  [100%]
    151 passed in 94.94s (0:01:34)
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_phase_trials.py tests/test_phase_trial_rules.py tests/test_phase_branches.py -k 'prove or missing_native_trial_metadata'
    bringing up nodes...
    bringing up nodes...

    ......                                                                   [100%]
    6 passed in 10.18s
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k gate_premise
    14 failed in 24.85s
    exit 1

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugin_parity.py -k gate_premise
    1 failed in 23.90s
    exit 1
    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k gate_premise
    bringing up nodes...
    bringing up nodes...

    ................                                                         [100%]
    16 passed in 26.22s
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k gate_premise
    bringing up nodes...
    bringing up nodes...

    ..................                                                       [100%]
    18 passed in 73.08s (0:01:13)
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k 'progress_native_journey or progress_cross_project_and_plan_gate or verified_native_floor or mvp_first_milestone or mvp_first_increment or mvp_first_amendment or mvp_first_compatibility or mvp_roadmap_listing or mvp_roadmap_coverage or mvp_roadmap_replay_gap or mvp_roadmap_compatibility or plan_triage or approved_phase_gap_wave_after_verification or unadmitted_plan_can_be_amended or nested_phase_status_branch_and_testlocks'
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 47%]
    ........................................................................ [ 95%]
    .......                                                                  [100%]
    151 passed in 206.19s (0:03:26)
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_phase_trials.py tests/test_phase_trial_rules.py tests/test_phase_branches.py -k 'prove or missing_native_trial_metadata'
    bringing up nodes...
    bringing up nodes...

    ......                                                                   [100%]
    6 passed in 11.71s
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugin_parity.py tests/test_plugins.py tests/test_sync.py tests/test_release_plugins.py tests/test_ci_local.py -k 'parity or paired or milestone_example'
    1 failed, 303 passed in 246.79s (0:04:06)
    exit 1

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugin_parity.py tests/test_plugins.py tests/test_sync.py tests/test_release_plugins.py tests/test_ci_local.py -k 'parity or paired or milestone_example'
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 23%]
    ........................................................................ [ 47%]
    ........................................................................ [ 71%]
    ........................................................................ [ 94%]
    ................                                                         [100%]
    304 passed in 227.55s (0:03:47)
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k 'gate_premise and r1_regression'
    12 failed in 78.42s (0:01:18)
    exit 1

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k gate_premise
    bringing up nodes...
    bringing up nodes...

    ..............................                                           [100%]
    30 passed in 106.67s (0:01:46)
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k 'progress_native_journey or progress_cross_project_and_plan_gate or verified_native_floor or mvp_first_milestone or mvp_first_increment or mvp_first_amendment or mvp_first_compatibility or mvp_roadmap_listing or mvp_roadmap_coverage or mvp_roadmap_replay_gap or mvp_roadmap_compatibility or plan_triage or approved_phase_gap_wave_after_verification or unadmitted_plan_can_be_amended or nested_phase_status_branch_and_testlocks'
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 47%]
    ........................................................................ [ 95%]
    .......                                                                  [100%]
    151 passed in 251.95s (0:04:11)
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_phase_trials.py tests/test_phase_trial_rules.py tests/test_phase_branches.py -k 'prove or missing_native_trial_metadata'
    bringing up nodes...
    bringing up nodes...

    ......                                                                   [100%]
    6 passed in 80.73s (0:01:20)
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_review_tool.py tests/test_tools.py -k 'mvp_first_physical_lines or verified_native_declarations or gate_premise_r1_regression'
    bringing up nodes...
    bringing up nodes...

    ................                                                         [100%]
    16 passed in 54.29s
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugin_parity.py tests/test_plugins.py tests/test_sync.py tests/test_release_plugins.py tests/test_ci_local.py -k 'parity or paired or milestone_example'
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 23%]
    ........................................................................ [ 47%]
    ........................................................................ [ 71%]
    ........................................................................ [ 94%]
    ................                                                         [100%]
    304 passed in 287.71s (0:04:47)
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k gate_premise
    bringing up nodes...
    bringing up nodes...

    ..............................                                           [100%]
    30 passed in 96.64s (0:01:36)
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k 'progress_native_journey or progress_cross_project_and_plan_gate or verified_native_floor or mvp_first_milestone or mvp_first_increment or mvp_first_amendment or mvp_first_compatibility or mvp_roadmap_listing or mvp_roadmap_coverage or mvp_roadmap_replay_gap or mvp_roadmap_compatibility or plan_triage or approved_phase_gap_wave_after_verification or unadmitted_plan_can_be_amended or nested_phase_status_branch_and_testlocks'
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 47%]
    ........................................................................ [ 95%]
    .......                                                                  [100%]
    151 passed in 217.09s (0:03:37)
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_phase_trials.py tests/test_phase_trial_rules.py tests/test_phase_branches.py -k 'prove or missing_native_trial_metadata'
    bringing up nodes...
    bringing up nodes...

    ......                                                                   [100%]
    6 passed in 55.59s
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugin_parity.py tests/test_plugins.py tests/test_sync.py tests/test_release_plugins.py tests/test_ci_local.py -k 'parity or paired or milestone_example'
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 23%]
    ........................................................................ [ 47%]
    ........................................................................ [ 71%]
    ........................................................................ [ 94%]
    ................                                                         [100%]
    304 passed in 268.10s (0:04:28)
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k 'gate_premise and r2_regression'
    10 failed in 52.55s
    exit 1

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k gate_premise
    bringing up nodes...
    bringing up nodes...

    ........................................                                 [100%]
    40 passed in 100.05s (0:01:40)
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k 'progress_native_journey or progress_cross_project_and_plan_gate or verified_native_floor or mvp_first_milestone or mvp_first_increment or mvp_first_amendment or mvp_first_compatibility or mvp_roadmap_listing or mvp_roadmap_coverage or mvp_roadmap_replay_gap or mvp_roadmap_compatibility or plan_triage or approved_phase_gap_wave_after_verification or unadmitted_plan_can_be_amended or nested_phase_status_branch_and_testlocks'
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 47%]
    ........................................................................ [ 95%]
    .......                                                                  [100%]
    151 passed in 220.34s (0:03:40)
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_phase_trials.py tests/test_phase_trial_rules.py tests/test_phase_branches.py -k 'prove or missing_native_trial_metadata'
    bringing up nodes...
    bringing up nodes...

    ......                                                                   [100%]
    6 passed in 55.33s
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugin_parity.py tests/test_plugins.py tests/test_sync.py tests/test_release_plugins.py tests/test_ci_local.py -k 'parity or paired or milestone_example'
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 23%]
    ........................................................................ [ 47%]
    ........................................................................ [ 71%]
    ........................................................................ [ 94%]
    ................                                                         [100%]
    304 passed in 279.16s (0:04:39)
    exit 0

    $ uv run --no-project --python 3.11 python devtools/build_plugins.py --check
    WARN `--no-project` was provided, but no project was found
    exit 0

    $ uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base "$(git merge-base origin/main HEAD)"
    WARN `--no-project` was provided, but no project was found
    exit 0

    $ uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
    WARN `--no-project` was provided, but no project was found
    exit 0

    $ uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base 837d813b --strict
    WARN `--no-project` was provided, but no project was found
    search rules: no new findings
    capability: devtools/plugin_parity.py:milestone_plan matches plugins.parity / devtools/plugin_parity.py:milestone_setup (checkout, milestone, native, plan). Record reuse/adapt/reject.
    capability: devtools/plugin_parity.py:Probes.roadmap_approval matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:check_plans (approval, claim, task, test). Record reuse/adapt/reject.
    capability: devtools/release_plugins.py:check_behavior matches handoff.notes / skills/dev-handoff/scripts/handoff.py:ignored_inventory (checkout, credential, file, ignored). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_state.py:declaration matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:plan_reuse_fields (declaration, ending, inside, line). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_state.py:premise_asset matches sync.copies / devtools/sync.py:walk_project (file, git, project, regular). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_state.py:Milestone.approval_at matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:wave_searched_receipts (approval, plan, receipt). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/phase_tool.py:prototype_proof matches phase.state / skills/phase/process-phase/scripts/milestone_tests.py:check_reports (call, exact, report, saved). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/phase_tool.py:gap_prototype matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:wave_searched_receipts (admitted, gap, plan). Record reuse/adapt/reject.
    changed against 837d813b (837d813): 114 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
    exit 0

    $ bash devtools/ci_local.sh parity
    plugin parity: 8 solo, 12 dual, 176 paths, 42 executable pairs, 0 skipped, sha256=fb8b33c8325b0304cbb6117294eb0cf20b6c1a4bd44c689dab085c75abe18059
    exit 0

    $ "$P/bin/dvt-python" "$P/skills/commit-checks/scripts/reach_gate.py" phase --target origin/main --state "$N/phase-4/reach-start.json" --output "$K/p4-end-obligations.json" --summary
    97f6c8df0a7a8923e6474e6bc0b66a419e748969e85f268c57f41aa188f287c4 skills/phase/process-phase/scripts/phase_tool.py supply a disposition and replay scenario
    exit 1

    $ "$P/bin/dvt-python" "$P/skills/commit-checks/scripts/reach_gate.py" phase --target origin/main --state "$N/phase-4/reach-start.json" --output "$K/p4-end-reach.json" --summary
    enforced cumulative: 50 obligations, 0 missing
    enforced local: 15 obligations, 0 missing
    exit 0

    $ bash devtools/ci_local.sh parity
    plugin parity: dvtm: ['ValueError: skills/process-roadmap-phase/scripts/milestone_state.py: reading the spec changed the project']
    plugin parity failed or returned incomplete evidence
    exit 1

    $ bash devtools/ci_local.sh parity
    plugin parity: 8 solo, 12 dual, 176 paths, 42 executable pairs, 0 skipped, sha256=ef892b2cc41a9a50ee45e1290e423c265f546a2ba75721a29f1059640714f5c0
    exit 0

    $ uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged
    component search exited 0
    exit 0

    $ "$P/bin/dvt-python" "$P/skills/process-phase/scripts/review_tool.py" run "$N/reviews/phase-4-r1" --reviewer agy --wait
    VERDICT: CHANGES_REQUESTED
    exit 0

    $ "$P/bin/dvt-python" "$P/skills/process-phase/scripts/review_tool.py" run "$N/reviews/phase-4-r2" --reviewer agy --wait
    VERDICT: CHANGES_REQUESTED
    exit 0

    $ "$P/bin/dvt-python" "$P/skills/process-phase/scripts/review_tool.py" status "$N/reviews/phase-4-r1" "$N/reviews/phase-4-r2"
    unreviewed: tests/test_tools.py (changed since .planning/milestones/mvp-first-planning/notes/reviews/phase-4-r2 read 50d42f5b3bb8)
    exit 1

    $ "$P/bin/dvt-python" "$P/skills/coders/scripts/coders_tool.py" check --base 837d813b --pending "$K/phase-4.message"
    check: 6 commit(s) checked after 837d813b, 0 refused
    exit 0

## Usage, size and reachability

The [five supervised turns](notes/phase-4/usage.md) cover 199 observations with no missing values or trace issues. All entry and completion checks exited 0. Each turn was archived after completion.

The readers added 250 lines against 340. Parity and version pins added 99 against 70. Tests added 401 against 340 and fixtures 40 against 70. Guidance added 146 against 140. The additional controls covered actual observations, partial sync, redirects and setup. Reuse small histories for phase 5. Count 1,448 generated lines separately. Exclude milestone records and component pages.

The build comparison against f1b498de and phase base 837d813b required 65 dispositions. Tree 8b085bd54028b7f269ddf2b29b6a57c9298040b3 contains the replay evidence. The [final report](notes/phase-4/reach-final.json) shows 50 cumulative and 15 local obligations, none missing. The installed cases supply workflow evidence beyond the configured build root.

## Boundary

The gate checks declared links, authority fields, input identity and retained bytes. It cannot certify a claim’s truth, infer omitted dependencies from prose or authorize a new command. Packet limits excluded parts of generated files and existing helpers. The public CLI already resolved an aliased project root. Test fixtures only simulate reviewer runs. The project rules file and phase branch checker are absent from the staged hook configuration. No publication, live qualification or full matrix. The latter is due on main.

## Open questions

003 Q2 resolved under C3. Changing the first plan is refused with surviving admission, acceptance or integration evidence alone. Replaying the intact proof and changing a never-started plan remain possible. Include both installations in the final combined journeys.

Q3. Does the paired installation comparison still detect unexpected changes while remaining stable after the fixture maintenance change? Check the independent close run. The changed-file diagnostic must stay active.

## Refuted premises

Matching two declarations was insufficient when both omitted the final newline. A materialized candidate did not contain its own history. The comment in the stock template was enough to load an optional adapter. Initialization consulted CONTEXT before the later proof check. A Git fixture could also change during a read without a product file edit.

## Refactoring review

Refactors EXECUTED. Share one declaration scanner in phase_tool.py between the partial roadmap reader and milestone adapter. Preserve duplicate and physical-line controls. Separate _plan_approval_problems from gate_problems with the same order and exceptions. Extract the approved milestone fixture for the independent installed controls. The read comparison still covers Git objects. An observed drift was consistent with background packing. Disable automatic maintenance in that disposable repository only. All 60 isolated repeats then exited 0. See [the observations](notes/phase-4/findings.md).
