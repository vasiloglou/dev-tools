---
milestone: parallel-milestones
station: phase-2
skill: "n/a -- repository development"
scope: phase-2
date: 2026-12-17
gates:
  - command: "uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest tests/test_process_roadmap.py tests/test_dispatch_delivery.py -k dispatch -n 5 --tb=short -q"
    exit: 1
    output: "107 failed in 64.50s (0:01:04)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_process_roadmap.py -q"
    exit: 0
    output: "208 passed in 2491.63s (0:41:31)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_process_roadmap.py -k dispatch_r1 --tb=short -q"
    exit: 1
    output: "6 failed, 15 passed, 208 deselected in 192.60s (0:03:12)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_process_roadmap.py -k dispatch_r1 --tb=short -q"
    exit: 0
    output: "21 passed, 208 deselected in 105.10s (0:01:45)"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base \"$(git merge-base origin/main HEAD)\""
    exit: 0
  - command: "bash devtools/ci_local.sh parity"
    exit: 0
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/process-phase/scripts/phase_tool.py status --planning --milestone parallel-milestones --phase phase-2 --format json --base \"$(git rev-parse cbd59f5e)\" --candidate \"$(git rev-parse 17c0cc97)\""
    exit: 0
slow_cadence:
  command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests -q"
  trigger: "CI when the numbered milestone close record reaches main"
  reason: "Focused tests and parity cover each increment."
evidence:
  - path: .planning/milestones/parallel-milestones/evidence/phase-2/entry.md
    sha256: dcf93a3d9290a18df4d493a3a4e7dd06a480040e0d2dbb9afd820f8568bc1467
  - path: .planning/milestones/parallel-milestones/evidence/phase-2/estimate-actual.json
    sha256: 47e62eedb7881e8eb7190fcd28671f23976efa75d046bc8345c5cf7a88e0c25e
  - path: .planning/milestones/parallel-milestones/evidence/phase-2/final-cost.json
    sha256: dd0a723f5b5ef7155573115467f404944ff80aed5c52c620c86730b48d81ff83
  - path: .planning/milestones/parallel-milestones/evidence/phase-2/r1-reach.json
    sha256: abab397ab627b065168f4beb0642c39bd39f74fc11fbcb27c0b49ae13c5d8ef6
  - path: .planning/milestones/parallel-milestones/evidence/phase-2/r1-verification.md
    sha256: 1d06530f84820cacf330356112b63719fcc34deca818a03fe721409166564252
  - path: .planning/milestones/parallel-milestones/evidence/phase-2/reach-start.json
    sha256: a7ea31ffdb0d171f4990314adc991f92c74836b9269a9a9318e33f85561112aa
  - path: .planning/milestones/parallel-milestones/evidence/phase-2/reach.json
    sha256: d5579034d1877733d8518da0c7c15afb5800ca7bcd9bdad108b5aad7b8433b30
  - path: .planning/milestones/parallel-milestones/evidence/phase-2/readiness.json
    sha256: d9578b733e93050a8e319e66780492602649cb36a9bf438a85f792462b8e14a6
  - path: .planning/milestones/parallel-milestones/evidence/phase-2/verification.md
    sha256: 93af4c17ce48e738e47e23a7e274a86633a107a1a1031d7ad097b010fe507340
  - path: .planning/milestones/parallel-milestones/notes/auto-intake.md
    sha256: 0b1bbbe7324d7ffb679bb96d9678f5b7ff01c112cc501ae13b65335e79e7b5af
  - path: .planning/milestones/parallel-milestones/notes/parallel-milestones-plan.md
    sha256: 90c7db935b365558ba15f147d73f696660a46c49bd14641bbb7234432bbd5973
  - path: .planning/milestones/parallel-milestones/notes/phase-2-answers/README.md
    sha256: e4d3310c4d36d602a481399e92e0f1d7936702f56d71722affd3dcd5580e24dd
  - path: .planning/milestones/parallel-milestones/notes/phase-2-corpus/README.md
    sha256: 688e10f5fbbf78b28d7ae30299f03417d0a54b63b8b298d5c837318adea1b273
  - path: .planning/milestones/parallel-milestones/notes/phase-2-gate.md
    sha256: e035c371a28d7b79d00e262eb010f0ec9b4379740022769e320f0f78f0196ff4
  - path: .planning/milestones/parallel-milestones/notes/phase-2-spec.md
    sha256: 2f5f299505aee9b7d7dd414f5f91d20ede8c29742b65793994d6191e8c80ba92
  - path: .planning/milestones/parallel-milestones/notes/reviews/phase-2-r1/BRIEF.md
    sha256: 56c38a624c1642aea332b6018115003b0b8bb91c2564009a3eecc4a918d63eb2
  - path: .planning/milestones/parallel-milestones/notes/reviews/phase-2-r1/FINDINGS.md
    sha256: 4895c0d402ce52aef897f23e1e12236b5638a88d6abdd51ae96b41275c3a475a
  - path: .planning/milestones/parallel-milestones/notes/reviews/phase-2-r1/brief.json
    sha256: cd4d56b6f366a4a5f4b49a6ca30042b3ca0465b9b5f7673c584f847d83cf8d52
  - path: .planning/milestones/parallel-milestones/notes/reviews/phase-2-r1/diff.patch
    sha256: 2109d251ddcbb30482b930adb265a64dd2e7d0e676eea59bc7e3ac1fd4eda4eb
  - path: .planning/milestones/parallel-milestones/notes/reviews/phase-2-r1/review.md
    sha256: 7b7401037ff8722a59633059c2736418d3be8176f800fb54a67601328ef92d36
  - path: .planning/milestones/parallel-milestones/notes/reviews/phase-2-r1/run.json
    sha256: bbfa1f938570b359b9b28e399945d9cfb5627318ca19f1483265b5ff2df28d73
---

# Claim

G2 and the phase 2 part of G5 exercised O3–O5 and O8 in isolated installations under host controls. The owner approved the spec and fixtures at cbd59f5e. The current delegation covers recording this result.

## What shipped

The coordinator reserves capacity and writes before dispatch. A worker renews those reservations between units, checks authority and commits input history. The controlled example admitted 31 after 28 and waited for both decisions before phase 3. Real Git worktrees exercised simulated host authority. The verification notes above preserve selections, retries and measurement.

Gemini examined 9d718198 through eb16d4b4. F1 assumed multiple effects per stage and was rejected after inspection. F2–F4 reproduced and were repaired at e7d19add. One reviewer is one reviewer. No independent opinion covers the repair.

## Gate output (verbatim)

~~~text
21 passed, 208 deselected in 105.10s (0:01:45)
plugin parity: 8 solo, 12 dual, 204 paths, 59 executable pairs, 0 skipped, sha256=6dc68c5032c616102eac64f7e5c7bea87ca7a4bbe7f55f2ec87d7491b9ed235b
~~~

The roadmap run after repair needed two retries for all 229 cases to succeed across runs. See r1-verification.md for the failures and controls.

## Refactoring review

Reviewed the split between Context, Worker and verified_refs. Admission and acceptance share proof validation. Their checkout and commit conditions differ, so combining the two would obscure the final write audit. Keep the split and extend the shared validation in phase 3. No refactoring edit.

## Boundary -- what this result did NOT establish

No live supervisor trial, automatic takeover, changed-input acceptance, publication or full CI. From cbd59f5e to 17c0cc97 the original and applicable approval 2f5f299505aee9b7d7dd414f5f91d20ede8c29742b65793994d6191e8c80ba92 yielded source 4125/6500 (0.635), tests 1444/2100 (0.688), fixtures 15/420 (0.036) and generated 3948/5400 (0.731). See final-cost.json for ranges and paths. Most fixtures live in Python.

## Refuted premises

An advancing producer tip alone invalidates neither a bound output nor its lineage. Inline code at the start of a line need not open a fence. Action words inside paths cannot identify a wait reason. The three regression groups in r1-verification.md distinguish these cases.

## Open questions

- Phase 3 · How will consumers distinguish a verified replacement from an edit to an output path?
- Close · Which event released milestone 31 and what held phase 3?
- Close · Which revisions, workers and effects were reconciled after interruption?
- Close · Which provider and client combinations have live evidence and which have offline evidence only?
