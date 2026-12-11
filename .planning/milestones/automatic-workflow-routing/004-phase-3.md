---
milestone: automatic-workflow-routing
station: phase-3
skill: process-phase
scope: phase-3
date: 2026-12-11
gates:
  - command: python -m pytest (focused guard, hooks, setup, sync, plugins and commit checks)
    exit: 0
    output: 409 passed
  - command: python tests/workflow_routing/run_write_guard.py --harness codex --delivery plugin (repair batch)
    exit: 0
    output: 13 verified native cases
  - command: python evidence/phase-3/neon/replay.py PATH_TO_NEON_REVIEW_HELPER
    exit: 0
    output: 4 verified Gemini substitute cases
---

# Owner gates on intercepted writes

The owner amended Gate C on December 11 to proceed with a Gemini substitute and defer native Claude coverage. All four Gemini runs served gemini-4-neon. An isolated BeforeTool adapter forwarded each actual write_file request to the installed guard, then enforced the guard decision. Pending and stale writes left the target absent. Approved implementation and designated planning writes produced the expected bytes. Each sanitized event and target fingerprint is in evidence/phase-3/neon.

The 27-case failing corpus preceded implementation. The paired commit-range controls rejected missing evidence and accepted the matching positive fixture under plugin and sync delivery. The measured driver and repair captured 67 and 44 observations. The repaired Codex live guard verified all 13 cases. The generated build, strict component index, staged checks and phase reachability exited 0. See evidence/phase-3/repair/verification.md.

## Review and refactoring review

Gemini requested a CRLF approval parsing repair and missing native Claude evidence. The repair reproduced the false denial for both adapters. Normalizing the ruling for parsing preserves the committed spec digest. The repaired focused suite exited 0 with 409 tests. Refactoring kept one policy reader and the existing setup transaction. The independent review covered the pre-repair bytes. The owner deferred the Claude finding.

## Refuted premises

The Claude account limit occurs before its native write request. It cannot supply evidence of a hook decision.

## Open questions

Native Claude write coverage is pending. Gate D has a separate installed-artifact matrix. Report each missing observation against that matrix.
