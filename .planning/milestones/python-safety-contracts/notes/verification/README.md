# Reproduce the local verification

Run from the dev-tools repository root on the milestone branch. These helpers preserve the checks cited in the Phase 6 and close records. The published guide and the test suite also contain runnable fixtures.

- Run `uv run --offline --no-project --python 3.13 --with pytest python .planning/milestones/python-safety-contracts/notes/verification/python-safety-guide-adopter.py` for the exact guide manifest, preparation shell and final correction. It creates and discards its own Git projects.
- Run `python3 .planning/milestones/python-safety-contracts/notes/verification/python-safety-pages-links.py docs/{adopt,components,handoff,index,milestone,python-safety-contracts}.html` for the local references.
- On macOS with Chrome installed under Applications and Node 22 or later, run `node .planning/milestones/python-safety-contracts/notes/verification/python-safety-preview.mjs docs/python-safety-contracts.html`. It uses a new temporary profile and writes PNG previews to /private/tmp.
- Run `python3 .planning/milestones/python-safety-contracts/notes/verification/python-safety-close-artifacts.py` to check numbered-record evidence against current or preserved historical snapshots.
- The reachability refresh helper is retained for the historical phase runs. It writes evidence and stages it when the configured build root needs new receipts. Run it only in a disposable checkout with the appropriate original phase start ref. The read-only close check is `reach_gate.py pr --target origin/main` with the pinned GND environment named by the close record.
- Run `python-safety-upgrade-refusal.py` in the same pinned GND environment to verify that changing one byte of an installed checker from a supported older release still refuses publication and preserves the original local file.

The file `../close-reach-report.json` preserves the input to close round 1, whose integration commit was later replaced. The active close uses `../close-final-reach-report.json` and its reachable commit.
