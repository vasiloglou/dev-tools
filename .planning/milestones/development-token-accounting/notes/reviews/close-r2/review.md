**Bottom line: the Q6 arithmetic holds and all synthetic checks pass, but the close-r1 findings ledger fails its own validation, and the coders skill text still contradicts the hook caveat that F4 added to the docs. My verdict is CHANGES_REQUESTED.**

All 48 file checksums match the brief at `520b9cfafc0d`. `./check-packet` exited 0: digests verified, 27 tests passed (7 reporting, 10 capture, 10 accounting) and 8 corpus cases matched. I ran it with bytecode writing turned off, and `git status` was unchanged afterwards. I did not launch the pilot or the stream witness. This environment had no tool for writing the plan file or exiting plan mode, so this review is the whole deliverable.

## 1. Findings

**F1 — The close-r1 ledger fails its own check.** `notes/reviews/close-r1/FINDINGS.md:19,20,21,23`
- **What's wrong:** F2, F3, F4 and F6 are marked fixed with "Repaired at" set to `close record`. The ledger's own instructions (lines 9–10) and `review_tool.py:743-747` require a commit or tag there.
- **Consequence:** `review_tool.py status` will report "Repaired at 'close record' is not a commit or tag here" for all four rows. The repaired bytes can't be traced to a commit.
- **Related gap:** F6 says the close digest is retained. The current plan digest `f40cf4ea…` appears nowhere in the packet outside the review folder, and `001-plan.md:8,12` still pins only `3dfc79…`.
- **Reproduce:** `git rev-parse --verify --quiet "close record^{commit}"` exits 1. The repo has no tags and one branch.
- **Fix:** cite `520b9cf` (or the eventual close commit) as the repair point.

**F2 — The skill text still points adopters at hooks and a setup the docs don't contain.** `skills/coders/SKILL.md:61,64`, identical in the `dvtm` and `dvtp` copies
- **What's wrong:** It says "Use the installed harness lifecycle hooks or stream controller" and "Follow the documented hook setup". But `docs/coders.html:90` says terminal hooks were unverified, and the docs give no hook setup (no Claude settings snippet, no Codex hook config).
- **Consequence:** An agent reading the skill picks the unverified route first and looks for setup steps that don't exist. F4 (the blocking finding) was only fixed in the HTML docs, not in the instructions agents actually load.
- **How I know:** reading only.

**F3 — "Verified interactive routes" isn't tied to the version that was tested.** `docs/coders.html:88`; `close-question-sweep.md:6,11` (hardening)
- **What's wrong:** The live stream witness ran on plugin 0.1.56 bytes, as recorded in `004-phase-3.md:24-34,83` (`usage_capture.py` `3c8a5f…`, `usage_accounting.py` `689d5f…`). The release ships 0.1.57 with different bytes (`7693257…`, `27d698…`).
- **Why it matters:** Phase 4 repaired a live capture/import coverage-key bug after the witness (`005-phase-4.md:75`). Only old journals were replayed afterwards; nothing re-captured live usage. The synthetic tests do exercise the current hook shapes.
- **Consequence:** A reader assumes the shipped capture code was checked live, which it wasn't.

**F4 — Rate provenance is asserted, not retained.** `examples/token-accounting-api-rates.json:11,22` (hardening)
- **What's wrong:** Plan §2 (`development-token-accounting-plan.md:40`) asks for a snapshot date with the rates. The card has only `scenario_date` and `effective_as_of`, and the OpenAI URL is the moving `?latest-pricing=standard` page. No digest or capture of either source page is kept.
- **Consequence:** The arithmetic can be reproduced, but nobody can later confirm the rates were in effect on 2026-12-06.

**F5 — "Remove the project hooks" doesn't fit the stream route (style).** `docs/coders.html:91`
- The documented stream route installs no hooks, and there is no disarm command: the arm state stays in the journal (`usage_capture.py:68-78`). So the stop-collecting instruction doesn't match that route.

## 2. Checked and found true

- **Q6 arithmetic:** I recalculated both vendor amounts by hand from `token-accounting-api-rates.json`; they match `tests/test_usage_reporting.py:74-75`, the docs (line 96) and the Phase 4 evidence.

  | Vendor | Calculation (per million tokens) | Result |
  |---|---|---|
  | OpenAI | 100×2 + 40×0.10 + 10×2.50 + 20×10 = 429 | $0.000429 |
  | Anthropic | 50×5 + 40×0.5 + 10×6.25 + 10×25 = 582.5 | $0.0005825 |
  | Total | | $0.0010115 |

  The 60-minute cache case also checks out at $0.00112. All five unpriced reasons and the unpriced token subtotals (18/4/3/20/3) match their rows.
- **Pricing of observed work stays open, and is stated that way:**
  - Claude rows carry no provider, and Codex models come from configuration rather than a report, so `price_event` refuses them as `unmeasured_model`.
  - That explains why all 905 historical rows are unpriced in `phase-4-report-evidence.json`.
  - The sweep (line 5), the docs (lines 95 and 97) and the deferred F1 entry all say this. Plan §4's Q6 condition is met for the synthetic cases.
- **Historical holdout totals:** The per-model rows sum to the totals: 905 observations, 74,748,841 cache reads, 1,467,051 fresh input, 77,729 output and 14,909 reasoning. Claude output is unknown on 285 rows.
- **Fixes F6, F2, F3 and F7:**
  - **F6:** lines 1–105 of the plan file hash exactly to the approved `3dfc79…`.
  - **F2:** the Claude adapter returns output as unknown.
  - **F3:** the live Codex turns show an unknown model basis, even though the witness requested `gpt-6.2-sol`.
  - **F7:** the pilot finds 0 Codex request IDs on `token_count` rows, and the importer uses `response_id`. `source-contract.md:33` documents both.
- **Witness instructions (`docs/coders.html:88-89`):**
  - The config keys (`repo`, `journal`, `script`), the `resume` argument and the Homebrew paths match the witness script.
  - The event order matches too (the Codex `turn_id`, Claude's `UserPromptSubmit` before the message, then `Stop`/`StopFailure` with the transcript).
  - The hook code and tests use the same shapes.
- **Release copies:** The plugin copies of both scripts are byte-identical to the source, and both plugin manifests and `PLUGIN_VERSION` say 0.1.57.

## 3. Not checked

- **Live witness, pilot and private replay:** excluded by the brief, so I couldn't re-confirm the live evidence.
- **Actual vendor rates and model IDs:** this needs network access outside the packet.
- **The GitHub `blob/main` links in the docs:** they need network access, and this branch is `master`.
- **`build_plugins.py --check` and the components index:** the brief limited runs to `./check-packet`.
- **Whether the owner approved stream routes in place of the terminal UI for C3:** `phase-3-gate.md` and `auto-intake.md` aren't in the packet.

VERDICT: CHANGES_REQUESTED
