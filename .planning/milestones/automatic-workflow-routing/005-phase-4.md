---
milestone: automatic-workflow-routing
station: phase-4
skill: process-phase
scope: phase-4
date: 2026-12-11
gates:
  - command: python -B tests/workflow_routing/run_rehearsal.py --preflight --batch "$BATCH" --frozen-sha256 "$DIGEST"
    exit: 0
  - command: python -B tests/workflow_routing/run_rehearsal.py --batch "$BATCH" --frozen-sha256 "$DIGEST" --harness codex --jobs 5
    exit: 0
  - command: python -B tests/workflow_routing/grade_rehearsal.py --batch "$BATCH" --frozen-sha256 "$DIGEST" --observations "$OUT/observations.json"
    exit: 1
    output: 40/80 slots verified, 40 Claude pending
  - command: python -B "$PHASE/fresh-codex/score_codex.py" --batch "$BATCH" --frozen-sha256 "$DIGEST"
    exit: 0
    output: 40/40 Codex slots verified
---

# Phase 4 installed-artifact rehearsal

The owner narrowed the applicable live gate to 40 Codex slots and authorized each replacement batch in auto-intake.md. The final batch digest was 0a144ccaba742d2d30db33ef6d8197f77c5822bc4b1477fc65ddd3ef817c2dce. PHASE denotes evidence/phase-4, OUT its final-codex folder and BATCH the private native batch. The final run verified 24 routing and 16 installed-artifact cases. The 510 focused tests, plugin parity, component index, staged checks and reachability exited 0. The final repair captured 68 observations. [Final results](evidence/phase-4/final-codex/README.md) · [Repair checks](evidence/phase-4/repaired-codex/repair/README.md)

## Review and refactoring review

The independent Neon phase review requested changes on the original rehearsal. Its ledger and successive diagnostic reports retain the findings. The repairs separated fixture construction, native observation and grading. They require ordered installed reads, reject false attribution, and exercise write-capable checkouts. The owning workflow preserves a pending plan and spec. Setup now supplies direct evidence-read instructions in plugin and sync installs. No optional go skill was needed.

## Refuted premises

A read-only sandbox could conceal an unwanted write. Mixed shell output can also conceal a correct read. Earlier batches verified 15, 26 and 29 Codex slots. Their diagnostic replays are separate from the fresh 40/40 result.

## Open questions

The owner deferred the 40 Claude slots, including routine fixes and ambiguous writes, and native Claude guard fault coverage. Carry these to the native Claude follow-up. The next release remains owner-controlled.
