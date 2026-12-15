---
milestone: prove-experiments
station: milestone close
skill: process-milestone
scope: close
date: 2026-12-14
gates:
  - command: "bash devtools/ci_local.sh parity"
    exit: 0
    output: |
      plugin parity: 8 solo, 12 dual, 181 paths, 44 executable pairs, 0 skipped, sha256=913204d4cf7eae7b03488a6e89b34f9f88d33809313bc8f769ae193fb6f341d6
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
    output: |
      No output.
  - command: "phase_tool.py milestone attest-close --name prove-experiments --phase phase-6 --harness codex --format json"
    exit: 1
    output: |
      "code": "HISTORY",
  - command: "phase_tool.py milestone close --name prove-experiments --phase phase-6 --harness codex --format json"
    exit: 1
    output: |
      "code": "HISTORY",
  - command: "grep -F 'Delegated approval (auto=true)' .planning/milestones/prove-experiments/notes/close-ruling.md"
    exit: 0
    output: |
      2026-12-14 · Delegated approval (auto=true) under the owner's prove-experiments invocation and record 002. Accept the six-phase bounded demonstration in the local evidence lane. Records 001 through 008 contain the plan decision, implementation, verification, limitations and CI correction. The two approved close commands exited 0 on 0c55a01f and again on 8e153623. The original full matrix exited 1. Accept the documented affected reruns in 008, retaining those original exits and the lack of a second full matrix as residuals.
evidence:
  - path: .planning/milestones/prove-experiments/001-plan.md
    sha256: 480f08f90cac9868831968cf5d870eb3e2b740d2c709b12237d08caa113fdc97
  - path: .planning/milestones/prove-experiments/002-phase-1-override.md
    sha256: f0412a77a11d237563a19c13f0d0e5ae224dee0ffe7b264d65706f6c617f5c7e
  - path: .planning/milestones/prove-experiments/003-phase-2.md
    sha256: 08599a616e1ad4702dfa3022212b070386b0b0e61bfc3a528dede9b261821ead
  - path: .planning/milestones/prove-experiments/004-phase-3.md
    sha256: dd4327fe6a3dae26d977c7cd32ef7f70b7b72d18f22070f221d201e8931fff0c
  - path: .planning/milestones/prove-experiments/005-phase-4.md
    sha256: 4675b4e887000890e6dd7562b73749799b306bb3b722058bdf1e052e855b7070
  - path: .planning/milestones/prove-experiments/006-phase-5.md
    sha256: 7cd5499c9c3f2fedb1d7b76895a08187022ff875166383f3737e7c015a00eac5
  - path: .planning/milestones/prove-experiments/007-phase-6.md
    sha256: 88a7772bc5635a718413912aa3c9e42345203fa8fae612a9f6f5fa0481979f71
  - path: .planning/milestones/prove-experiments/008-phase-6-ci.md
    sha256: 741bb80a4b027e88934dfc7939632349830d5cb3bc6b2722909a0b299297bc8a
  - path: .planning/milestones/prove-experiments/notes/prove-experiments-plan.md
    sha256: 3d43bdb5c656de4bf077a48c66147436d244dafacbd5b43c616c74b6c43bf1b7
  - path: .planning/milestones/prove-experiments/notes/auto-intake.md
    sha256: 907eef7956ca0ae2a86e0cc701f649eb1bf2d5d196626b918b26c0399200124a
  - path: .planning/milestones/prove-experiments/notes/close-ruling.md
    sha256: 07ccebb544cfbe734644a5f396732207e64a5189ee48fbd59f049788b5295111
  - path: .planning/milestones/prove-experiments/evidence/close/verification.json
    sha256: 39f2729b186cd412144f647ea77a7c45906a9fed3822feb9c5d443575bf9209d
  - path: .planning/milestones/prove-experiments/evidence/close/matrix.json
    sha256: a3412592726c293507b7b9fa35f8a246092d234b836ee46c64b5c4e5a0d83aec
  - path: .planning/milestones/prove-experiments/README.md
    sha256: 528096b9ab7cf69df4517d181af42beba1fdb424222ecf2e56bc2c19518f80fe
  - path: .planning/milestones/prove-experiments/notes/reviews/close-r1/BRIEF.md
    sha256: 2a9f9d30880f1e8fc2a4dea91f4e5077afc4f0c8eb30f127f2a3d91d12e0c129
  - path: .planning/milestones/prove-experiments/notes/reviews/close-r1/FINDINGS.md
    sha256: 01a8f4499ab1f2a0123a39338b3ca5c542458be4408bc12c2457cb71df1bf0f2
  - path: .planning/milestones/prove-experiments/notes/reviews/close-r1/brief.json
    sha256: 7bef4fa8eb7da40a768d3e036a5f62d6f34b5fef7a3e1ce0c334e5574b0f56a8
  - path: .planning/milestones/prove-experiments/notes/reviews/close-r1/review.md
    sha256: b9927aa61de319512d92c32c1936d32fd930aea1055b07bce43bbed0f356a86b
  - path: .planning/milestones/prove-experiments/notes/reviews/close-r1/run.json
    sha256: ed0e953df3c4fd730dce09081f4d62182b416c91a80f852c6b8af616e6e2cfbd
  - path: .planning/milestones/prove-experiments/notes/reviews/close-r2/BRIEF.md
    sha256: 2aa6fb2011a601d45cd6b4a1f239d29490ed1f02a5b2f18c5d443b7682ddea94
  - path: .planning/milestones/prove-experiments/notes/reviews/close-r2/FINDINGS.md
    sha256: 6a0179b98c5d242f6e87e0bbfdad482b1b28629bd4d970bc63871f06a146de0f
  - path: .planning/milestones/prove-experiments/notes/reviews/close-r2/brief.json
    sha256: e6c24bf19cec56dd0b29858c4747529c1365efad1431873c8222500fa2a047da
  - path: .planning/milestones/prove-experiments/notes/reviews/close-r2/review.md
    sha256: fe92fad3032cd5300dcb7ba9c4c6619e14c45f083d4e2d5c8fb89aadf14c41bd
  - path: .planning/milestones/prove-experiments/notes/reviews/close-r2/run.json
    sha256: 4bd3393a2511e9b59365ecaf4bed82c82236949016ea7868d08228e961d9ca80
---

# Claim

Both packaged workflows can challenge a registered claim, expose an ineffective measurement, preserve a reduced discrepancy under the existing acceptance lock and limit later reuse to demonstrated scope. All six phases are complete in the local evidence lane under record 002. The full matrix and focused recovery are recorded separately in 008.

## Gate output (verbatim)

    plugin parity: 8 solo, 12 dual, 181 paths, 44 executable pairs, 0 skipped, sha256=913204d4cf7eae7b03488a6e89b34f9f88d33809313bc8f769ae193fb6f341d6
    VERDICT: APPROVE
    "code": "HISTORY",

## Decision and evidence

The amended plan and intake in 001 authorize the fictional example and existing GND capabilities. The close ruling is distinct from executable verification and review. The original close gates ran at 0c55a01f. The sweep at 5695a5b binds that tested head. The same gates ran on the CI correction at 8e153623. Record 008 retains the later results. There were no further product edits.

| Contract | Observation | Record |
|---|---|---|
| C1 | Required paired controls accept the valid pair and refuse a missing negative. Existing methods remain available. | [002](002-phase-1-override.md), [008](008-phase-6-ci.md) |
| C2 | Each seed reproduced two generated and eleven authored cases with separately judged answers. | [003](003-phase-2.md) |
| C3 | Each seed produced 19 rendered cases, 38 observations and two reduced wrong-branch discrepancies. Renaming preserves the decision. Late activation reverses it. | [004](004-phase-3.md) |
| C4 | Both seeds caught 7/7 designated faults with zero reference mismatches. Withholding branch controls left one survivor and an inadequate verdict. | [005](005-phase-4.md) |
| C5 | The same locked assertion failed on the fault and succeeded on the reference. Editing the fixture invalidated the lock. | [006](006-phase-5.md), [paired trace](notes/reviews/close-r1/FINDINGS.md) |
| C6 | Complete matching cases reuse evidence. A reciprocal policy needs focused coverage. The actual offline example retains 13/15 variants and zero reuse of the incomplete checkout obligation in both plugins. | [007](007-phase-6.md), [008](008-phase-6-ci.md) |

## Review and disposition

One independent reviewer, agy Gemini 4 Neon High. Close round 1 requested changes. Its first and third findings reproduced. The revised sweep retains the missing review and history qualifications. The second finding concerned the trial identity for seed 29. The original single-trial projects each started at 001. Replaying both seeds in one project per provider assigned 002 to seed 29 and preserved every other proposal field. Reject the alleged misbinding. Round 2 verified all three dispositions and examined the outstanding phase 1, 3 and 5 repairs by inspection. No findings. The subsequent CI repair also received an independent diff review with no findings. Both opinions exclude execution and acknowledge limited packet coverage. Retained packets preserve original whitespace.

## Open-questions sweep

**Which claims require enforcement?**

Advisory by default. Record 001 approves explicit enforcement. Records 002 and 005 exercise required refusals for missing controls and inadequate measurements. A real baseline is still required.

**What evidence can a later phase reuse?**

Record 007 and phase-6-corpus/answers.json show exact reuse only with revalidated source links, matching rule, required variants, typed scope and all dependencies. Explicitly measure uncovered assumptions. Preserve defects and gaps. Verify original revision and trust separately.

**None outstanding at plan level. Verify enforcement and reuse in the close sweep.**

Records 002 and 007 demonstrate the two decisions at the plan gate. The offline example remains inadequate on both seeds. No plan amendment is needed.

**At close, how will the milestone report the absence of native replay for phase 1 and its dependent phases?**

Accepted residual for the dev-tools owner. Record 002 authorizes manual evidence sequencing only. Phase 1 attestation failed BAD_REVIEW. Its verification JSON covers 0a316d6c only. The phase-1-r2 ledger and 002 document the checks after f649e09f. All five status checks in 003–007 exited 1 with MISSING_APPROVAL. No native completion, attestation or replay for this milestone. The original plan received changes requested. The amended plan received delegated approval at 001 without a second plan opinion. The five-column plan ledger has six manual dispositions that the released status reader cannot count. Record 001 binds the intake prefix at 1a3b3238 (SHA256 74d90aab7354f987db8c25ef561a61272c52344a85fc9dcb97762cb0c342d1de). Two phase decisions were appended, resulting in SHA256 907eef7956ca0ae2a86e0cc701f649eb1bf2d5d196626b918b26c0399200124a. Verify immutable records against their introduction commits. All 161 cited digests matched there. Phase 1 and 5 second reviews requested changes. Phase 3 second review had no findings. The two-round budgets left f649e09f, e6328345 and 87cc55e6 without subsequent phase review. Retain that limitation. Phase 3 and 5 verification files bind their final repairs. Close review round 2 separately examines all three diffs. No retrospective phase approval is inferred.

**How should phase 3 preserve a branch-specific discrepancy while shrinking the input? Carry the missing native replay question from record 002 to close.**

Record 004 retains the original case, transformations and reduced input. Removing an annotation and unrelated grant preserves the branch mismatch on both seeds. The native limitation applies throughout as in 002.

**How will phase 4 demonstrate that an unrelated discrepancy earns no credit when all branch controls are withheld? Carry the missing native replay question from record 002 to close.**

Record 005 binds detection to designated pairs. Withholding branch controls leaves ignore-branch alive at 6/7 and yields inadequate_measurement on both seeds. Native limitation per 002.

**Which exact bytes must the approved lock protect so a later replay cannot silently change its expectation or helper? Carry the missing native replay question to close.**

Record 006 binds checkout.json, p04_helpers.py and test_checkout.py under the ordinary approved lock. The changed fixture is refused. Native limitation per 002. Phase 5 used a fresh project per seed. Both first registrations are EXP-001-trial. Close rechecked both original inventories and two-trial layouts on both installations. Seed 29 becomes EXP-002-trial with only the trial field changed. Both subjects and tamper refusals reproduce. See close-r1/FINDINGS.md F2.

**How will a later phase reuse verified obligations without extending them to a new branch policy? Carry the missing native replay question in 002 to close.**

Record 007 and the 12 frozen cases retain demo credit while reciprocal is untested. A separate local measurement can complete it. Native limitation per 002.

**How will close distinguish demonstrated coverage from the two lending gaps and the native replay limitation in 002?**

Record 007 and evidence/phase-6/replay.json show 13/15 variants, empty and unsupported uncovered, reused=0/1 and required exit 1 in both installations. Accept the bounded demonstration only. Record 002 governs all six phases and excludes native replay.

Record 008 raised no new questions. Its CI results supplement the earlier reviewed sweep. The phase 6 CI review covers the separate repair. The refuted assumptions in 001–008 were resolved by the recorded controls, narrower checks and explicit evidence boundaries. None requests an outstanding plan amendment. The approval in 001 settled the budget of 100 cases and 60 seconds across the two seeds. The retained runs were within the budget with no truncation.

## Boundary

The delegated ruling accepts a bounded demonstration. The example lacks empty and unsupported coverage, and the real inherited claim still exits 1. Assumptions, independent labels and source authenticity remain the adopting owner's responsibility. A single model cannot establish generalization across unrelated data sources. No automatic change to an existing lock.

The dev-tools owner retains the manual history limitation. No native attestation exists. Before record 007 the released verifier reported MISSING_APPROVAL. After the record it reports HISTORY because the parent lacks a native phase checkpoint. No synthetic origin or receipt. The original platform runs exited 1. Record 008 accounts for the corrected selections and remaining platform skips. The CI job needs published tags, zsh, ripgrep and a neutral scratch directory. No second full run is claimed. There is no pull request or GitHub check result on this branch. No push, publication or merge.

## Open questions

None.

## Refuted premises

Detection of all designated faults does not establish complete coverage. A trial number alone cannot identify a source across disposable projects. Exact fixture hashes depend on serialization. A green focused selection cannot predict every historical upgrade.

## Refactoring review

Reviewed 002–008. The phases preserved the shared reader, separated measurement and replay, and reused the existing lock and catalog. No deferred refactoring remains.
