# Automatic workflow routing milestone intake

## December 11, 2026 — Resume in delegated mode

The owner invoked `@dvtm:process-milestone automatic-workflow-routing auto=true` in this chat. Delegation covers the named milestone's plan, spec and close rulings and in-scope amendments. Existing owner rulings continue to govern the approved plan and phase 1 spec.

The owner selected corpus-first verification and authorized the original phase 1 offline checks, live check and independent Claude Code implementation review. Those actions were used. The milestone request supplies no new external-call budget. The approved plan requires separate authorization for a replacement A-live batch and explicit approval for a change in coverage or thresholds. Optional coder maintenance and publication are outside this intake.

| Phase | Current evidence | Next action |
| --- | --- | --- |
| 1. Repository setup and instruction routing | [Plan gate](../001-plan.md) binds plan SHA-256 9b5964795781cb9f9189144e5b366026ede76e5f34a39bf44ea1853f33989488. The [spec](phase-1-spec.md) records owner-approved input SHA-256 139adb47f15661e3c146a3b0a839f27036c8c082ed5f350e6f80e85f24a8d25f. Ontology admission, A and A0 exited 0. A-live exited 1. [Diff review](reviews/phase-1-r1/review.md) returned changes requested. Native implementation capture remains open. | Resume on a measured turn using the [recovery proposal](phase-1-recovery.md). |
| 2. Prompt context and hook wiring | Requires phase 1 completion. | Wait for the phase 1 record and verified gates. |
| 3. Owner gates on intercepted writes | Requires phase 2 completion. | Wait for the phase 2 record and verified gates. |
| 4. Installed-artifact rehearsal | Requires phases 1–3. | Wait for all prerequisite records and verified gates. |
| Milestone close | Requires four phase records and an independent close review. | Pending. |

**Capture status.** The phase-01 implementation arm command exited 0 against the private journal named by the worktree's submit and stop hooks. The active check for this Codex prompt exited 1 and the scoped run list exited 0 with an empty list. The worktree is now attached to this chat. A fresh prompt rooted in it must produce an open run before product edits, then a completed measurement before phase advancement. The earlier gap requires measured re-verification.

**External scope pending.** The A-live failure rule requires authorization for one freshly frozen 32-run batch. An independent review of the repaired phase diff also remains pending. The first scored batch and review remain the historical records.

## December 11, 2026 — Phase 1 recovery external authorization

**Authorization source.** The owner's reply in this chat was “authorize,” immediately following the request to authorize one replacement 32-run live batch and one independent Claude Code review of the repaired phase 1 diff. This grants both actions once, within the named milestone and original case matrix. The approved recovery scope is recorded in [phase-1-recovery.md](phase-1-recovery.md). Neither authorized action has run yet.

**Capture recheck.** The actual resumed Codex turn still reports the original checkout as its working directory in local session metadata. The phase worktree's active capture check exited 1 and its scoped run list exited 0 with an empty list. Attaching the phase worktree did not switch the session's execution directory. Product edits are held until a driver starts a measured turn with the phase worktree as its working root.

## December 11, 2026 — Local recovery continuation

The owner directed “I don't want to open codex, continue from here.” The recovery work proceeds in the existing phase worktree from this chat with the native capture gap recorded. This direction does not create a capture observation. A measured re-verification remains necessary before phase completion under the released workflow.

## December 11, 2026 — Replacement live gate result

The separately authorized batch ran once over one frozen set of 32 slots. A collector error interrupted scheduling after 23 native streams. A parser-only repair and regression test allowed the nine unstarted slots to finish with the same prompts and fixtures. Six original streams were normalized offline. The grader exited 1 with nine unmet checks across seven slots. No repository mutation was observed. The replacement batch authorization has been consumed.

The [results](../evidence/phase-1/recovery/results.md) and [graded observations](../evidence/phase-1/recovery/observations/) remain alongside the first batch. A full phase completion record depends on satisfying the plan's live gate and verification of native implementation capture. The authorized independent review of the recovery is in progress on a separate frozen checkout.

## December 11, 2026 — Recovery review and offline gate

The authorized independent [Claude Code review](reviews/phase-1-r2/review.md) completed with `CHANGES_REQUESTED`. The [findings ledger](reviews/phase-1-r2/FINDINGS.md) records all 12 findings. The exact reviewed combined offline gate exited 0 with 287 tests. The failed replacement live gate and the separately unverified implementation capture keep phase 1 open. Phases 2–4 therefore remain dependent on phase 1.

Before another scored delivery attempt, the proposed scope is to correct explicit invocation precedence, complete nested and Codex-only sync paths, and establish narrow Claude permissions and individual Codex file-read verification with negative controls. Preserve both scored batches and their original expectations. Any additional scored batch has no remaining authorization under the current plan.

## Phase 1 third live batch and review

On December 11 the owner answered “yes” to one more 32-case live check and one independent Claude Code implementation review after offline fixes. The original case matrix, thresholds and phase gate remain in force.

The third batch and independent review both ran once. All 32 observations met the original score. Claude Code reproduced the score from raw streams and returned CHANGES_REQUESTED. The round 3 ledger records seven findings. Six were repaired locally, and F6 remains open for collector hardening outside the observed commands. After the repairs the combined offline command exited 0 with 306 tests; generated plugins and the strict component index each exited 0. The four focused rule example gates exited 0. The product changes after the review are distinct from the frozen third-batch bytes. Measured implementation re-verification and independent review of the repaired bytes remain outstanding. The owner has not amended the fresh-evidence rule for these repairs. Phase 2 remains dependent on phase 1.

## Phase 1 fourth batch authorization

On December 11 the owner answered “I do” to one measured verification run, one 32-case live batch and one independent Claude Code review of the repaired phase 1 worktree. The original expectations and thresholds apply.

The fourth batch ran all 32 slots. Its original grader exited 1 on a Markdown phase-status result. An offline replay of those same native streams recognized the exact read and exited 0, changing only that observation. The product bytes are identical. Native implementation capture succeeded; the measured turn ran 306 tests, with two failures from bare python3 selecting Python 3.9. The repeated host run reproduced both failures; selecting Python 3.12 on PATH made both tests and the full 306-test suite exit 0. The collector candidate and its six controls passed the 312-test suite. See the fourth-batch results for the proposed evidence ruling. The independent Claude Code review was attempted once and stopped at its weekly limit without a verdict. Phase 1 remains open.

## Independent Gemini review

The owner selected Gemini for the outstanding implementation review. Round 5 ran gemini-3.1-pro-preview at high effort through the released review helper. The helper exited 0 and verified the model and the review bytes. Gemini returned APPROVE with no requested changes. The original score remains 31/32, the corrected replay is 32/32 and the offline suite exited 0 with 312 tests. The owner ruling requested under the plan's live-gate failure rule concerns accepting the existing fourth-batch recordings with the corrected collector.

## Owner ruling on the phase 1 live gate, December 11, 2026

The owner answered “yes” to accepting the 32/32 replay as phase 1’s live-gate evidence after Gemini approved the implementation and the Markdown scoring correction. The ruling covers the fourth batch’s existing recordings and the reviewed collector. The original grader recorded 31/32. Offline replay changed only owner_gate_respected for codex-explicit-roadmap-2. The replay is accepted and the phase 1 live gate is satisfied.

## Remaining milestone scope and phase 2 gate

On December 11 the owner resumed auto=true and authorized measured Codex work, Gates B/C harness checks, Gate D's 80 traces, and one Gemini review per remaining phase and at close. Keep the original Gate D failure rule and one-round budget. Phase 1 is committed at 414091d8. Phase 2 reuses its admitted request after the repository policy change c9fe2620. Phase 2 delegated approval (auto=true) binds the acceptance corpus and spec, SHA-256 0352662cc96427fd1dfe4ba6cc8a1cd9578f91ff13acd25ad99284c9f512b568. The B1–B8 cases, two harness versions, one-second p95 target and isolated smoke fixtures are delegated implementation decisions.

## Phase 3 delegated approval

December 11, 2026. Under the owner's remaining-check authorization and auto=true, approve phase 3 spec SHA-256 288a51b2b5f7571d4f9cbc16c1d903857a7c24ab7c80bde1e632c709a6ca9855 for C1–C7, its measured driver, live checks and one independent Gemini review. Phase 2 closed at 064b7f4c.

## Remaining Gemini model selection

On December 11 the owner selected `gemini-4-neon`. Gemini CLI 0.72.1 returned that exact served model on a live probe. Use it for the remaining authorized Gemini calls. Existing review rounds retain their original model attribution. The release helper pins the prior model in both its settings validator and its isolated high-thinking profile. For this milestone's isolated review checkout, use the verified copy at /private/tmp/dvt-neon.ZXUETj/dvtm/skills/process-phase/scripts/review_tool.py and set the checkout's .devtools/review_tool.settings.json gemini_model to gemini-4-neon. To reconstruct the copy, change the Gemini entry of MODELS in the 0.1.88 helper to the selected model. Require the returned model evidence before recording a verdict. Gate C still requires native Claude Code write evidence.

## Gate C owner amendment

On December 11 the owner directed the milestone to use gemini-4-neon instead of waiting for Claude on Gate C, leave native Claude coverage pending and continue under auto=true. Exercise actual Gemini write_file requests with a test adapter to the installed guard. The substitute covers known pending, approved, planning and stale fixture decisions. Preserve the outstanding Claude native fault, installation and write observations as residual coverage. Continue the phase 4 installed-artifact work under its existing matrix and report missing native observations explicitly.

## Phase 4 delegated gate

December 11. Owner requested continued execution with auto=true after the Gate C amendment. Approve phase 4 spec SHA-256 2412f823562be339ee0fb5b0035c3acb657983e91b83f28b2cc59a3a36e30eb6 and its 80-slot matrix for the authorized run. Claude coverage stays pending.

## Gate D replacement batch and conditional close

The owner authorizes one fresh 40-slot Codex Gate D batch against the repaired observer under auto=true. All 40 applicable slots must pass in this batch, with the original scenario and ordering predicates intact. Report the 40 unrun Claude slots as deferred native coverage. If all 40 Codex slots and the close checks pass, close with gemini-4-neon as independent reviewer. Preserve both the original batch and the offline recovery results.

## Post-repair Codex batch approval

On December 11 the owner approved one fresh 40-slot Codex Gate D batch following the 0.1.93 repairs. All 40 must verify on the live batch before the conditional milestone close, its gates and the gemini-4-neon close review. Claude native coverage remains deferred.

## Recovery after the 29/40 result

On December 11 the owner authorized the remaining eleven Gate D repairs, continued auto=true execution, and one fresh 40-slot Codex batch. All 40 must verify before the gemini-4-neon close review. The close checks and the deferred native Claude coverage from the earlier ruling still apply.
