### Findings

1. **Minor (non-blocking): `decide()` can offer `"once"` on a narrowed `standing` resume that `record()` rejects on the same `terms`**
   - **Location:** `skills/milestone/process-phase/scripts/milestone_intake.py:267-272` vs. `skills/milestone/process-phase/scripts/milestone_intake.py:303-309`
   - **Expected:** Either `decide()` omits `"once"` from `choices` when `marker["choice"] == "standing"` and `marker["denied"]` intersects `request["terms"]["actions"]`, or the host trims excluded actions before submitting `"once"`.
   - **Observed:** When resuming a milestone with a narrowed `standing` marker (e.g., `marker["denied"]` contains `"review"` from an earlier subset selection or lifted project denial) and a `terms` payload that includes `"review"` alongside a scope difference on an allowed action (e.g., `"commit"`), `_decision()` still inserts `"once"` into `choices` (because `choice != "declined"`). Submitting `record()` with `answer={"choice": "once", "denied": []}` and that same `terms` fails `g.require(marker["choice"] == "standing" and not set(marker["denied"]).intersection(value["terms"]["actions"]))`.
   - **User impact:** Fail-closed (no authority bypass). A caller that passes the same resume `terms` back to `record()` after selecting the offered `"once"` choice gets a refusal unless excluded actions are stripped from the one-time terms first.

2. **Minor (non-blocking test-coverage gap): No test exercises a subsequent `declined` after a narrowed `standing` selection**
   - **Location:** `tests/test_milestone_permissions_journey.py:502-625`, `skills/milestone/process-phase/scripts/milestone_grants.py:1067-1085`
   - **Expected:** A journey test verifies that recording a later `declined` answer on a milestone created with a narrowed `standing` marker (non-empty `marker["denied"]`) preserves all prior exclusions in `GrantStore._restrict()` and does not reopen omitted/previously denied actions.
   - **Observed:** Every non-fresh `declined` test in `tests/test_milestone_permissions_journey.py` (lines 407, 510, 748) operates on `"first"` from `Lab.enroll(lab)` (empty `denied`), while the new F1 narrowed-`standing` tests (`test_r1_only_matched_actions_survive_a_larger_grant`, `test_r1_project_denial_stays_closed_after_policy_lifts`) do not follow up with a subsequent `declined`. Because `milestone_grants.py` lines after 1085 are not in the packet, preservation of `old["denied"]` on `standing -> declined` could not be verified directly.
   - **User impact:** If `GrantStore._restrict()` only unions `old["denied"]` when `old["choice"] == "declined"` (an invariant that held before this change), a later decline on a narrowed `standing` milestone would silently drop earlier exclusions and reopen omitted actions.

3. **Style / unverifiable invariant (standing check): `actions[action][0]["budget"]` hardcodes index `0` for `review`**
   - **Location:** `skills/milestone/process-phase/scripts/milestone_intake.py:200`
   - **Expected:** Consistent handling of all rows in `actions["review"]` (matching `_review()` at line 143 and `_differences()` at line 86), unless `validate_terms()` enforces `len(actions["review"]) == 1` or identical budgets across rows.
   - **Observed:** Line 200 checks `all(level["calls"] for level in actions[action][0]["budget"].values())`, inspecting only index `0`. Because `validate_terms()` is outside the packet and code cannot be executed here, a breaking input cannot be confirmed; labeled as style pending confirmation of the `validate_terms()` invariant.
   - **User impact:** None if `validate_terms()` restricts `actions["review"]` to a single row; otherwise, a two-row `review` proposal with differing `calls` ceilings (e.g., `[calls=1, calls=0]` or `[calls=0, calls=1]`) would either miss a zero-call row or erroneously fail a valid alternative with `diagnostics["review"] = "budget"`.

---

### What I Verified

- **F1 (Total declines and scope):**
  - `skills/milestone/process-phase/scripts/milestone_intake.py:310-325` requires `marker is None`, active `prior`, unexpired `terms`, non-empty `matched`, empty `changes`, and `set(matched) == value["terms"]["actions"].keys() - denied` before setting `selected = set(matched)`. Total declines (including a single-action subset of a larger grant) and partial declines without full live coverage of the remainder fall back to `("local-only", ())`; all-project-denied or uncovered `standing` requests are refused.
  - `skills/milestone/process-phase/scripts/milestone_grants.py:651-662, 687, 1070-1084` persists `row["denied"] = sorted(ACTIONS.keys() - selected)` on fresh `standing`/`declined` selections, updates `validate_ledger()` to call `marker(row, stored=True)` (allowing stored `standing` markers with `denied < ACTIONS.keys()` while keeping incoming `standing` answers at `denied == []` and retaining compatibility with existing ledgers whose `standing` markers have `denied == []`).
  - Covered by `test_r1_total_decline_of_a_subset_closes_the_fresh_scope`, `test_r1_all_project_denied_cannot_hide_a_changed_ref`, `test_r1_only_matched_actions_survive_a_larger_grant`, `test_r1_project_denial_stays_closed_after_policy_lifts`, and `devtools/plugin_parity.py:1259-1267`.

- **F2 (Exhausted repository allowance vs. independent `once` & standing dispatch isolation):**
  - `skills/milestone/process-phase/scripts/milestone_intake.py:47` narrows `restricting` to `("declined", "local-only", "never")`, so `"once"` cannot record over a pending unsigned proposal.
  - `_compare(..., once=True)` (lines 176-226) enforces `denied`, `_capture`, `controller`, `_review`, `budget` (`calls > 0`), and `commit` branch checks, while bypassing standing `prior`, `location`, `launch_capacity`, and `_differences`. `_decision()` passes `prior=None` for `once`, yielding `remaining=None`, `expires=None`, `prior=None`, and `receipt["source"] == "once"`.
  - Covered by `test_r1_once_consent_is_independent_of_standing_spend`, `test_r1_once_still_needs_usable_bounds_and_cannot_dispatch` (verifying `once` blocks standing dispatch via `lab.invoke(packet, code=2)` with unchanged `spent`), `devtools/plugin_parity.py:1268-1278`, and `test_r1_paired_probe_rejects_silent_standing_fallback`.

- **F3 (Expiry/revocation vs. fresh independent `once` or verified `once` resume):**
  - `_standing()` (lines 158-173) separates `opt_out` (`"never"`), `revoked` (`"revoked"`), unsigned (`None`), and expired `prior` (`"expired"`).
  - `_decision()` (lines 238-274) checks `request["terms"]["expires"]` first; keeps existing `standing`/`declined` milestones blocked with `diagnostics["scope"] = inactive` and empty `choices`; allows fresh delegations after revocation/expiry/opt-out to offer `["once", "local-only", "never"]` (never `"standing"`); and allows existing `once` runs to resume independently of standing revocation/expiry when `answer == marker` (returning `owner-proof-required` without proof).
  - `record()` (lines 301-309) prevents relabeling revoked, expired, opted-out, or declined milestones as `"once"` (`g.require(prior)` and `marker["choice"] == "standing"`).
  - Covered by `test_r1_fresh_once_after_standing_ends`, `test_r1_original_once_proof_outlives_only_standing_terms`, `test_r1_inactive_standing_resume_cannot_be_relabelled_once`, `test_r1_once_does_not_override_a_private_decline`, and `devtools/plugin_parity.py:1271-1278`.

- **Claims 1–3, documentation, compatibility, and parity pins:**
  - A1/A2 delegation, measurement, and stale-capture diagnostics (`test_a1_fresh_delegation_and_real_actions`, `test_a2_eviction_and_separate_trust`), A3/A4 difference grouping and refusal isolation (`test_a3_exact_differences_and_denials`, `test_a4_private_choices_survive_note_loss`), and dual-provider resolution/lineage (`test_dual_active_provider_and_lineage`) are intact and consistent with `phase-5-spec.md`.
  - Guidance updates in `docs/adopt.html`, `docs/handoff.html`, `docs/milestone.html`, `skills/dev-handoff/SKILL.md`, `skills/dev-takeover/SKILL.md`, `skills/milestone/process-milestone/SKILL.md`, `skills/milestone/process-phase/SKILL.md`, and `skills/milestone/start-milestone/SKILL.md` match the implementation and remain general.
  - Pin digests across `devtools/ci_local.sh`, `devtools/release_plugins.py`, and `devtools/plugin_parity.py` match each other (`22d4fefa...` and `a8971b54...`), `devtools/PLUGIN_VERSION` bumped `0.2.24` -> `0.2.25`, and `tests/test_plugins.py:1119-1124` pins the exact new `**Limits on reuse.**` block without altering surrounding guidance.

- **Standing check (matchers inspected statically; execution unavailable):**
  - `skills/milestone/process-phase/scripts/milestone_intake.py:200` (`actions[action][0]["budget"]`): candidate input = two-row `actions["review"]` with `[calls=1, calls=0]` and `[calls=0, calls=1]` (see Finding 3).
  - `skills/milestone/process-phase/scripts/milestone_intake.py:346, 350` (`re.fullmatch` for Git commit hashes and phase IDs, pre-existing): flat token grammars; candidate inputs = 40/64-char hex digests, `phase-10a`, uppercase hex / leading zero (`phase-01`) appropriately rejected.
  - `skills/milestone/process-phase/scripts/milestone_intake.py:339` (`history.rstrip().rsplit(b"\n", 1)[-1].startswith(prefix)`, pre-existing): candidate input = CRLF or trailing blank lines before terminal `dvt-decision `; `rstrip()` strips trailing `\r\n` and `rsplit(b"\n", 1)[-1]` isolates the final line.
  - `tests/test_plugins.py:1119-1120` (`intake.index(b"**Limits on reuse.**")` / `b"**Ordinary intake.**"`): test-only slicing over repository-owned static skill markdown.

---

### What I Could Not Check / Limitations

- **No test or command execution:** This review had access only to the static packet; `pytest`, `plugin_parity.py`, `build_plugins.py --check`, and `ci_local.sh` were not executed.
- **Partial `milestone_grants.py` visibility:** Only diff hunks (`lines 648-690`, `1062-1086`) were supplied. I could not inspect `GrantStore._restrict()` beyond line 1085 (specifically `standing -> declined` merging of `old["denied"]` and re-recording `once` over `once`), `GrantStore.check()`, or `validate_terms()` (specifically whether `actions["review"]` is restricted to one row).
- **Rebuilt plugin outputs and hash recomputation:** Generated `plugins/dvtp/**`, `plugins/dvtm/**`, `.claude-plugin/marketplace.json`, and full bodies of `devtools/plugin_parity.py` and `tests/fixtures/plugin-parity/cells.json` were not in the packet, so I could not recompute the pinned SHA-256 digests or verify that rebuilt plugin artifacts are synchronized with `0.2.25`.

VERDICT: APPROVE
