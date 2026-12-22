---
milestone: codex-usage-compatibility
station: plan
skill: dvtm:start-milestone
scope: plan
date: 2026-12-21
gate:
  command: "ruling: owner approved .planning/milestones/codex-usage-compatibility/notes/codex-usage-compatibility-plan.md sha256 4636ecc0581e15ce9346e29a3140b4dea94631845a5de93b4295a21a0c6766e7"
  exit: "n/a -- ruling"
evidence:
  - path: .planning/milestones/codex-usage-compatibility/notes/codex-usage-compatibility-plan.md
    sha256: 4636ecc0581e15ce9346e29a3140b4dea94631845a5de93b4295a21a0c6766e7
  - path: .planning/milestones/codex-usage-compatibility/notes/reviews/plan-r1/BRIEF.md
    sha256: 7d52e09d60bbd34fc3d39c58f9891607c9207fdaf2b08e2a56d5c7c4cbfbfbc9
  - path: .planning/milestones/codex-usage-compatibility/notes/reviews/plan-r1/brief.json
    sha256: df18a03d888fb49d0bd5cf6846b7834c1bc4694a8368f596e5e9dab082fc8253
  - path: .planning/milestones/codex-usage-compatibility/notes/reviews/plan-r1/review.md
    sha256: 1ac559c8942457e01246576ad207ea46d32d27d30b8cb2e88c79757a8c2f5bf3
  - path: .planning/milestones/codex-usage-compatibility/notes/reviews/plan-r1/run.json
    sha256: 7533cf45d44bc59aaba41599730948324a0c2e6c2ae19936e3a8058eb1d655ae
  - path: .planning/milestones/codex-usage-compatibility/notes/reviews/plan-r1/FINDINGS.md
    sha256: dedd202f84dbcfd93be1a41daa8b0977e24bee56f9df359d56c62ba267e9b068
---

# Claim

The owner approved the [amended plan](notes/codex-usage-compatibility-plan.md)
at cc1b20dec240dd6efd41ace327d5e71b75ba5a08 for #256 and requested the
phase 1 spec. This record supersedes the pending status printed in the draft.

## Gate output (verbatim)

Owner in this conversation on 2026-12-21, after the amended plan and review
dispositions were presented.

> I approve the amended plan at cc1b20de. Go ahead with the phase 1 spec.

## Review and decision

The released dvtm review helper ran Claude Code claude-fable-5-2 at high
effort. Its [review](notes/reviews/plan-r1/review.md) requested changes on
16da7f99. Classification at 0e4f0da5 preceded repair at cc1b20de. The
[ledger](notes/reviews/plan-r1/FINDINGS.md) at 9c51ab19 closes F1–F8.
The owner selected the amended bytes explicitly. Only the original draft
has an independent opinion. Review status exited 1 for the changed plan,
reporting eight findings and no ledger problems.

dvt-plan-delta {"reviewed":"e04655a5d140fb58eca4920eaa8aadf433db34d46459d7ece4d4c85735f527f8","ruled":"4636ecc0581e15ce9346e29a3140b4dea94631845a5de93b4295a21a0c6766e7","reason":"The owner approved cc1b20de addressing F1–F8. Keep passive inspection, bound explicit probes, require both real exports, select each decision case, distinguish unattended refusals and verify structured models."}

The prerequisite and planning checks on beast-3 exited 0 with complete
history. The prerequisite digest is 74e4d91a8ba84b6563b276045ca30822dc2193d7ceb87e50b1090e4146e382df.
The plan grew from 1,790 to 2,193 words with five obligations and no
transfers. The range check through 9c51ab19 exited 0.

## Boundary

This ruling covers the plan and spec preparation only. No delegation,
App Server inventory, measured pilot, implementation or publication is
authorized. The phase owner gate remains separate.

## Open questions

Which protocol checks ran on real executables and which versions have measured turn evidence?
What evidence distinguishes configuration drift from a protocol mismatch?
