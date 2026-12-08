# Plan gate review: review-panel plan and Phase 1 spec

I found no blocker: nothing in the two drafts is concretely unsafe, contradictory or unimplementable. I reviewed only the supplied text, so the CLI flags, model IDs, upstream commits and linked files are unverified.

## Focus checks

**A safety incident holds the seat across light and full — confirmed.**
- Plan §5 places the hold on the seat "across both profiles", covering panels, exceptions and seven-seat verification.
- Spec §6 keys the safety record by project and stable seat ID, and an incident "fences off both profiles and every pin for that seat".
- The hold and generation are rechecked when a launch intent is acquired and before gate evidence is finalized or consumed.
- T8 tests a Light incident against Full panel, exception and verification preflights, and against an already admitted Full launch.

**The hold survives replacement configurations — confirmed.**
- Any change to a bound control yields a successor pin for the same seat (spec §6).
- Profile change, config edit, rollback, new worktree, different host, credential change and successor pin are each named as unable to clear a hold.
- Missing or unreadable state refuses dispatch and cannot be re-initialized empty.
- T6 tests a fully qualified successor still refused in both profiles.

**Only an owner ruling against the current incident and generation readmits the exact candidate — confirmed.**
- The ruling names the seat, incident ID, generation, pin digest and accepted evidence for both profiles.
- It is applied atomically against the current hold, and the generation advances again.
- An older ruling, new incident, changed pin, one-profile result or missing evidence refuses readmission.
- Accepting capability evidence has "no readmission effect", and old grants and held rounds stay unavailable.

**Sealed synthetic qualification is contained — confirmed.**
- Fixture bytes come only from a registered ID in a checked generator; file paths, inline content and unknown IDs are refused.
- Purpose is immutable from grant through reporting, with cross-purpose grants rejected in both directions (T2).
- A successful probe "leaves seat admission unchanged".
- Results carry no project review, quorum, gate or verification credit, and review consumers reject them.

**Seven seats, one pinned packet, read-only, at most high — confirmed.**
- One frozen payload and digest per round, identical for all seven, with no per-seat truncation or enrichment (plan §0 and §2, spec T1).
- CLIs run tool-free in an OS-enforced boundary with real denial probes (T5); API seats have no tool channel.
- Every native effort level is `medium` or `high`, and missing or above-ceiling effort is refused or invalid (T4, T7).

## Non-blocking: settle at the Phase 1 spec gate

1. **Pre-send route drift (spec §6 outcome and effect tables, T2).** A settings change between grant and preflight could be read as `authorization_invalid` with no hold, or as `control_mismatch` with a durable seat hold. Both readings send nothing. State which applies and have T2 assert whether a hold results.
2. **Pin selection after readmission (spec §6, seat and pin paragraphs).** After successor P2 is readmitted, no hold is active and incident pin P1 may still be `live_qualified`. T6 expects older pins to stay unavailable, but the spec does not say who may change the selected production pin. State that selection is an owner-recorded transaction and whether an incident demotes the originating pin.
3. **Safety record lifecycle (spec §6).** First initialization and detection of a rolled-back state store are not described. Declare both with the coordinator and storage location.
4. **Smaller clarifications.**
   - Which seats' generations the consumption-time recheck covers.
   - What "cleared" means for an "affected subject" in the plan §5 exception rule, given that round holds are permanent.
   - Whether a zero-send safety stop finalizes as `refused` or `held`.
   - Whether an interrupted or timed-out attempt with no safety evidence is an incident.

## Non-blocking: Phase 3 or hardening

- **Legacy single-reviewer path (spec §6, T9).** The legacy `run` path stays intact and is not listed among the entry points that consult the safety state. After activation it could still send project material to a held seat's route. Decide in the Phase 3 caller inventory whether it becomes hold-aware or is retired.
- **Shared components.** The four CLI seats share one boundary launcher, and Qwen and DeepSeek share transport controls. An incident traced to a shared digest holds only the detecting seat. Consider surfacing other seats bound to the same digest for the owner at incident time.

## Later implementation evidence, not plan defects

- Tool suppression and final-request traces for each CLI.
- Serving identity and effort-cap proof per route.
- Measured capacity.
- Offline T5 and live T6 results.
- The approved upstream pin.

All of these are already sequenced to the Phase 1 close and Phase 3 activation gates.

VERDICT: READY
