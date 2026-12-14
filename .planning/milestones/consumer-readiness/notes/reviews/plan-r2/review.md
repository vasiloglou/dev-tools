No digest differs: all seven files match the brief's SHA-256 values, and HEAD is `412b7b04ec1b`. I read source and ran only `shasum`, `git` reads and `grep`; I ran no project code, tests or probes. Below, `plan` is `notes/consumer-readiness-plan.md`, `spec` is `notes/phase-1-spec.md`, `corpus` is `notes/phase-1-corpus/README.md` and `key` is `notes/phase-1-answers.json`.

## 1. Findings

Each finding is labelled with the claim it tests and a suggested class. F3, F5, F6 and F7 concern text added by the round 1 repair; the rest concern text round 1 left unchanged.

F1. **Hardening, plan level (C1).** plan:78 says each phase depends on its predecessor's verified record and that no private import supplies a prerequisite. plan:94 says G2 stays pending without an approved real inventory, and `notes/auto-intake.md` (Authority) records that private consumer access and historical replay are not selected.
- Consequence: under `auto=true` the run either halts at phase 2 for phases 3 to 6, or starts phase 3 with G2 pending against an unaudited baseline. The plan supports both readings.
- Reproduce: read the cited lines. The plan needs one sentence saying which, for example a fixture method gate that unblocks phase 3 and a real-roster claim that blocks close.

F2. **Completeness, plan level (C4).** G7 (plan:170) requires "Reconcile the frozen audit against the final release candidate", and predicate 6 (plan:14) retains "the final audit reconciliation". The plan does not say what is compared, whether consumers are read a second time under a new authorization, or what counts as reconciled. The `dvt-close` line (plan:173) has only `parity` and `index` requirements.
- Consequence: the close can be recorded with both requirements exited 0 and no reconciliation behind it.
- Reproduce: read only.

F3. **Hardening (C2).** A linked Codex checkout has no way out of `unknown`. spec:131 reports capture `unknown` "until effective sources are established", but spec:74 reads only files under the project, and no flag or input establishes them. plan:112 then turns "unknown inherited capture" into a startup line.
- Consequence: exit 0 is unreachable in any linked Codex worktree, and after phase 5 every session there prints a drift line. This milestone's own checkout is that case (`notes/auto-intake.md`, Readiness and Capture setup).
- G5 (plan:165) measures only healthy and drift, so this state is never timed or keyed. corpus:42 (C26) keys the dead end without an exit.
- Reproduce: read only.

F4. **Completeness (C2, C3).** An explicitly disabled client is an existing recorded choice (`skills/workflow-routing/scripts/setup.py`:29), but the envelope's `delivery` values are `plugin`, `sync`, `mixed`, `source` or `unknown` (spec:99). The resolver raises `Conflict` for that client (`setup.py`:258-262), and spec:75 maps `Conflict` to exit 1 with `select_workflow`.
- Consequence: a client the owner switched off is reported as a gap with advice to select a workflow that is already selected. plan:94 requires "inapplicable" to be recorded separately, but the report cannot emit it.
- No corpus case covers it. Reproduce: read only.

F5. **Completeness (C2).** The key's C2 (key:17-22) names only `capture: unknown`. corpus:5 says to remove `--delivery-root` together with the inspection flag. Under the spec, that also makes other rows unknown:
- `attribution` in plugin cases, because "Absent grant or mismatch yields unknown" (spec:78, spec:128).
- `comparison` in the phase workflow, because local trial policy is read only with `--inspect-local` (spec:80, spec:129).
- The provider may also be unresolved, because enablement is a private read (spec:76).
- Consequence: an implementation that keeps `attribution` configured by treating the inspector as the delivery scores correct. That is the failure round 1 F3 named.
- Reproduce: read only.

F6. **Hardening, plan level (C4).** plan:112 says "Missing, stale or revoked permission" produces one actionable line, and silence requires current permission. The permission is local to each developer's client, and no recorded local decline is defined.
- Consequence: an owner or teammate who declines automatic inspection gets a line at every session start, against predicate 4 (plan:12) and R5 (plan:139). G5 has no case for it.
- Reproduce: read only.

F7. **Completeness.** plan:3 and spec:7 send the reader to `../README.md` for "current review status and digests". That file was not touched by `412b7b04`.
- It lists the round 0 digests `99a04ced…` and `2ddfa5b4…` (README:9-10), says `auto=false` (README:3) and says "No reviewer has run" (README:16).
- spec:217 says "No corpus, reviewer opinion or answer key is claimed here", while the same commit adds both files and this brief hashes them.
- Consequence: an owner who checks the linked digests with `shasum` gets a mismatch on both artifacts, and cannot tell whether the committed key is the proposed instrument.
- Reproduce: `shasum -a 256` on the plan and spec against README:9-10; `git show --stat 412b7b04`.

F8. **Completeness (C2, C3).** Three states the spec names have no keyed case.
- A handler pair whose observer path lies outside the supplied delivery root, for example a removed earlier version (the state `notes/auto-intake.md`, Capture setup, records). spec:78 gives `unknown`; spec:127 "mismatched" reads as `broken`.
- An explicit `project_rules: false`.
- A sync `declined` list. spec:135 keeps the last two as "legacy intent" without giving their `intent`, `setup` and `evidence` values.
- Consequence: the exit is 1 either way, but two scorers emit different rows. Read only.

F9. **Hardening.** spec:70 and corpus:10 invoke bare `python3`. `skills/commit-checks/scripts/install.py`:6-8 exits 2 below Python 3.11, and the shipped convention is the launcher (`skills/commit-checks/SKILL.md`:13).
- Consequence: on a host whose `python3` is older, every corpus case scores exit 2, the same code as unsafe input.
- Reproduce: read only.

## 2. Checked and found true

- **Round 1 repairs.** All sixteen are present in the bytes. The nine classed blocking are repaired in substance.
  - The restricted route path (spec:76) is implementable: `saved_route` and `project_workflow` read no provider settings (`setup.py`:194-224, :271-321), while `provider_settings` does (:135-170).
  - The plugin bundle carries no coders scripts (`install.py`:80-96), so the delivery-root rule is needed.
  - `Conflict` maps to exit 1, matching key C25.
- **Grace boundary.** `ontology_admission.py`:204-213 compares UTC dates and expires only when `valid_until < today`. Key C7 (broken) and C8 (configured) agree with it.
- **Reachability.** Base-before-checkout precedence and the decline reader match `check.py`:294-318 and key C13 and C14.
- **Legacy contracts.** The empty doctor list with exit 0 and readiness exits 0, 1 and 2 match `install.py`:167-192. Every function the spec reuses exists, with the stated `install()` signature.
- **Selectors.** Every existing `-k` selector in spec:186-188 resolves to a test, including the added `phase_entry_uses_custom_commit_checks_destination`. Only `feature_instructions` is new.
- **Pins.** The runner, catalog and workflow digests equal the values in `ci_local.sh`:42-43, `plugin_parity.py`:91 and :94. The catalog locks `skills/commit-checks/SKILL.md` per provider, so spec:139's refresh is required.
- **Native lines.** `dvt-close` and `dvt-verification` have exactly the keys `phase_verification.py`:39 and :532 require. The final `dvt-decision` in `auto-intake.md` binds the current plan digest and is the delegation note, not a ruling (`milestone_state.py`:530-546).
- **Stop rule.** plan:153 matches `review-convergence.md`:18-19 and :129, and is stated before round two.
- **Other.** dev-tools' ownership grace runs to 9999-12-31, so it cannot lapse mid-milestone. The seven proposed test homes in plan:168 exist. The key's invariants (nine rows at exits 0 and 1, none at 2, no verified rows) match the spec.

## 3. Could not check

- **Issue #142 and its assessment.** No local copy exists, so "five feature groups and seven proposals" is confirmed only against the plan's own citations.
- **Baseline observations** (plan:36-47), including the gnd-public figures: they need project code to run.
- **Client behaviour.** I could not check whether either client offers a session-start event, whether Codex exposes effective hook sources to a passive reader, or whether p95 of 300 ms is attainable. These need external documentation and live runs.
- **Tests.** None were run.

The plan-level changes are F1, F2 and the plan:112 sentences behind F3 and F6. F4, F5, F8 and F9 can be settled at the phase 1 owner gate, and F7 is a bindings refresh. None reopens the round 1 design.

VERDICT: CHANGES_REQUESTED
