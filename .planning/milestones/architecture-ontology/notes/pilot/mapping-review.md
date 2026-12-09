# Public mapping review packet

Author: Codex implementation session. Source commit: 314499028d906e3ef41633959ef3b7af95fc7f5d. The four module digests are in INPUTS.sha256. The fact export SHA-256 is fac24a7f64c6ab31b14041adf0fc9161df66c250e2796b25bccf263333c0dc5c. All rows await an independent ruling.

| ID | Proposed assertion | Inspect at the pinned commit |
|---|---|---|
| M1 | sync.copies owns detection of other planning systems. | devtools/sync.py, other_plans, lines 870–889, enumerates markers and returns detected tools. |
| M2 | plugins.release owns advancing the plugin version. | devtools/release_plugins.py, cmd_bump, lines 135–143, chooses the next version and writes the version file. |
| R1 | migrate.from_gsd delegates planning-system detection to sync.copies. | devtools/from_gsd.py, other_plans, lines 493–495, calls sync.other_plans and projects the result into migration records. |
| R2 | plugins.release delegates plugin regeneration to plugins.build. | devtools/release_plugins.py line 141 calls build_plugins.main. devtools/build_plugins.py lines 237–261 computes and writes the generated files. |

The facts export binds all four paths to their indexed component IDs. Its two component_runs entries describe observed module loads at from_gsd.py:49 and release_plugins.py:35. The call sites above supply the narrower interpretation in R1 and R2. The PNG remains unsupported and the synthetic absent endpoint remains invalid.

For each row the independent reviewer records accept, amend or reject, a source citation and a reason. Bind the ruling to this packet digest, identify reviewer and date, and record actual review minutes. An amendment identifies the exact revised assertion and its support. This packet contains public development examples only.
