F1: `skills/coders/SKILL.md:223` and `skills/phase/process-phase/SKILL.md:55` contain broken relative links in the source layout. `docs/coders.html:207` sends readers directly to `skills/coders/SKILL.md#from-codex-desktop` on GitHub, where `[Installed selection](../process-phase/references/verify.md#installed-selection)` resolves to nonexistent `skills/process-phase/references/verify.md` (the roadmap skill lives under `skills/phase/process-phase/`), yielding a 404. Likewise, `skills/phase/process-phase/SKILL.md:55` explicitly instructs a reader "In a synced or source layout" right before `[From Codex Desktop](../coders/SKILL.md#from-codex-desktop)`, which resolves in a source checkout to nonexistent `skills/phase/coders/SKILL.md` instead of `skills/coders/SKILL.md`.

F2: `tests/test_usage_progress.py:157-195` never executes the documented Python snippet from `## From Codex Desktop`. `test_desktop_route_guide` checks only five literal substrings (`DVT_CURRENT_TURN`, `01.1`, `drive(`, `advance(`, `inspect --repo`), while `test_desktop_route_measured` invokes `case.drive` and `case.controller.advance` directly. If a syntax error, wrong `expected`/`qualification` key, or mismatched setup name enters the `SKILL.md` snippet, all `test_desktop_route_*` tests still pass.

Verified:
- `diff.patch` leaves `usage_controller.py` (`drive`/`advance`), `usage_capture.py`, and `usage_accounting.py` untouched and bumps `PLUGIN_VERSION` and both plugin manifests to `0.2.47`.
- `devtools/ci_local.sh:43-44`, `devtools/release_plugins.py:196-197`, and `devtools/plugin_parity.py:94` agree on the `plugin_parity.py` SHA-256 (matching the packet digest) and `cells.json` SHA-256.
- `docs/coders.html`, `docs/milestone.html`, `docs/phase.html`, `docs/token-accounting.html`, `skills/coders/SKILL.md`, and `tests/test_usage_journey.py` consistently distinguish unverified native Desktop hook delivery from the external supervisor controller route, and document separate consent, optional decline, revocation before dispatch and edits, governed entry, and privacy.
- `tests/test_usage_progress.py:129-231` tests installed `dvtp`/`dvtm` copies for no-edit qualification, measured `01.1` advance, unqualified/mid-turn-revoked/provider-mismatched refusals, optional capture decline, and stdout/stderr privacy.
- Standing check: inspected `re.search(r"^## From Codex Desktop[ \t]*\n(.*?)(?=^## |\Z)", guide, re.M | re.S)` (`tests/test_usage_progress.py:160`) against a legal Markdown input containing a `## comment` line inside a fenced code block (would truncate early; test-only style note, not runnable here).

Could not check:
- Truncated packet files (`usage_controller.py`, earlier `tests/test_usage_progress.py`, earlier `skills/coders/SKILL.md` sections, `references/verify.md`, `cells.json`, and lower `plugin_parity.py` probes), including whether `plugins/dvtm/skills/process-phase/references/verify.md` contains `#installed-selection` or whether `authorize_turn` and `supervisor.record_pending` match earlier `SKILL.md` setup examples.
- Running pytest or the snippet (no execution tools available).

VERDICT: CHANGES_REQUESTED
