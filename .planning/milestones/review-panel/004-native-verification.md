---
milestone: review-panel
station: phase-3
skill: dvtm:process-phase
scope: native-verification
date: 2026-12-08
gates:
  - command: 'python3.13 /private/tmp/dvt-native-panel-run.py qualification light'
    exit: 1
  - command: 'DVT_NATIVE_RETRY=1 python3.13 /private/tmp/dvt-native-panel-run.py qualification light codex glm'
    exit: 0
  - command: 'python3.13 /private/tmp/dvt-native-panel-run.py qualification full'
    exit: 0
  - command: 'python3.13 /private/tmp/dvt-native-panel-run.py verification light'
    exit: 0
  - command: 'python3.13 /private/tmp/dvt-native-panel-run.py verification full'
    exit: 1
evidence:
  - path: .planning/milestones/review-panel/notes/phase-3-native-campaign.jsonl
    sha256: e02bb630b0e58a925cbcbf6cff1d6de8c335d5d064457804bb45c6f4aa0cf370
  - path: .planning/milestones/review-panel/notes/phase-3-native-run.py
    sha256: 86da7701a0e85b114a34efed210394badc218094b54a636294e434604292e038
  - path: .planning/milestones/review-panel/notes/phase-3-native-routes.json
    sha256: 6e1553679d378c21d7ded0fa26bfcb4d4475654f2baac9988961eea6bfe82281
---

# Native synthetic verification

## Claim

All seven reviewers qualified in both profiles, Light verification exited 0, and Full verification exited 1 after the Gemini Flash answer failed its final-verdict check.

## Gate output

The attached newline-delimited receipt contains the per-seat evidence and startup refusals. The Full Gemini Flash row reads `"exit": 0, "model_seen": "gemini-3-flash-preview", "effort_seen": "high", "tools": false, "answer_valid": false, "completed": false`. The approved 28-call budget is exhausted. Two Codex config refusals occurred before transmission and were separately reproduced against loopback.

## Boundary

The approved native-control amendment covers sealed synthetic packets on this Mac. The receipts record process invocation and CLI evidence. For Claude and Gemini effort is bound by the selected native controls. No project review was sent. No production activation or milestone close is recorded.

## Open questions

Gemini Flash returned a malformed or missing verdict. The runner recorded the refusal and did not retain the invalid answer. A further same-packet verification call requires owner authorization.

## Refactoring review

The standalone campaign reuses the canonical frozen packet, native recipes, Kimi and Gemini profile builders, and verdict validation. The capture of invalid synthetic answers is a remaining verification improvement.
