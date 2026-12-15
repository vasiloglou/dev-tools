The three-phase structure is viable in outline, but decision-boundary contradictions and missing falsifiable gates prevent approval.

**Findings**

1. **Contradictory severity for malformed/duplicate pins vs. advisory isolation** (`structured-prove-parsing-plan.md:39`; `phase-1-spec.md:65,67-68,77,87,89`). Plan §2 preserves advisory exit only for missing/invalid *trial evidence*, while Phase 1 §6.6 and D2 extend this to trial-local pin errors. Yet §6.3, §6.6, D2, and T2 mandate exit 1 for duplicate selectors, malformed quoting, and invalid document syntax, and §6.5 suppresses *all* proposals on document-structure errors. This contradicts §6.5 and T4, where `"fault_plan_EXP-001-a: <sha>` (missing closing quote before `:`) alongside a valid pin and a second valid trial must still emit proposals for the second trial. T4 omits an expected exit code, leaves unclosed-quote recovery unspecified, and never distinguishes a "duplicate selector" (always exit 1) from a "trial-local pin error" for duplicate `fault_plan_EXP-001-a`.

2. **Over-broad `inheritance_` reservation and unspecified cross-role keys** (`phase-1-spec.md:65-66,78`). D3 targets "trial-shaped" suffixes, but §6.4 reserves any `inheritance_` suffix starting with `EXP` case-insensitively "including missing separators," rejecting ordinary metadata such as `inheritance_expected: keep` or `inheritance_explanation: note`. §6.3 also leaves misplaced controlled keys (e.g., `prove_format: 2` in `CONTEXT.md`, `challenge: required` in `PROVE.md`) unspecified.

3. **Unenforced single-consumer, single-pass, and C2 gates** (`structured-prove-parsing-plan.md:11,50,61,63,79-87`; `phase-1-spec.md:70,93`). Plan §0 requires one tokenization per document per invocation and shared parsing across Prove consumers, yet Phase 1 only "inspects" registration and close (`:70`) without a T1–T8 test, and T8 (`:93`) audits only the new parser inventory—not public entry points—for single-pass execution or removal of displaced readers. Plan §4 C2 (`:50`) lacks a regex-audit exit gate and leaves unselected multi-table behavior undefined.

4. **Version-bump and `main`-integration conflict breaks phase boundaries** (`structured-prove-parsing-plan.md:15,19,45,51,79-87`; `phase-1-spec.md:28,95`). Both `main` (`abfbdc00`) and PR #163 claim `0.2.33` and conflict in component records, parity checks, and digests (`plan:19`). Plan C3 (`:51`) defers integration and proposed-version recording, contradicting Phase 1's per-phase `release_plugins.py bump` (`:28`) and reachability test "against the real base" (`:95`). Plan §9 (`:79-87`) also omits any falsifiable gate verifying `main`'s wave-override preservation (`plan:51`).

**Verified**
Phase 1 provenance SHA-256 (`phase-1-spec.md:9`) matches the supplied plan digest (`95a84502...`); both drafts consistently require stdlib-only, regex-free parsing and immutable evidence.

**Limitations**
Only the two `.planning/milestones/structured-prove-parsing/notes/` drafts were supplied; `phase_tool.py`, `routing.setup`, existing tests, `CONTRIBUTING.md`, `.devtools/project.md`, PR #163, and `main` (`abfbdc00`) could not be inspected.

VERDICT: CHANGES_REQUESTED
