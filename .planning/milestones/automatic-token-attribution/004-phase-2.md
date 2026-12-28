---
milestone: automatic-token-attribution
station: phase-2
skill: "n/a -- repository development, not a run of a project workflow skill"
scope: phase-2
date: 2026-12-28
gates:
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_capture.py::test_automatic_hook_compatibility"
    exit: 0
    output: "28 passed in 29.93s"
slow_cadence:
  command: "bash devtools/ci_local.sh parity"
  trigger: "after installed behavior changes and at close on beast-3"
  reason: "Focused offline parity for the two installed packages"
evidence:
  - path: .planning/milestones/automatic-token-attribution/evidence/phase-2/attestation.json
    sha256: 554ac046ab8e924fd4afe6d10e259055a710b413c27737f39d9af274020b64a1
  - path: .planning/milestones/automatic-token-attribution/evidence/phase-2/verification.json
    sha256: 0fa4c60dc85667ee4ae8cb74989b2c3cee1ba7f982223b5cb6a2138ba9995ac8
  - path: .planning/milestones/automatic-token-attribution/notes/automatic-token-attribution-plan.md
    sha256: 841d32942bf4fb89826e1a955cd577f7b180309fbbf78e86ddbe578239adcdba
  - path: .planning/milestones/automatic-token-attribution/notes/phase-2-REACH-START.json
    sha256: 0b79b0a71404eb94da1e70a365ab0f8f6be1a6131bebde808daca8efc5090af9
  - path: .planning/milestones/automatic-token-attribution/notes/phase-2-approval.json
    sha256: 393f8b1bd6a4bd928406b5077d1f4934470e347a5a1d461243e6c912a62fecf8
  - path: .planning/milestones/automatic-token-attribution/notes/phase-2-progress.json
    sha256: 0c889bf686fe2166f08d4ee9c5718404dcd93bd4f5a95949e428a392d39c9c5c
  - path: .planning/milestones/automatic-token-attribution/notes/phase-2-ruling.md
    sha256: 4bb38971a2d2d6334e6543fc899bbb69c491f491e5200955e49940cf9b8753d6
  - path: .planning/milestones/automatic-token-attribution/notes/phase-2-spec.md
    sha256: 1b6d56218ca7551030d01973bd741b4e03eafad38adf8402e2b10b43748c26ba
  - path: .planning/milestones/automatic-token-attribution/notes/reviews/phase-2-r1/BRIEF.md
    sha256: 63cf7ecc71506139787c52ba1db898558c52157d1a7c0ccb41994a16b504028c
  - path: .planning/milestones/automatic-token-attribution/notes/reviews/phase-2-r1/FINDINGS.md
    sha256: 2a726e6fdf8356382530d82bca4fcb7ae4b77454e2a23ead926a5296dcd0a5f5
  - path: .planning/milestones/automatic-token-attribution/notes/reviews/phase-2-r1/brief.json
    sha256: 6f98a311a2b6f8b0d5fd0c484a7ffa15d2e1f8b9e1d11fc36e000a1873cf79e5
  - path: .planning/milestones/automatic-token-attribution/notes/reviews/phase-2-r1/diff.patch
    sha256: d40b1749c0e0ea611fa06f7af6864b344ba7d9144afc759e62add903595a3da8
  - path: .planning/milestones/automatic-token-attribution/notes/reviews/phase-2-r1/review.md
    sha256: 5e78e48c381f2c9fe2f1f5303cdc59c4908f3caa9fa8ccd8a80535667e8fa520
  - path: .planning/milestones/automatic-token-attribution/notes/reviews/phase-2-r1/run.json
    sha256: d475fc7dac3f65124ddf7fa027b198f0fc2b407f30b61e4ba99ec6f5b2a3afd7
---

# Claim

The candidate stored automatic opt-in separately. In 24 supported cases, the two packages preserved the identities and totals of earlier measured observations and recorded fresh turns after recovery. On each harness the 0.3.10 hook omitted automatic turns under the new marker. That omission remains a coverage gap.

## Record correction

This corrects .planning/milestones/automatic-token-attribution/003-phase-2.md at 73dabf812e9facd0b4686fcc74106741509c4d39, SHA-256 748d27e71d86fe85226cfd8e09b35f58d8eabcbb35311b305e20c63d11144e09. The first complete command exited 1 because the gate output heading lacked the required parenthetical. That commit remains intact on the local evidence branch. The native validator requires a single phase record on the same attested parent. The new record uses the next number and preserves the original verification and attestation.

## Change

At 67813397cb38685e057bd093ff6a557fa2bdbcff both packages use the paired capture and accounting scripts. GND automatic_binding selects the supported automatic state. The hook recognizes the legacy null form without moving it. Explicit arming with the supporting pair writes the separate marker. Manual assignments take precedence. Both probe paths reuse capture_binding. A review with only automatic opt-in returns its answer and reports setup_unavailable. Required capture refuses.

The phase spec expanded from 96 to 213 words by the planning measure. It makes the per-client transition matrix, migration boundary and refusal controls explicit without adding obligations. The phase 1 cost question informed the choice to reuse the paired reader, version 1 state and review helper unchanged. No live journal or launcher was opened by these checks.

## Gate output (verbatim)

```text
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_capture.py::test_automatic_hook_compatibility
28 passed in 29.93s
exit 0
```

All product checks ran on beast-3. The version helper bumped 0.3.12 to 0.3.13 and rebuilt both exports. The historical tests read Git objects at 245bee81 and 3702285b. Each prior manual observation, expected new observation and resumed observation was checked by identity, role and counters after reopening the snapshot by digest. The optional review and refusal used synthetic clients.

```text
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_capture.py -k 'automatic or probe or arm or unarmed or check_phase or activation or capture_review' --tb=short
2 failed, 110 passed, 264 deselected in 90.57s (0:01:30)
exit 1
140 passed, 264 deselected in 128.79s (0:02:08)
exit 0

uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_capture.py::test_automatic_hook_compatibility tests/test_plugins.py::test_automatic_attribution_guidance --tb=short
4 failed, 25 passed in 30.63s
exit 1
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_capture.py::test_automatic_hook_compatibility -k unmigrated --tb=short
4 passed, 24 deselected in 2.90s
exit 0

bash devtools/ci_local.sh parity
plugin parity: 8 solo, 12 dual, 208 paths, 61 executable pairs, 0 skipped, sha256=1923dea2424c17c89ae9c7c377d3a0ed4bc77808d6286639027ec1a13b8f7ba0
exit 0
```

The final commands below exited 0. GND generation establishes agreement of the derived surface. Reversing opt_in in each installed copy prevented both automatic arming and submit. Restoring the projected requirements restored phase credit without driver authority. The reach replay checked package generation. Four local and six cumulative decisions covered invalid arming, unarmed submit and probe handling and the unbound review path. Both issue_probe and observe_probe reuse the same lookup, preserving the separate challenge and event responsibilities flagged by the index.

```sh
model=.devtools/automatic-usage/model.orm.yaml
out=$(mktemp -d ../gnd-attribution.XXXXXX)/generated
gnd validate "$model"
gnd codegen "$model" --out "$out"
gnd conformance "$model" "$out"
uv run --no-project --python 3.11 python devtools/build_plugins.py --check
uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base "$(git merge-base main HEAD)"
python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
python plugins/dvtm/skills/components/scripts/components_index.py workflow-check --workflow milestone --target automatic-token-attribution/phase-02 --verify-stdin --scope-from-index < ../queries.json
python skills/commit-checks/scripts/check.py --staged
python "$S/commit-checks/scripts/reach_gate.py" phase --target main --state .planning/milestones/automatic-token-attribution/notes/phase-2-REACH-START.json
python skills/commit-checks/scripts/check.py --range main..HEAD
```

## Refuted premises

An old hook could write a milestone row with no milestone under the raw null binding. In all four controls import exited 0 and the digest matched before replay exited 1. The public reader reports invalid private snapshot or digest even on a correct digest, so the control now inspects the bad row. Never roll back this form without first re-arming with a supporting pair.

The first model checks expected five decisions. The new control covers the sixth. Parity initially exited 1 because manual activation IDs can be opaque. Preserve opaque IDs for manual use and validate automatic timestamps separately. Staged GND exited 1 on a standalone Boolean wrapper. The arm and hook callers now consume the operation set directly. The final staged run did not select a separate GND decision check. Installed mutations and table equality verify consumption. The search lead milestone.grants capture_binding checks signed launch permissions rather than journal state, so it cannot serve in the standalone hook.

## Independent review

Fable 5.2 high returned CHANGES_REQUESTED at 67813397. The driver verified 23 file hashes and reproduced each observation on beast-3. No blocking impact in the supported matrix. See notes/reviews/phase-2-r1/FINDINGS.md for the three dispositions.

F1. Manual keys without project or with an extra field produced one run at 8270ae67 and zero at 67813397. All 16 revisions per source and installed script through 245bee81 wrote project. The earliest actual shape without activation produced one run in both. Preserve the distinction between historical rows and supported arm output.

F2. In a disposable clone restoring the old truthiness guard, the compatibility gate exited 0 with 28 cases in 32.81s. With real legacy null arming and a synthetic reviewer on both packages the candidate left bytes unchanged and reported setup_unavailable. The mutant changed both journals and reported observed. Retain that additional regression with phase 3 review coverage.

F3. Deleting either opt_in or journal_state alone still accepted the valid marker. Reversal established consumption, not independence. Keep that limitation visible. No change to the reviewed commit.

## Refactoring review

The shared lookup resolves legacy and current assignments once per read. Submit checks again under the lock. Probe, hook and review share binding validation, with manual driver checks unchanged. A new migration command would duplicate the explicit arm operation.

## Size

Measured by phase_tool.py status --planning from 8270ae6783deb7db72b48670960f0c4a2db15900 to 67813397cb38685e057bd093ff6a557fa2bdbcff in data.estimate_actual.

|Category|Estimated additions|Observed|
|---|---|---|
|source|100–550|398|
|tests|130–480|180|
|fixtures|1–30|2|
|generated|100–720|158|


## Boundary

The controller verified live entry and measured completion for implementation. The replay evidence covers synthetic events only. No deployment, migration of live data, recovery of damaged rows or restoration of manual work. Phase 3 owns manual finalization and explicit review binding.

After the record commit the pending checks are python "$S/coders/scripts/coders_tool.py" check --base 8270ae6783deb7db72b48670960f0c4a2db15900 and python plugins/dvtm/skills/components/scripts/components_index.py changed --strict --base 8270ae6783deb7db72b48670960f0c4a2db15900.

## Open questions

Phase 2 F1 — Owner at close to decide treatment of manually edited bindings with missing project or unknown keys. No supported writer produced these.
Phase 2 F2 — Phase 3 reviews must retain the installed null-binding review guard regression for both harnesses.
Phase 2 F3 — At close account for the correlated automatic_binding inputs. Phase 3 must independently exercise prior opt-in and current manual state.
