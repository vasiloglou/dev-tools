### Findings

**F1 — `_close_edges` drops completion on legal unrelated commits with a typechange+rename** (`skills/workflow-routing/scripts/prompt.py:390-397`)
- **Reproducer:** After a valid `003-close.md`, commit an unrelated maintenance change that replaces a file with a symlink to its moved target: `git mv README.md docs/README.md && ln -s docs/README.md README.md && git commit -m "chore: symlink README"`.
- **Expected:** Unrelated commits outside `milestones/` and cited evidence preserve `completion` (O1).
- **Actual:** `git log --raw -M` splits the `100644 -> 120000` typechange and pairs the deleted regular file with `docs/README.md`, emitting both `A README.md` and `R100 README.md docs/README.md`. Line 395 hits `if path in edge.changes: raise ValueError("ambiguous edge")`, caught by `_completion`, omitting `completion`.

**F2 — Native-signal scan inspects external cited deliverables with UTF-8/JSON decoding and broad filename matching** (`skills/workflow-routing/scripts/prompt.py:607-626, 1239-1247`)
- **Reproducer:** In a valid record-format `003-close.md` (canonical plan has no native signals), cite a non-milestone deliverable such as a binary asset (`assets/diagram.png`), a `{`-prefixed non-JSON file (e.g., JSONC/Nix), or a regular repo file named `tests/test_verification.py` or `docs/adr-001-decision.md`.
- **Expected:** Valid record-format closes citing ordinary repo files emit `completion` with `residuals.count = "unknown"` (O2).
- **Actual:** `_extend_close_tree` (line 1240) merges external citations into `tree` before lines 1246–1247 run `_native_path` and `_native_text` across all of `tree`. Binary or `{`-prefixed non-JSON files raise `UnicodeDecodeError`/`JSONDecodeError` (lines 624–626); normal files matching `_native_path` (line 610) or historical `002-AB2.md` prose mentioning `verification.json` set `native = True`, failing `_native_close` and withholding `completion`.

**F3 — Correction prose mentioning native evidence filenames is falsely rejected** (`skills/workflow-routing/scripts/prompt.py:640-645, 1313-1317`)
- **Reproducer:** After a valid close (especially native), commit a conforming `004-close-records.md` whose required explanatory body mentions `verification.json` or `close-ruling.md` (e.g., `"Clarified metadata reference to verification.json."`).
- **Expected:** Prose has no decision semantics; the correction increments `corrections.count` and retains `completion` (O1).
- **Actual:** Line 1316 rejects any correction where `_native_text(path, raw)` is truthy, and lines 641–642 match bare filenames like `verification.json` in unfenced prose. `_close_continuity` raises `ValueError("unsupported correction")`, dropping `completion` completely.

**F4 — Workspace check counts all historical milestones against the 256-file cap and double-charges the 8 MiB budget** (`skills/workflow-routing/scripts/prompt.py:1273-1295, 1320-1324`)
- **Reproducer:** Repository with >256 tracked files (or >4 MiB) across prior completed milestones under `milestones/`, followed by a clean, valid `demo` close with 2 evidence files.
- **Expected:** The 256-file and 8 MiB ceilings apply to the close inspection without failing on unrelated historical milestones in a clean worktree (O1, O3).
- **Actual:** Line 1321 passes the entire `milestones/` subtree into `tree` and calls `_close_workspace` twice (`for _ in range(2):`, line 1323), tripping `len(tree) > 256` (line 1273) or charging disk bytes twice (line 1295) to exhaust the 8 MiB budget at ~4 MiB and omit `completion`.

### Verified
- `HEAD` pinning, shallow/graft rejection, `GIT_NO_REPLACE_OBJECTS`/`GIT_NO_LAZY_FETCH`, `core.commitGraph=false`, single-parent enforcement through C3, and 512-commit limit (`prompt.py:56-60, 281-335, 359-432`).
- Record-format close header/ruling/citation/SHA-256 checks, `planning`-relative output, 2048-byte envelope cap, and `milestone_facts` vs `_completion` precedence (`prompt.py:505-604, 1213-1267, 1439-1474`).

### Could Not Check
- Omitted sections of `prompt.py` (native proof helpers `_native_close`/`_native_close_message`, `opt_in`, `roadmap_facts`, `write_guard`) and any tests, installers, or external files outside the packet.

END-176-history-dfa808184f
VERDICT: CHANGES_REQUESTED
