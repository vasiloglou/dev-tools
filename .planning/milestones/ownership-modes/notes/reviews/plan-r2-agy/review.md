### Findings

No remaining concrete blockers to implementability or contradictions in the proposed behavior.

- **Implementation note (non-blocking):** `.planning/milestones/ownership-modes/notes/phase-1-spec.md:38,64` keeps the snapshot verifier unchanged while requiring `ontology_admission.py` to classify stale evidence and well-formed ruling digest mismatches as ownership failures, malformed review JSON and invalid schema as control errors, and never broadly catch `ValueError`. Because `skills/components/scripts/ontology_admission.py:101,205-206` delegates those checks to `ontology_snapshot.py`, validate review JSON/schema before delegating or confirm `ontology_snapshot.py`'s exact exceptions during implementation.

### Verified

- **Release sequencing:** `.planning/milestones/ownership-modes/notes/ownership-modes-plan.md:21,39,45` and `.planning/milestones/ownership-modes/notes/phase-1-spec.md:72,78,93,100` keep the live policy unchanged through Phase 1, rehearse `policy/2` in a disposable fixture, verify pre-upgrade reader refusal, and defer reader upgrade and live switching post-release.
- **Error classification & cache:** `.planning/milestones/ownership-modes/notes/phase-1-spec.md:55-56,62-66` separates ownership failures from control/infrastructure errors, rejects duplicate keys before dispatch and top-level `valid_until` (including `null`) across all `policy/2` modes, validates all supplied field shapes even in `disabled`, checks installation integrity before missing-scope advisory warnings, and preserves `verified.json` cache shape (`skills/components/scripts/ontology_admission.py:150-163`).
- **Stale warnings & deferred confirmation:** `.planning/milestones/ownership-modes/notes/phase-1-spec.md:57-58,70` emits stderr warnings only on `start`, reads only `current_warning` on `reuse=True` (suppressing stale warnings after mode/coverage changes), never warns on `confirm`, and binds deferred `policy/2` authorization under both defer flags to committed revision and `policy_sha256` while preserving legacy `grace/1` (`skills/components/scripts/ontology_admission.py:249-273,307`).
- **Test coverage & claims:** `.planning/milestones/ownership-modes/notes/phase-1-spec.md:88-100` covers both claims: distinct outcomes across `required`/`advisory`/`disabled` with ordinary gate refusals under both advisory and disabled, `json`/`md` wrapper flows (`setup`, `init`, `activate`), control and publication failures, verified snapshot lookup and cache-downgrade behavior, and pending recovery plus re-enforcement across both plugin families and synced scripts.

### Could not check

- Files omitted from the packet: `skills/components/scripts/ontology_snapshot.py`, `skills/phase/process-phase/scripts/phase_tool.py`, milestone/phase skill markdown files, `docs/`, round-1 review, and other referenced test suites (`test_plugins.py`, `test_sync.py`, `test_phase_branches.py`, `test_own_index.py`, `test_ci_local.py`).

VERDICT: APPROVE
