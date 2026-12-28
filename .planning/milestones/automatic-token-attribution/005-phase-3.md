---
milestone: automatic-token-attribution
station: phase-3
skill: "n/a -- repository development, not a run of a project workflow skill"
scope: phase-3
date: 2026-12-28
gates:
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_capture.py::test_automatic_reporting_restoration"
    exit: 0
    output: "52 passed in 62.01s (0:01:02)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_capture.py::test_automatic_attribution_reviews"
    exit: 0
    output: "4 passed in 10.30s"
slow_cadence:
  command: "bash devtools/ci_local.sh parity"
  trigger: "after installed behavior changes and at close on beast-3"
  reason: "Focused offline parity for the two installed packages"
evidence:
  - path: .planning/milestones/automatic-token-attribution/evidence/phase-3/attestation.json
    sha256: b522d38f7ccadd39c8dfe847cdae7c355991d508e252eb827ba0bf775ae345ac
  - path: .planning/milestones/automatic-token-attribution/evidence/phase-3/verification.json
    sha256: 07bc5552e8c0031bb372baadfad672d9dbeeae33f06b00b5fef9c2eb9cbe2b31
  - path: .planning/milestones/automatic-token-attribution/notes/automatic-token-attribution-plan.md
    sha256: 841d32942bf4fb89826e1a955cd577f7b180309fbbf78e86ddbe578239adcdba
  - path: .planning/milestones/automatic-token-attribution/notes/phase-3-REACH-START.json
    sha256: c100e9dcc25435a23162afdda3c7061bfc97a153e0fc3dcddb1c8db581864b5a
  - path: .planning/milestones/automatic-token-attribution/notes/phase-3-approval.json
    sha256: 5f96b331050611143d5bd751d6911666c51345ea501b7d547c90f5f18bb83dbb
  - path: .planning/milestones/automatic-token-attribution/notes/phase-3-progress.json
    sha256: c35710df36760eb2e2c7ee6ae2c68c228f90ff05e4120f27dd3c7cb5220fcd9e
  - path: .planning/milestones/automatic-token-attribution/notes/phase-3-ruling.md
    sha256: e00d6347e31b649261137cb82fa896cb8fc030dc0258e25018bd0ecfb5153e06
  - path: .planning/milestones/automatic-token-attribution/notes/phase-3-spec.md
    sha256: 1e4f4ade34da2b210724fd7a93bfd6844a6457885f47b50bffc3a0df5eb7af9e
  - path: .planning/milestones/automatic-token-attribution/notes/reviews/phase-3-r1/BRIEF.md
    sha256: 824a352f6cb82f41dd5878c2e005b21c4a13b367367a908d91346b8d38aecd9f
  - path: .planning/milestones/automatic-token-attribution/notes/reviews/phase-3-r1/FINDINGS.md
    sha256: 16951acaa0b9c0e176a6d60012f67902b241bb53b23675f9e7c29ebce77f8da5
  - path: .planning/milestones/automatic-token-attribution/notes/reviews/phase-3-r1/brief.json
    sha256: 02a15067c7e71a8474bfe4193521f178b964fda3dc64165b896cb8703a19f856
  - path: .planning/milestones/automatic-token-attribution/notes/reviews/phase-3-r1/diff.patch
    sha256: 024ce856e1dce2bd4bd1f6fdbda9f03aa7ff96b4f0196c8913470999e41cbb43
  - path: .planning/milestones/automatic-token-attribution/notes/reviews/phase-3-r1/review.md
    sha256: 46186027958f7ccdc141c2ef8457c250d80440e6c0a125812d5d73a7656a21e7
  - path: .planning/milestones/automatic-token-attribution/notes/reviews/phase-3-r1/run.json
    sha256: 1b40d2f371b7387c03b89ba366cdb6ae29be0b1e2bbd796764a41f95e0e32a50
  - path: .planning/milestones/automatic-token-attribution/notes/reviews/phase-3-r2/BRIEF.md
    sha256: 7e89f9343ff6ed41459c82e0eafac7d009f11021cad9052e2f9a6ac9c282b3a9
  - path: .planning/milestones/automatic-token-attribution/notes/reviews/phase-3-r2/FINDINGS.md
    sha256: 5434ac6b280b85f8b01db06e8607e5afe3c46ec384ac0dc0ff2c3fc793fa3570
  - path: .planning/milestones/automatic-token-attribution/notes/reviews/phase-3-r2/brief.json
    sha256: 590c0e3000021ea953df9f7f677d2c0082a08e7317c85239842ce94fa2c4af57
  - path: .planning/milestones/automatic-token-attribution/notes/reviews/phase-3-r2/diff.patch
    sha256: a4f953de20402c332a8af1baade43ffc9ab53b1f085751e01bb6581f328d221a
  - path: .planning/milestones/automatic-token-attribution/notes/reviews/phase-3-r2/review.md
    sha256: 8c9a4721f0cbedd8c3034847878c3287dcc313d0c3916b16aceaf0663e9143f6
  - path: .planning/milestones/automatic-token-attribution/notes/reviews/phase-3-r2/run.json
    sha256: d7b9a744f7d3f451dd751e8de5cce3bababd24e8f0147e831633aa5b7d393f72
---

# Claim

The paired scripts at 97cc056cda4311cf28fa6482bc8e0706dd0e8c1d can return to ordinary reporting after a verified manual session. Manual-only state, pending drivers, failed completion and superseding assignments do not authorize restoration. Optional review capture now needs an explicit review role. Unscoped optional review still returns its answer.

## Change

The model adds restore_reporting, review_binding and renew_activation. The restore command reuses driver checks within the private lock. Only the matching manual override is released. It leaves run history and the saved opt-in in place. Existing check calls remain observational. The manual workflow orders release after accepted native or governed proof and after any worker has consumed its evidence. Controller state stays separate.

The review path preserves authenticated launch capture. A legacy --usage-journal review uses a separate explicit review assignment. An implementation assignment alone no longer grants review credit. The synthetic tests exercise both clients and installed exports, including the phase 2 F2 legacy null state and marker. The phase.state single_review index match verifies submitted review evidence. It cannot replace journal setup and collection inside capture_review.

## Gate output (verbatim)

```text
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_capture.py::test_automatic_reporting_restoration
52 passed in 62.01s (0:01:02)
exit 0

uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_capture.py::test_automatic_attribution_reviews
4 passed in 10.30s
exit 0
```

On beast-3 the dedicated commands above ran on the committed revision. Additional focused evidence follows.

```text
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_capture.py::CaptureTest::test_phase_gate_recovery_and_coverage_on_role_switch --tb=short
1 failed in 0.68s
exit 1
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_capture.py tests/test_plugins.py tests/test_review_tool.py -k 'automatic or test_synthetic_review_launch_preserves_text_and_captures_usage or test_delegated_launch_review_routes or test_delegated_launch_review_setup_refusal or test_desktop_counts_restart or test_check_phase or test_activation or test_phase_gate or test_completed_gate' --tb=short
164 passed, 983 deselected in 196.72s (0:03:16)
exit 0
bash devtools/ci_local.sh parity
plugin parity: 8 solo, 12 dual, 208 paths, 61 executable pairs, 0 skipped, sha256=6ce77ee4066d17100b63b7f8ee74eb171c8c26fc67052f29f4b1711588a1912c
exit 0
```

The following final gates exited 0. The version helper produced both 0.3.14 packages. GND 0.8.0 validates the connected model. The public reversals and restored controls test the consumers. Local and cumulative reachability dispositions cover review setup, execution, parsing and settlement and the new command dispatch. Generation replay covers packaging only.

```sh
model=.devtools/automatic-usage/model.orm.yaml
out=$(mktemp -d ../gnd-attribution.XXXXXX)/generated
gnd validate "$model"
gnd codegen "$model" --out "$out"
gnd conformance "$model" "$out"
uv run --no-project --python 3.11 python devtools/build_plugins.py --check
uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base "$(git merge-base main HEAD)"
python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
python plugins/dvtm/skills/components/scripts/components_index.py workflow-check --workflow milestone --target automatic-token-attribution/phase-03 --verify-stdin --scope-from-index < ../queries.json
python skills/commit-checks/scripts/check.py --staged
python "$S/commit-checks/scripts/reach_gate.py" phase --target main --state .planning/milestones/automatic-token-attribution/notes/phase-3-REACH-START.json
python skills/commit-checks/scripts/check.py --range main..HEAD
```

## Refuted premises

Renewing every activation after a role switch made established manual-only history invisible. The prior two rows disappeared on returning from review to implementation. The old regression now runs alongside the new proof. Both packages retain manual-only recovery and use the saved opt-in plus a changed role to require a fresh activation. Reversing the role_change requirement in the installed table made an old proof usable again. Restoring the projection made both check and restore refuse the old proof.

The initial implementation inferred governance from the selected row. A missing admission thereby looked like legacy work. The repaired version inspects the committed policy and uses check_phase for the final decision. A later observed administrative prompt without admission no longer invalidates the governed proof after stop. A pending turn, failure, interruption or later admission still prevents release. The instructions require a terminal outside hooked prompts, no new prompt on the legacy route and separate review journals. An administrative prompt recorded before release still has the manual role.

```text
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_capture.py::test_automatic_reporting_restoration -k governed --tb=short
4 failed, 48 deselected in 3.57s
exit 1
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_capture.py::test_automatic_reporting_restoration tests/test_plugins.py::test_automatic_attribution_guidance -k 'governed or role-switch or later- or guidance' --tb=short
21 passed, 32 deselected in 30.41s
exit 0
```

## Independent review

The first Fable 5.2 high review at 7e6703fe returned CHANGES_REQUESTED. The driver matched all 34 hashes. In both installed packages an unadmitted turn could release a governed assignment. An administrative prompt made an admitted proof permanently stale. Both reproduced on beast-3. A real governed entry now refuses while the administrative prompt is open and accepts after it has stopped. The governed public attestation replays after restoration. See notes/reviews/phase-3-r1/FINDINGS.md and notes/phase-3-repair-authority.md.

The fourth finding concerns the evidence boundary. Deleting completion, activation and assignment from the restoration projection and intent from review_binding in disposable copies left 44 cases green in 46.87s. Earlier checks already establish some of those values. The separate reversals prove rule consumption only for the discriminating conditions.

The owner extended the one-time limits to 26 measured launches and ten execution reviews. Repair fd11009a used launch 24. The ninth execution review at 97cc056c returned APPROVE. All 41 review hashes matched. See notes/reviews/phase-3-r2/FINDINGS.md. The driver reproduced four nonblocking observations.

- An open driver left by an exited session blocked release in both plugins. An interrupted administrative prompt also blocked release. Each retained the implementation assignment for the next ordinary prompt. The no-open and interruption guards are intentional. No inferred cleanup is authorized.
- A disposable copy without the terminal paragraph in the dvtm coders skill still satisfied test_automatic_attribution_guidance in 0.23s. Parity pins the document hash separately.
- An unborn branch with a simulated exit 129 for git show-ref --exists caused both plugins to refuse and include the fixture path in stderr. This was a controlled simulation on Git 2.54.0. Accepted workflow records require an existing commit.

## Refactoring review

The manual path keeps completion reads observational. A single locked restore operation reuses the existing final driver check and the rule projection. It avoids parallel release paths for legacy and governed reviews. Review setup retains the existing plain-result fallback and leaves authenticated launches separate.

## Size

Measured by phase_tool.py status --planning from 33ee4de01c8c9e9965ed61c5ba137a8659026517 to 97cc056cda4311cf28fa6482bc8e0706dd0e8c1d in data.estimate_actual.

|Category|Estimated additions|Observed|
|---|---|---|
|source|180–800|712|
|tests|140–500|290|
|fixtures|2–60|8|
|generated|180–900|226|


## Boundary

The controller verified entry and measured completion for the edits. The installed replay uses synthetic hooks and reviewer clients. The paired reader cannot establish live delivery or authenticate an outside workflow decision. Acceptance and worker ordering are instructions for manual use. No activation or publication.

Pending after the record commit, run python "$S/coders/scripts/coders_tool.py" check --base 33ee4de01c8c9e9965ed61c5ba137a8659026517 and python plugins/dvtm/skills/components/scripts/components_index.py changed --strict --base 33ee4de01c8c9e9965ed61c5ba137a8659026517.

## Open questions

Phase 3 r1 F4 — At close distinguish the installed rule reversals from requirements already enforced by earlier guards.
Phase 3 r2 F1 and F2 — Owner to consider separate recovery for abandoned drivers and interrupted administrative prompts. Both can retain manual credit.
Phase 3 r2 F3 — At close check all delivered terminal instructions and assign permanent regression coverage.
Phase 3 r2 F4 — Record the simulated unsupported Git option and its diagnostic boundary before a first commit.
