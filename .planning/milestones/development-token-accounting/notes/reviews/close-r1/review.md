# Close review: development-token-accounting at `7ebc5319155d`

All 38 files in the brief match their listed SHA-256 values, so I reviewed the bytes the brief names. I changed nothing in the repository. Every check I ran used synthetic data in temporary directories that were deleted afterwards. The `__pycache__` folders were already there before I started.

## 1. Findings

**F1: No shipped adapter can produce a priced observation, so Q6's "Resolved" goes further than the evidence (C4/Q6, blocking)**
- **Where:** `skills/coders/scripts/usage_accounting.py:719` only prices rows whose model basis is `reported`, `transcript_model` or `review_result_model`.
  - Codex history import labels every row `sampling_or_configured` (`:174-175`).
  - Claude rows get no provider (`:195-196`).
  - Nothing in `normalized()` (`:199-214`) or in `usage_capture.py` ever sets `tier`.
  - Codex review results are labelled `declared` (`usage_capture.py:236`). Claude review results get no provider (`:259`).
- **What you'd see:** Real data can never be priced. Any priced row has to be hand-edited into the snapshot. That edit then breaks the documented `report --sha256 DIGEST` replay, because the digest from the import no longer matches.
- **How to reproduce:** Take a synthetic Codex rollout with `model_provider: openai`, model `gpt-6.2-sol` (exactly the rate-card model) and all four billable token counts known. Run `import`, then `report --prices examples/token-accounting-api-rates.json`. The result is `priced_observations: 0, unpriced: {unmeasured_model: 1}`.
- **Why it matters:** The sweep at `close-question-sweep.md:5` admits the adapters "lack complete price attestation" but still marks Q6 Resolved. In fact the shipped product cannot compare costs across vendors for any observed development usage. The two priced cases ($0.000429 and $0.0005825, which I recomputed and confirmed) prove the arithmetic only.

**F2: Claude capture never records output tokens, even for live interactive turns (C3/C4, completeness)**
- **Where:** `usage_accounting.py:190-196` reads only the input and cache counters. `usage_capture.py:127` reuses that same reader.
- **How to reproduce:** Arm a phase, then send a Claude `UserPromptSubmit` and a `Stop` whose transcript has `output_tokens: 777`. The captured row has `output: None` and `usage_basis: partial`, and the phase rollup shows `output: {known: 0, unknown_rows: 1}`.
- **Why it matters:** The record presents this as a limit of historical import only (`close-question-sweep.md:7`, "285 output counts"). But all three Claude interactive turns in `phase-3-live-evidence.json` use `transcript_model`, so Claude phase totals always leave out output. `004-phase-3.md:83` does not mention this.

**F3: The live Codex interactive route records no model (C3, completeness; I only read this)**
- **Where:** `phase-3-live-evidence.json`, Codex `interactive_turns`: all three turns have `model_basis: ["unknown"]`.
- **Why it matters:** The plan's goal is reporting by phase, role and model, and C3 asks for mixed model/role work. That is shown only by synthetic tests. `004-phase-3.md` Boundary doesn't mention it.

**F4: The interactive capture paths C3 names aren't shipped, and the documented path is the one that wasn't verified (C3/C5, blocking)**
- **Where:**
  - `004-phase-3.md:83` says the terminal (TUI)/hook routes never produced a measured turn. Acceptance rests on App Server stdio and Claude bidirectional-stream controllers.
  - No such controller exists anywhere in the packet. `notes/phase-3-stream-witness.py` is pinned in the evidence but not included.
  - `docs/coders.html:88` tells adopters to wire hooks and doesn't warn that this route is unverified. `:89` only says a controller "can forward" the identifiers.
  - `skills/coders/SKILL.md:61` says the same.
- **What you'd see:** Someone following the C5 documentation sets up the unverified hook route, or has to write their own controller. "One named, working interactive path for each assistant" works only inside the operator's private witness setup.

**F5: The source manifest reports the wrong Codex version (hardening)**
- **Where:** `usage_accounting.py:460` always writes `WRITERS[harness]`, although `:22` also accepts files from Codex 0.173.0.
- **How to reproduce:** Import a 0.173.0 rollout. The report shows `sources.codex.writer: "0.174.0-alpha.17"`, while the row itself correctly says `source_version: "0.173.0"`.

**F6: The plan file no longer matches the bytes the plan gate approved (traceability)**
- **Where:** `001-plan.md:8,12` pin the plan at `3dfc79…`, but the current file hashes to `467bbd…`.
- **Why it matters:** The plan file's own amendment at line 110 says section 2 "originally linked" `openai.com/api/pricing/`, and line 40 now links `developers.openai.com`. So the approved text was edited in place, not just added to. The authorizing `phase-4-amendment.md` isn't in the packet, so the approved wording can't be recovered from it.

**F7: The Phase 1 pilot contradicts a field the Phase 2 importer depends on (C1, read only)**
- **Where:** `phase-1-pilot.json:45` reports Codex `request_identity: 0` of 15 sessions. The importer requires `response_id` (`usage_accounting.py:157-160`), yet Phase 2 imported 620 Codex rows for the same UTC day.
- **Why it matters:** The pilot script (`phase-1-pilot.py`) isn't in the packet, so I can't tell whether it measured a different field. As tracked, the C1 capability record contradicts the identity that C2's deduplication relies on.

**F8: Gate output labelled "verbatim" isn't (style)**
- **Where:** `002-phase-1.md:63-75`. It leaves out the 7 output lines of `review_controls.py`, which is listed as a gate at `:20`. It also includes lines from `phase-1-pilot.py`, which isn't in the packet.

## 2. What I checked and found true

- **`./check-packet`:** exits 0.
  - Digests verified.
  - `test_usage_reporting`: 7 tests OK.
  - `test_usage_capture`: 10 tests OK.
  - "8 fixture cases match the independently keyed results".
- **Phase 1 mutation gates:** all five `--mutate` options exit 1 with exactly the messages recorded. `review_controls.py` and `followup_controls.py` both exit 0.
- **Price arithmetic, recomputed by hand:**
  - OpenAI: 100×2 + 40×0.10 + 10×2.50 + 20×10 = 429 per million tokens, i.e. $0.000429.
  - Anthropic: 50×5 + 40×0.5 + 10×6.25 + 10×25 = 582.5 per million tokens, i.e. $0.0005825.
  - The unpriced-token subtotals and project totals in `phase-4-report-evidence.json` also check out (18/4/3/20/3 and 168/84/23/50/11).
- **Phase 2 holdout:** the per-model rows add up exactly to the totals (905 observations; 74,748,841 cache reads; 1,467,051 fresh input; 77,729 output; 14,909 reasoning). All 905 rows being unpriced as `unmeasured_model` matches the code.
- **C2 behaviour on synthetic traces:**
  - Importing twice gives byte-identical output.
  - A copied rollout is counted once (`duplicate_rows: 1`).
  - A different repository gets only its own usage.
  - A fresh checkout with a historical mapping reproduces the total (100).
  - An unrelated checkout with no mapping contributes 0.
- **C5 copies:** both plugin copies of `usage_accounting.py` are byte-identical to the source, and `PLUGIN_VERSION`, `dvtm` and `dvtp` all say 0.1.57.
- **Files changed after their phase:** every file pinned by an earlier phase and later modified matches its Phase 4 pin.

## 3. What I could not check

- **Private pilot and replay data:** not authorized for this review, so I couldn't verify the replay claims or the live witness hashes.
- **Files the records cite that aren't in the packet:**
  - the phase specs, gate notes and earlier review rounds
  - `auto-intake.md`
  - `phase-4-amendment.md`
  - `phase-1-pilot.py`
  - `phase-3-stream-witness.py`
  - `tests/test_usage_accounting.py`
  - the plugin copies of `usage_capture.py`, `review_tool.py` and `SKILL.md`

  Because the plugin copies are missing, I could only check "synchronized release artifacts" for `usage_accounting.py` and the version numbers.
- **Other gates I didn't run:** the build, component index, reachability and full CI gates were outside the packet.
- **Rate card against the live pricing pages:** I didn't fetch the official pages, because the brief limits the review to this packet.

VERDICT: CHANGES_REQUESTED
