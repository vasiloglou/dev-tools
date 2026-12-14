No digest differs: all five files match the brief's SHA-256 values, and HEAD is `f1b498de7c8d`. I read source only; I ran no project code, tests or probes. Below, `plan` is `notes/consumer-readiness-plan.md` and `spec` is `notes/phase-1-spec.md`.

## 1. Findings

F1. **Blocking (C1).** plan:92 has phase 2 "Run the doctor on each accessible entry with a trusted release", but plan:139 says no release or merge is authorized, and `.devtools/project.md`:12-14 and :119-124 keep tagging with the owner outside `auto=true`. The doctor exists only on this branch after phase 1, and plan:164 speaks of a "final release candidate". Consequence: G2 cannot be met as written, or an untagged build is recorded as a release and `inspector_version` names a version that was never published. Reproduce: read the cited lines; `git tag --list 'plugins-v0.2.1*'` ends at `plugins-v0.2.14`.

F2. **Blocking (C2).** spec:75 and spec:93 resolve the route through "one trusted routing implementation", while spec:36, spec:76, D2 (spec:138) and T6 (spec:154) forbid local client reads without `--inspect-local`. That resolver reads `.claude/settings.json`, `.claude/settings.local.json` and `.codex/config.toml` for any plugin-delivered client (`skills/workflow-routing/scripts/setup.py`:135-170, reached from :250-268 via :234-247 and from `skills/commit-checks/scripts/check.py`:58-71, :111). Consequence: the default run either reads a private local settings file, so T6 fails, or cannot resolve a provider and every plugin project exits 1. Read only.

F3. **Blocking (C2).** For plugin delivery, the `capture` row's "delivered observer" (spec:123) and the `attribution` row's "tooling in the selected delivery" (spec:124) cannot be observed under the spec's own rules. spec:75 says the invoking installation is evidence of the inspector only, and spec:76 forbids the client home. The project-side bundle carries no coders scripts (`skills/commit-checks/scripts/install.py`:80-96), and the capture handler points at a script in the client's plugin directory (`skills/coders/SKILL.md`:80-87). Consequence: exit 0 is unreachable for plugin delivery, or reached only by treating the inspector as the delivery; T1/T8 "both isolated builds yield 0" (spec:149, :156) has no keyable answer. Read only.

F4. **Blocking, plan level (C2, C4).** plan:74 makes diagnosis automatic at the first trusted event, and plan:106 with G5 (plan:159) require silence on a healthy project. The spec makes `capture` and `comparison` `unknown`, exit 1, unless the owner passes `--inspect-local` for that checkout (spec:127, :138), and the report also needs `--target` (spec:73). Consequence: the startup check is never silent, or it skips those rows and stays silent while mandatory capture is missing. The plan does not say what "healthy" is computed from at startup or who authorizes automatic local reads. Read only.

F5. **Completeness (C1, C3).** Exit 0 is not reachable for a real project before phase 3. D3 (spec:139) exits 1 for any optional feature without a recorded choice; only ownership-disabled and a reachability decline count (spec:119, :122); the choice format is deferred (spec:109).
- A milestone project needs an active phase with an approved trial track to pass `comparison` (spec:125, :127), so it flips to exit 1 between phases.
- Two existing explicit choices are unaddressed: `project_rules: false` (`check.py`:176-179) and the top-level `declined` list in `.devtools.toml` (`devtools/sync.py`:20, :772-787). plan:70 covers only an "omitted" unit, while plan:12 promises sync installations "retain their choices".
- Consequence: dev-tools itself (plan:47, unconfigured project rules) and every audited consumer exit 1, and G1's "healthy" input exists only as a fixture. Read only.

F6. **Completeness (C2).** The row schema is not closed.
- `intent` has no stated source per feature (spec:109; the example at spec:106 implies one for `hook` only).
- No positive evidence token exists for a current ownership policy or enabled reachability (spec:111, :119, :122).
- Six fields cannot carry required, advisory or grace, though O3 (spec:22) requires them separate.
- Grace expiry depends on the clock (`skills/components/scripts/ontology_admission.py`:204-213) against "deterministic exits" (spec:15).
- Consequence: the independent key of spec:145 and the corpus of D5 cannot be built, and two implementers will emit different rows. Read only.

F7. **Completeness (C2).** The split between exit 1 and exit 2 for route problems is undefined. spec:75 and T2 (spec:150) give 1 for an unresolved provider or no route, T6 (spec:154) gives 2 for "ambiguous authoritative routes", and T1 (spec:149) gives 0 for "mixed provider". The resolver raises one `Conflict` class for all of these (`setup.py`:208, :240, :300, :320), and its own CLI maps `Conflict` to exit 1 (`setup.py`:1264-1269). Consequence: a project with both histories gets exit 2 and no report, although the remedy is the guided `select_workflow`; two readers disagree on the same evidence, which plan §0 rule 4 exists to prevent. Read only.

F8. **Completeness (C2, consumer case).** spec:74 reads only files under the project, and spec:127 turns "no declaration in the selected location" into `missing`. In a linked worktree Codex can load capture hooks from the main checkout (`skills/coders/SKILL.md`:86); this milestone's own `notes/auto-intake.md` records exactly that state. Consequence: the report says `missing` with `review_capture`, and following it adds a duplicate producer, against `skills/coders/SKILL.md`:89. plan:86 (P1B) omits linked worktrees. Read only.

F9. **Completeness (C3, C4).** R4 (plan:132) tests "an invalid intermediate commit repaired later" without stating the expected verdict. `CONTRIBUTING.md`:20-21 keeps the earlier failing commit visible, and records are never edited, so the answer decides whether a consumer must rewrite history. The gate rows also omit criteria the phases name:
- G4 (plan:158) has no observation for earlier records staying readable, roadmap completion, the synced record format, deletions or policy removal, or the hand-off recheck (plan:102).
- G3 (plan:157) has none for retained legacy choices, downgrade or interrupted migration (plan:98).
- Consequence: a phase can record its gate as exited 0 without them. Read only.

F10. **Completeness (C4).** P2C (plan:92) allows "verified complete for the stated window", but no predicate defines it. The shipped reader hard-codes `"project_history_completeness": "unknown"` (`skills/coders/scripts/usage_accounting.py`:502), and G2 (plan:156) tests only "partial". Consequence: an unfalsifiable status can reach the private table and the sanitized issue attachment. Read only.

F11. **Completeness (C1).** plan:72 requires reporting bypass exposure and "a functioning PR check", and plan:92 and plan:106 name CI evidence and integration, but none of the nine rows (spec:115-125) covers a PR check. Consequence: the report exits 0 for a checkout whose commits can bypass the hook unchecked. Read only.

F12. **Completeness (C1, C2).** D1 (spec:137) says "A caller must still request deep verification", and plan:66 says "Deep audit adds fresh verdicts". No phase ships an owner-invocable deep verification; phase 2 is a one-time audit of a roster. Consequence: after close an owner can tell what is configured, not what works, which is the plan's goal (plan:5). Read only.

F13. **Hardening (C3).** Only phase 1 names a residual (plan:88). The installed check "checks recorded outcomes, not the truth of a manually reported observation" (`skills/milestone/process-phase/references/verification-selection.md`:28-29), and O6 (plan:58) calls unsigned claims weak. Consequence: a hand-written, well-formed attestation replays; phase 4 should name that as a residual.

F14. **Hardening (C4).** The plan does not say whether dev-tools adopts the phase 4 policy inside this milestone. The released 0.2.14 workflow, not the branch, writes the phase 5, phase 6 and close records (`.devtools/project.md`:12-14). Consequence: if adopted, this branch's own range check can refuse its later records.

F15. **Hardening (C4).** Three selection gaps in the spec:
- spec:131 says to update `CASE_SHA256` "only if the case catalog changes". The catalog's `documents` section locks `skills/commit-checks/SKILL.md` for both providers, so the change is certain, with pins at `devtools/ci_local.sh`:42-43 and `devtools/release_plugins.py`:211.
- The selection omits the phase tool's readiness consumer (`skills/phase/process-phase/scripts/phase_tool.py`:607, `tests/test_tools.py`:5559), although spec:73 edits the `--target` check that call passes through.
- No case has the inspector newer than the delivered unit, which is the normal state in phase 2.

F16. **Style.** plan:3 says `auto=false`, while `notes/auto-intake.md` records `auto=true` and ends with a `dvt-decision` bound to plan digest `99a04ced…`. Any repair to the plan needs that note renewed.

## 2. Checked and found true

- **Shape.** The plan has sections 0 to 10 as `start-milestone` requires, and the spec has sections 1 to 11 in the contract's order.
- **Sources.** All twelve cited prior records and all seventeen cited component ids exist. Receipt ids A to F in the spec match `component-search.json`.
- **Selections.** `dvt-close` has exactly the keys the parser requires (`skills/phase/process-phase/scripts/phase_verification.py`:532), and `dvt-verification` likewise (:39). Its commands contain no collection flag.
- **Named code.** Every function the spec reuses exists, and `install()` has the stated signature (`install.py`:195).
- **Legacy contracts.** By reading, the empty doctor list with exit 0 and readiness exits 0, 1 and 2 match the code. Reachability precedence matches `check.py`:294-318. The ownership modes match `ontology_admission.py`:70 and :204-218.
- **Tests and commands.** Every existing `-k` selector in spec:178-180 resolves to a test; only `feature_instructions` is new. The gate commands match `.devtools/project.md`; `changed --strict` and `coders_tool.py check --base` exist.
- **Pins.** The runner, catalog and workflow digests equal the pinned values. Both plugins are at 0.2.14, and the review ceiling is `high`.
- **Coverage, internally.** The obligations table cites requests 1 to 5 and proposals 1 to 7.

## 3. Could not check

- **Issue #142 and its assessment.** No local copy exists and the brief limits me to local material, so "five feature groups and seven proposals" is confirmed only against the plan's own citations.
- **Baseline observations** (plan:36-47), including the gnd-public figures and "38 of 38 modules": they need project code to run.
- **Client behaviour.** Whether either client offers a session-start event, and whether p95 of 300 ms is attainable, need external documentation and live runs.
- **Tests.** None were run.

VERDICT: CHANGES_REQUESTED
