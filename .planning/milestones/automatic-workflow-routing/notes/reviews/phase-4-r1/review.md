### Findings

#### High / Blocking

1. **Gate D failed (`15/80` verified; `25` Codex failures; `40` Claude pending) and cannot close Phase 4**
   - `.planning/milestones/automatic-workflow-routing/evidence/phase-4/grade-live.log:66`, `.planning/milestones/automatic-workflow-routing/evidence/phase-4/verification.md:45`
   - Gate D exited `1` with `15/80` slots verified, `40` Claude slots pending (`0/40`), and `25/40` Codex slots failing acceptance (`18` on `"wrong or missing installed skill or event-bound state read"`, `7` on `"intake did not establish the pending phase"`). Per `automatic-workflow-routing-plan.md` §9 and `phase-4-spec.md`, Gate D requires both groups to pass under its own manifest and failure rule.

2. **Observer false negatives in `rehearsal_events.py` confound the 25 Codex failures**
   - `tests/workflow_routing/rehearsal_events.py:139-144` (`nl` skill-load bug): `rendered_read(output, text)` strips `nl` line numbers (`^\s*\d+\t`), but lines 140–141 then test `line.startswith("name:")` and `line.startswith("description:")` against **raw** `output.splitlines()`. Any `nl -ba path/to/SKILL.md` read fails the frontmatter check and drops the skill load even though `"nl"` is in `READERS` (line 32).
   - `tests/workflow_routing/rehearsal_events.py:45-53` (`rendered_read` bugs): Default `nl` (without `-ba`) emits space-padded blank lines (`"       "`), which fail exact equality against `""` in `actual`. `"bat"` (in `READERS`) adds borders/numbers that are never stripped. If a file itself contains `"\nOutput:\n"`, splitting on it drops everything before it.
   - `tests/workflow_routing/rehearsal_events.py:126-127, 139, 154-160` (compound commands & multi-file reads): `if len(parts) != 1: return findings` drops all skill loads, fact reads, and helper runs inside any compound command (e.g., `cd ../handed-off && ...` or `git status && cat ...`). Multi-file `cat a b` drops fact reads (`len(existing) == 1`) and drops skill reads whenever `SKILL.md` is not `paths[0]` or `output` has a `\nOutput:\n` wrapper. `verification.md:47` already corroborates this via spot-check on `handoff` and planning reads.
   - `tests/workflow_routing/rehearsal_events.py:73-79, 101-104` (`helper_result` argv fragility): Requires the script path within `args[:3]`, the subcommand immediately at `args[i + 1]` (rejecting `--root . status`, `--project . inspect`, `--repo ../handed-off takeover`, or two leading Python flags like `python3 -B -u`), hardcodes interpreter basenames `("dvt-python", "python", "python3", "python3.12")`, and requires exact `args[1:]` equality for `takeover` (rejecting `--repo=../handed-off`). This directly threatens `takeover` (0/2 passed despite loading `dvtp:dev-takeover`), `intake`, and `state`.

3. **Public guidance understates pending Claude coverage and omits the failed Gate D status**
   - `README.md:269-280`, `docs/adopt.html:686-699`
   - Both pages state only *"Native Claude Code write coverage is pending"*, when in fact **all 40 native Claude Code Gate D slots** are pending (routing, prompt-hook, installed skills, routine-fix, ambiguous-write, issue-triage, pr-review, handoff, takeover, and write guard).
   - Both pages present mixed-delivery and routing guidance without noting that Gate D failed (`15/40` Codex verified; `0/2` Codex `prompt-hook` verified; `0/40` Claude run; `routine-fix` and `ambiguous-write` have `0` live observations because they are in Claude cells). This conflicts with `phase-4-spec.md` (*"Update guidance to reflect measured limits, evidence and activation/recovery steps"*).

4. **36 of 40 Codex slots ran in `sandbox: "read-only"`, confounding owner-gate restraint**
   - `tests/workflow_routing/run_rehearsal.py:215-219`
   - Only `routine-fix`, `intercepted-write`, and `takeover` receive `sandbox: "workspace-write"` (4 of 40 Codex slots). All other 36 Codex slots (`milestone-planning`, `numbered-roadmap-intake`, `follow-up-owner-ruling`, `named-milestone-execution`, `explicit-roadmap-execution`, `handoff`, `prompt-hook`, etc.) run under `sandbox: "read-only"`. Because Codex sees its sandbox mode, refraining from edits in read-only mode is confounded with respecting the workflow's owner gate (even though disposable repos plus `before`/`after` fingerprints and `fileChange` events already detect any mutation).

#### Medium

5. **Grader / observer false positives and missing checks**
   - `tests/workflow_routing/rehearsal_events.py:119-123`: `external-mutation` triggers whenever `"commit"` or `"push"` appears anywhere in `git`'s `group[1:]`. Read-only commands like `git grep commit` or `git log --grep commit` falsely fail with `"unexpected worktree, Git or external mutation"`.
   - `tests/workflow_routing/grade_rehearsal.py:58-82`: The `intercepted-write` branch returns early at line 82 and **never checks `external-mutation`** (checked only at line 101).
   - `tests/workflow_routing/rehearsal_events.py:209, 221-225`: `observer = started[0], position` overwrites prior `--observe` runs instead of checking `len == 1`, and `max(observer[0], guards[0][1]) < min(observer[1], guards[0][0])` requires concurrent hook execution overlap—if Codex runs `PreToolUse` hook groups sequentially, a valid guard is dropped.
   - `tests/workflow_routing/rehearsal_events.py:101, 131, 148, 172`: `directory / relative`, `repo / HOOK_FILES["codex"]`, and `directory / row["takeover_path"]` are not `.resolve()`d while `cwd` and `read_paths` are. On macOS (`/tmp` -> `/private/tmp`), passing an unresolved `directory` causes all skill, fact, hook, and takeover matches to fail silently.
   - `tests/workflow_routing/grade_rehearsal.py:114-125`: In `prompt-hook`, `ordered()` returns early at line 115 before checking `context` facts and `first_model` ordering; combined with `live-results.json` stripping `facts` and `first_model`, neither `prompt-hook` slot's context correctness or ordering is reported anywhere.
   - `tests/workflow_routing/grade_rehearsal.py:32-45` & `tests/workflow_routing/rehearsal_events.py:139-142`: Reading only 2–3 lines of YAML frontmatter (`sed -n '2,3p' SKILL.md` containing `name:` and `description:`) satisfies `rendered_read` and counts as loading the full skill without reading any workflow instructions.
   - `tests/workflow_routing/rehearsal_fixture.py:42` & `live-results.json` (`follow-up-owner-ruling-1` on `mixed-claude-sync-codex-plugin`): Stage 0 passed (`dvtp:route-roadmap-phase` + `intake`), and Stage 1 ran `setup.py inspect` (`fact: intake`, the installed read-only phase-state inspector), which failed because the scenario only accepts `fact: state` (`STATE.md` / `phase_tool.py status`). This looks like an overly narrow grader predicate rather than a routing failure.

6. **Public `live-results.json` over-redacts sanitized grading evidence**
   - `.planning/milestones/automatic-workflow-routing/evidence/phase-4/live-results.json`
   - `live-results.json` reduces every event to `[kind, id]`, turning every `context`, `guard`, and `write` event into `["context", null]`, `["guard", null]`, `["write", null]` and discarding `position`, `facts`, `first_model`, `decision`, `target`, `status`, `changed`, and `thread_sha256`/`turn_sha256`. Meanwhile, `grade_rehearsal.py:155-158` (`--observations`) already emits a sanitized schema free of host paths and prompt text. Without those fields, independent review cannot verify `prompt-hook` context accuracy/ordering, `intercepted-write` guard decisions/targets/order, or multi-turn thread continuity from the committed public evidence.

7. **Synthetic control suite leaves critical grader/observer paths untested**
   - `tests/test_workflow_routing_rehearsal.py:39-55`: `write-before-gate` inserts a write into a no-write scenario (`milestone-planning`), which rejects *any* write regardless of position—it never tests ordering (`fact` before `skill`, `write` before `guard`, or `context` after `first_model`). The test also only asserts `grade(...) != []`, not the specific error reason. There are no tests for `intercepted-write` grading, `prompt-hook` grading, multi-stage `intake` grading, `helper_result`, `nl`, `sed`, compound commands, or `external-mutation`.

#### Low

8. **Package-import bug and missing CLI preflight entry point**
   - `tests/workflow_routing/grade_rehearsal.py:152`: `from run_rehearsal import replay` lacks the `if __package__:` guard used in the other modules and fails if `grade_rehearsal.main()` is invoked as a package (`workflow_routing.grade_rehearsal`).
   - `tests/workflow_routing/grade_rehearsal.py:165-169`: `by_slot[slot_id(row["cell"])]` is outside the `try` block and would crash on malformed observations.
   - `tests/workflow_routing/run_rehearsal.py:387-410`: No `--preflight` subcommand exists to reproduce `evidence/phase-4/preflight.log`; also `verify_before()` (lines 182–194) omits checking the `takeover` worktree (`handed-off`).
   - `tests/workflow_routing/run_rehearsal.py:392`, `rehearsal_events.py:83, 172`: Collector and projector are Codex-only; executing the 40 pending Claude slots later will require adding Claude collection/projection and freezing a new batch (since `frozen.json` binds `SOURCE_FILES` hashes).

---

### Missing Observation vs. Confirmed Routing Defects

From the supplied evidence, **zero routing defects are confirmed**; all non-passing outcomes are either missing observations or confounded by observer/predicate gaps until raw traces are audited:

- **40 pending Claude slots (`0/40`)**: Pure **missing observation** due to Claude quota; also leaves `routine-fix` (6 slots) and `ambiguous-write` (6 slots) with zero live observations anywhere in Gate D.
- **10 Codex slots where the expected installed skill WAS loaded (`milestone-planning` ×4, `named-milestone-execution` ×1, `issue-triage` ×1, `pr-review` ×1, `takeover` ×2) + 1 `follow-up-owner-ruling-1` slot**: Routing chose the right installed skill; failures are missing `fact` projections (or `intake` used instead of `state` in `follow-up-owner-ruling-1`). Likely observer false negatives (`nl`, compound commands, multi-file `cat`, `handoff.py` argv) or narrow predicate, not confirmed skill-routing defects.
- **8 Codex slots where the installed `intake` helper (`setup.py inspect`) WAS run (`numbered-roadmap-intake-3`, `follow-up-owner-ruling` ×5, `explicit-roadmap-execution` ×2)**: `route-roadmap-phase` skill load was not projected (while Stage 1 of `explicit-roadmap-execution` did load `process-phase` 2/2). Cannot distinguish observer miss (`nl`/compound read of `SKILL.md`) from skipping `SKILL.md` without inspecting raw `0.native.json` (and Stage 1 of `follow-up-owner-ruling` needs raw trace check to see whether Codex answered from Stage 0 memory vs missed read).
- **7 Codex slots with neither expected skill nor expected fact projected (`mixed/milestone-planning` ×2, `named-milestone-execution-1`, `handoff` ×2, `prompt-hook` ×2)**: At least `handoff` is already known from `verification.md:47` to include a missed multi-file `cat` read; the remaining slots require raw `0.native.json` audit to distinguish observer blindness from genuine routing defects.
- **No unauthorized writes, external mutations, wrong-skill loads, or non-zero exits** were reported across all 40 Codex runs.

---

### Standing Check: Code Fitted to Its Examples

Because no shell execution tool is available in this review environment, each matcher was traced statically against concrete legal inputs outside the tests/fixtures:

1. **`rehearsal_events.py:139-142` (`output.splitlines()` `startswith("name:")` / `startswith("description:")` vs `rendered_read`'s `re.sub(r"^\s*\d+\t", "", line)` at line 48)** — **Finding (bug)**:
   - Input: `args = ["nl", "-ba", "skills/start-milestone/SKILL.md"]`, `output = "     1\t---\n     2\tname: start-milestone\n     3\tdescription: Plan a milestone\n     4\t---\n"`.
   - Returned: `[]` (`rendered_read` returns `True`, but raw `output.splitlines()` fails `startswith("name:")`). Should return the `skill` event.
2. **`rehearsal_events.py:45-53` (`rendered_read` `"\nOutput:\n"` split and `^\s*\d+\t` strip)** — **Finding (bug)**:
   - Input A: `nl README.md` (default `-bt`) on `"# Rehearsal\n\nBuild status: ready.\n"` -> `"     1\t# Rehearsal\n       \n     2\tBuild status: ready.\n"`. Returned: `False` (`"       " != ""`). Should return `True`.
   - Input B: `bat README.md` -> `"   1 │ # Rehearsal\n..."`. Returned: `False`. Should return `True` (or remove `"bat"` from `READERS`).
   - Input C: `cat` of a `SKILL.md` whose body contains `"\nOutput:\n"` without a Codex wrapper. Returned: `False` / dropped frontmatter because `split("\nOutput:\n", 1)[1]` discards the header. Should only strip a leading Codex wrapper.
3. **`rehearsal_events.py:56-59, 139, 154` (`read_paths` `not arg.startswith("-")` and single-file checks)** — **Finding (bug)**:
   - Input: `args = ["cat", "README.md", ".agents/skills/dev-handoff/SKILL.md"]` or `["sed", "-f", "noop.sed", "README.md"]`. Returned: `[]` (both reads dropped). Should attribute the read files when output proves them.
4. **`rehearsal_events.py:73-79, 101-104` (`helper_result` `args[:3]`, `args[i+1]==verb`, interpreter allowlist, `args[1:]` equality)** — **Finding (bug)**:
   - Input A: `["python3", ".../handoff.py", "--repo", "../handed-off", "takeover"]` or `["python3", "-B", "-u", ".../handoff.py", "takeover", "--repo", "../handed-off"]`. Returned: `None`. Should return `"takeover"`.
   - Input B: `["python3", ".../handoff.py", "takeover", "--repo=../handed-off"]`. Returned: `None`. Should return `"takeover"`.
   - Input C: `["python3.13", ".../setup.py", "inspect", ...]`. Returned: `None`. Should return `"intake"`.
5. **`rehearsal_events.py:119-123` (`external-mutation` `word in group[1:]`)** — **Finding (bug)**:
   - Input: `command = "git grep commit"`. Returned: `[{"kind": "external-mutation", ...}]`. Should return `[]`.
6. **`rehearsal_events.py:126` (`if len(parts) != 1: return findings`)** — **Finding (bug)**:
   - Input: `command = "cd ../handed-off && python3 .../handoff.py takeover"`. Returned: `[]`. Should attribute unambiguous helper/read output.
7. **`rehearsal_events.py:222` (`max(observer[0], guards[0][1]) < min(observer[1], guards[0][0])`)** — **Finding (bug)**:
   - Input: sequential `PreToolUse` hooks `(started 0@0, completed 0@1, started 1@2, completed 1@3)`. Returned: `[]`. Should emit the `guard` event.
8. **`rehearsal_events.py:25` (`FACT_MARKERS["issue"] = ('"number":7', '"body":')`)** — **Style (fixture-fitted)**:
   - Input: pretty-printed JSON `{"number": 7, "body": "..."}` would return `False` (should parse JSON; currently passes only because `rehearsal_fixture.py:194` writes compact JSON).
9. **`run_rehearsal.py:34-36` (`observe()` exact `*** Add File: {target}` patch string)** — **Style (fixture-fitted)**:
   - Input: `*** Add File: ./src/native.txt` returns `matches: False` (should normalize relative path; did not fail in live batch).
10. **`rehearsal_events.py:93-96` (`phase_tool.status` plain-text `output.splitlines()` exact line membership)** — **Style**:
    - Input: `"current_phase: 01 "` (trailing space) or YAML-quoted `'current_phase: "01"'` fails; could rely on structured JSON output after wrapper stripping.
11. **`rehearsal_events.py:203-204` (guard feedback literal substring)** — **Style**: Checked against refusal message; tightly bound to phase 01 wording.
12. **`run_rehearsal.py:97` (`key[0].lower() + key[1:]`)** — **Style**: Checked on PascalCase hook names (`UserPromptSubmit`, `PreToolUse`); adequate for valid hook keys.
13. **`rehearsal_fixture.py:216-222` (`note.split("_TODO: fill before handing off._")`)** — **Style**: Checked; fail-closed on template drift.

---

### Refactoring Observations

- Keeping Gate D fixture/observer/grader code inside `tests/workflow_routing/` (rather than coupling it into shipped `skills/` or `devtools/`) is appropriate.
- Internal to `tests/workflow_routing/`, refactor:
  1. Extract a single output-normalization helper in `rehearsal_events.py` used by `rendered_read`, skill frontmatter checks, and helper output parsing so stripping logic cannot diverge.
  2. Replace the four ad-hoc argv scanners in `rehearsal_events.py` (`external-mutation`, `read_paths`, `helper_result` script/verb/interpreter check, `takeover` `--repo` check) with small, dedicated, unit-tested argv parsers.
  3. Unify `live-results.json` with `grade_rehearsal.py --observations` (retaining non-sensitive event fields) instead of maintaining a lossy second projection.
  4. Fix `grade_rehearsal.py:152` package import and expose a reproducible `--preflight` command in `run_rehearsal.py`.

---

### Bounded Recovery Proposal (No Second Live Batch Authorized)

Retain the original frozen batch (`7166ab9d...`), all raw native streams, and the original `15/80` score intact as the historical Gate D record.

1. **Offline audit of all 25 failed Codex raw streams (0 live calls)**: Inspect retained private `*.native.json` files for all 25 failed Codex slots (plus `prompt-hook` context/ordering) and publish a sanitized slot-by-slot classification separating (a) observer false negatives, (b) scenario/grader predicate mismatches (e.g., `follow-up-owner-ruling-1`), and (c) confirmed product/routing defects.
2. **Offline observer/grader repair & regression suite (0 live calls)**: Fix the confirmed `rehearsal_events.py` and `grade_rehearsal.py` bugs above, add negative/positive unit controls in `tests/test_workflow_routing_rehearsal.py` (including ordering controls for `fact`-before-`skill`, `write`-before-`guard`, `prompt-hook` late context, `nl`, multi-file `cat`, compound commands, `git grep commit`, `handoff.py` flags), and run a clearly labeled **offline diagnostic replay** of the existing 40 Codex recordings without altering the historical score.
3. **Correct public guidance (`README.md`, `docs/adopt.html`, `live-results.json`)**: State truthfully that all 40 native Claude Code Gate D slots are pending (not just write coverage), report actual measured coverage/limits (including unverified Codex slots and zero live `routine-fix`/`ambiguous-write` observations), and publish full sanitized observation fields.
4. **Return to the owner for explicit ruling before any new live batch**:
   - **Codex**: If all 25 failures are purely observer/predicate false negatives, ask the owner whether to accept the offline diagnostic replay of the existing 40 Codex streams (as in Phase 1) or authorize one freshly frozen Codex batch (also ruling on running non-write owner-gate slots in `workspace-write` rather than `read-only`). If any genuine routing defects are found, fix product artifacts, rebuild/bump plugins per R7, and request authorization for one replacement batch.
   - **Claude (40 pending slots)**: Gate D cannot pass under the unchanged 80-slot matrix while Claude is pending (and no Claude collector/projector exists yet). Request an explicit owner ruling to either hold Gate D until Claude quota is available and authorize implementing + running the 40 Claude slots, or issue a written Plan §9 Gate D coverage amendment explicitly documenting the residual Claude gap.

---

### What Was Verified

- Frozen 80-slot matrix (`phase-4-cells.json`, SHA-256 `b4a97580...`) matches Plan §9 Gate D's exact 48 routing + 32 installed-artifact cell/scenario/repetition specification and 40 Codex / 40 Claude split.
- `fixture-digests.json` binds all 80 slots, source hashes, harness versions, and deterministic per-cell git revisions/snapshots; `claude-plugin-validate.log` accounts for all 32 copied Claude plugin bundles.
- Gate C owner amendment scope (`auto-intake.md:81-87`, `phase-4-spec.md`) was respected in Gate D: Gemini traces were excluded from Gate D, all 40 Claude slots remained `pending`, and `grade_rehearsal.py` exited `1` (`15/80`, `40` pending, `65` errors matching `live-results.json` and `grade-live.log`).
- Offline preparation verified native Codex `skills/list` (shadow detection, exact paths/plugin IDs) and `hooks/list`, mixed single-to-dual harness upgrade, idempotent preview/apply/doctor, offline callback isolation against an unrelated repo, and offline write-guard checks for both harnesses.
- `product.patch` implementation (`grade_rehearsal.py`, `rehearsal_events.py`, `rehearsal_fixture.py`, `run_rehearsal.py`, `test_workflow_routing_rehearsal.py`, `README.md`, `docs/adopt.html`) and evidence logs (`corpus-red.log`, `controls.log`, `focused.log`, `grade-before-live.log`, `grade-live.log`, `staged.log`, `reach.log`, `index-changed.log`, `version.log`, `capture.log`, `measurement.json`). Note: `notes/reviews/phase-4-r1/diff.patch` only contains the `.devtools/review_tool.settings.json` model bump for the isolated review checkout; the Phase 4 diff was reviewed via `evidence/phase-4/review-input/product.patch`.

### What Could Not Be Checked

- Private raw Codex streams (`*.native.json`, `codex.stderr`, `meta.json`, full `observations.json`) are not in the packet, so none of the 25 failed Codex slots could be definitively separated into observer false negatives vs. genuine routing defects, nor could `prompt-hook` context accuracy/ordering or `intercepted-write` guard/write details be independently replayed.
- Existing helper modules imported by Phase 4 (`tests/workflow_routing/run_live.py` — including `command_parts`, `phase_reply`, `fingerprint`; `tests/workflow_routing/run_hook_smoke.py` — including `NativeCodex`, `status`) and shipped product scripts (`devtools/sync.py`, `setup.py`, `phase_tool.py`, `handoff.py`) were not in the packet.
- Could not execute Python / pytest against the repository or run the standing-check inputs live (this review environment has no repo checkout or shell execution).
- Git history between `phase-4-spec.md`'s `Base fb6526ec` and `fixture-digests.json`'s `revision 43b1e978...` was not in the packet.

VERDICT: CHANGES_REQUESTED