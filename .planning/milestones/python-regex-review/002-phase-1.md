---
milestone: python-regex-review
station: phase-1
skill: process-milestone-phase
scope: phase-1
date: 2026-12-16
gates:
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_commit_checks.py::test_regex_review_staged_inventory -q"
    exit: 0
    output: |
      1 passed in 21.67s
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_commit_checks.py -k regex_review -q"
    exit: 0
    output: |
      210 passed in 600.07s (0:10:00)
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_commit_checks.py tests/test_commit_install.py tests/test_reach_gate.py tests/test_python_safety_workflow.py -q"
    exit: 0
    output: |
      494 passed in 563.37s (0:09:23)
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py tests/test_release_plugins.py -q"
    exit: 0
    output: |
      339 passed in 2295.51s (0:38:15)
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_sync.py tests/test_reach_upgrade.py -k parity_upgrade -q"
    exit: 0
    output: |
      25 passed in 481.14s (0:08:01)
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugins.py tests/test_ci_local.py -k 'paired or parity_wiring' -q"
    exit: 0
    output: |
      106 passed in 21.62s
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
    output: |
      No output.
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base \"$(git merge-base origin/main HEAD)\""
    exit: 0
    output: |
      No output.
  - command: "bash devtools/ci_local.sh parity"
    exit: 0
    output: |
      plugin parity: 8 solo, 12 dual, 197 paths, 57 executable pairs, 0 skipped, sha256=e627a11e4e6d7456fff397a7ff007570cdb8e8cd69e21e5451a8a2fc6b9c72a6
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: |
      No output.
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base 31a88c748421527cfab973edaedd1bf3bc7d737a --strict"
    exit: 0
    output: |
      changed against 31a88c748421527cfab973edaedd1bf3bc7d737a (31a88c7): 145 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base origin/main"
    exit: 0
    output: |
      changed against origin/main (31a88c7): 145 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged"
    exit: 0
    output: |
      Staged tree 757c0ec4616969bc59ea15555036967eac98ba9d. Component search exited 0.
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range origin/main..HEAD"
    exit: 0
    output: |
      Checked origin/main through d261c241. Component search exited 0.
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/python-regex-review/notes/phase-1-reach-start.json"
    exit: 0
    output: |
      Both comparisons enforced with no missing evidence. Native state also exited 0.
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_governed_completion.py -k 'delivered_pr_judges_with_target_reader or r1_governed_pr_with_python_safety' -q"
    exit: 0
    output: |
      3 passed in 11.21s
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_reach_upgrade.py::test_upgrade_prior_catalog -q"
    exit: 0
    output: |
      1 passed in 7.14s
slow_cadence:
  command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests -q"
  trigger: "milestone close on beast-3"
  reason: "Run the full local suite once at close with pinned GND"
evidence:
  - path: .planning/milestones/python-regex-review/001-plan.md
    sha256: 55d1307194b11267f1763b3a86e3f6a979a44c968db8add4f166777f74d00ba9
  - path: .planning/milestones/python-regex-review/evidence/phase-1/attestation.json
    sha256: 5ed8e29048d4cb343c6b381a424e35fe31035456fe33a23607bc9f2a417cf60a
  - path: .planning/milestones/python-regex-review/evidence/phase-1/verification.json
    sha256: 20bcfd21987eceec049ec957570190b3027f81aa02ee08b91546339bd8d39024
  - path: .planning/milestones/python-regex-review/notes/phase-1-REACH-START.json
    sha256: 7a573c7067b65bea757c4e96e702e00456b93816b39e1aab7e0d95c818ac1887
  - path: .planning/milestones/python-regex-review/notes/phase-1-approval.json
    sha256: f729c7dfc20fdd82fc5d0d254e2a3eac2ecace22825fbbd4a218c738b924c107
  - path: .planning/milestones/python-regex-review/notes/phase-1-progress.json
    sha256: 1314a0ea8accdb13a3aeaa394e8af4fda67440bc0026b151604825164aa97984
  - path: .planning/milestones/python-regex-review/notes/phase-1-ruling.md
    sha256: a58326d5757c9af2e4739529a38f3a54d4b75bb13c79fc54fa34b3f041ddb0bf
  - path: .planning/milestones/python-regex-review/notes/phase-1-spec.md
    sha256: a675b6ff4d3c36c7d7ba96fd4c1eede0b03d51ed911b05167905a72762969014
  - path: .planning/milestones/python-regex-review/notes/phase-1-uncertainty.md
    sha256: 6a6733acd3c848073b06c14863474538ef4e93992f7c107620cbea167bc380ea
  - path: .planning/milestones/python-regex-review/notes/python-regex-review-plan.md
    sha256: dd60fba2d8e5b424ed2225534138624d6eba8397091037b303bf04c6ec35b7c4
  - path: .planning/milestones/python-regex-review/notes/reviews/phase-1-r1/BRIEF.md
    sha256: 9ef671551ba141dcf2ee5b897450621c1468ff633c47a4f6dff1e972791f49ac
  - path: .planning/milestones/python-regex-review/notes/reviews/phase-1-r1/FINDINGS.md
    sha256: 252803b28999097f09741602e9b0acf561bbaecfbe071f6fee96d19cec5ecdd8
  - path: .planning/milestones/python-regex-review/notes/reviews/phase-1-r1/brief.json
    sha256: d220a5826c166f006adc9b4e7477c47cb244da6c9efcc9befbf30b79dacd4b65
  - path: .planning/milestones/python-regex-review/notes/reviews/phase-1-r1/diff.patch
    sha256: c7fabb04c42778f05e571d2f3e906b97c58910202993eb1940f7eaf800b13196
  - path: .planning/milestones/python-regex-review/notes/reviews/phase-1-r1/review.md
    sha256: 68345d243091e16f4acddc1202da1f5d5b6e768938a3f60b991919a34560b910
  - path: .planning/milestones/python-regex-review/notes/reviews/phase-1-r1/run.json
    sha256: 8dcd5967c39cb5e491dc009eb7e374b4009bfd18abb2f7f5930f1600528670a9
  - path: .planning/milestones/python-regex-review/notes/reviews/phase-1-r2/BRIEF.md
    sha256: 3576d2e73435d83862a16dd54cb132b71948a6b3a05c25a21d5495bcb795747d
  - path: .planning/milestones/python-regex-review/notes/reviews/phase-1-r2/FINDINGS.md
    sha256: 68556a51e5011da843f702001695a503aae87bf5e27339a7eef6c239988df8eb
  - path: .planning/milestones/python-regex-review/notes/reviews/phase-1-r2/brief.json
    sha256: 18d3604cc6428cf433e67614b92d8259ce8d4d584e3a7553932d042bbbce300e
  - path: .planning/milestones/python-regex-review/notes/reviews/phase-1-r2/diff.patch
    sha256: 6dd53b7304e078637d08e55cd0e7e1b5325ff7e63b04347fbcd68ac03e6b19dd
  - path: .planning/milestones/python-regex-review/notes/reviews/phase-1-r2/review.md
    sha256: 822861c1353b1f67ce15b883a08d0d166257275a1d7f63669bd5acb714bf8d69
  - path: .planning/milestones/python-regex-review/notes/reviews/phase-1-r2/run.json
    sha256: 5100eea83de489dd2993649a3d3c9f859886cb03b36e800a1c4ffd245e8febff
  - path: .planning/milestones/python-regex-review/notes/reviews/phase-1-r3/BRIEF.md
    sha256: 8c2514a3eefe92c1711bef3b0ba7d015710bef505857c949891dfcb628cc5ce9
  - path: .planning/milestones/python-regex-review/notes/reviews/phase-1-r3/FINDINGS.md
    sha256: ce09be20f9c2fb0ba6b88b3d995c4f38cd2529fbd007655588ae427a064105bd
  - path: .planning/milestones/python-regex-review/notes/reviews/phase-1-r3/brief.json
    sha256: 5bfd5a883d922a4cba2a37433a0d6d260fd29304bddbaaf8eec144c475036ec7
  - path: .planning/milestones/python-regex-review/notes/reviews/phase-1-r3/diff.patch
    sha256: f1874d6c0f34935e4ebbe2ec6f9924846832e98dbc9f3c61400483340a3bf55f
  - path: .planning/milestones/python-regex-review/notes/reviews/phase-1-r3/review.md
    sha256: 60c609d2a073bdde7f164802fce3fb5e204335c98cbf6a5f8110bb083b065cfb
  - path: .planning/milestones/python-regex-review/notes/reviews/phase-1-r3/run.json
    sha256: f83af0641b5cf22dd599774f54e75a4416a90c3903c6134473423c0ceeba46e1
  - path: .planning/milestones/python-regex-review/notes/reviews/phase-1-r4/BRIEF.md
    sha256: 0fac205816a74544701c2bfc60d7355d3317d821aca3130bc6e69cbfe4adea07
  - path: .planning/milestones/python-regex-review/notes/reviews/phase-1-r4/FINDINGS.md
    sha256: 2abfd40c852b8f5073d73b4449abb90f7f93656adc26faba703382e77d95d532
  - path: .planning/milestones/python-regex-review/notes/reviews/phase-1-r4/brief.json
    sha256: a7d44496aa79ff4001bae1ff478352a9c98b4ceacebf866406067499b257e0de
  - path: .planning/milestones/python-regex-review/notes/reviews/phase-1-r4/diff.patch
    sha256: f8d2407b3762c1444a5e9c9130efd0891aa019f7c3bb5a82c049c51b208f61c6
  - path: .planning/milestones/python-regex-review/notes/reviews/phase-1-r4/review.md
    sha256: 6b15a5cf782cf2347989114a11b9b05e1993ff29b16eae18386bc20a54551986
  - path: .planning/milestones/python-regex-review/notes/reviews/phase-1-r4/run.json
    sha256: d578f80a82db096a596c22bbb5c25b6802db822d5fb90b37e7d54a1a289c3f61
  - path: .planning/milestones/python-regex-review/notes/reviews/phase-1-r5/BRIEF.md
    sha256: 3ddb0c0d4b1efbf21e70194cbccf6ce4c521a3ff5781cf2c07b3b3bfe50e36a7
  - path: .planning/milestones/python-regex-review/notes/reviews/phase-1-r5/FINDINGS.md
    sha256: 3945a043c5f97a52e2776a6651ad1945369f7fe2f32da6fc9eae0f0c1d734849
  - path: .planning/milestones/python-regex-review/notes/reviews/phase-1-r5/brief.json
    sha256: ed3df7bcc7dc31d78ce3bb3714f43d5ffb1304e120b0b261e2e87300af33a80f
  - path: .planning/milestones/python-regex-review/notes/reviews/phase-1-r5/diff.patch
    sha256: cbf33217af08d71cdd87e4ee44208e8a01075c29c9018d5b44c6363c62d342f1
  - path: .planning/milestones/python-regex-review/notes/reviews/phase-1-r5/review.md
    sha256: cf71f2db3cb0586623d25a38a179aeb05ab63a2d3ca066d8666be9ae2bec2a35
  - path: .planning/milestones/python-regex-review/notes/reviews/phase-1-r5/run.json
    sha256: efd78049eb7169f55143efb0e4c842027913f0656171544029a385e4dbfed2a2
  - path: .planning/milestones/python-regex-review/notes/reviews/phase-1-r6/BRIEF.md
    sha256: 7e4923c987b60175e06830b75ac79cf364c810b7768d70c6cd4b87b2018607f6
  - path: .planning/milestones/python-regex-review/notes/reviews/phase-1-r6/FINDINGS.md
    sha256: 6f605c97f3ac692e001c6fcd91238f1f8e2a0fcd725f455c5695940f38f02736
  - path: .planning/milestones/python-regex-review/notes/reviews/phase-1-r6/brief.json
    sha256: f72338b03210bbeae798de4a3fad3699dcebec9fccf14c6df7ec35c29dfa26cf
  - path: .planning/milestones/python-regex-review/notes/reviews/phase-1-r6/diff.patch
    sha256: 5fce02c622d37d292c2517f088aa0f7dad4bedd98f89b44a7fad5f3d6d79bbfc
  - path: .planning/milestones/python-regex-review/notes/reviews/phase-1-r6/review.md
    sha256: 0e3faf08ef81ccd2d5f6e62a7f891548de9920c4dc14debc32a8be6a41159394
  - path: .planning/milestones/python-regex-review/notes/reviews/phase-1-r6/run.json
    sha256: f0a10fe02257e9f900516909f776d55f2cbf99485b9eddd2514ba6ddc7ec2da1
  - path: .planning/milestones/python-regex-review/notes/reviews/phase-1-r7/BRIEF.md
    sha256: 454cde5d0e8f3dae8ced8fb747b93e0d649c2061f4c0fe8cd704682613fd9a76
  - path: .planning/milestones/python-regex-review/notes/reviews/phase-1-r7/FINDINGS.md
    sha256: 5ce0be71a899d33398f8794b8ecb8c2dc39af93287ce5c1eee7a7be29aa604ae
  - path: .planning/milestones/python-regex-review/notes/reviews/phase-1-r7/brief.json
    sha256: 714b3634a07de0528185e012bc931de5a9f6f5404abe163f678d6806c23dd01e
  - path: .planning/milestones/python-regex-review/notes/reviews/phase-1-r7/diff.patch
    sha256: 6ebfce048e014627015eb3569ca65d5ae83e1b802a2a93447181359de9adaf0f
  - path: .planning/milestones/python-regex-review/notes/reviews/phase-1-r7/review.md
    sha256: 0b8153a246e5e6b19a900e84840f89a309beca010ec7b357d850693f24deae49
  - path: .planning/milestones/python-regex-review/notes/reviews/phase-1-r7/run.json
    sha256: ad6ffd25ee44ec024defea5579b74e8e32ea7f3044114e8f8e327092d399b6a8
---

# Claim

The owner approved the bounded lexical reader and accepted best-effort detection. Phase 1 applies the target policy to staged and cumulative calls. An inventory edit cannot authorize itself. Both generated providers carry the reader. Release and installation remain separate.

## Review and measurement

Gemini via agy requested changes in round 7 against d261c241. F1 was refuted by the generator cases. F2 and F3 reproduced when a helper supplied a global binding or a later loop iteration changed a closure cell. Carry these accepted limits into the phase 2 guide and close. They do not affect the direct alias, inventory or protected-decision examples. Keep the verdict as returned. The local review helper based on 5a37ba7a shortened repeated literal labels and checked byte-exact expansion before delivery. Both read-only messages were acknowledged. The installed plugin was unchanged.

The earlier interrupted driver remained a coverage gap. The fresh implementation turn completed with 93 observations. On beast-3, the previous reader failed 24 revised cases. The final reader retained every supported site in 109 fixtures on Python 3.11–3.14. Python 3.14 rejected eight additional annotation examples at compilation. Staged and range checks both exited 2 on the unsupported syntax. Twelve extra sites occur after jumps, and fourteen new rows are uncertain. Seventeen existing sites became uncertain and another also lost a definite flag value.

The first two shipping runs exited 1 with seven and twelve failures. The logs showed seven and ten probe timeouts respectively and two additional release assertions on the second run. All 339 cases exited 0 with three workers and zero retries. Planning and native reach checks used separate checkouts. The full suite is reserved for close.

## Refactoring review

Refactors EXECUTED. Replaced pending transfers and execution-path simulation with a lexical scope index and one call classification pass. Both use shared scope and write handling. Kept identity, counts and protected decisions independent of diagnostics.

## Gate output (verbatim)

Selected final lines from beast-3 follow. The verification receipt includes the silent commands.

MVP

```text
1 passed in 21.67s
```

CALLS

```text
210 passed in 600.07s (0:10:00)
```

CHECKS

```text
494 passed in 563.37s (0:09:23)
```

SHIP

```text
339 passed in 2295.51s (0:38:15)
```

PARITY

```text
plugin parity: 8 solo, 12 dual, 197 paths, 57 executable pairs, 0 skipped, sha256=e627a11e4e6d7456fff397a7ff007570cdb8e8cd69e21e5451a8a2fc6b9c72a6
```

## Boundary

Keep local commits only. The owner retains publication, merge, installation and release decisions.

## Open questions

None.

## Refuted premises

An apparently missing generator call was already reported. The reader checks comprehension scope and delayed execution independently.
