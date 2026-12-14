**Visibility check:** The last changed test file in the supplied patch is `tests/test_usage_capture.py`.

---

### Confirmed Defects

#### 1. `observed()` rejects `confirm`/`attest` whenever any subsequent turn exists in the journal (breaks live hooked agents)
- **Location:** `skills/commit-checks/scripts/governed.py:501-512`
- **Issue:** On `finishing=True` (`confirm` and `attest`), `observed()` fetches `latest = json.loads(capture["check_phase"](*args, None, True))[-1]` and requires `json.loads(checked) == latest` (line 509). In a real hooked Claude/Codex session, Turn A cannot attest itself before `Stop` fires, and starting Turn B to run `milestone attest` / `governed.py attest` fires `UserPromptSubmit`, appending an `"open"` Turn B at `runs[-1]`. Similarly, any later interrupted/failed turn becomes `[-1]`. The check passes only in the test harness (`tests/test_governed_completion.py:281-298, 468-477`) because the tests invoke `attest` directly from Python without starting a new hooked turn.
- **Legal missing input / Minimal repro:**
  1. Arm phase, submit Turn A (`UserPromptSubmit`), run `governed.py enter` (stamps `run_A`), stop Turn A with measured usage (`run_A` is `completed`, `observations=1`, `known > 0`).
  2. Start Turn B (`UserPromptSubmit` with `turn_id=b`) in the same session so the agent can execute completion.
  3. Run `governed.py attest` (or `milestone attest`) with `completed = run_A["id"]`.
  4. `latest` is `run_B` (`status: "open"`), `json.loads(checked)` is `run_A`, so `json.loads(checked) == latest` fails and `attest` refuses.

#### 2. `judge()` + `replay_range()` permanently rejects concurrent branches once `target` completes a phase, and breaks legitimate merge commits
- **Location:** `skills/commit-checks/scripts/governed.py:421-478` (specifically lines 444-466 and 476-478)
- **Issue:**
  1. `replay_range()` passes `[target, *bases, *others]` as `protected` to `judge()` for **every** intermediate commit in `target..tip`. Inside `judge()`, every `authority` in `enabled` (including `target`) forces `after` to contain all prior completion records, companions, attestations, and `completed_phases` from `target` (lines 440-453). Once `main` advances with a new completed phase after a feature branch forks, every pre-merge commit on the feature branch fails `judge()` — even **after** cleanly merging `main`, violating §7 ("Never rewrite").
  2. On a merge commit `M` (first parent `feat`, second parent `main` carrying a completed phase), `judge()` diffs `before = parents[0]` against `M`:
     - Line 460 runs `Unit(feat, ...).replay(M, record)`, which fails because `expected["revision"]` is `feat` (not the commit on `main` that attested the phase) and `changes(feat, M)` contains `main`'s product files.
     - Line 466 calls `attribution(before, proposed, paths)` using `changes(parents[0], M)` without intersecting across `*others` (unlike `Tree.credited` at lines 125-127), rejecting normal merge commits that lack a `Coded-By:` trailer whenever `main` touched counted files.
- **Minimal repro:**
  1. On governed `main` at commit `A`, create branch `feat` and commit `C1` (`src/a.py`, `Coded-By: human`).
  2. On `main`, complete a phase in commit `B` (adds `002-phase-1.md` + `completion.json`).
  3. On `feat`, run `git merge main` -> commit `M`.
  4. Run `governed.py verify --range main..M`. `replay_range` checks `C1` with `authority = Tree(B)` and refuses `"retain prior completion evidence"`; even checking `M` alone fails both `Unit.replay` and `attribution`.

#### 3. Native milestone `base` derived from `git log --reverse -- phase-N-progress.json` drifts or collapses to `HEAD`
- **Location:** `skills/commit-checks/scripts/governed.py:311-312`
- **Issue:** `Unit.scope()` computes a native milestone's `base` as `history[0]^` where `history` is the commit log of `phase-N-progress.json`, falling back to `tree.rev` (`HEAD`) if `history` is empty. This is fitted to `tests/test_governed_completion.py:464`, which commits `phase-1-progress.json` immediately after `milestone start`.
  - If an implementer commits any product change `H1` after `milestone start` (on `H0`) before committing `phase-1-progress.json` in `H2`, `base` shifts to `H1`, breaking both `run["governed"]["scope"]` (stamped with `H0` at `enter`) and `attestation["base"]` (`H0`).
  - If `phase-1-progress.json` is never committed, `base` equals `tree.rev` (`HEAD`), collapsing `components_index.py changed --base HEAD --strict`, `comparison(tree, HEAD, HEAD)`, and `tree.credited(HEAD)` to empty ranges (and failing `attestation["base"] == scope["base"]`).
- **Legal missing input / Minimal repro:**
  1. On commit `H0` (with approval/ruling/spec committed), run `milestone start` (`governed.py enter` records `base = H0`; `phase-1-progress.json` is written on disk).
  2. Edit `src/app.py` and commit only `src/app.py` as `H1`.
  3. Commit `phase-1-progress.json` in `H2`.
  4. Run `milestone attest` / `governed.py attest`: `governed.py` computes `base = H1`, which disagrees with both the stamped journal scope (`H0`) and native `attestation.json` (`H0`), permanently refusing completion.

#### 4. `judge()` does not protect `phase-N-ruling.md` or roadmap `DECISIONS.md` exception rows after completion
- **Location:** `skills/commit-checks/scripts/governed.py:282, 303, 320, 449-453`
- **Issue:** `judge()` protects prior approval inputs by constructing `unit = Unit(authority, scope["milestone"], scope["phase"])` and checking `[*unit.inputs, unit.checks]`. However, `Unit.__init__()` initializes `self.inputs = [self.approval, self.spec]` only; `phase-N-ruling.md` (line 303) and `DECISIONS.md` (line 320) are appended only inside `Unit.scope()`, which `judge()` never calls.
- **Minimal repro:**
  1. Complete a governed native milestone phase 1 (committing `002-phase-1.md`, `completion.json`, `phase-1-ruling.md`).
  2. In a subsequent commit, run `git rm .planning/milestones/reader/notes/phase-1-ruling.md` (or tamper with it) and commit.
  3. Run `check.py --staged`, `check.py --range HEAD^..HEAD`, and `governed.py verify --range HEAD^..HEAD`. All exit `0`. (Note: for `DECISIONS.md`, protection should retain prior exception rows rather than freeze the whole file, so later phases can still append new decisions.)

#### 5. `completed()` in `governed.py` is bypassed by a leading newline in `STATE.md`, mishandles multiline YAML lists, and breaks on single-digit-major decimal phases
- **Location:** `skills/commit-checks/scripts/governed.py:32, 140-152, 159`
- **Issue:**
  1. `fields = text.partition("\n---\n")[0]` (line 145) splits on the first `"\n---\n"`. If `STATE.md` starts with a leading newline (`"\n---\n..."`), `fields` becomes `""`, `completed()` returns `set()`, and `phase_status: complete` is never inspected.
  2. `re.findall(r"^completed_phases\s*:(.*)$", fields, re.M)` ignores legal YAML block sequences (`completed_phases:\n  - 01`).
  3. `key.zfill(2)` (lines 148, 151, 159) leaves `"1.1"` as `"1.1"` (`len == 3`), which fails `NUMBER = r"\d{2,}(?:\.\d+){0,3}"` in `Unit.__init__`.
- **Minimal repro (bypass):**
  1. On a governed roadmap repo, write `.planning/STATE.md` as `"\n---\ncurrent_phase: 01\ncompleted_phases: 01\nphase_status: complete\n---\n"` without creating `01-DVT-COMPLETION.json`.
  2. Stage and commit; both `check.py --staged` and `governed.py verify --range HEAD^..HEAD` exit `0`.

#### 6. `governed_replay()` in `phase_tool.py` disagrees with `governed.py` on trial-adoption+completion and diverged branches
- **Location:** `skills/phase/process-phase/scripts/phase_tool.py:5185-5189`, `skills/phase/process-phase/scripts/phase_verification.py:513, 684`
- **Issue:** `governed_replay(root, rev)` only checks `git(root, "ls-tree", rev + "^", "--", ".devtools/governed-completion.json")`.
  - If a commit introduces `.devtools/governed-completion.json` together with a phase completion (violating "trial adoption separately from phase completion"), `rev^` lacks `POLICY`, so `governed_replay` returns `False` and native `phase_verification.py` accepts what `check.py`/`governed.py` rejects.
  - If `origin/main` has `POLICY` while a diverged branch's `rev^` does not, `governed_replay` returns `False` and native verification accepts it.
- **Minimal repro:**
  1. On an ungoverned repo with a native milestone ready to finish, add `.devtools/governed-completion.json` (`{"version": 1}`) in the same commit as `002-phase-1.md` and `attestation.json` (omitting `completion.json`).
  2. `check.py --range HEAD^..HEAD` exits `1` (`"trial adoption separately from phase completion"`), whereas `governed_replay(root, "HEAD")` returns `False` and native `milestone complete` / `phase_verification.replay` accepts.

#### 7. `Unit.proof` breaks post-verification roadmap reviews, overwrites a requirement named `"regression"`, and rejects duplicate gate commands
- **Location:** `skills/commit-checks/scripts/governed.py:291-292, 314-315, 327, 353, 356-359`
- **Issue:**
  1. Line 358 formats the allowed post-verification review prefix as `self.folder + "/milestones/" + (self.milestone or "") + "/notes/reviews/"`. For roadmaps (`self.milestone is None`), this produces `".planning/milestones//notes/reviews/"`, rejecting any roadmap review files committed after `tested` outside `NN-EVIDENCE/`. (`tests/test_governed_completion.py:480` avoids this by passing `review=False`.)
  2. Line 315 assigns `required["regression"] = data["regression"]`. If a legal `roadmap-verification/1` approval has a requirement key literally named `"regression"`, its check command is silently overwritten and dropped; furthermore `data["regression"]` is added after line 292's non-empty string validation.
  3. Line 327 deduplicates commands (`sorted(set(required.values()))`), while line 353 compares against `sorted(g["command"] for g in gates)` without deduplicating. If two requirements share one command and `verification.json` records one gate entry per requirement, `Unit.proof` refuses.
- **Minimal repro (item 2):**
  Provide `01-DVT-VERIFICATION.json` (`format: "roadmap-verification/1"`) with `"requirements": {"regression": "pytest tests/test_reg.py"}` and `"regression": "pytest tests/test_all.py"`. `self.required` becomes `["pytest tests/test_all.py"]`; `"pytest tests/test_reg.py"` is never checked.

#### 8. `produce()` runs strict component comparison against the dirty working tree instead of `tree.rev` (`HEAD`)
- **Location:** `skills/commit-checks/scripts/governed.py:556-568`
- **Issue:** `produce()` runs `components_index.py --root root --no-cache changed --base scope["base"] --strict` on `root` (the working tree), but then constructs `comparison(tree, scope["base"], tree.rev)` from committed `HEAD` (`tree.rev`) without checking that tracked/untracked product files in the working tree match `tree.rev`.
- **Minimal repro:**
  1. Commit an undocumented module `src/unindexed.py` in `HEAD` (fails `components_index.py changed --strict`).
  2. Locally edit `guide/catalog/COMPONENTS.md` (or remove `src/unindexed.py`) in the working tree without staging/committing it.
  3. Run `governed.py attest ...`: `components_index.py` succeeds on the dirty worktree and writes a valid `completion.json` bound to `HEAD` with `components.exit == 0`.
  4. Revert the uncommitted worktree edit, commit `record` + `completion.json`; public replay passes despite `HEAD` failing strict component comparison.

#### 9. `cmd_complete()` crashes with `KeyError` when `base_branch` is omitted in `STATE.md`, and several new CLI paths lack tests
- **Location:** `skills/phase/process-phase/scripts/phase_tool.py:3789, 4161, 4616, 4642`; `skills/phase/process-phase/scripts/milestone_state.py:939-942`; `tests/test_governed_completion.py`
- **Issue:**
  1. `cmd_wave` (line 3789) and `advance_locked` (line 4161) default missing `base_branch` via `.get("base_branch") or "main"`, whereas `cmd_complete` (lines 4616, 4642) indexes `state["base_branch"]` directly.
  2. Against the standing rule in `.planning/milestones/consumer-readiness/notes/phase-4-spec.md` §4 ("A script change comes with a test for every new path"), `tests/test_governed_completion.py` has no tests for: `phase_tool.py advance --to plan_approved`, `phase_tool.py wave-start`, governed roadmap `complete` with `capture=True` (`--usage-stdin`), `milestone_state.py` `amend` / `wave-start` / `wave-resume`, or native milestone `hook_exception: "owner approved"`.
- **Minimal repro (item 1):** Run `phase_tool.py complete --phase 01 --harness codex` on a roadmap whose `STATE.md` omits `base_branch`; raises `KeyError: 'base_branch'`.

#### 10. Smaller input/edge-case defects in `governed.py`
- **Location & Issues:**
  1. `skills/commit-checks/scripts/governed.py:183`: `ack["inventory"] == 1` omits `type(...) is int` (unlike lines 167 and 179), allowing JSON `true` to pass as `1`.
  2. `skills/commit-checks/scripts/governed.py:180, 193`: `"expires" not in row` / `"valid_until" not in policy` fails with `TypeError` -> refusal if the field is legally present as JSON `null`.
  3. `skills/commit-checks/scripts/governed.py:34, 419, 445-448, 458-459, 465`: `RECORD` and `companion` match repo-wide `.+/milestones/...` and `.+/NN-DVT-COMPLETION.json` instead of scoping to `folder` (`planning_dir`). Any governed repo with test fixtures or docs matching those paths outside `planning_dir` (e.g., `tests/fixtures/milestones/demo/002-phase-1.md`) is refused as an unexpected record or orphan attestation.
  4. `skills/commit-checks/scripts/governed.py:120, 476`: `commit, parent, *others = row.split()` raises `ValueError` on any root commit appearing in `target..tip` (e.g., `--allow-unrelated-histories` merge).
- **Minimal repro (item 3):** On a governed repo (`planning_dir = ".planning"`), add `tests/fixtures/milestones/demo/002-phase-1.md`. Both `check.py --staged` and `governed.py verify` reject with `"unexpected or replaced phase record"`.

---

### Potential Gaps (Unconfirmable From This Packet Alone)

1. **`install.py --phase-readiness` non-managed exit-0 states (`skills/commit-checks/scripts/governed.py:544-549`):** `live()` only verifies installed `check.py`/`governed.py` bytes when `ready.returncode == 0` **and** `hook.state == "managed"`. Because `install.py` is outside the packet, I could not verify whether `--phase-readiness` can exit `0` under grace/advisory/external/disabled hook states, which would bypass both managed-hook verification and the `scope["exception"]` check.
2. **Journal outside-worktree enforcement & lock reentrancy (`skills/commit-checks/scripts/governed.py:489, 501-503`):** `skills/commit-checks/SKILL.md:422` requires `journal` to be outside worktrees, but `governed.py:489` only checks `location.is_absolute()`. Also, `governed.py:501-503` invokes `capture["check_phase"]` inside `capture["transaction"]`; without the full `usage_capture.py`, I could not verify whether `usage_capture.py` rejects in-worktree journals or whether `check_phase` avoids re-acquiring an exclusive `flock` on a separate file descriptor (which would deadlock on Linux).
3. **`phase-verification/1` exact-field match (`skills/commit-checks/scripts/governed.py:366-371`):** `Unit.proof` requires `set(attestation) == fields` against a fixed set. Without `phase_verification.py`'s producer code, I could not verify whether optional fields (e.g., Python safety results or review metadata) can appear in `attestation.json` and cause false refusals.
4. **`components-check.yml` `if/elif` interaction with `python-safety.json` (`examples/components-check.yml:41-59`):** Lines after 58 are outside the diff. If the `elif` branch sets additional flags/variables for `python-safety.json` (not just `runner`), a repo adopting both governance and `python-safety.json` would take the `if` branch and skip those steps.
5. **`phase_tool.py` `private_input` loading & `TRANSITIONS` (`skills/phase/process-phase/scripts/phase_tool.py:4160, 5181`):** Because `phase_tool.py`'s `main()` and `TRANSITIONS` are outside the diff, I could not verify whether `args.private_input` is populated for `advance` and `wave-start` (only `milestone` was tested with `--usage-stdin`), nor whether other resume transitions exist in `TRANSITIONS` besides `plan_approved`.
6. **`handoff.py` `takeover()` against pre-adoption `HEAD` (`skills/dev-handoff/scripts/handoff.py:1401`):** `takeover()` checks `ls-tree HEAD -- .devtools/governed-completion.json`, not `args.base`. Running `handoff.py takeover` without `--enter-phase` on a stale branch forked before `origin/main` adopted governance will not report the governed-entry blocker.

---

### Inherent Public-Replay Boundary (Not a Defect)

Consistent with `phase-4-spec.md` §6, `skills/commit-checks/SKILL.md:443-444`, and `docs/token-accounting.html:156`, public replay (`governed.py verify/pr`, `check.py`) reads only Git objects and never accesses private journals/transcripts or executes proposed code. Consequently, a direct Git committer can craft consistent `verification.json`, `attestation.json`, and `completion.json` blobs (including `usage: {"status": "observed", "observations": 1}` and a backdated `date` within choice validity) without actually running a driver turn or `components_index.py`. This is an inherent limitation of public consistency replay and is accurately documented in the patch rather than a defect.

---

### What I Verified

- **Fresh-turn capture (`skills/coders/scripts/usage_capture.py:119-123, 227-231`):** Verified that `check_phase()` requires `DVT_CURRENT_TURN` matching `active[0]["turn"]` (blocking FRESH3/4/5 while preserving `--completed` and `--runs`), and that `hook()` stop matching requires `row["turn"] == turn` (blocking delayed/unnumbered stops from closing a newer numbered run, FRESH7).
- **Protected PR execution boundary (`examples/components-check.yml:41-59`, `skills/commit-checks/references/components-check.yml:41-59`):** Verified both files match and check out a detached worktree from the protected target (`$BASE_SHA` / `$merge_base`) to run `governed.py` and `check.py`, preventing proposed-branch code execution even on trial adoption.
- **No governance enabled on this checkout:** Confirmed `.devtools/governed-completion.json` is not added to the repository in the patch.
- **Public-proof hygiene & CLI option safety (`skills/commit-checks/scripts/governed.py`):** Verified `document()` rejects duplicate keys and NaN/Infinity; `revision()` uses `--end-of-options`; `diagnostic()` restricts errors to fixed `Refusal` messages; `live()` never receives `private`; `Unit.proof` allows only `{status, observations}` in `usage`.
- **Packaging, parity, and docs:** Verified version bump (`0.2.21` -> `0.2.22`), `plugin_inventory.json`, `feature_choices.py`, `install.py`, `plugin_parity.py` (`Probes.governed` testing both `codex` and `claude`), `ci_local.sh`, `release_plugins.py`, `cells.json`, `SKILL.md` updates, and all required HTML docs (`adopt`, `coders`, `components`, `milestone`, `phase`, `token-accounting`), including the rationale wording and public-replay caveat.

---

### What I Could Not Check

- Unpatched surrounding code in `usage_capture.py`, `install.py`, `feature_choices.py`, `phase_tool.py`, `milestone_state.py`, `phase_verification.py`, `check.py`, `handoff.py`, and `components-check.yml` beyond the diff hunks.
- Generated plugin builds (`plugins/dvtm`, `plugins/dvtp`), SHA-256 values of `devtools/plugin_parity.py` and `cells.json` against actual built files, component index pages, reach evidence, and runtime execution of the pytest/parity/check commands (static review only).

VERDICT: CHANGES_REQUESTED
