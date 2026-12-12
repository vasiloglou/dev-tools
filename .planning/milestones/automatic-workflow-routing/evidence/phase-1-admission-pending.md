# Phase 1 admission pending

Owner scope: phase 1 of automatic workflow routing. The [phase spec owner gate](../notes/phase-1-spec.md#owner-gate) is approved.

The implementation worktree is on `codex/automatic-workflow-routing` at the approved base `11efc328170f0e27810aa8da9ad9e56aa326ef58`. The installed dvtm 0.1.88 phase-readiness inspector exited 0 in that checkout. Ontology admission used the installed dvtm 0.1.88 `skills/components/scripts/ontology_admission.py` with Python 3.12 and `--root . --kind phase --target automatic-workflow-routing/phase-01 start`. The command exited 3 and the status query confirmed the same pending request:

```json
{"action":"start","id":"3e7cb846565854bbcc18de22450f3b45628f5b274ff92d4245e072617f550d43","kind":"phase","next":"repair the owner policy, source or review inputs and resume this target","reason":"new mapping has an unknown endpoint or stale evidence: components.ontology","status":"pending","target":"automatic-workflow-routing/phase-01"}
```

The committed `components.ontology` mapping cites `skills/components/scripts/ontology_admission.py` with SHA-256 `50896035a5f70d8fde525818a6853599ba9ff995259f9e918088a65196dc54bc`, which exactly matches the source at `7d1fe956`. The pinned source has SHA-256 `752af301bc57de8b44b561b2182466772a0573fbb939aba798fd3ae99787073c`. The snapshot verifier compares the evidence locator to the whole source file digest. This is an existing baseline evidence mismatch, before any phase implementation. The current remote main still points to the pinned base.

Resolve the committed ontology evidence through its independent review contract, or obtain a separate owner ruling for a time-limited grace policy. Resume the existing target rather than allocate a new start request. No corpus, product implementation, generated distribution or change to the repository's admission policy has been made.
