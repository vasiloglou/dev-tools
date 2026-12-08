I reviewed the plan and the phase-1 spec at `347b915`, and my verdict is that they need changes before the plan gate. Both SHA-256 values match the brief. Everything below comes from reading the code; I ran no reproductions because this session was read-only.

**Answer to the brief's question:** not as written. A phase run in one assistant turn can never pass the proposed check. The client versions installed on this machine produce no measured usage. And nothing protects existing users who can't capture.

## 1. Findings

**F1 (blocking): the check cannot pass while a phase runs inside one turn.**
- **Where:** plan §2 and §4; spec line 9 ("on phase entry establish a binding… a completed measured driver run from that activation").
- **What is wrong:**
  - `hook()` creates a run only on `UserPromptSubmit`, and only if the worktree is already armed (`skills/coders/scripts/usage_capture.py:153-165`).
  - A turn that arms at phase entry started before the arm, so it gets no run. Its `Stop` event becomes an `orphan_events` entry (`usage_capture.py:181-184`).
  - The next turn's run is still `open` while that turn works, so it isn't "completed".
  - A run's milestone and phase are copied when it starts (`usage_capture.py:92`). Re-arming for phase-2 partway through a turn therefore doesn't rebind the open run. The docs say as much: "Re-arm between prompts" (`docs/token-accounting.html:56`).
- **Consequence:**
  - `process-milestone … auto=true` does phase entry, implementation and completion in one turn, so it is always refused.
  - With `auto=false`, the earliest passing point is two owner prompts after the arm, not "before implementation".
  - Phase-2 inside the same turn finds nothing bound to phase-2.
- **Reproduce (by reading):** arm, then in the same turn the session's `Stop` reaches the `len(candidates) != 1` branch with no `previous` row, so it lands in `orphan_events`. Nothing in the journal ever reads "completed".
- **What the plan needs:** say which turn counts as evidence, and how auto or single-turn runs satisfy the check.

**F2 (blocking): the client versions installed here measure nothing, and the plan rules out the fix.**
- **Where:** plan §7 ("provider adapter expansion… outside"), plan §9 ("Verify a real driver turn"), spec line 12.
- **What is wrong:**
  - `usage_accounting.py:21-22` pins the accepted writers to `claude 2.1.334` and `codex 0.173.0 / 0.174.0-alpha.17`.
  - `claude_observation` (line 179) and `codex_observation` (line 154) mark any other version `unsupported_source`.
  - This machine reports `2.1.337 (Claude Code)` and `codex-cli 0.174.0`. I ran `--version` on both.
- **Consequence:**
  - Every native-trace run here ends with `measurement: "unavailable"` (`usage_capture.py:136-137, 197`), so the enforced check refuses every phase.
  - §9's real-turn verification can't succeed without the writer work that §7 excludes.
  - Under default enforcement, every client upgrade would block all phases for every user until a new plugin ships.
  - This may also explain the empty journal from December 7, which the spec cites but never diagnoses.

**F3 (blocking): nothing keeps existing users who can't capture from being blocked.**
- **Where:** plan §2, §5 and §6 ("Refuse with recovery instructions").
- **What is wrong:**
  - Only the two custom stream controllers were ever verified. Ordinary terminal sessions (TUI startup, hook trust) were left unverified (`.planning/milestones/development-token-accounting/004-phase-3.md:83,88`; `docs/coders.html:91`).
  - `HARNESSES` is just `("codex", "claude")`.
  - The plan has no opt-out, project setting, owner override or degraded "record as unmeasured" mode.
  - No test is planned for a project that never opted in.
- **Consequence:** after the release, any project running `process-phase` from a stock Claude Code or Codex terminal, another driver, or with no trace root configured is refused at phase entry. That is exactly the "breaking existing users" case the question asks about.

**F4 (blocking): the default journal may not be the journal the hooks write to.**
- **Where:** plan §3 and §5; spec line 9 ("default per-user private journal").
- **What is wrong:**
  - `hook` requires `--journal` (`usage_capture.py:318`), and `--trace-root` is optional (line 320). Without it a run records `unconfigured_trace_root` (line 110).
  - Existing users' hooks and controllers name an explicit journal.
  - The plan doesn't say how the check finds the journal and trace root that the event source actually writes to.
- **Consequence:**
  - If `arm` or the check uses the default while the hooks write elsewhere, capture fails silently and the phase is refused.
  - The spec's tests run the CLI "with no explicit journal and with the existing explicit option", but never pair it with the journal the hooks are configured for.

**F5 (hardening): the journal has no notion of an "activation", and adding one risks older readers.**
- **Where:** plan §2 and §6; spec line 9 ("preserve its activation boundary").
- **What is wrong:**
  - `arm()` overwrites `worktrees[key]` and stores no activation id or time (`usage_capture.py:75-78`).
  - `read_capture_state` rejects any `version` other than 1 (`usage_accounting.py:385`).
  - The spec defines neither the new field, nor how a same-phase re-arm keeps the old boundary, nor whether the version changes.
- **Consequence:**
  - If the version is bumped, older released plugins and importers reading the shared default journal fail with `unsupported usage journal`.
  - If it isn't bumped, the schema change has no stated compatibility contract.
  - Either way, existing journals can be hit, which §5 promises to keep supported.

**F6 (completeness): "measured" is undefined, and Claude rows are always partial.**
- **Where:** plan §2 ("Partial counters remain visible"); spec line 9 ("measured driver run").
- **What is wrong:** `claude_observation` always returns no output counter (`usage_accounting.py:194`), so every Claude row gets `usage_basis: "partial"` (line 211).
- **Consequence:** if "measured" is checked per row, Claude drivers never pass. If it means the run-level `measurement == "observed"`, they do. The spec has to pick one, and the tests have to pin it.

**F7 (completeness): the spec doesn't discharge the standing design rules by name, as `.devtools/project.md` requires.**
- **Where:** spec lines 14-15.
- **What is missing:**
  - No functions are named, and neither is the test that fails without the change.
  - It doesn't say what was checked for Claude Code versus Codex (paths, `${CLAUDE_PLUGIN_ROOT}`, how the skill is invoked).
  - It names no specific site capture.
  - It lists only "the token accounting page". `docs/coders.html:88-92` also describes arming and hooks, and the workflow pages will describe the new prerequisite.

**F8 (style): plan §9 says "unittest discovery".** The project's gates use pytest. No observable consequence.

## 2. Checked and found true

- Both file hashes match the brief, and HEAD is `347b915`.
- The components the plan reuses exist:
  - `private_path` already refuses symlinks and paths inside the worktrees.
  - The arm and hook lifecycle exists.
  - `project_identity`, `worktree_roots` and `digest` exist.
  - `capture_review` already records review runs with role `review`, which supports excluding review-only evidence.
- Bindings are keyed by worktree digest, which supports the wrong-worktree negative tests.
- The prior record does say hooks alone didn't prove capture (004-phase-3 lines 83 and 88), as plan §1 states.
- §10 correctly leaves release tagging, publication and merge with the owner.

## 3. Could not check

- **Behaviour at runtime:** plan mode and the brief's read-only rule prevented creating a scratch git repo and journal. F1, F4 and F5 come from reading the code, not from runs.
- **Native hook firing and trust in the local clients:** this needs live client sessions and their trust prompts.
- **The cause of the December 7 empty journal:** the spec gives no artifact for it. The writer pin in F2 is a plausible cause, but I didn't confirm it.

VERDICT: CHANGES_REQUESTED
