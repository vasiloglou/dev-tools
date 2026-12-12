### Findings

#### 1. Contradiction: migrating `dev-tools` to `policy/2` in Phase 1 violates D3 and the reader-upgrade rule
- **Evidence:**
  - `.planning/milestones/ownership-modes/notes/ownership-modes-plan.md:13,32,47,51,55` — Released `dvtm 0.1.91` admitted this milestone and runs the released workflow (§8); updating the released reader must precede adopting `devtools-ontology-policy/2` in any checkout that must start another phase (§3); publishing, merging, and tagging are explicitly out of scope and require separate owner direction (§7).
  - `.planning/milestones/ownership-modes/notes/phase-1-spec.md:50,72` — "Update readers before migration. Old readers refuse the new format." / D3: "Require updated readers before switching formats."
  - `.planning/milestones/ownership-modes/notes/ownership-modes-plan.md:39` and `.planning/milestones/ownership-modes/notes/phase-1-spec.md:64` — Phase 1 Gate D simultaneously migrates `dev-tools`'s own `.devtools/ontology-policy.json` to `devtools-ontology-policy/2` (`mode: "advisory"`).
- **Impact:** Completing Gate D in the same unpublished phase switches `dev-tools` to `policy/2` before any updated released reader is published or installed. Immediately on commit/merge, the released `dvtm 0.1.91` reader will refuse any subsequent start or follow-up phase in `dev-tools` with exit 3 (`missing or incompatible owner policy`).
- **Resolution needed:** Either defer the live `dev-tools/.devtools/ontology-policy.json` switch to a post-release/post-upgrade step (testing the candidate policy on a fixture/branch in Phase 1), or explicitly amend D3 with a bounded self-hosting cutover exception (confirming neither close nor CI invokes the pre-upgrade released reader and requiring plugin install before the next governed start).

#### 2. Underspecified exception & scope boundaries in `ontology_admission.py` create silent-bypass hazards under `advisory`
- **Evidence:**
  - `.planning/milestones/ownership-modes/notes/phase-1-spec.md:38,47,55-56` — Requires reusing `ontology_snapshot.py` unchanged, allowing a minimal `policy/2` advisory policy with no `sources`/`exclusions`, and ensuring invalid policy field types, Git failures, failed exporter process, broken installation, and state I/O or publication errors are never converted to advisory success.
  - `skills/components/scripts/ontology_admission.py:35-40,109,147,177,183,193` — `tracked_bytes()` currently raises `Pending` for **both** ownership inputs (`policy["mappings"]` at line 177, `entry["record"]` at line 193) and control/installation inputs (`POLICY` at line 109, `exporter_settings` at line 147, and in-repo synced `exporter` at line 183). If `advisory` catches `Pending` broadly, a broken synced installation (missing/untracked exporter or settings) will be converted into advisory exit 0.
  - `skills/components/scripts/ontology_admission.py:55-80` — `selected_scope()` indexes `policy["sources"]` and `policy["exclusions"]` directly (raising `KeyError` on the minimal policy in spec line 47), raises `Pending` for invalid field types/exclusions (lines 57, 61, 63) alongside unclassified files (line 73), and raises `Pending` for **untracked files inside `sources`** (lines 76–79). The spec does not state whether an untracked source file in `sources` (or malformed JSON inside `mappings.json`/review records) is a blocking control error or an advisory warning.
  - `skills/components/scripts/ontology_admission.py:28-32` — `object_json()` uses `json.loads()` without an `object_pairs_hook`, so duplicate keys (including duplicate `"format"` or `"mode"` keys) are silently overwritten unless rejected at parse time before format dispatch.
  - `skills/components/scripts/ontology_admission.py:150-163,216-220` and `.planning/milestones/ownership-modes/notes/phase-1-spec.md:38,57,62` — `policy/2` verified runs publish `verified.json` with a new format/fields (`mode`, `ownership`), yet nothing specifies or tests compatibility with the unchanged verified-only lookup consumer.
- **Resolution needed:** Specify in §6: (a) distinct exception/error classification for `tracked_bytes()` call sites and `selected_scope()` missing-vs-wrong-type fields, (b) exact disposition of untracked files under `sources` and malformed mapping/review JSON in `advisory` mode, (c) parse-time duplicate-key rejection before format dispatch, and (d) whether `verified.json` written under `policy/2` preserves the exact schema expected by existing verified-only lookups.

#### 3. Phase wrapper warning duplication / stale-warning hazard under `start --defer-start --admit-grace-at-start` + `confirm`
- **Evidence:**
  - `.planning/milestones/ownership-modes/notes/phase-1-spec.md:57-58,62` — `ontology_call(pl, *command)` must expose the current advisory diagnostic **once** on stderr for **either** output format (`json` and `text`) while preserving stdout.
  - `skills/components/scripts/ontology_admission.py:272,302-306` — `confirm` returns `dict(previous, status="admitted", artifact=artifact)` (still containing `previous["warning"]`), and a repeated `start` returns `dict(previous, reuse=True, ...)` (still containing historical `previous["warning"]` even when `current_ownership` is now `verified` or `skipped` and `current_warning` is absent).
- **Impact:** Because the phase wrapper captures both streams and calls `start` before mutation and `confirm` after mutation, `ontology_call` will emit duplicate warnings if it inspects `confirm` responses, and will emit stale historical warnings on repeated `start` if it falls back from `current_warning` to `warning` when `reuse` is true.
- **Resolution needed:** State explicitly in §6 that `ontology_call` emits stderr warnings only on `start`, reading `current_warning` when `reuse` is true and `warning` only on non-reuse starts, and cover both behaviors in §8.

#### 4. Concrete missing tests in `.planning/milestones/ownership-modes/notes/phase-1-spec.md:80-85`
- **Gate A (`phase-1-spec.md:80-81`):**
  1. Top-level `valid_until` rejected with exit 3 on `policy/2` (including future dates under `advisory` and `disabled`, required by line 55; line 81 only mentions legacy expiry).
  2. Invalid non-control ownership/scope field types (e.g., `"sources": "src"`, `"exclusions": []`, `"manual_sources": []`, `"reviews": {}`, `"zero_source_review": []`) refusing with exit 3 in `advisory` mode (required by line 56; line 81 only tests "Invalid control fields").
  3. Broken installation (missing/untracked synced exporter at `ontology_admission.py:183` or settings at line 147), Git failure, and snapshot/`verified.json` publication failure refusing in `advisory` mode (required by line 56; absent from line 81).
  4. Verified-only lookup consumer accepting a `verified.json` published under `policy/2` (`required` and `advisory`), and confirming a prior cached `verified.json` cannot turn a `disabled` (`skipped`) or `advisory` (`unverified`) request into `verified` (lines 38, 57, 62).
  5. Both untracked `mode: "disabled"` policy and tracked dirty edit changing `required` → `disabled` refusing with exit 3 (plan §6 line 47).
- **Gate B (`phase-1-spec.md:82-83`):**
  6. `phase_tool.py` in `--format text` mode (required by line 62 "for either output format"; line 82 only checks clean JSON), asserting the advisory warning appears **exactly once** on stderr across `start` + `confirm`, and asserting **no** stale stderr warning on repeated `phase_tool.py` runs after moving to `verified` or `disabled`.
  7. `phase_tool.py activate` under `policy/2` modes (existing governed entry command exercised in `tests/test_ontology_admission.py:368-376`, omitted from line 82 which only lists `setup`, `init`, and `complete`).
  8. Deferred `policy/2` `confirm` with `--admit-grace-at-start`: explicitly proving (a) `--admit-grace-at-start` still defers `policy/2` to `authorized` (does not take the grace immediate-admit shortcut at `ontology_admission.py:308`), (b) **HEAD revision changed with unchanged policy digest** returns pending (exit 3) on `confirm` (not just policy-digest change), and (c) recovery via `resume` + `confirm` retains the same request ID.
  9. Ordinary phase-gate refusal under `advisory` (unverified) in addition to `disabled` (line 83 only tests `disabled`, while Claim 1 covers all three modes).
- **Gate C (`phase-1-spec.md:84`):**
  10. Pending-request recovery and re-enabling `required` enforcement across **both** delivery paths (plugin `dvtm`/`dvtp` and synced scripts) — directly required by Claim 2, whereas line 84 only runs Gate A's three modes, fresh setup, and legacy upgrade.
  11. Legacy upgrade coverage for **both** `devtools-ontology-admission/1` and `devtools-ontology-grace/1` (preserving prior admitted request status/receipts when switching to `policy/2`, relevant to PR #135 reconciliation in plan §1 line 21).

---

### What I Verified
- Checked `skills/components/scripts/ontology_admission.py:245-314` against the proposed `policy/2` state machine:
  - `defer_start` sets `request["workflow"] = True` and persists it across `pending` transitions (lines 245–246, 265), so `resume` + `confirm` after a failed `confirm` can keep the same request ID.
  - Because `grace` is `None` for `policy/2`, line 308 (`not (grace and admit_grace_at_start)`) naturally keeps `policy/2` deferred (`status="authorized"`) even when `phase_tool.py` passes `--admit-grace-at-start`, provided `policy/2` is not implemented via the `grace` field.
  - Re-reading policy on repeated `start`/`resume` for an already-`admitted` target already refuses with exit 3 without rewriting the `admitted` record when `verify()` fails (lines 287–299), matching `phase-1-spec.md:58` and existing grace tests in `tests/test_ontology_admission.py:60-61`.
  - Tracked clean view (line 107) and final Git stability (lines 291–293) run before/around `verify()`, which supports Rule 1 across all three modes once `disabled` runs after line 109.
- Checked `tests/test_ontology_admission.py:17-376` to confirm current coverage of legacy `admission/1`, `grace/1`, `--admit-grace-at-start` midnight rollover, `confirm` policy-change failure, concurrent `init`, `dvtm`/`dvtp`/synced paths, and `complete` vs `activate` opt-in behavior.

---

### What I Could Not Check
- `skills/phase/process-phase/scripts/phase_tool.py` (not in packet): could not inspect `ontology_call`, verify how policy presence is detected when a tracked policy is deleted in the working tree, confirm that no governed subcommand creates a Git commit between `start` and `confirm` (which would break the `HEAD` revision check on `confirm`), or check `--format text` output handling.
- `skills/components/scripts/ontology_snapshot.py` and `tests/test_ontology_snapshot.py` (not in packet): could not verify whether verified-only lookup consumers validate `verified.json["inputs"]["format"] == "devtools-ontology-admission/1"` or reject new fields, nor what exact exception types `check_mapping_review()`, `snapshot()`, and `check_current()` raise on stale evidence versus Git/runtime failures.
- `.devtools/ontology-policy.json`, `.devtools/project.md`, CI workflow / `tests/test_ci_local.py`, `tests/test_plugins.py`, `tests/test_sync.py`, `tests/test_phase_branches.py`, `tests/test_own_index.py`, and milestone/phase skill markdown files (not in packet): could not verify whether CI invokes the in-repo or released `ontology_admission.py`, whether `dev-tools`'s current policy has a top-level `valid_until` that must be removed when migrating to `policy/2`, or whether existing delivery tests cover Codex copies and both `dvtm`/`dvtp` plugin builds.

VERDICT: CHANGES_REQUESTED
