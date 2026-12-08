**Decisions: M1 amend, M2 accept, R1 amend, R2 accept.**
Packet SHA-256 (as stated in the packet, not recomputed): `b777424afd8056319de742f1bd3911de0831530ec47c42da0ad3a824690cedbe`

I reviewed only the excerpts pasted in the packet. I did not open the repository at commit 3144990, check `INPUTS.sha256`, or recompute the packet or fact-export digests.

| ID | Ruling | Assertion after review |
|---|---|---|
| M1 | Amend | sync.copies owns marker-based detection of other planning tools. |
| M2 | Accept | plugins.release owns advancing the plugin version. |
| R1 | Amend | migrate.from_gsd delegates marker-based detection of other planning tools to sync.copies. |
| R2 | Accept | plugins.release delegates plugin regeneration to plugins.build. |

## M1: amend
**Replacement:** "sync.copies owns marker-based detection of other planning tools."

**Citations:**
- `devtools/sync.py:865-867` (`OTHER_PLANS`)
- `devtools/sync.py:870-878` (glob each marker, collect one sign per tool)
- `devtools/sync.py:879-889` (optional foreign planning-folder check)
- `devtools/from_gsd.py:645-650` (a competing local check)

**Reasons:**
- **Citation gap:** the markers live at 865–867, outside the packet's cited range of 870–889.
- **Overbroad scope:** "detection of other planning systems" covers more than sync.copies demonstrably owns. `from_gsd.py:645` checks the planning folder for `ROADMAP.md`, `STATE.md` and `REQUIREMENTS.md` itself and reports a plan "in another format" without going through sync.
- **Unowned branch:** the foreign-folder branch at 879–888 runs only when `planning` is passed. The packet shows no caller that passes it, so the amended text leaves it out.

## M2: accept
**Citations:**
- `devtools/release_plugins.py:135-140` (`cmd_bump` reads the current version, floors it against released tags, writes the new one)
- `devtools/release_plugins.py:72-84` (`next_version`)
- `devtools/release_plugins.py:65-69` (`parse`)

**Reasons:**
- The choice of the next version and the write to the version file both happen in plugins.release.
- Nothing shown in `build_plugins.py` writes the version file.
- **Citation correction:** the choosing is done by `next_version` at 72–84, called from line 139. Lines 141–142 are regeneration and a message, not version advancement.
- **Caveat:** plugins.build defines the version file, its reader and its format (`VERSION_FILE`, `version()`, `SEMVER`, used at lines 136, 140, 66 and 73). The assertion stands only as "advancing", not as ownership of the version itself.

## R1: amend
**Replacement:** "migrate.from_gsd delegates marker-based detection of other planning tools to sync.copies."

**Citations:**
- `devtools/from_gsd.py:493-495` (wrapper calls `sync.other_plans(project)`)
- `devtools/from_gsd.py:49-51` (module load)
- `devtools/from_gsd.py:646` (the one call site shown)
- `devtools/sync.py:870-878` (the code actually reached)

**Reasons:**
- The delegation is real but partial. The call passes no `planning` argument, so `sync.py:879-888` is never reached.
- from_gsd keeps its own foreign-plan check at line 645.
- **Unsupported description:** the packet says the result is projected "into migration records". The only use shown is a `Stop` error message for a non-GSD project (646–650).

## R2: accept
**Citations:**
- `devtools/release_plugins.py:141` (`build_plugins.main([])`)
- `devtools/release_plugins.py:35-37` (module load)
- `devtools/build_plugins.py:209-218` (`build()` computes the outputs)
- `devtools/build_plugins.py:237-262` (`main` removes stale files, writes changed ones, fixes modes, prunes empty directories)

**Reasons:**
- The empty argument list means `--check` is off, so the call performs a real write.
- plugins.release contains no generation logic in the excerpts.
- **Citation corrections:** `main` ends at line 262, not 261. The computing is in `build()` (209 onward, called at 241), not in `main`.

## Unsupported generalizations
- **"Owns" (M1, M2):** exclusivity rests on the absence of a counterexample in the excerpts, not on a repo-wide search. For M1 the packet itself contains a counterexample to the unscoped wording.
- **Delegation in the export (R1, R2):** both `component_runs` entries are `loads` with `"stated": false`. The export supports only "loads"; delegation rests on the call sites alone.
- **R2 is narrower than the load edge:** plugins.release also takes `SEMVER`, `version()` and `VERSION_FILE` from plugins.build, so R2 is valid but not the whole relation.
- **R2 breadth:** the delegation is shown only inside `cmd_bump`. Other release commands are not in the packet.
- **PNG and absent endpoint:** the packet says the PNG "remains unsupported" and the synthetic absent endpoint "remains invalid", but includes no evidence for either. I made no ruling on them.

## Ruling record
- **Bound to packet:** `b777424afd8056319de742f1bd3911de0831530ec47c42da0ad3a824690cedbe`
- **Reviewer:** Claude Fable 5.2 (`claude-fable-5-2`), public mapping reviewer, separate from the Codex authoring session.
- **Date:** 2026-12-07
- **Review minutes:** not measured. I have no clock for this session, so please record the elapsed time on your side rather than take a figure from me.
