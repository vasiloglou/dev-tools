### Findings

- **F1 — Phase 4 omits the required release gate after synchronizing `020fde87` and changing delivered plugin files.**
  - `.planning/milestones/python-regex-review/notes/python-regex-review-plan.md:184,188` (ruled by `.planning/milestones/python-regex-review/006-plan.md:8-12`) states that `main` advanced to `020fde87` (*"Its new review helper and pins are synchronized at cdf8e6ac"*) and requires Phase 4 (`O8`) to *"Replay both upgrade paths and inventory checks, **release and build gates**, and all failed cases on beast-3."*
  - `.planning/milestones/python-regex-review/007-phase-4.md:7-47` records 10 gates (`test_plugins.py`, `test_reach_upgrade.py`, `test_plugin_parity.py`, `build_plugins.py`, `ci_local.sh parity`, `components_index.py`, `check.py`, `reach_gate.py`, and `test_review_tool.py`), and `.planning/milestones/python-regex-review/evidence/close/verification.json:4-15` records only the two `dvt-close` commands (`exit` and `parity`). Neither `tests/test_release_plugins.py` (run in `002-phase-1.md:20`, `003-phase-2.md:16`, and `005-phase-3.md:8`, including `toolchain_pin_regenerates` and `regex_review_install`) nor `devtools/release_plugins.py` was replayed on the repaired candidate, even though delivered plugin/upgrade files changed (the parity digest shifted from `1bcc2c6f...` in `005-phase-3.md:23` to `d3699ade...` in `007-phase-4.md:23`).

- **F2 — Incomplete accounting for the two full runs, failed test node IDs, raw-result retention, and SCRATCH invocation under ruling `006`.**
  - `.planning/milestones/python-regex-review/notes/python-regex-review-plan.md:188` allows affected verification in place of a third full run only if Phase 4 *"retain[s] the raw results and require[s] exit 0 for all failed nodes and affected selections on the repaired candidate."*
  - `.planning/milestones/python-regex-review/evidence/close/verification.json:27` claims: *"For F2 see record 007 for both full exits, commands, skip accounting and affected reruns under ruling 006."*
  - However, `.planning/milestones/python-regex-review/007-phase-4.md`:
    - Lists no retained raw-result artifact (path or SHA-256) for the second full run in `evidence:` (`007-phase-4.md:52-84`).
    - Omits the command and 4-skip accounting for the first full run at `43b9b108` (`007-phase-4.md:129`).
    - Omits the exact 12 failed test node IDs from the second full run (`b846f33` against `993c0a21`), giving only prose category counts (`007-phase-4.md:135-138`), making it impossible to verify from the close packet that the 41 SHIP and 9 SCRATCH cases cover every failed node.
    - States in prose that SCRATCH *"used a private directory under the system temporary root"* / *"Giving the latter a private temporary directory outside the home tree prevents inherited agy configuration"* (`007-phase-4.md:93,138`), yet gate 10 (`007-phase-4.md:44`) records no `--basetemp` or temp-dir option and neither `# Claim` (`007-phase-4.md:89-93`) nor `## Refactoring review` (`007-phase-4.md:97`) clarifies whether the fix was a code/test change or an unrecorded runner option. (In addition, the second full run preceded `020fde87`, and only 9 of 306 tests in `test_review_tool.py` ran on `cd8da210`.)

- **F3 — Opaque disposition of first-close findings (`F3`, `F4`) and incomplete accounting of retained residuals in the close sweep.**
  - `.planning/milestones/python-regex-review/notes/python-regex-review-plan.md:180,188` requires including *"the first close findings and remaining detection limits in the sweep"* and *"accounting for skipped cases and retained residuals in the final sweep."*
  - `.planning/milestones/python-regex-review/evidence/close/verification.json:27` disposes of the first close review (`428da021`) with *"F3 was rejected on the recorded measured evidence and explicit delegation. F4 is addressed here."* Neither `verification.json` nor any other supplied record states what `F3` or `F4` actually found, what evidence refuted `F3`, or how `F4` was addressed.
  - The sweep in `verification.json:22-29` also omits explicit accounting of retained residuals in the close receipt itself: `slow` (`verification.json:16-20`) carries no recorded outcome or disclaimer that no green full run is claimed on the repaired candidate; the 4 skips are only referenced indirectly in `007-phase-4.md`; and earlier residuals/dispositions (unreviewed plan deltas in `001-plan.md`, `004-plan.md`, `006-plan.md`; the interrupted-driver coverage gap in `002-phase-1.md:195`; and the rejected `P2-R1` finding in `003-phase-2.md:95`) are not accounted for in the sweep.

- **F4 — Contradiction on merge and administrator-override authority between `007-phase-4.md` and the governing ruling/plan and close claims.**
  - `.planning/milestones/python-regex-review/007-phase-4.md:91` claims *"The owner instructed a merge through PR 182 and authorized the administrator review exception for that PR only once checks clear"*, and `007-phase-4.md:117` (`## Boundary`) states *"The owner requested a merge through PR 182. Plugin installation and publication remain separate decisions."*
  - This contradicts the governing plan and ruling cited by `007-phase-4.md` itself:
    - `.planning/milestones/python-regex-review/notes/python-regex-review-plan.md:180,188`: *"Merge into main and publication of a release remain owner actions"* and *"Keep the same review and capture scope, with no release or merge to main."*
    - `.planning/milestones/python-regex-review/006-plan.md:49-51,57`: the verbatim gate output contains no merge or administrator-override authorization, and `## Boundary` explicitly states *"Only PR updates are authorized."*
    - The close packet's own `claims` state *"Draft PR 182 is open... No fresh green full suite, merge to main, release or consumer activation is claimed."*
  - No verbatim owner ruling or evidence artifact in the packet substantiates the merge or administrator-review-exception authority recorded in `007-phase-4.md`.

---

### What I Verified

- **Digest and ruling chain:**
  - `python-regex-review-plan.md` SHA-256 (`573e9cfb...`) matches `006-plan.md:8,12,53`, `007-phase-4.md:72`, and `evidence/close/verification.json:3`.
  - `001-plan.md` SHA-256 (`55d13071...`) matches references in `002-phase-1.md:82` and `003-phase-2.md:58`; `004-plan.md` SHA-256 (`714ce1ee...`) matches `005-phase-3.md:50`; `006-plan.md` SHA-256 (`0c56aadc...`) matches `007-phase-4.md:54`.
- **Phase completion records (`002`, `003`, `005`, `007`):**
  - All four phases declared in `dvt-close` (`python-regex-review-plan.md:13`) have numbered records with `## Open questions` set to `None` across `001`–`007`.
  - Phase 1 (`002-phase-1.md`) records exit 0 for MVP (`1 passed`), CALLS (`210 passed`), CHECKS (`494 passed`), SHIP (`339 passed`), sync/upgrade, build, parity, index, staged/range, reach, governed completion, and prior catalog upgrade.
  - Phase 2 (`003-phase-2.md`) records exit 0 for HOOK (`246 passed`), GUIDE (`2 passed`), SHIP (`45 passed`), build, parity, index, staged/range, and reach.
  - Phase 3 (`005-phase-3.md`) records exit 0 for its focused parity/release selection (`6 passed`), build, parity (`198 paths, 57 executable pairs`), index, staged/range, and reach, and was appropriately superseded by ruling `006` after the second full run exited 1.
- **Integrated `dvt-close` commands and detection-limit consistency:**
  - `evidence/close/verification.json:6-14` runs the exact two `dvt-close.requirements` commands from `python-regex-review-plan.md:13` with exit 0 (`242 passed` for `exit`; `198 paths, 57 executable pairs, 0 skipped, sha256=d3699ade...` matching `007-phase-4.md:23` for `parity`).
  - Both `dvt-close` questions are answered in `verification.json:23-28`. The detection-limit figures in Question 1 (`verification.json:24`: helper-installed global imports, loop-carried closure cells, 17 existing uncertain sites, 14 new uncertain rows, 1 site losing a definite flag, 12 post-jump sites, 8 Python 3.14 annotation exit-2 examples) match `002-phase-1.md:193-195` accurately.
  - Note (non-blocking): `002-phase-1.md:64` references `phase-1-reach-start.json` in lowercase while `002-phase-1.md:87` lists `phase-1-REACH-START.json`.

---

### What I Could Not Check

- **Git history and diffs:** The packet contains no repository diffs, commit trees, or file lists; I could not verify that `cd8da210..b5aa4748` (`verification.json:2,27`) is confined to planning files, that the regex reader and installer are unchanged since `d261c241` and `1448a533` (`007-phase-4.md:89`), or whether the Phase 4 SCRATCH fix modified `review_tool.py`/`tests/test_review_tool.py`.
- **Unincluded review ledgers and phase artifacts:** The individual phase specs, rulings, attestations, `verification.json` files, `auto-intake.md`, `docs/rules.html`, `notes/reviews/phase-1-r7` through `phase-4-r1`, and `notes/review-history/two-phase-close-r1` were not supplied, so I could not independently audit `phase-1-r7` (`F1`–`F3`), `phase-2-r1` (`P2-R1`), `phase-3-r1`, `phase-4-r1`, or the original close findings `F1`–`F4` at `428da021`.
- **Raw test logs and external state:** No raw pytest outputs from either full run (`43b9b108` or `b846f33`) or from `cd8da210` were supplied, nor was GitHub PR 182 status or remote CI state verifiable from the packet.

VERDICT: CHANGES_REQUESTED
