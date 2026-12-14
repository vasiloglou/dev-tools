---
milestone: unattended-phase-progress
station: close
skill: process-milestone
scope: close
date: 2026-12-14
gates:
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
  - command: "bash devtools/ci_local.sh parity"
    exit: 0
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
  - command: "$P/bin/dvt-python $P/skills/process-phase/scripts/review_tool.py run .planning/milestones/unattended-phase-progress/notes/reviews/close-r1 --reviewer agy --wait"
    exit: 0
  - command: "python3 -I -B notes/phase-4-corpus/replay.py evidence/phase-4/dvtm.json evidence/phase-4/dvtp.json"
    exit: 0
  - command: "python -I -B <private>/denial4.py dvtm"
    exit: 0
  - command: "python -I -B <private>/denial4.py dvtp"
    exit: 0
  - command: "ruling: delegated (auto=true) approved .planning/milestones/unattended-phase-progress/notes/unattended-phase-progress-plan.md sha256 bc83a15fa300bef494bc3bb1456b34fcc16ce750ab68b84e171b02b9fa21c234"
    exit: "n/a -- ruling"
slow_cadence:
  command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests -q"
  trigger: "CI when the numbered close record reaches main"
  reason: "Focused gates cover changed behavior during each phase."
evidence:
  - path: .planning/milestones/unattended-phase-progress/notes/unattended-phase-progress-plan.md
    sha256: bc83a15fa300bef494bc3bb1456b34fcc16ce750ab68b84e171b02b9fa21c234
  - path: .planning/milestones/unattended-phase-progress/notes/auto-intake.md
    sha256: bad383ae35fdacbbc18c464daaca428cbb781b4eba5aaf6e47d58cab96a51210
  - path: .planning/milestones/unattended-phase-progress/notes/reviewer-selection.md
    sha256: cd84c5c77e4c5d45b4463bfb71cf12ad3a6836e7a38799721a5fbcb6c1f19450
  - path: .planning/milestones/unattended-phase-progress/notes/recovery-authorization.md
    sha256: 09803f7f48ad8beac0c65edb1b847bff4bcef0110b2d6217700db8fba562a325
  - path: .planning/milestones/unattended-phase-progress/notes/close-question-sweep.md
    sha256: 7a4073dcc8ee28036e6daff277f0d41da06d8d91fbf8a9bc49afe9aa201f9fbd
  - path: .planning/milestones/unattended-phase-progress/evidence/close/verification.json
    sha256: edb07d768a31d5d6adde5601ac44034146c80e376852254934f0e89c4387f563
  - path: .planning/milestones/unattended-phase-progress/notes/close-ruling.md
    sha256: b8212b301eae2774a90e5996597590120eb60e8e0d1a397d666f2856881b7790
  - path: .planning/milestones/unattended-phase-progress/001-plan.md
    sha256: a251633a53ea360c4c08bd88794344f3feb4bacabc6917453714b10bdd0a0d43
  - path: .planning/milestones/unattended-phase-progress/002-phase-1.md
    sha256: fd3b97a2996cfd79bcf1d45141a45f1ba5f8183357b1f79b63dd944424b03ef1
  - path: .planning/milestones/unattended-phase-progress/003-phase-2.md
    sha256: 0fd150858ee5898d9ee1899d30183aed493398097b85c0cef4bcff2f5dfbc876
  - path: .planning/milestones/unattended-phase-progress/004-phase-3.md
    sha256: f24fd484fa1d504aab80a71cc460e4596bf8c7a5cfe6e0321e42d70f6ee74b68
  - path: .planning/milestones/unattended-phase-progress/005-phase-4.md
    sha256: 1ef16c78ae8080e3e85f3e592fabe9e2794998825769d7e05d0eae46419fd2fd
  - path: .planning/milestones/unattended-phase-progress/evidence/phase-4/admission.json
    sha256: 7f0f3e75af53e758aaa6dc26d0ced94e27c53249e94ee5b4340a7f5af457417f
  - path: .planning/milestones/unattended-phase-progress/evidence/phase-4/authority-denials.json
    sha256: ead216c232615aef527ca135704475b0dbdef328c022f06bd6d04d7920550ce8
  - path: .planning/milestones/unattended-phase-progress/evidence/phase-4/dvtm-events.jsonl
    sha256: 5b431ee87c178ef1c2e5b41fdafa1159bcd2d09248355753105d9bcb5d51424f
  - path: .planning/milestones/unattended-phase-progress/evidence/phase-4/dvtm.json
    sha256: c2eda15363f92c3e1437a05be4935a51a0cf1438bd5c84eaeae01f00842e3c73
  - path: .planning/milestones/unattended-phase-progress/evidence/phase-4/dvtp-events.jsonl
    sha256: 509e134c7ee5f5aa1d3eea20e2c24805877dcc216a8e8695b25bf0ad7b3ea253
  - path: .planning/milestones/unattended-phase-progress/evidence/phase-4/dvtp-initial-refusal.json
    sha256: bb953b2e66225eda83ec000d56a96dec1006ba6709489f430beffdc30fb8f0c0
  - path: .planning/milestones/unattended-phase-progress/evidence/phase-4/dvtp-plan-events.jsonl
    sha256: ea4fa7d4c85d34207b605f4bd9c4be072c8304932dcf40a870adacd182547fd3
  - path: .planning/milestones/unattended-phase-progress/evidence/phase-4/dvtp-pre-edit-refusal.json
    sha256: 6964a5d52ded2802f245668ea206cba3cc8cd7d1a00c20586a46f435f3ee453a
  - path: .planning/milestones/unattended-phase-progress/evidence/phase-4/dvtp.json
    sha256: a027d4e6e4ccbc187848258adf0ffa4fc527d5d15ccdf59fdf75f3a4988a9c3e
  - path: .planning/milestones/unattended-phase-progress/evidence/phase-4/gates.md
    sha256: d31d1cefa00038bb075aaf2262503187d175715df7616d2aa10807bc79e2bef4
  - path: .planning/milestones/unattended-phase-progress/evidence/phase-4/initial-trials.md
    sha256: 77fbb7e1d0880db0494887d155cb5e659e6c781537543ea1dd136c9a3674e20b
  - path: .planning/milestones/unattended-phase-progress/evidence/phase-4/live-gates.md
    sha256: 86e870f0e2025da5664a5c22450757f66e46b833df350e9fdf324eaab7d7853c
  - path: .planning/milestones/unattended-phase-progress/evidence/phase-4/reach-initial.json
    sha256: f9fc6dec9f30321a5b4590c76f493d66d21090bdd8f213f4cc83a4793d8b4f80
  - path: .planning/milestones/unattended-phase-progress/evidence/phase-4/reach.json
    sha256: 82f6328de6539a2bd3144d071ccd9be4cdaa21b9027693df97616304ebc0cf0f
  - path: .planning/milestones/unattended-phase-progress/evidence/phase-4/readiness.json
    sha256: e01f66d1b0f66dca7ffc4a23ac7e65d9c80b3fb040d5b9cf282ecefc3af68b37
  - path: .planning/milestones/unattended-phase-progress/evidence/phase-4/recovery.md
    sha256: bec90bd771f64d4624c6d8a3e62a781fda45e703a4c6ae138837ef081f7b1370
  - path: .planning/milestones/unattended-phase-progress/evidence/phase-4/reuse.json
    sha256: 30759acad305a052a37e096533b9fbf3d8d9e9417bd2e463618374b5db470a22
  - path: .planning/milestones/unattended-phase-progress/evidence/phase-4/review-checks.md
    sha256: bfc65e6c6941c9a1b281405a575539c02318d6eca045bed7db31ce562b115504
  - path: .planning/milestones/unattended-phase-progress/evidence/phase-4/turns.md
    sha256: 5449f1a233ea6c82fe381608b1e6e20381b6a754ed54615ba9f191351f692a97
  - path: .planning/milestones/unattended-phase-progress/notes/reviews/close-r1/brief.json
    sha256: 9d4f1f9b1ae4563fd1ab7ed340ce3d26bced726563609e132ec4650813936dea
  - path: .planning/milestones/unattended-phase-progress/notes/reviews/close-r1/BRIEF.md
    sha256: 62da3b28df7aa6246d9ff6294aec76f8efea9bd60e55c407d70d49dcb1fe112f
  - path: .planning/milestones/unattended-phase-progress/notes/reviews/close-r1/FINDINGS.md
    sha256: 7817155c00003a6a9b6a16a8e9061e2139cc92946f1710a97ce5da06e747e6ff
  - path: .planning/milestones/unattended-phase-progress/notes/reviews/close-r1/review.md
    sha256: e641a69c3284c9eb5032fd6b7d39fdd888deffe980aced9c845ad9d6cb59d79a
  - path: .planning/milestones/unattended-phase-progress/notes/reviews/close-r1/run.json
    sha256: 9f33db30da45e17ba6a9ae9481cf8054a6be039dc5367bf275c471b8d825d4ba
  - path: .planning/milestones/unattended-phase-progress/evidence/close/driver-attempts.json
    sha256: b788176259fd454f77b89efdbf6ef059589ef67d181c331fbac25f89cf77ab42
  - path: .planning/milestones/unattended-phase-progress/evidence/close/reconciliation.md
    sha256: 75ddba3bc99fdfc9e14d4cc07109a9f06bff17f9891b789626dd387f0fe903ae
---

# Claim

The four required phases are recorded and all three selected close commands exited 0 at 32647540. The [delegated ruling](notes/close-ruling.md) accepts the bounded local result for both installations.

## What shipped

| Record | Result |
|---|---|
| [001 · Plan](001-plan.md) | Named four phases and kept live acceptance separate from offline checks. |
| [002 · Checkout](002-phase-1.md) | A qualifying sibling run can explain a mismatch. A stale or absent signal cannot authorize work. |
| [003 · Measured turn](003-phase-2.md) | The qualified supervisor starts the intended driver, keeps writes behind fresh entry and verifies the stopped turn. A refused, uncertain or missing measurement cannot advance a unit. |
| [004 · Progression](004-phase-3.md) | The installed loop verifies authority, rechecks evidence and advances eligible phases after their committed receipts. Direct and single-roadmap selections stop at the selected unit. |
| [005 · Installation trials](005-phase-4.md) | Both generated 0.2.21 packages completed the bounded live trials. The separate T06 probes refused an unauthorized successor before work. |

## Exit predicates

- **A1.** Two completed milestones, four dependent phase records, two successor transitions and two distinct closes. Eight independent demonstration reviews. Both completed walks used zero intervening owner messages or requests. The separate blocked trials are retained.
- **A2.** Each disposable installation was selected explicitly. The trusted supervisor verified the client, checkout and active producer, qualified in B and checked observed completion separately from entry. Earlier qualification attempts, diagnostic checks and denied dispatches never established implementation.
- **A3.** Each successful trial exercised an A-only refusal with one correction before the supervisor used B. The original checkout remained unchanged. There were zero foreign usage credits. See [dvtm](evidence/phase-4/dvtm.json), [dvtp](evidence/phase-4/dvtp.json) and the [recovery history](evidence/phase-4/recovery.md).
- **A4.** The two measured roadmaps completed only phase 01. Neither pointer to 02 triggered work. Each completed trial retained an audited gap, verified fresh recovery and refused an extra launch at the local cap. The [authority probes](evidence/phase-4/authority-denials.json) exercised admission separately, including ordinary selections without a driver counter. Public replay checks consistency. The supervisor independently verified private observations on the retained installations.

The final close parity run reported 8 solo, 12 dual, 177 paths, 43 executable pairs and zero skips. The [verification](evidence/close/verification.json) binds the three selected commands, plan, records and live artifacts to the tested revision. A check at each record's introducing commit verified all 268 earlier evidence references. No product changes followed 58dd6ecb.

## Independent review and ruling

The independent close review ran once through agy with observed model gemini-4-neon-high. The command exited 0 and the opinion was CHANGES_REQUESTED. It covered the approved plan, all numbered records, exit results, sweep and public reports through a cutoff inside dvtp.json. Read the [ledger](notes/reviews/close-r1/FINDINGS.md) and [post-review reconciliation](evidence/close/reconciliation.md) with that opinion.

F1 leaves incomplete independent coverage of the dvtp tail and authority checks. The supervisor verified those bytes locally and repeated the paired replay and both admission probes. F2 was resolved by matching all [36 driver reservations](evidence/close/driver-attempts.json) to private rows, including the four earlier dvtp control turns at 22 and 27–29. A failed supervisor preflight needed a path correction before advance. It used no model slot. F3 limits the dvtp result to the verified checkpoint and observed host. The supervisor used a Python trace callback to pause for three seconds after account and thread responses. The installed bytes were identical to the frozen candidate. The completed dvtp walk resumed from an earlier reviewed plan and first spec. A clean first attempt and operation without that timing condition remain unverified.

The [ruling](notes/close-ruling.md) accepts that bounded result under the owner's delegation. No blocking finding remains under the approved criteria. The close review did not approve the later evidence.

The released helper's status inspection found six finished rounds and no ledger errors. Its coverage check exited 1 because 14 files differed from their applicable review snapshots. Repairs and regenerated files have no second opinion. The phase 3, phase 4 and close packets were truncated. The reviews establish only their observed scope. The review and the delegated ruling are separate from the exit commands.

The owner authorized 14 reviews. The first three used Claude Code. All eleven subsequent reviews used Gemini 4 Neon high through agy. The separate driver counter closed at 36 of 36 charged attempts with 33 actual turns, including three intentionally interrupted observations across the completed and stopped trials. Three pre-turn refusals remained charged. Three separate pilot diagnostics requested no turn. Existing accounts only, no extra credit and no hook edits. No new launches are available.

## The open-questions sweep

The [sweep](notes/close-question-sweep.md) addresses three plan questions and all nine questions or carryovers from the five preceding records. Items 1–10 are answered by the cited records. Two residuals have named targets.

- **11 · Review delivery.** The dev-tools owner carries packet sizing and delivery verification to the next review-tool milestone.
- **12 · Configuration drift.** The dev-tools owner carries diagnosis and symptom-specific guidance to the next Codex adapter qualification. The three-second supervisor pause in the final dvtp trial is an observed condition. Its necessity and sufficiency remain unknown.

## Refuted premises

The pilot contradicted assumptions about immediate rollout availability and empty server overrides. A positive review acknowledgement could leave findings unresolved. An unchanged account and configured route did not ensure a stable effective configuration. The source records, reproductions and digests are in 003, 004 and 005 respectively. The sweep retires the faulty assumptions, preserves the original plan language and records the owner's subsequent reviewer and ceiling decisions. There is no outstanding plan repair.

## Refactoring review

No deferred refactoring. Phase 1 separated diagnostics from active-run checks. Phase 2 extracted inventory, ownership, rollout and settlement responsibilities. Phase 3 separated eligibility, route and proof checks from workflow ordering. Phase 4 kept the public checker independent of the trusted test application. Each decision and its evidence remain in the respective phase record.

## Boundary

Local acceptance for a trusted supervisor on a qualified Codex CLI 0.177.4 App Server route using gpt-6.2-astra. Ordinary milestone records and native measured roadmap completion were exercised. No guarantee of stable client configuration, implicit desktop routing, passive hook progress or a live Claude Code implementation route. The private ledgers, transcripts and disposable Git histories remain outside this repository. Public evidence alone cannot authenticate them. Full CI runs when the numbered close reaches main. No hosted CI, push, pull request, merge, tag or publication was performed.

## Gate output (verbatim)

P denotes the installed dvtm 0.2.14 root. Run the public replay from the milestone folder. The authority probes used its evidence/phase-4 folder and the private test installations. The independent review is retained in full in the [close round](notes/reviews/close-r1/review.md). Its terminal line appears below.

~~~text
uv run --no-project --python 3.11 python devtools/build_plugins.py --check
WARN `--no-project` was provided, but no project was found
exit 0
~~~

~~~text
bash devtools/ci_local.sh parity
plugin parity: 8 solo, 12 dual, 177 paths, 43 executable pairs, 0 skipped, sha256=b08bb9f8e84b38992b36b5b3685730a36ec413fb722dd43080889c8eda627274
exit 0
~~~

~~~text
uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
WARN `--no-project` was provided, but no project was found
exit 0
~~~

~~~text
$P/bin/dvt-python $P/skills/process-phase/scripts/review_tool.py run .planning/milestones/unattended-phase-progress/notes/reviews/close-r1 --reviewer agy --wait
VERDICT: CHANGES_REQUESTED
exit 0
~~~

~~~text
python3 -I -B notes/phase-4-corpus/replay.py evidence/phase-4/dvtm.json evidence/phase-4/dvtp.json
Public reports are consistent. The supervisor must verify the private observations.
exit 0
~~~

~~~text
python -I -B <private>/denial4.py dvtm
dvtm capture=True Renew current authority for admission. callbacks=1 effects=0 launches=0 charges=0 unchanged=true
dvtm capture=False Renew current authority for admission. callbacks=1 effects=0 launches=0 charges=0 unchanged=true
exit 0
~~~

~~~text
python -I -B <private>/denial4.py dvtp
dvtp capture=True Renew current authority for admission. callbacks=1 effects=0 launches=0 charges=0 unchanged=true
dvtp capture=False Renew current authority for admission. callbacks=1 effects=0 launches=0 charges=0 unchanged=true
exit 0
~~~

~~~text
ruling: delegated (auto=true) approved .planning/milestones/unattended-phase-progress/notes/unattended-phase-progress-plan.md sha256 bc83a15fa300bef494bc3bb1456b34fcc16ce750ab68b84e171b02b9fa21c234
December 14, 2026 · delegated (auto=true) approved the local close of unattended-phase-progress for both dvtm and dvtp.
Authority from the owner in this chat
@dvtm:process-milestone unattended-phase-progress auto=true
exit n/a -- ruling
~~~
