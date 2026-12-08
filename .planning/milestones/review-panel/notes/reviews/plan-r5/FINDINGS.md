# Findings ledger — plan-r5

Claude Fable 5.2 returned `READY` at `high` with no blocking findings. [The brief](BRIEF.md) binds the review to the exact plan and spec digests. [The full review](review.md) confirms that the seat hold covers both profiles and replacement configurations, only an owner ruling against the current incident and generation can readmit the exact pin, and sealed synthetic runs cannot clear holds or contribute project review evidence.

## Non-blocking follow-up

| Finding | Class | Disposition | Gate |
|---|---|---|---|
| Choose the reason and hold effect for route drift before send and assert it in T2. | Hardening | Deferred | Phase 1 spec gate |
| Name the authority for production-pin selection after readmission and settle the originating pin's retained qualification. | Hardening | Deferred | Phase 1 spec gate |
| Specify first safety-record initialization, rollback detection and which seat generations are checked at evidence consumption. | Hardening | Deferred | Phase 1 spec gate |
| Clarify exception scope for affected subjects, zero-send round status and the treatment of missing safety evidence after timeout or interruption. | Completeness | Deferred | Phase 1 spec gate |
| Make legacy review entry points hold-aware or retire the routes that could bypass project holds after activation. | Hardening | Deferred | Phase 3 caller inventory and activation |
| Surface other seats sharing the incident's launcher or transport control digest for owner review. | Hardening | Deferred | Phase 3 caller inventory and activation |

The plan gate still requires an owner ruling. This round reviewed the design only. Evidence for the seven providers is due at the named implementation gates.
