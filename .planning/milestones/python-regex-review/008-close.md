---
milestone: python-regex-review
station: close
skill: process-milestone
scope: close
date: 2026-12-17
gates:
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_commit_checks.py tests/test_commit_install.py -k regex_review -q"
    exit: 0
    output: |
      242 passed in 121.13s (0:02:01)
  - command: "bash devtools/ci_local.sh parity"
    exit: 0
    output: |
      plugin parity: 8 solo, 12 dual, 198 paths, 57 executable pairs, 0 skipped, sha256=d3699adef5050c045ee95563f9143d9ca61a8251a98cf32aa5e711edda7b0985
slow_cadence:
  command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests -q"
  trigger: "milestone close on beast-3"
  reason: "Run the full local suite once at close with pinned GND"
evidence:
  - path: .planning/milestones/python-regex-review/001-plan.md
    sha256: 55d1307194b11267f1763b3a86e3f6a979a44c968db8add4f166777f74d00ba9
  - path: .planning/milestones/python-regex-review/002-phase-1.md
    sha256: 9139c2a632a7cfb85afe34211a0e2b3f021c9bca41a7ceef5752fb7b8242d1fb
  - path: .planning/milestones/python-regex-review/003-phase-2.md
    sha256: cc2f774c8ec50a0a67d15d4188c9c2067c5c95f7b5c9da2996abf80ab8bd9dfc
  - path: .planning/milestones/python-regex-review/004-plan.md
    sha256: 714ce1ee0132af00418da0fa386386fbfd744243f7a78ae5d7b557784d84fc24
  - path: .planning/milestones/python-regex-review/005-phase-3.md
    sha256: 4764721e6af8a3b5da9f7429a2ef46447dac8c26753f77c8a1f6df03def9098a
  - path: .planning/milestones/python-regex-review/006-plan.md
    sha256: 0c56aadc0f9cd7c1d807477b5a905b8e61b600a7583f7f00f66e836dc8cbf722
  - path: .planning/milestones/python-regex-review/007-phase-4.md
    sha256: 466081a7c64e4a1161955a40ce7274613ba81b5d83be4b9bc41f62fd1bfa4c77
  - path: .planning/milestones/python-regex-review/evidence/close/attestation.json
    sha256: 3875ee9757ec8dbdf1b0a3d0c6e0556c7183ec90bc867652ea2553c4d7c99174
  - path: .planning/milestones/python-regex-review/evidence/close/verification.json
    sha256: c8cf4c45656d7adac33b31c10d47e7703daf44c5a3ad96e61e97d2facb9191e5
  - path: .planning/milestones/python-regex-review/notes/close-delegation.md
    sha256: fd3b15c4e2047c71fa48591b8778ead8f4db9dc651a7bb51872566d32a35d3cb
  - path: .planning/milestones/python-regex-review/notes/close-ruling.md
    sha256: 83a7d2e082bc89f0c16185ac6c31c14fa2b8e142693aea121e5ecadb12a67baf
  - path: .planning/milestones/python-regex-review/notes/close-supplement.md
    sha256: b5fe897c9c11450b8299d9ef8ce95237ae0c2b639c777bce4f921cb67529204e
  - path: .planning/milestones/python-regex-review/notes/python-regex-review-plan.md
    sha256: 573e9cfb993bb75f5043b6400d4f749fe09602b07bc68f3afdfe4757853bc96b
  - path: .planning/milestones/python-regex-review/notes/reviews/close-r1/BRIEF.md
    sha256: 9e8825c3798db4ad46f25ca09f86b960df2a6657a265d3a05a6508333104e7dd
  - path: .planning/milestones/python-regex-review/notes/reviews/close-r1/FINDINGS.md
    sha256: 6451c353e19d8ddc048ea4967b79ec1b8b1092d308d2ad97366bce5209bf016d
  - path: .planning/milestones/python-regex-review/notes/reviews/close-r1/brief.json
    sha256: 2436ff64bb2321aa112d37adf6594d49045c109dc762b7d1f493e1fe105fddac
  - path: .planning/milestones/python-regex-review/notes/reviews/close-r1/review.md
    sha256: 2d52d505b42f558c6a6b4fd9d41c7be8bc0fcd3460123770b451ea27fca88912
  - path: .planning/milestones/python-regex-review/notes/reviews/close-r1/run.json
    sha256: cc3bced85ebc00144736484b2d42d127c78c0a2f45413a6b66fd14daf1b105cf
  - path: .planning/milestones/python-regex-review/notes/reviews/close-r2/BRIEF.md
    sha256: 602479de0535049e2cfffbc1e457d3ba1e90cc315b7819bc9ea4cf698a4c9805
  - path: .planning/milestones/python-regex-review/notes/reviews/close-r2/FINDINGS.md
    sha256: cbda01078636d9fdbe07ea02bcdd7d2aa2c6d46e9b4b36d9bfa90e4b5293a47c
  - path: .planning/milestones/python-regex-review/notes/reviews/close-r2/brief.json
    sha256: 597966dc89f0fbc9bc4dadf4620ec2410460062f3619fbca8cd89ebbeb84bc03
  - path: .planning/milestones/python-regex-review/notes/reviews/close-r2/review.md
    sha256: dea8897b51701d0d60e633bcc135837ecee6374f99244d68037c8fa96df2a4c3
  - path: .planning/milestones/python-regex-review/notes/reviews/close-r2/run.json
    sha256: ac445430109c2a7a08d82b675f215c6cb3f7e69346f93cdc63bc49e7a60497bc
---

# Claim

Close the four-phase milestone under delegated authority. A change cannot use its own inventory edit to approve a reported regex call. The reader is best effort. The hook diagnostics separate a delivered release from an active checker. Both provider upgrade paths and the independent catalog are verified. No release is claimed.

Gemini approved the close after the evidence supplement addressed all four review findings. Its two nonblocking notes concern earlier wording and path capitalization. The later owner instructions in the supplement supersede the earlier PR-only boundary. The integration repair in ruling 006 covers delivery despite the earlier shared wording. Use the tracked phase-1-REACH-START.json spelling when reproducing record 002 on a case-sensitive file system. Earlier records remain intact.

## Refactoring review

Refactors NONE NEEDED. The lexical reader and the separate dispatch diagnostics have distinct responsibilities. Exact released digests use the existing adoption mechanism. No further product changes at close.

## Gate output (verbatim)

Selected final lines from beast-3 follow.

```text
242 passed in 121.13s (0:02:01)
```

```text
plugin parity: 8 solo, 12 dual, 198 paths, 57 executable pairs, 0 skipped, sha256=d3699adef5050c045ee95563f9143d9ca61a8251a98cf32aa5e711edda7b0985
```

## Question sweep

Which pattern changes can static analysis miss?

Phase 1 record 002 and its round 7 ledger document missed effects from helper-installed global imports and loop-carried closure cells. Unchanged dynamic expressions, wrappers, wildcard-only imports and reflection may also hide changes. The owner accepts best-effort detection. Record 002 reports 17 existing sites and 14 new rows becoming uncertain, one additional site losing a definite flag value and 12 extra post-jump sites. Python 3.14 rejected eight annotation examples, yielding an explicit exit 2 on both routes. See docs/rules.html. Prefer a direct dedicated import. A same-branch inventory edit cannot authorize a reported call.

Which evidence distinguishes a working checkout from an installed release?

Phase 2 record 003 and its GUIDE controls distinguish the inspector from the hook and bundled checker. Both provider examples observed a stale hook exiting 0, an external readiness refusal, repair, then a real refusal for an added call. The GUIDE fixtures distinguish source or release identity, hook resolution, checker and reader hashes, protected target and policy, selected rule and unknowns. Removing dispatch from a working release changes readiness from 0 to 1. A past execution remains unknown from inspection alone. Publishing a plugin and refreshing a consumer installation are separate owner actions. Evidence for delivery comes from records 005 and 007. The first close review at 428da021 is retained under notes/review-history/two-phase-close-r1. Its F1 mutation is covered in SHIP at cd8da210. For F2 see record 007 for both full exits, commands, skip accounting and affected reruns under ruling 006. F3 was rejected on the recorded measured evidence and explicit delegation. F4 is addressed here. Both integrated commands ran on beast-3 at cd8da210 against 020fde87. The subsequent changes are confined to planning files.

## Boundary

The owner authorized a merge through PR 182. Release and installation remain separate. The first two phase reviews requested changes. Their ledgers record disproved findings and accepted detection limits. Gemini approved phases 3 and 4. Verification used the local Gemini reviewer build with lossless packet encoding and support for P2-R1 identifiers.

## Open questions

None.

## Refuted premises

The feature report mutation assumed a unique JSON print statement. The new diagnostics also print JSON. Qualifying the mutation by its JSON branch preserves the assertion and leaves the shipped code unchanged.
