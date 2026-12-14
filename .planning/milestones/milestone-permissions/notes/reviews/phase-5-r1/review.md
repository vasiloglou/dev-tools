### Findings

#### F1 · Total refusal (or all-denied terms) on a fresh milestone satisfies `covered`, converting a refusal into standing access for unrequested actions or persisting `standing` with zero matched actions
- **Location:** `skills/milestone/process-phase/scripts/milestone_intake.py:164-199` (`_compare`) and `skills/milestone/process-phase/scripts/milestone_intake.py:273-288` (`record`).
- **Expected behavior:** On a fresh milestone (`marker is None`), `record()` must downgrade a decline to `"local-only"` unless at least one remaining action is actively matched against signed `prior` terms with no uncovered location/scope differences, and must refuse `choice == "standing"` unless every non-denied requested action—and at least one action—matched `prior` with no location differences. A refusal must never open standing authority for unrequested actions (Claim 2; Plan §0 Owner authority; Spec §5–§6).
- **Observed behavior:**
  1. In `_compare`, every action present in `denied` sets `diagnostics[action] = "denied"` and executes `continue` (lines 169–184) before `changes.update(location | delta)` (line 193). When all actions in `terms["actions"]` are in `denied`, `_compare` returns `matched = []` and `changes = []` even when `location` is non-empty (e.g., an unapproved worktree, branch, or later expiry).
  2. In `record()` (lines 278–280):
     ```python
     covered = (result["prior"] and not result["questions"] and
                set(value["terms"]["actions"]) - denied == set(result["receipt"]["actions"])
                and "scope" not in result["diagnostics"])
     ```
     Because `covered` does not require `bool(result["receipt"]["actions"])` (nor an empty `_location`), two failure modes pass `covered == True` whenever a valid repository grant `prior` exists:
     - **Total decline of a subset request:** Suppose `prior` covers `["capture", "review", "commit"]`, a fresh milestone `"second"` proposes `terms["actions"]` containing only `{"review": [...]}` (or `{"capture": [...], "review": [...]}`), and the owner declines every proposed action (`answer = {"choice": "declined", "denied": ["review"]}`). `set(value["terms"]["actions"]) - denied` is `set()`, `result["receipt"]["actions"]` is `[]`, `result["questions"]` is `[]`, so `covered` is `True`. `record()` persists `restrictions["second"] = {"choice": "declined", "denied": ["review"]}` instead of `"local-only"`. Because `GrantStore` stores only the denied list, the unrequested actions in `prior` (`capture`, `commit`) are now silently authorized for standing use in milestone `"second"`.
     - **Standing recorded when all proposed actions are project-denied:** If `.devtools/milestone-grants.json` currently denies all actions present in `terms["actions"]`, `record(mode="fresh", answer={"choice": "standing", "denied": []})` passes `covered == True` and writes a `"standing"` marker even though zero actions matched `prior` and `terms` may contain an unapproved worktree, branch, or expiry.
- **User impact:** Refusing every proposed action on a fresh milestone can silently grant standing permission to other actions covered by an earlier repository grant, and a fresh milestone can receive a `"standing"` marker without matching any action or location in `prior`.

#### F2 · Verified one-time (`once`) decisions check `launch_capacity` against the standing ledger and silently stall `review` with no question or diagnostic
- **Location:** `skills/milestone/process-phase/scripts/milestone_intake.py:187-199` (`_compare`) and `skills/milestone/process-phase/scripts/milestone_intake.py:217-224` (`_decision`).
- **Expected behavior:** A separate one-time (`once`) approval operates outside standing grant reuse (Plan §2: *"The owner can still authorize a separate one-time action outside a standing grant"* and *"Never remember ... allows separate one-time choices"*). It must not be blocked by cumulative calls/spend already consumed under a previous standing grant lineage, and an action must not be left `pending` with both `questions == []` and `diagnostics == {}`.
- **Observed behavior:** In `_decision` (line 224), the verified `choice == "once"` path calls `_compare(tx, request, router, denied, request["terms"], diagnostics)` passing `request["terms"]` as `prior`. Inside `_compare` (lines 187–192), `action == "review"` sees non-empty `alternatives` and calls `g.launch_capacity(tx.state, request["terms"], request["milestone"])`. If prior standing milestones in `tx.state` have already recorded cumulative spend equal to or exceeding the one-time request's `cumulative` limit (for example, after exhausting a standing grant or opting out via `"never"` after earlier standing runs), `launch_capacity` raises `ValueError`, setting `exhausted = True`. `_differences` then returns `delta = {"budget"}`, preventing `"review"` from being appended to `matched`, while line 224 discards `changes` (`matched, _ = _compare(...)`). `tests/test_milestone_permissions_journey.py` misses this because `test_a4_private_choices_survive_note_loss` (lines 348–364) only tests `"once"` while cumulative spend is `0`.
- **User impact:** After a repository's standing grant has consumed its cumulative allowance (or exceeded a smaller one-time budget), subsequent one-time (`once`) approvals silently leave `review` in `pending` with `outcome = "pending"`, `questions = []`, `choices = []`, and `diagnostics = {}`.

#### F3 · Revoked (and expired) repository grants block fresh one-time (`once`) choices and break resume of pre-existing `once` milestones
- **Location:** `skills/milestone/process-phase/scripts/milestone_intake.py:210-239` (`_decision`) and `skills/milestone/process-phase/scripts/milestone_intake.py:267-289` (`record`); compare with `skills/milestone/process-phase/scripts/milestone_grants.py:1072-1088` (`GrantStore._restrict`).
- **Expected behavior:** Revoking or expiring a repository standing grant must block standing reuse (Plan §2, §4 2B) without preventing independent one-time (`once`) consent on a fresh milestone or breaking an already-recorded `once` milestone's verified resume—consistent with how `state["opt_out"]` is handled on line 214 (`state["opt_out"] and marker and choice != "once"`).
- **Observed behavior:**
  1. Line 210 (`if state["revoked"]: diagnostics["scope"] = "revoked"`) executes unconditionally before `choice == "once"` (line 217) and before distinguishing fresh milestones (`marker is None`) from existing standing/declined markers. Consequently, after `revoke`:
     - A pre-existing `once` milestone resuming with verified owner proof receives `source = "none"`, `actions = []`, `diagnostics = {"scope": "revoked"}`.
     - A fresh milestone receives `questions = []`, `choices = []`, `diagnostics = {"scope": "revoked"}` instead of offering `["once", "local-only", "never"]`.
     - `record(mode="fresh", answer={"choice": "once", "denied": []})` succeeds in writing `"once"` to `state["restrictions"]` (because `GrantStore._restrict` only checks `not state["revoked"]` for `choice == "standing"`), then immediately rereads `source = "none"`, `actions = []`, `diagnostics = {"scope": "revoked"}`.
  2. Similarly, when `prior` is expired (`time.time() >= prior["expires"]`, line 229), a fresh milestone with a valid future `request["terms"]["expires"]` sets `diagnostics["scope"] = "expired"`, skips `_compare`, and returns `questions = []`, `choices = []` instead of offering one-time or new-enrollment choices.
- **User impact:** Revoking a repository standing grant locks the installed intake flow out of one-time (`once`) consent on new milestones and invalidates in-flight `once` milestones until a new standing grant is signed.

---

### Standing Check: Code Fitted to Its Examples

Per the standing check, every new or changed matcher/parser in the diff was inspected (by static tracing, since tool execution is disabled for this review):

1. **`_validate_history` (`skills/milestone/process-phase/scripts/milestone_intake.py:292-314`) — Style / unverified against `milestone_state.py`:**
   - Reimplements `dvt-decision` line parsing (`history.rstrip().rsplit(b"\n", 1)[-1].startswith(b"dvt-decision ")`, `terminal.startswith/endswith/count`, `g.decode(..., exact=False)`, and regexes `r"[0-9a-f]{40}(?:[0-9a-f]{24})?"` and `r"phase-[1-9][0-9]{0,3}[a-z]?"`) rather than reusing `milestone_state.py:decision_note` in the same scripts directory.
   - *Inputs traced:*
     - `history = b"Earlier note.\r\ndvt-decision {...}\r\n"`, `terminal = b""`: `rstrip().rsplit(b"\n", 1)[-1]` correctly detects `b"dvt-decision "` and refuses empty `terminal`.
     - `receipt["date"] = "20300317"` or `"2030-W11-7"`: `date.fromisoformat(...).isoformat() != receipt["date"]` correctly refuses compact/week ISO dates.
     - `terminal = b'dvt-decision  {"scope": "plan", ...}\r\n'` (double space, non-canonical spacing, CRLF): `append_history` accepts and appends it verbatim because `g.decode(..., exact=False)` ignores JSON whitespace and trailing `\r`, mixing CRLF into LF `dvt-permission` output. Whether `milestone_state.py:decision_note` rejects that input cannot be verified from this packet (labeled **style** pending verification against `milestone_state.py`).
     - Both regexes (`project` 40/64-char hex commit ID and `phase` `phase-[1-9][0-9]{0,3}[a-z]?`) describe flat token grammars and match the repository's naming conventions.
2. **Attached `HEAD` check (`skills/milestone/process-phase/scripts/milestone_intake.py:55`) — Style (duplicate matcher):**
   - Directly compares `g.read(admin / "HEAD", 4096) == f'ref: {value["ref"]}\n'.encode()`, even though `host._context(terms, repo)` on line 52 already calls `attached(git, common, admin, tree["refs"])` (`milestone_grants.py:621`) and discards its return value.
   - *Input traced:* A legal Git repository initialized with `--ref-format=reftable` stores `ref: refs/heads/.invalid\n` in `HEAD` rather than `ref: <branch>\n`. Because `attached()`'s implementation is outside the packet, it cannot be verified whether `attached()` itself accepts reftable; labeled **style**.
3. **Parity summary regex (`devtools/ci_local.sh:49`, `devtools/release_plugins.py:220`, `tests/test_plugin_parity.py:31`):**
   - Pre-existing summary-line check updated only for the 2 added script copies (`182 -> 184 paths`, `48 -> 50 executable pairs`). No new breaking input introduced.
4. **Test slicing (`tests/test_plugins.py:1117-1121`, `tests/test_milestone_permissions_journey.py:29`):**
   - Test-only literal slicing over `SKILL.md` and `test_milestone_actions.py:CHILD`. Style/test-coupling only; no product impact.

---

### What I Verified

- **Scope comparison and difference grouping (`milestone_intake.py:60-103`, `milestone_permissions.py`):** Verified `_location` distinguishes new worktrees vs. new refs on an already-enrolled tree and checks `terms["expires"] > prior["expires"]`; `_differences` compares complete alternatives via `compare_scope`, anchors `commit` path changes to same-branch alternatives so a changed path on an approved branch cannot borrow another branch's paths, and orders output deterministically via `ORDER`.
- **Capture and review diagnostics (`milestone_intake.py:106-145`):** Verified `_capture` checks `capture_inventory`, inspects inherited project sources on narrower worktree subsets, diagnoses evicted `host.previous` as `"stale"` and mismatched binaries as `"changed"`; `_review` checks `.devtools/review_tool.settings.json` across `host.projects` (rejecting non-legacy/required panel policy and non-`auto` repo reviewer) and verifies every review alternative against `local_adapter()` without paid fallback.
- **Active invocation binding and transaction recheck (`milestone_grants.py:1558-1584`, `milestone_intake.py:24-57, 254-290`):** Verified `_active_invocation` checks `outside_git(Path.cwd())`, 32-byte session digest, and exact canonical request digest in `active-actions.json`, and is rechecked before returning in `_read` and before writing in `record`, followed by a lock-reacquired `reread`.
- **Public receipt redaction and append-only history (`milestone_intake.py:249-250, 292-326`):** Verified `receipt` contains only the five closed public keys (`scope`, `date`, `source`, `actions`, `outcome`); `append_history` catches parser/date errors and raises generic `g.REFUSAL` without echoing private bytes, preserves prior bytes, and keeps a terminal `dvt-decision` line when history already ends with one.
- **Documentation, skills, and compatibility surfaces:** Verified `docs/milestone.html`, `docs/handoff.html`, `docs/adopt.html`, and the five updated `SKILL.md` files (`start-milestone`, `process-milestone`, `process-phase`, `dev-handoff`, `dev-takeover`) document workflow/provider resolution first, both `${CLAUDE_PLUGIN_ROOT}` and Codex resolved absolute roots, required prompt fields, inspect/revoke, one-time defaults, privacy boundaries, capture repair, and offline test limitations while keeping ordinary intake intact (`tests/test_plugins.py:1115-1121`) and keeping project-specific policy out of shared skills.
- **Journey suite and parity wiring (`tests/test_milestone_permissions_journey.py`, `devtools/plugin_parity.py`, `devtools/plugin_inventory.json`, `tests/fixtures/plugin-parity/cells.json`, `tests/test_own_index.py`, `tests/test_plugin_parity.py`, `tests/test_release_plugins.py`, `tests/test_toolchain.py`):** Verified all 16 solo scenario groups (A1–A4 across `dvtp`/`dvtm` × `codex`/`claude`, including both linked worktrees and second-ref reuse in A1), all 6 dual configurations with distinct versions (`0.2.24` vs `0.3.99`), provider transfer/return, balance and revocation preservation, paired `milestone_intake` parity probes with permissive mutation refusal, and consistent inventory/count updates (`0.2.24`, 184 paths, 50 executable pairs).

---

### Limitations / What I Could Not Check

- **No code or test execution:** Review was restricted to the supplied packet with no tool invocation; tests, parity probes, index checks, and build checks were not run.
- **Unseen code outside the diff:** Full implementations of `milestone_grants.py` (including `ACTIONS`, `CLOSED`, `validate_terms`, `denials`, `locked`, `remaining`, `launch_capacity`, `attached`, and the interior of `Host._context`—specifically whether `self.denied` is always seeded into `denied`, whether `"once"` is in `CLOSED` so `declined` cannot overwrite an existing `"once"` marker, and whether `"setup"` is in `ACTIONS` without an `_compare` handler), `milestone_state.py` (`decision_note`), `review_tool.py`, `test_milestone_actions.py`, and `test_capture_upgrade.py` are not in the packet and could not be inspected.
- **Hash pins and generated outputs:** Could not recompute or verify the updated SHA-256 pins in `devtools/ci_local.sh`, `devtools/release_plugins.py`, `devtools/plugin_parity.py`, `tests/fixtures/plugin-parity/cells.json`, or `tests/test_plugins.py`, nor inspect generated plugin copies, reachability, historical records, or live native client behavior (noted as out of scope/checked separately).

VERDICT: CHANGES_REQUESTED
