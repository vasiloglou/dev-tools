# Review of the amended duplication-audit plan and phase-1 spec (plan-r2)

Both files match the SHA-256 values in the brief, and HEAD is `1e6c39f7a276`. The four receipt digests listed in spec lines 86–89 also match the files on disk. I only read files: I edited nothing, and I did not open `plan-r2/review.md` or `FINDINGS.md`. Every finding below comes from reading the code. I built no fixtures and ran no tests.

**What happened to round one's findings:**
- **Fixed:** F2 (the plan check is now wired into the `plan_approved` gate), F3 (the base is now recorded at `tests_approved`), F5 (a temporary integration branch), F7 (case G now uses `check --plan`) and F9 (receipts pinned by digest).
- **Partly fixed:** F1 (the new `wave-start` command conflicts with a rule in `implement.md`), F4 (the init command is unnamed and the `gaps_found` case is unresolved), F6 (D1 overclaims) and F8 (`none` and JSON `null` are both used).

## 1. Findings

**F1 (blocking): a plan can't reuse code that an earlier wave of the same phase adds.**
- **Where:** spec line 42 (step 3), lines 43, 64 (case C) and 66 (case E); `phase_tool.py:183-190` (`gaps_found → plan_approved`).
- **What's wrong:** Candidates are resolved in the base tree, which is HEAD at `tests_approved`. Every plan of a phase is written before any of it is implemented. So when a wave-2 plan reuses a function that plan 01 (wave 1) adds, the candidate isn't in the base tree and the check fails with "missing file". The only way through is `null` with "new because", which records a reuse as a new implementation. Gap-closure plans written after `gaps_found` can't cite the phase's own implemented code either.
- **Consequence:** A correct plan exits 1, or its author has to write false evidence that phase 2 would then read.
- **Reproduce:** by reading only. Build a two-plan fixture where 01-02 has `capability: {...,"candidate":"<file added by 01-01>","line":N,"verdict":"reuses"}`.

**F2 (blocking for upgrades): the grandfathering rule contradicts itself for a phase at `gaps_found`.**
- **Where:** spec line 44, "At plan_approved and later … remains grandfathered" against "New plan approval always requires the contract"; spec line 53 (D4).
- **What's wrong:** A phase approved before the upgrade that went to `gaps_found` has to pass `plan_approved` again. STATE keeps only the current status, so the tool can't tell "previously approved" from "new approval".
- **Consequence:** Two implementers would ship opposite exits for the same `advance --to plan_approved`: 0 under the first rule, 1 under the second.

**F3 (blocking for phase 3): `implement.md` lets later-wave tasks start early, which `wave-start` would refuse.**
- **Where:** `references/implement.md:21` ("single tasks of later plans whose inputs already exist" may run as tracks before their wave); plan lines 40 and 73.
- **What's wrong:** `wave-start NN W` refuses wave W unless the earlier waves have audit evidence. Plan line 73 says "all documented dispatch paths … must invoke wave-start first". The early-start path dispatches a single task, not a wave, and P3.2 doesn't say whether this permission is removed or reconciled.
- **Consequence:** Either `wave-start` refuses a documented practice, or that practice builds on unaudited earlier-wave code. Issue 74 says the per-wave audit exists to prevent exactly that.

**F4 (hardening, needs the owner): a DEC override could waive the new refusals.**
- **Where:** spec line 44 (step 5); `phase_tool.py:2238-2241` and the `plan_approved` row of `ARTIFACTS` (line 205).
- **What's wrong:** `--override DEC-NNN` waives every problem whose text starts with `missing artifact: `. The spec doesn't say what prefix the new problems (missing contract, rows, empty inventory) are reported with. Today an empty inventory is already reported as the waivable `missing artifact: NN-MM-PLAN.md`.
- **Consequence:** If the missing contract is reported as a missing artifact, `advance --to plan_approved --override DEC-001` skips proposal 1. If "refuse an empty inventory" becomes a hard problem instead, a documented override that works today stops working.

**F5 (hardening): the pinned base commit may stop existing.**
- **Where:** spec lines 42 and 44 (`base_commit`, "read candidate lines … in the recorded tree"); plan line 73 ("completed phases remain readable").
- **What's wrong:** After a squash merge or rebase of the phase branch, followed by deleting the branch or running gc, `base_commit` can become unreachable. The spec turns an unavailable base into a diagnostic.
- **Consequence:** A later `check --plan` of a completed phase that adopted the contract exits 1, which breaks the "remain readable" promise. I reasoned this from the text and did not reproduce it.

**F6 (completeness, left over from round-one F8): `none` and JSON `null` are both used.**
- **Where:** spec line 41 requires JSON `null` with no `line`, but D2 (line 51) and case E (line 65) say `none`.
- **Consequence:** Two people could write case E fixtures with `"candidate":"none"` and `"candidate":null` and expect different exits.
- **Style, no observable consequence:** the Plan verdict is `moves` (spec line 41), while the phase-2 reviewer's verdict is `move` (plan line 28).

**F7 (completeness, left over from round-one F4): parts of the upgrade path are named but not defined.**
- **Where:** spec line 44 and case G (line 67).
- **What's wrong:**
  - "A documented initialization command" for phases already at `tests_approved` has no name. Plan §10 names only `wave-start` and `check --dedup`.
  - The rule for recovering from an interrupted write is handed to "the phase 1 tests" instead of being stated.
  - "Committed by the implementation boundary" doesn't name which command checks it.
- **Consequence:** Case G's "initialization and interrupted retry" has no command and no expected exit that the owner could rule on at the gate.

**F8 (completeness, left over from round-one F6): D1 promises more than step 1 delivers.**
- **Where:** D1 (line 50) says "An omitted new module exits 1 at Plan".
- **What's wrong:** Step 1 (line 40) gives automatic coverage only to Python modules under the configured source roots (`package_dir` and `extra_source_dirs`). Case C's "non-definition line exits 1" also holds only for Python, because step 3 accepts any readable non-Python location.
- **Consequence:** A TypeScript module left out of `adds` passes Plan and is first caught in phase 2. Someone ruling on D1 as written would expect it to fail at Plan.

**F9 (needs the owner): when commits land for a single-plan wave.**
- **Where:** plan line 73 ("integrated wave as the pre-commit boundary … preserving task commits on isolated tracks") and line 40; `implement.md:201`.
- **What's wrong:** A single-plan wave with no tracks commits each task straight onto the phase branch, before its audit. Issue 74 proposal 2 says the audit comes "before commit".
- **Consequence:** The plan doesn't say whether single-plan waves also go through a temporary integration branch. Until it does, the phase-3 rehearsal for "a clean single-plan wave" has no defined order of commit and audit.

**F10 (style):** Case G (spec line 67) says a pre-adoption plan is "accepted", while plan line 64 says it "retains its result". An old plan can fail `check --plan` today (`plan.md:28`), so "retains" is the property worth testing.

## 2. Checked and found true

- **Every phase passes through `tests_approved`.** `TRANSITIONS` (`phase_tool.py:183-190`) is linear, and `activate` resets the status to `not_started` (line 2455). So recording the base there is well defined (round-one F3).
- **`advance --to plan_approved` checks no plan evidence today.** `gate_problems` (lines 2182-2215) never calls `check_plan_reuse`. P1.2 and spec step 5 now cover this, and case G tests a direct advance (round-one F2).
- **The function signatures match.** `check_doc_file` and `check_plan_reuse` have the signatures the spec gives (lines 973, 989). `phase_plans` exists (line 1118).
- **The task-id form matches the template.** The spec's `01-01-T1` matches `templates/PLAN.md`'s `{{PHASE}}-01-T1`. `parse_plan`'s field regex accepts `- **adds:** [...]`.
- **Source roots can be configured.** The index settings carry `package_dir` and `extra_source_dirs`.
- **Tracks merge by cherry-pick** (`implement.md:21`). The temporary integration branch in plan line 40 now names the diff that gets reviewed (round-one F5).
- **Issue 74 is still open,** and its four proposals map to plan §1. Proposal 3's `check --dedup NN-MM` and its `advance --to implemented` requirement are carried in P3.1 and §10.
- **References line up.** There are seven standing rules in `CONTRIBUTING.md`, and the spec discharges each by name. `docs/phase.html` and `docs/components.html` exist.
- **The notes and receipts are still untracked.** The spec now says so (lines 84-89), and its receipt digests are correct (round-one F9).

## 3. Not checked

- No fixtures or tests: the brief allows reading only, and all of the above comes from reading the code.
- Whether a synced phase-only install receives `review_tool.py`, and whether Claude Code and Codex resolve the same paths. The plan already makes both phase checks.
- Whether downstream projects squash-merge phase branches (F5 depends on it).

## Decisions the owner needs to make before execution

1. **Plan §10:** using the integrated wave as the pre-commit boundary, and whether single-plan waves follow the same rule (F9).
2. **Plan §10:** adopting the contract prospectively, and grandfathering phases that re-enter `plan_approved` from `gaps_found` (F2).
3. **Plan §10:** the empty-inventory treatment, and whether a DEC override can waive any of the new refusals (F4).
4. **Plan §10:** making `wave-start` mandatory, accepting the stated limit that nothing outside the workflow is prevented, and whether early starts of later-wave tasks survive (F3).
5. **Plan line 75:** the non-Python fallback, with D1 restated to match it (F8).
6. **Spec D1–D4.** For D3, add how a plan cites code that an earlier wave of the same phase adds or will add, and how a gap-closure plan cites the phase's own code (F1). Also say whether `base_commit` has to stay reachable after the phase merges (F5).
7. **Name the initialization command and the interrupted-write recovery rule** before the phase-1 gate (F7).

VERDICT: CHANGES_REQUESTED
