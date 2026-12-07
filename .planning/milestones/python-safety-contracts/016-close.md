---
milestone: python-safety-contracts
station: close
scope: close
skill: process-milestone
date: 2026-12-07
gates:
  - command: "uv run --offline --no-project --python 3.13 --with pytest --with 'get-nick-done[synth] @ git+https://github.com/vasiloglou/gnd-public@391db8dea8f0fd488d1e07fce7fae34d3579bb52' python -m pytest tests/test_python_contracts.py tests/test_python_safety_workflow.py tests/test_python_safety_workflow_review.py tests/test_python_safety_workloads.py tests/test_reach_upgrade.py tests/test_usage_accounting.py tests/test_plugins.py tests/test_disk_cleanup.py::test_t83_every_page_has_the_same_navigation tests/test_sync.py::test_safety_contract_bad_receipt_cli -q --tb=short"
    exit: 0
  - command: "uv run --offline --no-project --python 3.13 --with 'get-nick-done[synth] @ git+https://github.com/vasiloglou/gnd-public@391db8dea8f0fd488d1e07fce7fae34d3579bb52' python -B skills/commit-checks/scripts/check.py --range origin/main..HEAD"
    exit: 0
  - command: "uv run --offline --no-project --python 3.13 --with 'get-nick-done[synth] @ git+https://github.com/vasiloglou/gnd-public@391db8dea8f0fd488d1e07fce7fae34d3579bb52' python -B skills/commit-checks/scripts/reach_gate.py pr --target origin/main --summary --output .planning/milestones/python-safety-contracts/notes/close-final-reach-report.json"
    exit: 0
  - command: "uv run --offline --no-project --python 3.13 --with 'get-nick-done[synth] @ git+https://github.com/vasiloglou/gnd-public@391db8dea8f0fd488d1e07fce7fae34d3579bb52' python -B plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
  - command: "/Users/nikolaosvasiloglou/.local/bin/python3.13 devtools/build_plugins.py --check"
    exit: 0
  - command: "/Users/nikolaosvasiloglou/.local/bin/python3.13 .planning/milestones/python-safety-contracts/notes/verification/python-safety-close-artifacts.py"
    exit: 0
  - command: "/Users/nikolaosvasiloglou/.local/bin/python3.13 .planning/milestones/python-safety-contracts/notes/verification/python-safety-pages-links.py docs/adopt.html docs/components.html docs/handoff.html docs/index.html docs/milestone.html docs/python-safety-contracts.html"
    exit: 0
  - command: "uv run --offline --no-project --python 3.13 --with pytest python .planning/milestones/python-safety-contracts/notes/verification/python-safety-guide-adopter.py"
    exit: 0
  - command: "node .planning/milestones/python-safety-contracts/notes/verification/python-safety-preview.mjs docs/python-safety-contracts.html"
    exit: 0
  - command: "uv run --offline --no-project --python 3.13 --with 'get-nick-done[synth] @ git+https://github.com/vasiloglou/gnd-public@391db8dea8f0fd488d1e07fce7fae34d3579bb52' python -B .planning/milestones/python-safety-contracts/notes/verification/python-safety-upgrade-refusal.py"
    exit: 0
  - command: "ruling: delegated (auto=true) close with plan sha256 5ee74dcf3b63e064792b92d0254dc52b81d7ae1a12681ed701873fae75478192 and sweep sha256 a9ca282ba8297531f939a706f4174722e193504d892abf77eb1cba47b4f9afd7"
    exit: "n/a -- ruling"
evidence:
  - path: .planning/milestones/python-safety-contracts/004-plan.md
    sha256: 0f6f204b2f81245df6f0f754092c5b928c1f5d9bacea0be82b0be1f7d04b82ad
  - path: .planning/milestones/python-safety-contracts/005-phase-1.md
    sha256: 4b2d727faa023c7586f0228b21c8a3fe6e5e3d9d19031eaed5b757e050186dfd
  - path: .planning/milestones/python-safety-contracts/007-phase-2.md
    sha256: 8f2342e0b01cb5d0c5cb0e6477ab6fa5acae5ce9ef6f5aac9c2f4937e1e43ec6
  - path: .planning/milestones/python-safety-contracts/009-phase-3.md
    sha256: 1fad86390402ab1d77e2bf0a28fee78c656481bc7f468722369808cae684512f
  - path: .planning/milestones/python-safety-contracts/011-phase-4.md
    sha256: c5d507f89e9e1af108ae5bb39407315543c33870818021ec7da25dff325f890e
  - path: .planning/milestones/python-safety-contracts/013-phase-5.md
    sha256: 021d1405e0dbb42e3db4d4080d33a18b210551b0429501fbf03cef93fbd1206a
  - path: .planning/milestones/python-safety-contracts/015-phase-6.md
    sha256: d4d12c31aeb6260907477ea0655af6627f675e59ca2051adb700fa611cff85f4
  - path: .planning/milestones/python-safety-contracts/notes/python-safety-contracts-plan.md
    sha256: 5ee74dcf3b63e064792b92d0254dc52b81d7ae1a12681ed701873fae75478192
  - path: .planning/milestones/python-safety-contracts/notes/close-integration.md
    sha256: 33fa43a2acbbfb638cd338dad977fcda47f86569872e44499f45478c1265047a
  - path: .planning/milestones/python-safety-contracts/notes/close-sweep.md
    sha256: a9ca282ba8297531f939a706f4174722e193504d892abf77eb1cba47b4f9afd7
  - path: .planning/milestones/python-safety-contracts/notes/close-final-reach-report.json
    sha256: 3fe8ec731ec7bed295359f9d42da826c225d219c22a95ea4d3127fbff6b378ba
  - path: .planning/milestones/python-safety-contracts/notes/phase-1-spec-reviewed-draft.md
    sha256: b0128f4943a9783b41fdcde39cb4b3d3132b0b5c39a6cbd07d4c9868e95d9fd3
  - path: .planning/milestones/python-safety-contracts/notes/verification/README.md
    sha256: 72b0d22b608424472036c7d784ae5d72521fdc049ffe7cbd015cc4806ac7d190
  - path: .planning/milestones/python-safety-contracts/notes/verification/python-safety-close-artifacts.py
    sha256: 063f7d57a3419cb5f79313ed49934618a4b191f3441ebb341c8b5716a771acd6
  - path: .planning/milestones/python-safety-contracts/notes/verification/python-safety-guide-adopter.py
    sha256: fc75a51ae1170c98381820b0d7f8c7616b3281f90df4e9895608214be7bc5e91
  - path: .planning/milestones/python-safety-contracts/notes/verification/python-safety-pages-links.py
    sha256: 6810d46372358d27001a2c7be71835058c9f372d99ab489c15817bf404f2acf3
  - path: .planning/milestones/python-safety-contracts/notes/verification/python-safety-preview.mjs
    sha256: 054e2788baf2da441a4a3e32dfd47d8601c989c54f93bdc3715bb8eaba2db410
  - path: .planning/milestones/python-safety-contracts/notes/verification/python-safety-refresh-reach.py
    sha256: 90f3f2a8ec4b01c6ca9e53320f505d9a10134991013aafff8bec6e92e7c47525
  - path: .planning/milestones/python-safety-contracts/notes/reviews/close-r1/review.md
    sha256: 861d185cce0f15443d9a586fe88aca5590e22107b5100df9cfe6c10ac6722c70
  - path: .planning/milestones/python-safety-contracts/notes/reviews/close-r1/FINDINGS.md
    sha256: ca51498d0909b8442c6c9476c642f8e70c33524fd770f68bbb815d8562300984
  - path: .planning/milestones/python-safety-contracts/notes/reviews/close-r2/review.md
    sha256: 01068bf0a39f806225dfaad48fe251249dd4720f9db9d7afaf8d82fc1a025880
  - path: .planning/milestones/python-safety-contracts/notes/reviews/close-r2/FINDINGS.md
    sha256: 7baca44354b607b32311571e6a248865a2bed64d25ec9a51682250b8a1fcc513
  - path: .planning/milestones/python-safety-contracts/notes/reviews/close-r2/run.json
    sha256: d863beaf679a2c5751a50e282e8699246d503824a2ce71a08e99419af2c8af32
  - path: skills/commit-checks/references/upgrade-prior.json
    sha256: 0019e00d64ac94e3d5ca191f4ce4071d2029fddf7e0136d9b044295098aa9d70
  - path: docs/python-safety-contracts.html
    sha256: 086747ad376f5b41c7b9919cbbed29b8eee4a25e08e3b948c9604ff8acf38aa2
  - path: .planning/milestones/python-safety-contracts/notes/verification/python-safety-upgrade-refusal.py
    sha256: 06df85e768b544c437ca357647289d7a9c94e4b1eb5b43699af15f74cbae90fb

---

# Close · Python safety contracts

## Delegated ruling

Delegated approval (auto=true) under the owner’s invocation of this named milestone. The evidence above binds the effective plan, all six phase records, the two independent close rounds, the question sweep and the prepared GitHub Pages source. The owner selected Claude Code for Codex work and Codex for the Fable 5.2 documentation diff. Accept the local close and the residuals named in the sweep.

## Exit criteria and final gates

C1 and C2 establish the two public fixes and two bounded, advisory static queries. C3 and C4 establish opt-in protected test replay, original phase-start recovery, live comparison and phase/PR agreement. C5 establishes the local pilot’s paired costs and controlled outcomes. C6 establishes the guide, navigation and a runnable safe recovery and correction in the same fresh checkout. Phase 6’s independent Codex review used the declared three-round limit. The last two corrections were mechanically verified after the review convergence stop.

The final affected selection reported **111 passed in 105.84s**. The branch-range gate exited 0 against `42c3df4` through the final product head `5a1ef36`. It found two cumulative obligations and zero missing. Both the strict component check and plugin packaging check exited 0. Local inspection checked 145 links and assets, desktop at 1440 pixels and mobile at 390 pixels. The exactly reproduced guide correction selected and satisfied the case with exit 0.

The first post-integration regression run found that six older tagged plugin variants could not upgrade with their untouched installed checker. The repair added six exact installed payload hashes to the existing reference and rebuilt the plugins to 0.1.63. Final regression verification includes all six upgrade variants, the negative controls, the new safety behaviour and the prior token-accounting upgrade.

## Independent close review and remaining observations

The first Claude Code round found stale snapshot references, ephemeral guide verification and undocumented path sanitation. The repairs bind a final ancestor reachable from this branch, preserve the exact executable checks and disclose historical digest changes. Claude Code approved the corrected close in round 2 once the affected tests and branch range exited 0. Its last two findings are recorded as fixed. The old reach report is labeled as round 1’s input and a live one-byte modification of a tagged-release checker refused with exit 2, preserving the file and Git head.

Keep both static checks advisory. Projects choose required replay after their own trial. The pilot ran with disposable fixtures and leaves field precision and triage cost unavailable. The question sweep retains the known journal failure, declared static limits and the adopter’s test-process isolation and workload responsibilities.

The clean local topic branch is reconciled with the fetched main revision. The project runs its full CI matrix when a numbered close record reaches main. The release maintainer owns the hosted GitHub Pages observation after an owner-authorized merge. The Pages source and plugin artifacts are prepared locally.
