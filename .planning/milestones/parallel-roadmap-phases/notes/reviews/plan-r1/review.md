# Review: plan-r1, parallel-roadmap-phases plan

The plan file's SHA-256 matches the brief (`79f36075…`) and HEAD is `a2378ad1c580`. Everything below is from reading; I ran no tests, checks or network commands. To reproduce a finding, read the cited lines.

**Answer to the question:** not as written. The preview (C1) is feasible. Execution (C2) and recovery (C3) rest on dispatcher invariants the plan says it keeps but which the real phase workflow breaks.

## 1. Findings

**F1. Acceptance and recovery assume one commit per unit.**
- Where: `skills/milestone/process-roadmap/scripts/dispatch.py:516`, `:856`, `:1136-1143`; `worker.py:325-327`; plan lines 11 and 65.
- Wrong: the child must keep the topic tip at the admitted tip until a single commit whose parent is that tip. A verified roadmap phase needs at least three commits: tested head, evidence commit, landing commit (`skills/phase/process-phase/scripts/phase_verification.py:487-490`, `:759-762`).
- Consequence: the worker is held with `changed proof or topic` at its first intermediate commit. An interrupted phase resumes as `held uncertain worker effects`, so G2 and G3 cannot exit 0 with the "kept" settlement and recovery protocol.

**F2. Shared metadata collides with reservations, writer pins and the scope audit.**
- Where: `dispatch.py:614-615`, `:623-625` with `:561-595`, `:665-685`; `phase_tool.py:8391-8400`; plan lines 11 and 53.
- Wrong: every completion writes `STATE.md`, `ROADMAP.md` and `REQUIREMENTS.md`, and activation needs a `DECISIONS.md` row. The plan keeps "shared reservations" yet has four workers write these files.
- Consequence: if the files are declared, the second phase waits on `path .planning/STATE.md` and nothing runs concurrently. If they are exempted from overlap only, the first acceptance pins that worker's `STATE.md` blob and 17.3 and 17.6 wait on `refresh .planning/STATE.md` forever, because the integrated blob differs. If undeclared, the audit holds on `undeclared write`.
- Needed: the plan names the shared set and its treatment in all three checks, and says what G2's "exclusive owners" excludes.

**F3. "Keep the base branch unchanged" breaks per-phase evidence for dependent phases.**
- Where: `phase_verification.py:116-123`, `:506`, `:710`, `:398-416`; `skills/commit-checks/scripts/governed.py:370`, `:449-453`; plan line 53.
- Wrong: a phase's verification base must equal the merge-base of HEAD with the base branch. For 17.3 started from the integration ref, that is the pre-17 commit.
- Consequence: 17.3's review patch and governed comparison span 17.2's diff, and 17.6's span all five. The alternative is rewriting `base_branch` to the integration ref, against `skills/phase/process-phase/SKILL.md:18` ("Retain the base_branch"); that moves the protected target to a ref the coordinator itself writes. The plan picks neither, so C3's "preserve per-phase evidence" is unmet.

**F4. A completed phase has no route to "fresh evidence".**
- Where: `phase_tool.py:223-230`, `:8221`; `phase_verification.py:722`, `:738`, `:750`; `governed.py:496`, `:601`; plan lines 57 and 122.
- Wrong: there is no transition out of complete, activation refuses a completed phase, and attestation and selection must each have exactly one history entry. The milestone `supersedes` proof (`references/preview.md:86-107`) is tied to numbered milestone records.
- Consequence: after 17.2 changes, the run can only hold. G3's "Require fresh evidence for both affected consumers" is either unsatisfiable or needs a new successor format in the phase tool and write guard, which §3 says are retained. G3 does not say which outcome passes.

**F5. "Verified 16.5" and "verified output" are undefined for roadmap phases.**
- Where: `phase_tool.py:8344-8353`, `:8385-8397`, `:567-571`; plan lines 41, 45 and 47.
- Wrong: a replayable proof exists only where a phase opted into `NN-DVT-VERIFICATION.json`. Ordinary completion leaves only recorded status, and `ROADMAP.md` declares no outputs.
- Consequence: with an ordinary 16.5, either all four roots hold forever or recorded status is accepted and the plan's distinction is void. A G1 fixture built from the templates has no attestation, so the "four eligible" row passes only under the weaker reading.

**F6. Status and resume have no run identity.**
- Where: `roadmap.py:986-987`, `:997-998`; `dispatch.py:1327`, `:1337`, `:1056`; plan lines 35-38.
- Wrong: the saved run, tickets and grants are keyed by NAME, resume accepts only the harness flag, and the saved-grant check rejects `17.1` as a selection entry.
- Consequence: the host cannot key a `phases=` run, and two selections in one repository are indistinguishable. A resume whose list differs from the saved one has no defined result.

**F7. The reservation book's phase encoding is left open.**
- Where: `skills/phase/process-phase/scripts/milestone_execution.py:73-74`, `:93-95`, `:102`, `:817-840`; `roadmap.py:781-794`; plan line 66.
- Wrong: readers require version 1, a hyphenated slug and a unit of `phase-N` or `close`.
- Consequence: a row written with a dotted ID makes every 0.2.103 reader in that repository fail closed while the reservation lives. Native waves refuse and preview shows `live=unavailable`. The plan names a check but no decision or old-reader compatibility case.

**F8. Preview scope conflicts and "eligible" are ambiguous for phases that have not started.**
- Where: `phase_tool.py:241-248`; plan lines 49, 110 and 120.
- Wrong: phase plans exist only after a phase's own Plan step, and standalone preview has no host.
- Consequence: for the issue example every scope is unknown. The MVP's expected "eligible" contradicts "missing scope blocks a write" unless the row format separates the two; G1's path holds need a fixture state the workflow never produces.

**F9 (style).** Plan line 96 cites `plugin_inventory.json`; the file is `devtools/plugin_inventory.json`.

## 2. Checked and found true

- **Observed-on-main claims (plan line 19):** `delivery` always requests milestone (`roadmap.py:897`), release is 0.2.103, and the single-phase skill takes one ID.
- **Parser risks (plan line 41):** `phase_list` drops range wording, so "17.1 through 17.5" yields two IDs (`phase_tool.py:397-398`). The `num` field coalesces 17.10 with 17.1 (`:484-486`). The plan's pre-validation is needed and sufficient in principle.
- **Existing preview:** it pins refs and rechecks them (`roadmap.py:943`), and reads the book without taking the lock.
- **Activation:** a ready phase other than the current one can be activated with a DEC row (`phase_tool.py:8213-8230`), so four worktrees can start.
- **Controller:** a single-unit `scope="roadmap"` selection exists (`skills/coders/scripts/usage_controller.py:880-884`, `:1135-1139`). `dispatch.py:405-407`, `:949` and `worker.py:194-196` reject it today, which is expected extension work.
- **Regression cadence:** the per-phase schema takes any distinct regression command behind an owner DEC row (`phase_verification.py:715-725`). A focused regression for 17.1–17.5 fits, and §10 correctly says auto does not grant it.
- **Governed replay of merges:** a merge whose completed set equals the union of its parents needs no new attestation (`governed.py:585-604`).
- **Cited tests and paths:** the legacy tests `test_early_duckdb_preview` and `test_resume_journey` exist. All other cited paths and anchors resolve except F9.

## 3. Could not check

- Issue #248's text: no network, and it is not in the repository.
- The beast-3 selector observation, exit codes, and whether `resolve --requested phase` writes anything: nothing was run.
- Whether the commit-checks hook and component-index strict mode accept a coordinator-authored reconciliation commit: I read only `governed.py`.
- Whether ontology admission refuses concurrent phase starts in an ontology-governed project: I only skimmed `ontology_admission.py`.

VERDICT: CHANGES_REQUESTED
