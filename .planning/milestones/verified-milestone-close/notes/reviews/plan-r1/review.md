### Findings

The proposed reader has a sound high-level architecture (observation-only `completion` object separate from `phase`/`gate`, fail-closed stance, bounded read-only companion), **but it cannot yet guarantee honest reporting and rejection under the stated hook limits** because several critical evidence, Git-traversal, parity, and falsifiability contracts are underspecified or mutually inconsistent.

---

#### 1. Blocker — Git DAG traversal and bounded history conflict with long maintenance, merges, shallow clones, and reverted-edit detection (§2.1–2.4, §6)
- **Evidence:** `.planning/milestones/verified-milestone-close/notes/verified-milestone-close-plan.md:44-47`, `:93-94`
- **Issue:** §2.1 requires selecting the latest relevant milestone event across milestones, ignoring unrelated commits, and never ordering by filename, timestamps, or record number. §2.3 requires rejecting altered evidence **"including a committed edit later reverted."** §6 requires rejecting **"ambiguous merge"** and **"incomplete history"** while bounding history queries, bytes, and time inside a **1.75 s internal timer** (20-process target p95 ≤1 s, max ≤2 s) even under **"long unrelated history."** The plan specifies neither the Git traversal model nor the boundary rules needed to make these mutually satisfiable.
- **Concrete counterexamples:**
  1. **Long unrelated maintenance vs. bounded query:** An unscoped `git log -n N` fails to `unknown` after `N+1` routine code commits (breaking Goal `:5` and O1 `:78`).
  2. **Path-scoped `git log -- <planning_root>` TREESAME pruning:** Default path-scoped `git log` prunes merge parents whenever the merge tree matches one parent on `<planning_root>`. If a side branch edits `003-close.md` or `notes/close-ruling.md` and either reverts it or is merged keeping mainline's tree, default path-scoped `git log` silently hides both the tampered commit and the ambiguous merge. Conversely, `--full-history` scans the full commit graph and threatens the 1.75 s budget on large histories.
  3. **Standard PR merge vs. `--first-parent`:** Under `--first-parent`, merging a PR branch containing both `003-close.md` and `004-close-records.md` surfaces both additions in one first-parent diff, violating §2.2 ("unique numbered addition bound to its commit") and §2.3 ("separately committed corrections"). Without `--first-parent`, parallel branches closing two milestones before a merge have no topological order without timestamps (forbidden by §2.1).
  4. **Edited-then-reverted cited input:** If a cited close input (`close-ruling.md`, `close-sweep.md`, or a file outside `<planning_root>`) is edited in `R4` and reverted in `R5`, checking committed bytes at `R_close` against the current worktree (`:45`) passes. Catching the reverted edit requires history inspection over the full set of cited paths across `R_close..HEAD`, not just the close record path or tip bytes.
  5. **Shallow clone provenance:** In a shallow clone (`--depth=k`) where `003-close.md` predates the shallow boundary, the grafted boundary commit reports `003-close.md` as added (`A`), risking false provenance ("full Git revision introducing that close", `:38`) unless shallow/grafted boundaries explicitly abort to `unknown`.
- **Required fix:** Freeze the exact Git traversal model (merge-commit handling, `--first-parent` vs. ancestry check, path-scoping without hiding reverted edits on cited inputs, and explicit shallow/grafted-history rejection) before Phase 1.

---

#### 2. Blocker — Undefined path/event boundary between routine maintenance, non-record planning activity, cited-input immutability, and dirty files (§2.1–2.2, §2.4, §8)
- **Evidence:** `.planning/milestones/verified-milestone-close/notes/verified-milestone-close-plan.md:44-45`, `:47`, `:105`
- **Issue:** §2.1 ignores "unrelated commits," §2.2 checks cited close inputs against committed bytes and the current worktree, and §2.4 suppresses an old close on "planning changes before a numbered record and dirty relevant files." The plan never defines the exact path scope for "relevant" files or how worktree status treats untracked vs. gitignored files.
- **Concrete counterexamples:**
  1. **Routine maintenance touching `ROADMAP.md` or `.devtools/project.md`:** Updating `.planning/ROADMAP.md` after closing `demo` (or updating `.devtools/project.md` for an unrelated project rule) either falsely suppresses `demo`'s close (if all of `<planning_root>` counts as unresolved milestone activity, or if `.devtools/project.md` is treated as a cited close input whose current worktree bytes must match `R_close`) or, if excluded carelessly, permits unmonitored planning changes.
  2. **Untracked vs. gitignored files in `<planning_root>/milestones/`:** If "dirty relevant files" checks only tracked `git diff`, an untracked `.planning/milestones/next/notes/next-plan.md` or `.planning/milestones/demo/004-reopen.md` fails to suppress `demo`'s close. Conversely, if it flags gitignored files (note §8 `:105`: "Keep private observations out of Git") or dirty code files outside `<planning_root>/milestones/`, routine worktree state falsely suppresses `demo`'s close.
- **Required fix:** Define the exact path namespace for milestone events/reopenings (e.g., `<planning_root>/milestones/**`), exclude non-milestone root files like `ROADMAP.md` (or state their exact rule), specify which cited inputs must stay immutable vs. project-level metadata, and define "dirty relevant files" as staged, unstaged, and **non-ignored untracked** files under the milestone path scope.

---

#### 3. Blocker — Ambiguous sweep-fallback and correction-record boundaries weaken honesty and falsifiability (§0, §2, §2.2–2.3, §4, §6)
- **Evidence:** `.planning/milestones/verified-milestone-close/notes/verified-milestone-close-plan.md:18`, `:40`, `:45-46`, `:78`, `:93`
- **Issue:** Two acceptance rules leave exploitable ambiguity between valid legacy/correction cases and invalid/tampered cases:
  1. **Structured sweep fallback vs. tampered/missing sweep:** §2 (`:40`) allows "older records without a structured sweep" to report `closed` with `count: unknown` pointing to the close record, while §2.2 (`:45`) only bars fallback for malformed native *rulings*, and §6 (`:93`) requires rejecting a "changed sweep."
     - **Counterexample:** A native `close-ruling.md` close whose cited `close-sweep.md` is missing, malformed, or stripped of its structured table could silently degrade to `count: unknown` instead of omitting `completion` unless the plan explicitly restricts `count: unknown` to legacy non-native close records that cite no sweep artifact at all.
  2. **Correction classification and chaining:** §2.3 (`:46`) accepts consecutively numbered corrections with matching identity and explicit path/SHA-256 binding the original close, while rejecting "conflicting decisions."
     - **Counterexample A (Disguised reopening):** A later commit adds `004-reopen.md` or `004-phase-2.md` (or a `004-close-records.md` that revokes the close) while referencing `milestones/demo/003-close.md` and its SHA-256 in evidence. The plan does not state the positive machine-checkable station/kind/ruling-preservation contract that distinguishes a valid correction from a reopening or conflicting decision.
     - **Counterexample B (Consecutive corrections `004` → `005`):** O1 (`:78`) requires testing consecutive valid corrections, but §2.3 does not state whether `005` must bind `003` directly, `004`, or both, nor whether a correction may add/amend a residual reference without tripping §2.2's cited-input immutability check.
- **Required fix:** State explicit discriminator rules for (a) when `count: unknown` sweep fallback is permitted vs. hard-rejected, (b) the exact machine-checkable grammar of a valid correction vs. reopening/conflict, and (c) chaining and residual precedence across consecutive corrections.

---

#### 4. Blocker — Standalone re-implementation parity with native `close_record` and legacy phase IDs is unverified (§0, §2, §3, §4, §9)
- **Evidence:** `.planning/milestones/verified-milestone-close/notes/verified-milestone-close-plan.md:19`, `:36`, `:45`, `:49`, `:58`, `:79`, `:114`
- **Issue:** §3 (`:58`) prohibits the standalone hook `prompt.py` from importing the project or depending on an installed phase engine, requiring `prompt.py` to re-implement record parsing and native `close-ruling.md` / attestation / delegation / sweep verification. At the same time, §2 (`:45`) relaxes phase-ID grammar for legacy predecessors (`002-AB2.md`), while §2 (`:49`) states: "The native `close_record` rejects following records. Verify historical facts for display at the close revision and check continuity separately. Preserve that verifier's execution rules."
- **Concrete counterexample:** In the five-commit fixture (`001-phase-1.md`, `002-AB2.md`, `003-close.md`, `004-close-records.md`, maintenance), if `003-close.md` uses the native `close-ruling.md` form and `phase_verification.py::close_record` rejects non-conforming predecessor IDs (`002-AB2.md`) or evaluates attestation/delegation inputs differently than `prompt.py`'s standalone re-implementation, the two verifiers diverge—either `prompt.py` reports `closed` when the owning verifier rejects the close (authority split-brain) or `prompt.py` fails O1. Yet §9 (`:114`) only runs `tests/test_tools.py -k verified_native_close` in isolation and defines no **differential parity test** asserting that `prompt.py` (evaluated at the close revision) and `phase_verification.py::close_record` agree on identical positive and negative native fixtures.
- **Required fix:** Clarify whether legacy phase IDs (`002-AB2.md`) are accepted by the native close contract or only the record-format contract, and add an explicit differential parity check in O2/§9 comparing `prompt.py` and `phase_verification.py::close_record` across shared native owner/delegated positive and negative fixtures.

---

#### 5. Blocker — Falsifiability, output-budget, custom-root, and prompt-injection contract gaps (§0, §2, §4, §5, §6, §9)
- **Evidence:** `.planning/milestones/verified-milestone-close/notes/verified-milestone-close-plan.md:9`, `:18`, `:36`, `:38`, `:40`, `:78`, `:87`, `:93-95`, `:113-116`
- **Concrete gaps:**
  1. **Revisions 1–2 of the 5-revision fixture lack expected assertions:** §2 (`:36`) and O1 (`:78`) require checking all five revisions, but §2 (`:38`) only specifies expected `additionalContext` for "each of the last three revisions." At revision 2 (`002-AB2.md` with stale review text), expected `phase`, `gate`, and `completion` are unstated—so two clients could both emit wrong phase facts and still "agree."
  2. **Correction field shape & 2 KiB ceiling overflow:** §2 (`:38`) says "Keep any correction reference separate" without specifying nesting or cardinality across consecutive valid corrections (`:78`). An unbounded list of corrections or long paths can exceed the **2 KiB output ceiling** (`:94`) with no specified fail-closed rule (e.g., emit latest correction + count, and omit `completion` if serialized output would exceed 2 KiB).
  3. **Custom planning roots are promised but untested:** §5 (`:87`) promises to preserve custom planning roots and §2 (`:38`) requires planning-root-relative paths (`milestones/demo/003-close.md`), but §4 and §9 contain no test with a non-default planning root (nor clarify whether record-embedded artifact paths are repo-root-relative vs. planning-root-relative).
  4. **Untrusted filename/path injection & symlink mode checks (Authority/Safety Boundary):** §0 (`:18`) forbids copying free-form prose into prompt context and §6 (`:93`) lists symlink tests. Without a strict character/length allowlist on emitted milestone slugs and record/sweep paths—and checking regular-file Git modes (`100644`/`100755`, never `120000`) plus no-symlink traversal on disk—a committed path inside `milestones/<slug>/notes/` could inject arbitrary prompt text into `additionalContext` or escape the repo on read.
  5. **Self-contradictory output-keys check in §6 (`:95`):** "Compare worktree snapshots, output keys and guard decisions with and without close evidence" reads as requiring identical output keys with close evidence, whereas close evidence intentionally adds `completion`. Specify that only `completion` is added while existing keys (`phase`, `gate`, envelope) and guard decisions remain invariant.

---

#### 6. Minor — Authority-boundary and governance wording deltas (§5, §7, §8, Status)
- **Evidence:** `.planning/milestones/verified-milestone-close/notes/verified-milestone-close-plan.md:3`, `:89`, `:99`, `:103`, `:105`
- **Issues:**
  1. **Reviewer substitution:** Status (`:3`) and §8 (`:103`) hardcode "Claude Code" as the independent plan reviewer, whereas the owner selected `agy` for this round. Update §8/Status or explicitly record the owner-approved reviewer substitution at the plan gate.
  2. **Release-bump boundary:** §5 (`:89`) instructs Phase 1 to "Run the release bump, rebuild both exports," which sits uneasily beside §7 (`:99`, "No publication") and §8 (`:105`, "Commits, pushes, GitHub actions and release remain with the owner"). Clarify that Phase 1 only prepares local version-bumped exports in the working tree for owner review and does not perform commit, push, tag, or release actions.

---

### What Was Verified
- Reviewed all 122 lines of `.planning/milestones/verified-milestone-close/notes/verified-milestone-close-plan.md` (SHA-256 `93880739d9a0bd8e72a8fa46bf1fff1505a5ea453933a1f628341cf590e3c31a`), including `dvt-mvp`, `dvt-plan-review`, `dvt-close`, `dvt-obligation` O1–O4, and §§0–10.
- Verified that the authority separation between prompt observation (`completion`) and execution/permission (`milestone_gate`, `phase`/`gate` staying `unknown`, no spending/delegation/write side effects) is consistently stated across §0 (`:17-19`), §2 (`:38`), §3 (`:57`), §6 (`:95`), and §10 (`:122`).
- Verified that rejecting #176's bare phase-shaped example and settling the §2 evidence boundary are explicitly flagged for owner decision at the plan gate (§2 `:49`, §10 `:122`) rather than assumed unilaterally.
- Verified that paired plugin/client coverage (`dvtm`/`dvtp` × `Codex`/`Claude Code`), read-only execution, privacy canaries, and explicit latency/size budgets (1.75 s internal timer, 2 KiB output ceiling, 20-process p95 ≤1 s / max ≤2 s) are explicitly scoped (§0, §4, §5, §6, §9).

### What Could Not Be Checked
Only `.planning/milestones/verified-milestone-close/notes/verified-milestone-close-plan.md` was included in the packet. The following referenced artifacts could not be inspected:
- GitHub issue `#176` (exact reproduction fixture, scoped subjects, trailers, and requested behaviors 1–4).
- Current hook implementation and tests: `skills/workflow-routing/scripts/prompt.py` (`milestone_facts` at L231, `milestone_gate`), `tests/test_workflow_routing_hooks.py` (`B5` at L270), `tests/test_workflow_routing_guard.py`, `tests/test_workflow_routing_setup.py`, `setup.py`, and `hook_setup.py`.
- Reference record and native close verification contracts: `skills/milestone/process-phase/references/milestone-record-format.md`, `skills/phase/process-phase/scripts/phase_verification.py` (`close_record` at L580), `milestone_state.py`, and `tests/test_tools.py::test_verified_native_close` (specifically whether `close_record` accepts legacy phase IDs such as `002-AB2.md` and which files/metadata native attestation and delegation inspect).
- Repository governance, roadmap, prior routing specs, and parity infrastructure: `.devtools/project.md`, `CONTRIBUTING.md`, `.planning/ROADMAP.md`, `automatic-workflow-routing` plan/spec/records/sweep, `devtools/plugin_inventory.json`, `devtools/plugin_parity.py`, `devtools/ci_local.sh`, `devtools/release_plugins.py`, and `tests/fixtures/plugin-parity/cells.json`.
- Baseline revision `e218f4fb8d8854fc47954e4c18044f1fd2a58fbd` and empirical timing/size behavior under the stated hook limits.

VERDICT: CHANGES_REQUESTED
