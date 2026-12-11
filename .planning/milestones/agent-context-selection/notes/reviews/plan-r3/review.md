### Findings

1. **100% confound between hand-off direction and execution order in C3**
   - **Location:** `.planning/milestones/agent-context-selection/notes/agent-context-selection-plan.md:11,73,75`
   - **Issue:** §9 pairs the 6 runs in history-then-repeat order, assigns `Codex → Claude Code` to H1 repeats 1 & 3 and H2 repeat 2 (lines 73), and runs `full` first on odd pairs and `selected` first on even pairs (line 75). That makes direction and run order perfectly collinear:

     | Pair | Fixture & Repeat | Direction | Parity → Order |
     |---|---|---|---|
     | 1 | H1, R1 | Codex → Claude Code | Odd → Full first |
     | 2 | H1, R2 | Claude Code → Codex | Even → Selected first |
     | 3 | H1, R3 | Codex → Claude Code | Odd → Full first |
     | 4 | H2, R1 | Claude Code → Codex | Even → Selected first |
     | 5 | H2, R2 | Codex → Claude Code | Odd → Full first |
     | 6 | H2, R3 | Claude Code → Codex | Even → Selected first |

     Every `Codex → Claude Code` pair runs `full` first; every `Claude Code → Codex` pair runs `selected` first. This violates §0 Rule C ("Change one variable per comparison", line 11) and completely aliases receiver client identity (Claude Code vs. Codex) with order effects (provider prompt-cache warmth, local filesystem cache, rate-limit latency), while also skewing order 2:1 in opposite directions on the per-fixture recovery-time gate.
   - **Fix:** Decouple execution-order parity from direction (e.g., run `full` first on pairs 1, 2, 5 or 1, 4, 5 so both directions experience both orders while keeping 3 full-first and 3 selected-first pairs overall).

2. **Pooled 6-pair median for token savings masks severe per-fixture regressions, and C3 fixture provenance is unconstrained**
   - **Location:** `.planning/milestones/agent-context-selection/notes/agent-context-selection-plan.md:34,71,73,75`
   - **Issue:** §9 gates recovery time **per fixture** ("at most 10% per fixture", line 73) but gates token savings only **overall** across all 6 pairs using the midpoint of the two central values (lines 73, 75). Because History 1 ("repeated status") is designed for high compaction while History 2 ("superseded interface with an unresolved failure") exercises failure/history recovery, whenever `max(H2) <= min(H1)` the overall median reduces to `(max(H2) + min(H1)) / 2`, ignoring `min(H2)` and `median(H2)`.
   - **Reproduction:** Suppose History 2 increases token usage on every repeat (`H2 = [-50%, -20%, -10%]`, median `-20%`) while History 1 saves `H1 = [+40%, +45%, +50%]`. Sorted pairs: `[-50%, -20%, -10%, +40%, +45%, +50%]`. The midpoint of the two central values is `(-10% + 40%) / 2 = +15.0%`, which **passes** the `>= 15%` overall threshold despite a 10%–50% token regression on all 3 repeats of History 2. Compounding this, line 71 cites "the pinned trial or compatibility cases in §4" (none are pinned in §4), and §3 line 34 only specifies synthetic data for C1, leaving C3's removable-status volume unconstrained beyond "at least one safely removable status" (line 73)—so History 1's status volume can swing the pooled median arbitrarily.
   - **Fix:** Add a per-fixture token-savings or non-regression floor (parallel to the per-fixture time gate), fix the §4 cross-reference, and state the provenance/realism constraint for the two C3 histories.

3. **C3 correctness gate and stopping rule fail to separate baseline (`full`) failures from treatment (`selected`) failures**
   - **Location:** `.planning/milestones/agent-context-selection/notes/agent-context-selection-plan.md:73,75`
   - **Issue:** §9 requires "every required item is recovered, every result uses the right revision, all correctness checks hold" (line 73) and "A failed correctness check rejects adoption regardless of timing" (line 75), without distinguishing `selected` failures from `full` failures. Furthermore, timing and token counting stop "at the first independently verified correct integrated result" (line 75), with no termination rule for non-converging runs.
   - **Reproduction:** Suppose `selected` passes all 6 pairs cleanly with 25% token savings, while one `full` baseline run fails a correctness check (e.g., distracted by repeated status) and exhausts its turn/time budget without producing a verified correct integrated result. Under lines 73 and 75, that `full`-arm failure either (a) triggers "A failed correctness check rejects adoption", forcing retention of `full` precisely because `full` failed, or (b) leaves `full`'s stop-point and denominator in `100 × (full − selected) / full` undefined, making the run a missing measurement / inconclusive result and again retaining `full`.
   - **Fix:** Scope unconditional adoption rejection to `selected`-arm correctness failures, define the ruling when `full` fails where `selected` succeeds (e.g., dominance vs. invalid fixture/baseline), and define a terminal stop condition (cap/failure boundary) so failed-run cost/timing observations are bounded and retained per §0 Rule C.

4. **Contract contradiction between §2 and C1 on whether superseded contract/interface revisions may be omitted**
   - **Location:** `.planning/milestones/agent-context-selection/notes/agent-context-selection-plan.md:28,30,41,69,73`
   - **Issue:** §2 states two incompatible compaction rules:
     - *Status-only:* "Collapse **only** superseded informational status with identical scope" (line 28) and "**Only** an explicit later status in the same scope and stream can replace an earlier informational status" (line 30), echoed in C1: "Repeated informational status can disappear safely" (lines 41, 69).
     - *Also prior revisions:* "Preserve ... **latest** contract revisions" (line 28) and "A prior revision remains available as history" (line 30), paired with C3 History 2 ("a superseded interface with an unresolved failure", line 73).
   - **Reproduction:** Given a hand-off containing interface revision `v1` (superseded by `v2`) plus an unresolved failure: if C2 omits `v1` and keeps `v2` + a history reference (per "latest contract revisions" / "prior revision remains available as history"), it violates "Collapse only superseded informational status" and fails a strict C1 oracle that only allows repeated informational status to disappear. Conversely, if C2 retains `v1` (per status-only), then "prior revision remains available as history" is unused and C3 History 2's superseded interface is never compacted by the view.
   - **Fix:** State explicitly whether superseded typed contract/interface revisions are (a) collapsible into checked history references alongside superseded informational status (updating lines 28, 30, 41, 69 to match), or (b) always retained in full (removing the implication in lines 28 and 30 that prior revisions are moved out of the view).

5. **Phase 2 vs. Phase 3 ownership conflict on skill docs and version bumps**
   - **Location:** `.planning/milestones/agent-context-selection/notes/agent-context-selection-plan.md:12,21,45,53,70`; `.devtools/project.md:30-32,101,106`
   - **Issue:** §5 line 53 assigns `docs/handoff.html`, the hand-off and takeover references, and the release decision to Phase 3, while the same paragraph requires: "Each changed skill ships its corresponding page, version bump, generated plugins and refreshed component index in the same change." Yet Phase 2 implements the opt-in view through the `dev-handoff` takeover/pilot entry point (§1 line 21, §4 line 45, §9 line 70), modifying `skills/dev-handoff/`, and §0 line 12 binds every phase spec to all seven rules in `.devtools/project.md` (including version bump at line 101 and updating `docs/` in the same PR at line 106). Phase 2 cannot simultaneously defer `docs/handoff.html` and the release decision to Phase 3 (which may delete the experiment on a negative result, §4 line 49) and ship `docs/handoff.html` + a version bump in Phase 2's own change.
   - **Fix:** Clarify in §5 whether Phase 2 lands as an internal/undocumented pilot (explicitly discharging `docs/handoff.html` and `release_plugins.py bump` as deferred to Phase 3's publish-or-remove decision, or holding merge/release until Phase 3) rather than contradicting its own sentence on line 53.

---

### What I verified

- **Relative link and project-policy alignment:** `[project policy](../../../../.devtools/project.md)` at plan line 12 resolves cleanly from `.planning/milestones/agent-context-selection/notes/agent-context-selection-plan.md` to `.devtools/project.md`; the milestone lane, review-round storage (`notes/reviews/`), numbered records, full-CI-once-at-close cadence, and `auto=true` boundaries align with `.devtools/project.md:49-51,77,87-88,110-115`.
- **Fail-safe budget and integrity semantics (§2):** The UTF-8 byte budget applied to the complete rendered view including references, overflow fallback to the full verified input with a reason (never silent truncation), retention of unclassified prose/inventory, and stopping takeover on corrupt source/required evidence/inventory (lines 28–30) are internally consistent once Finding 4 is resolved.
- **Phase dependency ordering and pending-close semantics (§3, §9):** C1 → C2 → C3 ordering, C3's dependency on the recorded R3 baseline decision in `dependency-update-routing`, and leaving C3 pending (rather than closing) when R3 is absent or C3 is unlaunched (lines 5, 34, 75) are consistent.
- **C1 oracle structure (§4, §9):** Using an out-of-band manifest, single-item mutation checks (omission, stale replacement, missing reference), and negative controls (forged supersession, ambiguous status, competing scopes) is implementable and falsifiable once Finding 4 clarifies the allowed omission set.

---

### What I could not check

- Files referenced by the plan but absent from the supplied packet: `auto-intake.md` (lines 3, 65, 79 — `auto=true` delegation, live-run authorization authority, and Gemini model binding), `history/agent-context-selection-plan.md` (line 3), `.devtools/review_tool.settings.json`, `CONTRIBUTING.md`, `docs/handoff.html`, `skills/dev-handoff/scripts/handoff.py` (`check_note`, `takeover`), `skills/milestone/process-phase/references/agent-delegation.md`, `devtools/build_plugins.py`, `devtools/release_plugins.py`, `usage_capture.py`, and `review_tool.py`.
- External / repository state not in the packet: baseline commit `fa7dc5308443bc88264c4c340465f0d3b8dc01c7`, admission digest `5710484963bb6002711d998f357d86308ec3f16f4018b3e594d1dd06cfcf9b47`, GitHub issue `#112`, the December 10 dependency-routing research note, the `dependency-update-routing` R3 decision, and installed `dvtm 0.1.91` behavior.

VERDICT: CHANGES_REQUESTED