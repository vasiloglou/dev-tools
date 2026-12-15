### Findings

1. **[Plan blocker] Missing Codex explicit-invocation policy (`agents/openai.yaml`) in §5**
   - **File & line:** `.planning/milestones/gnd-application-extension/notes/gnd-application-extension-plan.md` lines 52–54 (cross-check: `CONTRIBUTING.md` lines 220–228, 250–252; `.devtools/project.md` line 113).
   - **Consequence:** §5 states `Ship once from skills/gnd-existing-applications/SKILL.md, explicitly invoked with disable-model-invocation: true`, which only controls Claude Code. Per `CONTRIBUTING.md` lines 220–225, enforcing explicit-only invocation in Codex requires `agents/openai.yaml` with `policy: {allow_implicit_invocation: false}` (and registering it in `devtools/plugin_inventory.json` and `tests/fixtures/plugin-parity/cells.json`, plus any ownership scope decision). Shipping only `SKILL.md` leaves Codex able to invoke `gnd-existing-applications` implicitly, failing Claim 1 and the "Both agents read the same file" standing rule unless `devtools/build_plugins.py` auto-generates that file (not verifiable from this packet).
   - **How to reproduce:** Compare `gnd-application-extension-plan.md` lines 52–54 with `CONTRIBUTING.md` lines 220–228; `SKILL.md` and `disable-model-invocation: true` are named, while `agents/openai.yaml` / `allow_implicit_invocation: false` are omitted.

2. **[Plan blocker] §8 hardcodes Claude Code as the close reviewer while leaving the phase driver unselected**
   - **File & line:** `.planning/milestones/gnd-application-extension/notes/gnd-application-extension-plan.md` lines 70 and 72 (cross-check: `.devtools/project.md` lines 84–88).
   - **Consequence:** Line 70 fixes the reviewer to Claude Code for both plan and close (`select one independent Claude Code review through review_tool.py ... subject plan or close`), whereas line 72 defers choosing the driver to each phase gate. If Claude Code drives Phase 2 or milestone close, line 70 violates `.devtools/project.md` lines 84–88 (`the reviewer is the other tool (Codex when Claude Code drives, Claude Code when Codex drives)`).
   - **How to reproduce:** Read `gnd-application-extension-plan.md` line 70 alongside line 72 and `.devtools/project.md` lines 84–88. Specify "one independent review in the other tool through `review_tool.py`" (or explicitly pin Codex as the driver for plan and close).

3. **[Plan blocker / Claim 4 gap] E4's installed-trial execution mode and client/authority scope are unspecified, and its model-evolution prerequisite is unproven at the pinned GND revision**
   - **File & line:** `.planning/milestones/gnd-application-extension/notes/gnd-application-extension-plan.md` lines 35, 40, 48, 56, 72, 81, 95 (cross-check: `CONTRIBUTING.md` lines 191–192).
   - **Consequence:**
     - Line 81 requires running 7 cases per plugin (`dvtp` and `dvtm`) using the installed instructions, while line 56 separates offline parity from behavioral trials, line 72 denies inherited paid-run authority, and line 95's `dvt-close` requirements only run Phase 1's `test_gnd_existing_applications.py` and offline `ci_local.sh parity`. The plan does not state whether E4's per-plugin trials are live agent sessions (and whether both Claude Code and Codex must run all 7 cases per plugin—up to 28 paid runs requiring owner authorization) or scripted/manual replays of installed assets.
     - Line 48 requires a supported model evolution with observable effect, stale preview refusal, and preserved authored files at pinned GND `391db8dea8f0fd488d1e07fce7fae34d3579bb52`, but defers proving feasibility to the Phase 2 spec gate (`If the pin cannot represent it, bring the limitation to the owner before narrowing the claim`). Thus Claim 4 ("E1 through E4 have attainable prerequisites") is conditional rather than verified for E4's model-evolution path.
   - **How to reproduce:** Compare Claim 4 against `gnd-application-extension-plan.md` lines 48, 56, 72, 81, and 95; note the absence of a specified trial harness/client matrix for E4 and the explicit feasibility contingency on line 48.

4. **[Non-blocking plan hardening] §5 and §9 omit mandatory index-update, commit-check, and `test_gnd_application.py` verification steps for `devtools/` and `skills/` edits**
   - **File & line:** `.planning/milestones/gnd-application-extension/notes/gnd-application-extension-plan.md` lines 20, 52–56, 74, 84–90 (cross-check: `.devtools/project.md` lines 30–32, 36–40, 73–76; `CONTRIBUTING.md` lines 17–21, 33–36, 45, 240–257).
   - **Consequence:** §5 edits multiple `devtools/` scripts and adds a new skill under `skills/`, which requires regenerating `.devtools/components/` (`components_index.py write`), recording component `search --record` + reuse decisions before committing new modules (`check.py --range` flags any earlier failing commit even if fixed later), and resolving any ownership scope rulings/exclusions for newly added governed files once repository grace is checked. While §8 line 74 references `.devtools/project.md` gates generally, §9 lines 84–90 omit `components_index.py --check --strict`, `components_index.py changed --base origin/main`, `skills/commit-checks/scripts/check.py --staged/--range`, and `tests/test_gnd_application.py` (leaving the existing `gnd-application` regression test out of focused verification until milestone close).
   - **How to reproduce:** Compare the Phase 2 edits in `gnd-application-extension-plan.md` lines 52–56 and the gate commands in lines 84–90 against `.devtools/project.md` lines 30–40, 73–76 and `CONTRIBUTING.md` lines 17–21, 45.

5. **[Non-blocking plan hardening] §9 defines E1–E3's gate by referencing an unapproved draft spec section (`Phase 1 spec §8`)**
   - **File & line:** `.planning/milestones/gnd-application-extension/notes/gnd-application-extension-plan.md` lines 20, 46, 80 (cross-check: `.planning/milestones/gnd-application-extension/notes/phase-1-spec.md` lines 3, 7, 70–82).
   - **Consequence:** Plan §9 line 80 delegates E1–E3's required evidence to `Phase 1 spec §8` even though line 20 says all specs await rulings and `phase-1-spec.md` line 7 binds back to the plan's pre-review SHA-256 (`1b41c307...`). Any amendment to the plan invalidates the draft spec's digest, and any renumbering at the Phase 1 spec gate breaks the section pointer. Listing E1–E3's required cases directly in §9 line 80 (as line 81 already does for E4) avoids circularity.
   - **How to reproduce:** Compare `gnd-application-extension-plan.md` line 80 with line 81 and `phase-1-spec.md` lines 3 and 7.

---

### Details properly left to later spec gates

- **Phase 1 spec gate:** Exact envelope schema (`{"members": [...]}`), error message preservation for `ValueError("Expected an array of person names")`, helper signatures (`snapshot`, `stage_candidate`, `compare_cases`), and T1–T7 pytest parameterization (`phase-1-spec.md` lines 56–82).
- **Phase 2 spec gate:** Exact small supported model change and fixture for E4, exact installed invocation commands, exact `cells.json` document digests, failing-mutation test case in `test_plugin_parity.py`, `SKILL.md` wording, and HTML capture updates (`gnd-application-extension-plan.md` lines 48, 52–56, 81).
- **Per-phase execution gates:** Actual driver choice (once Finding 2 is fixed), hook readiness, private token capture, and native progression/attestation selection (`gnd-application-extension-plan.md` line 72).

---

### What was verified

- **Claim 1 (separate workflow, preserved safeguard, baseline-before-edits):** Plan Goal (line 5), §0 (line 11), §1 (line 24), §2.1–2.2 (lines 32–33), §5 (line 54), and §7 (line 66) specify a separate `gnd-existing-applications` workflow, preserve `gnd-application`'s empty-destination and hidden-file guard (confirmed present in `skills/gnd-application/SKILL.md` lines 9–12), require an approved change plan and full inventory/baseline before edits, and route missing/ambiguous models to a stop. (Except for Codex explicit invocation in Finding 1.)
- **Claim 2 (requirement mapping, reuse, Python predicate rationale, unresolved IDs):** Plan §0 (lines 13–14), §1 (lines 25, 27), §2.3–2.4 (lines 34–35), and §3 (line 40) require one frozen row per approved ID (preserve vs change, model/code references, Python necessity and types), reuse of the badge trial and existing GND/delivery components, and marking unsupported items (U1) unresolved.
- **Claim 3 (incremental change, intact unrelated files, regression & overwrite controls, paired delivery):** Plan §0 (line 12), §2.2 & §2.5 (lines 33, 36), §4 (lines 46–48), §5 (line 56), §6 (lines 60–62), and §9 (lines 80–82) require one incremental provider change (E2) with preserved arrays/native conditions/unrelated files, regression preventing `complete`, zero-write refusal on ambiguous overwrite/stale target (E3), and paired `dvtp`/`dvtm` verification plus offline parity controls (E4).
- **Badge trial baseline feasibility for Phase 1 (E1–E3):** Verified from `app/service/roster.py` (lines 9–17), `app/model.orm.yaml`, `badge-plan.md`, and `evidence/replay.py` that the existing `fixture_provider` raises `ValueError("Expected an array of person names")` on non-list JSON (so R1 object envelopes indeed fail with exit 2 before edits), that `rostered` is kept partial and membership-only in `model.orm.yaml`, and that `replay.py` checks `gnd validate`, `gnd codegen` manifest equality, 4 `gnd conformance` assertions, `gnd verify`, and CLI guards.
- **Provider vs model-evolution distinction:** Verified Plan §2.4 (line 35) and §4 (lines 46–48) explicitly distinguish a provider-only change (no evolution required) from model evolution with observable effects.

---

### What could not be checked & external GND behavior limits

- **External GND behavior at commit `391db8dea8f0fd488d1e07fce7fae34d3579bb52`:** Neither the pinned `get-nick-done` source/CLI nor `docs/guides/evolution-and-recovery.md` is in the packet. Could not verify:
  - Whether this GND revision provides a preview/apply model-evolution CLI/API, detects stale previews/source drift, or reports unsupported edits as assumed in §2.4 (line 35) and §4 (line 48).
  - Whether a small supported edit to `app/model.orm.yaml` at this pin produces an observable CLI effect through `service/badge.py` while regenerating only manifest-owned files and preserving authored files (`service/badge.py`, `service/roster.py`).
  - Whether `gnd codegen`, `gnd conformance`, `gnd verify`, and `gnd.api.transition` behave as expected on beast-3 with Python 3.11.
- **Repository files and external artifacts absent from the packet:**
  - GitHub issue `#160` text (judged via the supplied claims and plan mapping only), commit `22393e38`, and milestone admission receipt `785ad380df51e62f4e29335578ce1e20ebc6c766c43dccb58b023047f1c42bf6` / repository grace policy.
  - `devtools/build_plugins.py`, `devtools/plugin_inventory.json`, `devtools/plugin_parity.py`, `devtools/ci_local.sh`, `devtools/release_plugins.py`, `tests/fixtures/plugin-parity/cells.json`, `tests/test_gnd_application.py`, `examples/*-project.devtools.toml`, `docs/*.html`, and whether `skills/gnd-application/agents/openai.yaml` exists or is generated by `build_plugins.py`.
  - Prior trial files not supplied: `app/service/badge.py`, `app/service/.gnd-codegen.json`, `app/fixtures/malformed.json` (in particular, could not check whether `malformed.json` happens to use a `{"members": ...}` shape that would collide with R1 in `replay.py`), `evidence/README.md`, `004-phase-2-evidence.md`, `005-close.md`, `phase-1-spec-amendment.md`, and `gnd-application-adoption-plan.md`.
  - No tests, CI, or live commands were run (read-only inspection of supplied packet text only).

VERDICT: CHANGES_REQUESTED
