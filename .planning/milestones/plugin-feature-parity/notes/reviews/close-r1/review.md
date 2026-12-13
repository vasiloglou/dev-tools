All 31 SHA-256 values in the brief match the files at `f2398ec6f938`; these are the bytes the brief names. Nothing was edited, staged or posted; the working tree is unchanged. This run started in plan mode with no way to submit a plan, so this review is the whole deliverable and no plan file was written.

## 1. Findings

No blocking finding. One hardening, three completeness, one style.

**F1 (hardening). The PR wiring check accepts workflow edits that switch the behavior step off.**
- **Where:** `devtools/plugin_parity.py:128-142` (`required_pr_step`); the claim it backs is `CONTRIBUTING.md:136-138`.
- **What is wrong:** the check reads only the trigger text, the phase job's `if:` and `continue-on-error:` lines, and the one step block. Three edits to `gates.yml` pass it unchanged:
  - `needs: [gates]` on the phase job. `gates` runs only on push, so by GitHub's documented default the phase job is skipped on every pull request (read from the documentation, not run on a hosted runner).
  - `defaults.run.shell` set to a no-op at workflow or job level.
  - An earlier step that overwrites `devtools/ci_local.sh`.
- **Consequence:** with any of these, `test_parity_wiring`, `bash devtools/ci_local.sh parity` and the release preflight still exit 0 while pull requests no longer run the installed-behavior check. The sentence "A disabled PR step or one that tolerates failure blocks the local and release checks too" is false for these forms. A release is still protected, because the preflight runs the gate directly.
- **Reproduce:** load `devtools/plugin_parity.py` with `runpy.run_path`, call `required_pr_step` on the workflow text with each edit applied. All three returned normally; `if: false`, step or job `continue-on-error`, `|| true`, a `paths:` filter, a step `shell:` and a block-scalar `run:` were refused.

**F2 (completeness). The sweep closes record 010's question on evidence it does not show.**
- **Where:** `notes/close-sweep.md:30` against `010-phase-9.md:484`.
- **What is wrong:** 010 asks close to verify "dry-run refusal boundaries and release coverage". The sweep's transcript (lines 66-218) holds one successful dry run and no test command, so no refusal was observed at close.
- **Consequence:** the owner ruling at 011 would rest on record 010's earlier run, not on a close observation.
- **Reproduce:** the claim holds on the bytes. At `f2398ec6`, `pytest tests/test_plugin_parity.py` gave 83 passed, and `pytest tests/test_ci_local.py tests/test_release_plugins.py -k "parity or behavior or preflight"` gave 54 passed, 11 deselected. Record 011 can cite such a run.

**F3 (completeness). Residuals have no single list with owners, and the largest one has no owner.**
- **Where:** `notes/close-sweep.md:38`; the plan requires "remaining risk owners" at `notes/plugin-feature-parity-plan.md:127`.
- **What is wrong:** nine of the ten rounds returned CHANGES_REQUESTED (only phase 8 approved). Thirty-seven of the 65 phase findings are classed blocking, and every repair landed after its only round. The sweep says "each with an empty problem list", which describes the helper's status, not the verdicts. It reports 132 unreviewed paths but names no owner or disposition for them.
- **Consequence:** the unreviewed bytes include all four milestone engines (`milestone_state.py`, `milestone_execution.py`, `milestone_tests.py`, `phase_verification.py`), `build_plugins.py`, `check.py`, `prompt.py`, and the repaired gate from `ba420efb` (14 files, +4253/-243). This round read the gate and its callers only. The other residuals are scattered across sweep rows; two have no owner (private capture needing live verification, unsigned public evidence).
- **Reproduce:** `review_tool.py status .planning/milestones/plugin-feature-parity/notes/reviews`, and the last `VERDICT:` line of each `review.md`.

**F4 (completeness). C4 holds only through the specs, not through "the phase records and sweep".**
- **Where:** `notes/close-sweep.md:19-30`; the plan's obligation map at `notes/plugin-feature-parity-plan.md:33-43`.
- **What is wrong:** records 002–010 and the sweep contain zero mentions of the inherited sources the plan names (O55.1, O55.3, O55.4, C6/C7, issue-132, issue-134, wave-adoption, the capture-hook, token-tracking and auto-workflow-gates closes, the forty deferred native Claude slots). They are harvested in the phase 1, 4, 5, 6, 7 and 8 specs. The sweep reconciles `comparison.md` by path counts only; its shared-skill table (lines 35-47) and capability table (lines 71-81) are not reconciled row by row.
- **Consequence:** a reader of the sweep cannot tell which carryover was discharged and which stays deferred. The forty native Claude slots, for example, remain deferred under rows 004 and 009 but are never named.
- **Reproduce:** grep those ids across `0*.md`, `notes/close-sweep.md` and `notes/phase-*-spec.md`.

**F5 (style). Two small inaccuracies with no observable consequence.**
- `README.md:36` lists phase 3 criteria as 3A–3C; record `004-phase-3.md:226` covers 3D.
- `notes/close-sweep.md:132` runs `"$CT"` without defining it. It is `coders_tool.py`; the installed dvtm copy reproduces the line.

## 2. What I checked and found true

**C1, union and no package exceptions**
- Both transitional maps in `devtools/plugin_inventory.json` are empty; 175 shared paths plus the manifest give 176.
- Recomputed tree counts match the sweep line for line: 0.1.96, `34a21502`, `origin/main`, `b868fec5` (168/168) and HEAD (176/176, 18 skills each, five agents, 46 template files).
- No path from any of the 37 release tags (including the older `dvt-phase` and `dvt-milestone` folders), `34a21502`, `origin/main`, `b868fec5` or `10decd40` is missing from either current package.
- A direct diff of the two packages shows only the namespace, the manifest description, the `process-phase` alias header and mode line, and its `openai.yaml` policy. Those are the declared intended differences.
- `34a21502` and the merge base differ only in the version file and two manifests.

**C3, the gates (run at `f2398ec6`)**
- `bash devtools/ci_local.sh parity` exited 0 with the sweep's digest `4aacfdd3…`. Three concurrent repeats also exited 0 with the same digest, so the intermittent Git errors did not appear.
- `build_plugins.py --check` and `--check --parity-base <merge base>` exited 0. The phase 1 comparator blob `bcc8860f` has the pinned SHA-256 and exited 0 when run from a file, as the PR job runs it.
- The gate compares each of 42 executables to a pinned two-signal answer in both installations, pins all 134 static files by digest, and requires the inventory to equal the case owners.
- The tests in F2 exercise the mutations the phase 9 ledger names (dead CLIs, hollow results, truncated guidance, one-sided change, single broken route, release refusal).
- `components_index.py --check --strict` exited 0; `release_plugins.py status` exited 1 with "0.2.14 is ready"; the coders check reported 19 commits, 0 refused; the entry-inventory smoke passed. Only `plugins-v0.2.0` exists as a 0.2 tag.

**C2, provider switch**
- Read from the gate, and exercised by the 12 dual cells. A transfer changes only `AGENTS.md`, the routing config and the receipt. The saved workflow is unchanged, the former provider and a stale transfer are refused, and nothing under `.planning` is touched.

**C4 and previous findings**
- Each of the ten records has exactly one commit. Every evidence hash matches the blob in that commit, with the sweep's counts (8, 48, 63, 50, 42, 43, 53, 56, 46, 49).
- Ledger ids match the finding ids in each verbatim review: 8 plan, 65 phase. All are marked reproduced; all are fixed except phase 1 F5, deferred and now covered by the empty-payload and hollow-result controls.
- The 84 test names I took from the ledgers exist in `tests/`.
- Each sweep row matches its record's open question. D1–D8 appear in the rulings.

## 3. What I could not check, and why

- **Linux and hosted CI.** The gate and its callers ran only on this Mac (Python 3.11). The sweep also selected no platform matrix. Every pull request will depend on a step that has not run on a hosted runner; if it fails there, it blocks PRs but does not pass a bad one.
- **The full suite and the phase 4–8 focused tests.** Not run, for time. C2's deeper claims (16 upgrade transitions, mixed delivery, pending work) rest on record 009, which I read but did not re-run.
- **The PR job's commit-range check and `ontology_admission.py start`.** Not run; I could not confirm they write nothing.
- **Whether `origin/main` is current.** I used the ref as last fetched; fetching was outside read-only scope.
- **The sweep's exact 341/132 review-status count.** This round changed the denominator; status now shows 337 reviewed and 157 unreviewed, 31 of them pending under close-r1.
- **Live clients, private usage journals, paid runs and publication.** Excluded by the brief.

VERDICT: APPROVE
