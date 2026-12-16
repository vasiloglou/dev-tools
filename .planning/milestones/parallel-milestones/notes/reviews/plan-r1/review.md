### Assessment Summary

The four-phase decomposition (Preview → Authorized Dispatch → Revision Recheck → Recovery/Journey) is structurally sound in outline, and the core scheduling invariants (single worker per milestone, acceptance-lock rechecks, conservative handling of unacknowledged launches and expired heartbeats) are well chosen. However, **the four phases cannot be cleanly implemented and tested in order against A1–A6 as currently written** because seven contract-level gaps and contradictions span phase boundaries—affecting how Phase 1 reads cross-branch evidence, how Phase 2 enforces path reservations and admits `31` phase 3, how Phase 3 verifies superseding revisions without mutating historical records, how Phase 4 scopes cross-machine exclusion, and how native progression parses the plan's own directives.

---

### Contract Defects (Blocking)

All file references below point to `.planning/milestones/parallel-milestones/notes/parallel-milestones-plan.md`.

#### 1. Unspecified cross-branch ref resolution and base-vs-materialized consumption mode (A1, A2, A4, A6)
- **Location:** §2 (lines 55, 57, 63–64), §3 (line 77), §4 Phase 2 (line 99), §4 Phase 3 (line 111), §7 (line 143).
- **Defect:** Each worker runs on a separate Git branch and linked worktree (A2 line 12; §2 line 63), while automatic integration is out of scope (§7 line 143) and incompatible bases must be held for authorized integration (§3 line 77). Yet §2 defines neither (a) how stateless preview/status/scheduler resolves each milestone's authoritative Git ref when verified records live on separate milestone branches rather than a single `HEAD` (scheduler-local state cannot establish completion per §0 rule 2 line 21 and §3 line 78), nor (b) which prerequisites require **Git base ancestry** vs. **verified materialized inputs** (§3 line 77).
- **Counterexample:** In the six-milestone journey (A6, §2 lines 63–64, §4 line 99), `28`, `29`, and `30` branch independently from `C27` onto `m28`, `m29`, and `m30`. After `28` qualifies (`C28`), `31` branches from `C28` onto `m31` and completes phases 1 and 2 (`C31_2`). When `29` commits `C29` on `m29` and `30` commits `C30` on `m30`, the three branches `m31`, `m29`, and `m30` are mutually diverged. Under the current contract, Phase 1 preview and Phase 2 G2 (*"Demonstrate ... exactly one [phase 3 admission] with both"*) disagree on whether `31` phase 3 is immediately eligible via materialized inputs (in which case staging those bytes into `m31` must be explicitly defined and exempted from out-of-scope write checks) or held for an explicit owner-authorized integration commit merging `m29` and `m30` into `m31`. The same gap hits Phase 3 (line 111): requiring *"the updated bytes in the consumer checkout"* when `27` publishes revision B on `m27` while `29`/`30` are on diverged branches contradicts no-automatic-integration (§7 line 143) unless the contract specifies whether affected consumers block for authorized base refresh or re-materialize inputs.

#### 2. Intra-worker phase transitions and milestone `close` are omitted from path reservations and input-pinning (A2, A4)
- **Location:** §2 (line 55), §3 (line 81), §4 Phase 2 (lines 97, 99), §4 Phase 3 (line 109), §6 (lines 136–137).
- **Defect:** Three contract clauses leave a structural gap:
  1. Each worker runs full `process-milestone` across multiple phases and `close` (§3 line 81; §4 line 99: *"Admit 31 phases 1 and 2 in sequence"*).
  2. Reservations are taken *"before launch"* (§4 line 97) for *"only approved writes for the current phase"* (§6 line 136), and the manifest only declares `allowed write paths per phase` (§2 line 55)—omitting `close` and milestone-private record paths.
  3. Inside a running worker, `authorize` is only specified to check *"external prerequisites"* (§3 line 81), and input digests are only specified to be recorded *"at dispatch"* (§4 line 109).
- **Counterexamples:**
  - *Intra-worker path race / deadlock:* Worker `31` launches at phase 1 reserving only phase 1's paths (`src/constraints/`). Phase 1 completes and the same `process-milestone` worker advances to phase 2, whose declared write path (`shared/registry.py`) is currently reserved by active worker `29`. Because `authorize` is not contracted to release phase 1's reservation, attempt non-blocking acquisition of phase 2's paths under the shared lock, and yield the worker slot if occupied, `31` phase 2 either writes `shared/registry.py` concurrently with `29` (violating A2) or blocks inside `authorize` while holding its worker slot (violating §2 line 68 and inviting hold-and-wait deadlock).
  - *Milestone close collision / false rejection:* Milestones `29` and `30` complete their final phases concurrently and enter `close`, writing close records and updating a shared file such as `ROADMAP.md`. With no `close` entry in `allowed write paths per phase` (§2 line 55), strict write-scope verification (§4 line 99, §6 line 137) either rejects legitimate close/record writes or exempts `close` and lets `29` and `30` race on shared files.
  - *Unpinned successor-phase inputs:* When a single worker advances from `31` phase 1 into a later phase consuming different prerequisites (`29`/`30` at phase 3), recording consumed input digests only *"at dispatch"* (§4 line 109) misses the new phase's input snapshot unless pinning runs at every phase admission.

#### 3. Immutable historical records conflict with §2's single-record verifier and stateless transitive re-evaluation (A4, §0 Rule 2)
- **Location:** §0 rule 2 (line 21), §2 (lines 57, 66), §3 (line 78), §4 Phase 1 (line 89), §4 Phase 3 (lines 109, 111), §6 (line 138).
- **Defect:** §2 (line 57) models proof verification around one committed record per named producer phase or close (*"Each output names a producer phase or close, its required evidence path and the proof to check in the committed record"*). Meanwhile §4 Phase 3 (line 111) and §6 (line 138) forbid editing historical records or silently reopening a closed run while requiring mid-run revision B publication and transitive downstream re-evaluation. In addition, §4 line 109 records consumed `(producer, output, commit, digest, consumer phase)` at dispatch without requiring consumed-input provenance to be persisted in the consumer's committed record.
- **Counterexamples:**
  - *Closed producer publishing revision B:* Milestone `27` finishes phase 2 (recording `contract.json` digest `D_A` in `003-phase-2.md`) and closes (`004-close.md`). Mid-run, `contract.json` changes to `D_B` without editing `003-phase-2.md` or `004-close.md`. Under §2 line 57, a Phase 1-built verifier reading `003-phase-2.md` either keeps seeing `D_A` (blind to revision B) or fails verification (`D_B != D_A`) and permanently deadlocks all consumers because `003-phase-2.md` is immutable. §2 needs an append-only superseding/amendment record contract (and a rule for re-verifying an already-closed direct consumer such as `28` when `27` changes).
  - *Lost transitive staleness after stateless preview or takeover:* Milestone `28` completes on `27@D_A`, and `31` phase 1 consumes `28`. Then `27` publishes `D_B`, and a stateless `preview` (or Phase 4 takeover without local dispatch state) inspects committed artifacts. If `28`'s committed record does not record its consumed input digests (`27@D_A`), verification cannot tell whether `28`'s committed output was proved against `D_A` (stale—must hold `31`) or re-proved against `D_B` (fresh), violating §0 rule 2 (line 21) and §3 (line 78).

#### 4. Monolithic run-level binding to `plan identities` breaks unrelated-work isolation on amendment (A3, A4)
- **Location:** §0 rule 3 (line 22), A4 (line 14), §2 (line 55), §4 Phase 3 (line 111).
- **Defect:** §2 (line 55) binds the roadmap run authorization to the entire set of `plan identities` (*"Bind the run to the selected set, manifest digest, project, provider, plan identities and positive integer limit. Show changes and obtain authority for a changed selection."*), whereas A4 (line 14) and §4 Phase 3 (line 111) require affected consumers to re-verify under *"that milestone's review and amendment rules"* while *"an unrelated worker [keeps] progressing."*
- **Counterexample:** A run is bound to `{28: P28, 29: P29, 30: P30, 31: P31}`. Mid-run, `27` publishes revision B; `29` amends its plan (`P29 -> P29'`) while unrelated control worker `U` (G3 line 165) is running. Enforcing the run-level `plan identities` binding strictly invalidates the run and halts unrelated worker `U` (violating A4 and §0 rule 3); relaxing it globally allows `29` to run an unauthorized amended plan (violating A3). The contract must bind `plan_identity` per milestone (holding only the changed milestone and its dependents for fresh authority) while keeping selection/manifest/limit at the run level.

#### 5. Shared-path serialization across independent sibling branches does not prevent stale-base writes (A2, §6)
- **Location:** §2 (line 55), §4 Phase 2 (lines 97, 99), §6 (line 136), §7 (line 143).
- **Defect:** §6 (line 136) requires *"Serialize registry, metadata, layer map, disclosure and documentation edits, refresh bases and rerun affected comparisons before accepting integration,"* while Phase 2 (lines 97, 99) serializes overlapping paths via exclusive locks released when a phase finishes. Because independent sibling milestones run on separate branches with no dependency edge between them, releasing a path lock does not refresh the next writer's base.
- **Counterexample:** Independent siblings `29` (`m29` from `C27`) and `30` (`m30` from `C27`) both declare `registry.json` in phase 2. `29` acquires the lock, edits `registry.json` on `m29` (`C29`), commits, and releases the lock. `30` then acquires the lock and edits the stale `C27` version of `registry.json` on `m30` (`C30`), producing a conflicting edit. Neither Phase 2's path lock nor Phase 3's dependency-graph recheck catches it because `29` and `30` have no dependency edge. The contract must state whether a shared-path commit on one branch holds subsequent writers of that path for base refresh (tracking shared-path generation), or explicitly narrow Phase 2's guarantee to non-overlapping execution with manual integration conflict resolution later.

#### 6. Internal contradictions in native progression directives (`dvt-plan-review` and `dvt-obligation O8`)
- **Location:** Draft header (line 3), §1 (line 42), §4 Phase 1 (line 93), §8 (lines 147, 151, 154).
- **Defect:** Two machine-parsed directives preserved for installed native progression (§8 line 151) contradict the prose contract:
  1. §8 line 154 specifies `dvt-plan-review {"driver":"codex"}`, directly contradicting line 3 and §8 line 147, which mandate one independent **Gemini** (`agy` / `gemini-4-neon-high`) plan review.
  2. §4 line 93 declares `dvt-obligation {"id":"O8","producer":"phase-1","consumer":"phase-1"}`, contradicting §1 line 42, which assigns O8 across `1–4 · G5 throughout, 4 · G4 for the journey`.
- **Counterexample:** Native progression verifying the plan gate against line 154 expects a `codex` review instead of the `agy`/Gemini review recorded in `notes/reviews/plan-r1/` (line 147); and obligation tracking closes O8 at Phase 1 before Phases 2–4 dual-plugin parity and the Phase 4 journey/recovery proof (`G4`) exist.

#### 7. Cross-machine takeover promise ("exclusion of the original writer") conflicts with single-Git-common-directory scope (A5, §7)
- **Location:** §0 rule 4 (line 23), §3 (line 78), §4 Phase 4 (line 117), §7 (line 143).
- **Defect:** §4 Phase 4 (line 117) requires *"On another machine, require verified hand-off and exclusion of the original writer,"* yet §3 (line 78) keeps reservations local to one Git common directory and private host state outside the repo (§0 rule 4 line 23), and §7 (line 143) excludes any distributed lock service (*"The first release coordinates a single Git common directory"*).
- **Counterexample:** Machine A holds an active local reservation in `.git/` and private host state for `29`. Machine B clones the repo (getting an empty local reservation directory) and executes `run`—or resumes from a handoff bundle while Machine A later wakes up. Without a distributed lock or remote lease, Machine B cannot mechanically detect an unannounced writer on Machine A or prevent Machine A from resuming after handoff. The contract must define what "exclusion of the original writer" actually verifies in v1 (e.g., `resume` across hosts requires a committed/signed stop-and-handoff record plus grant revocation, while an independent `run` on a separate clone is explicitly outside v1 mutual-exclusion guarantees).

---

### Boundary Cases Appropriately Left to Phase Specs (Not Contract Defects)

The following boundary cases were examined and can be safely specified within their respective phase specs once the contract defects above are fixed:
- **Phase 1 spec:** Exact manifest JSON schema and proof-predicate grammar; read-only observation interface/fixture hook for simulating *"active 29 and 30"* in `test_early_duckdb_preview` (line 87) before Phase 2 workers exist; explicit refusal behavior for `run`/`resume`/`status` when the skill registers in Phase 1 (§5 line 125); confirming that `27`–`31` report *both* pending plan-review gates and missing upstream evidence in the initial six-unreviewed-plans preview (lines 66, 87).
- **Phase 2 spec:** Realpath/symlink/rename normalization alongside case and Unicode aliases (line 99); exact lock-key schema for account/provider concurrency limits across two simultaneous roadmap runs vs. standalone `process-milestone` runs (lines 97, 137); clarifying whether `28`'s *"qualified 28"* output is at `28` close or an earlier phase (and if earlier, verifying `28` yields its slot at a blocked close gate so `31` can run at `workers=3`, lines 5, 20, 81).
- **Phase 4 spec:** Pre-allocated `attempt_id` registration protocol to narrow the pre-acknowledgement crash window (line 117); distinguishing a confirmed clean failure (verified stop + settled charges → releases worker slot and path locks while holding the milestone for fresh retry authority) from an unverified crash/expired heartbeat (holds slot and path locks until reconciled, lines 117, 119).

---

### Claim-by-Claim Check

1. **A1 & A6 (six-milestone example, early entry to 31, phase 3 wait):** Phase counts (4+2+3+2+2+3 = 16) and dependency topology support early entry to `31` phase 1–2 and blocking phase 3 until both `29` and `30` decisions exist, **except** that Defects 1 and 2 leave branch discovery, diverged-branch consumption for `31` phase 3, and intra-worker phase 1→2 reservation handoff underspecified.
2. **A2 & A3 (capacity, isolated usage, exclusive writes, per-milestone gates/authority):** Capacity locking, per-checkout process isolation, and per-effect grant rechecks are solid in principle, **except** that Defects 2, 4, and 5 break exclusive writes across intra-worker phase transitions/close, stale-base shared-path edits across sibling branches, and per-milestone plan amendment under run-level `plan identities` binding.
3. **A4 & A5 (stale results, duplicate launches, recovery without blocking unrelated work):** Acceptance-lock generation rechecks and conservative recovery rules are strong, **except** that Defects 3, 4, and 7 leave revision-B verification on closed producers, committed transitive provenance, amendment isolation, and cross-machine writer exclusion unresolved.

---

### What Was Verified

- Full text and internal consistency of `.planning/milestones/parallel-milestones/notes/parallel-milestones-plan.md` (lines 1–179), including all 11 sections (§0–§10), A1–A6 predicates, G1–G5 gates, and the six-milestone fixture phase totals (16 phases).
- Mapping between §1 obligations (`O1`–`O8`, lines 35–42) and §4 `dvt-obligation` lines (lines 91–93, 103–105, 113, 121).
- Mapping between §8 review/close prose (lines 3, 147, 151) and structured directives (`dvt-mvp`, `dvt-plan-review`, `dvt-close`, lines 153–155).
- Phase-by-phase build and test ordering across Phases 1–4 under boundary cases for readiness, shared ownership, authority, contract changes, and interrupted dispatch.

### What Could Not Be Checked

- GitHub issue `vasiloglou/dev-tools#171` (A1–A6 acceptance criteria were evaluated strictly as restated in lines 9–16).
- External GND planning documents cited in §1 (`PROJECT.md`, `rule-backends-plan.md`, `prepared-derivations/README.md`).
- Existing repository code and contracts referenced in §1, §3, §5, and §9 (`usage_controller.py`, `usage_capture.py`, `milestone_state.py`, `milestone_execution.py`, `process-milestone/SKILL.md`, `devtools/build_plugins.py`, `plugin_inventory.json`, `cells.json`, `components_index.py`, `.devtools/project.md`, `CONTRIBUTING.md`, `ROADMAP.md`, prior close records, and baseline commit `31a88c748421527cfab973edaedd1bf3bc7d737a`), including whether `usage_controller.py`'s `authorize` hook can cleanly release/re-acquire reservations or yield between phases and whether `milestone_state.py` already supports amendment/provenance fields.
- Native progression parser behavior for `dvt-plan-review`, `dvt-obligation`, `dvt-mvp`, and `dvt-close`.

VERDICT: CHANGES_REQUESTED
