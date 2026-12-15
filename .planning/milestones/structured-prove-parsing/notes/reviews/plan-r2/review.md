### Findings

1. **Contradictory C2 competing-table decision matrix** (`.planning/milestones/structured-prove-parsing/notes/structured-prove-parsing-plan.md`, L14, L39, L52; `phase-1-spec.md`, L68). Plan §4 (L52) combines incompatible rules for two visible method tables:
   - `CONTEXT.md` with `fault_plan_EXP-001-a: <64hex>` (or `challenge_replays: propose`) and no `challenge:` key is "selected" (exit 1), yet implicitly advisory (preserve legacy exit 0).
   - Registered trials with none of those four CONTEXT selectors (or only `prove_format: 2` in `PROVE.md`) match both "retain the first visible table" and "implicit advisory... flag ambiguity in notes and issue no support".
   - Explicit `challenge: advisory` rejecting competing tables as structural errors (implying exit 1 per L39) conflicts with non-blocking advisory reporting (L14; `phase-1-spec.md` L68) without explicit breaking-change scope.

2. **Broken-key-quote recovery fails on quoted values** (`structured-prove-parsing-plan.md`, L39; `phase-1-spec.md`, L67). Plan §2 (L39) delegates priority/recovery to the phase 1 draft, where §6.5 (L67) runs "Try a complete quoted token first" before line-end recovery. On `"fault_plan_EXP-001-a: "0123...<64hex>"` under `challenge: advisory`, the value's opening `"` closes the key token, bypassing recovery and causing a global document error (exit 1) instead of a trial-local pin error.

3. **Prefix-reservation gap and unregistered-ID ambiguity** (`phase-1-spec.md`, L66–L67, L88, L90; `structured-prove-parsing-plan.md`, L39). Reserving `inheritance_` only when followed by `EXP` plus `-`, digit, or end-of-key (L66) silently ignores `inheritance_EXP_001-a: <64hex>`, contradicting T3 (L88, vary separator) and T5 (L90, inherited typos). For a syntactically valid unregistered key (`fault_plan_EXP-001-b: <64hex>` when only `EXP-001-a` is registered), §6.5 (L67) also leaves unclear whether `EXP-001-a`'s proposals are suppressed.

4. **Missing falsifiable gates in pre-C1 integration and C2** (`structured-prove-parsing-plan.md`, L19, L49, L52, L83, L87). Pre-C1 integration (L49) runs `BUILD`, `INDEX`, `PARITY`, and `WAVE` but omits `FOCUS` (L83) and `MUTATIONS` (L87) despite parity-check conflicts (L19). C2 (L52) cites `facts` and standalone challenge mode without exit criteria and states unconditional exits ("unsupported trial ... exits 1"; "single valid table exits 0") without mode or premise preconditions.

### Verified
- Plan SHA-256 matches `phase-1-spec.md` L9.
- C1–C3 ordering has no dependency on a later phase; `AUDIT` and stdlib/no-regex enforcement are staged across C1–C3.

### Could Not Check (Limitations)
- Repository code (`phase_tool.py`, lending adapter, `devtools/ci_local.sh parity`, test suites), git revisions (`d7864913`, `abfbdc00`), `dvt-close` schema, and `trials.md` were not in the packet.

VERDICT: CHANGES_REQUESTED
