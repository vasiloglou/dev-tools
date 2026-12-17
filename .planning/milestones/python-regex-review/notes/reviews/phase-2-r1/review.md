
## Findings

### Concrete Regressions

- **P2-R1 (Opt-in / doctor compatibility regression for legacy managed hooks)** — `skills/commit-checks/scripts/install.py:385,390` (and identical delivered copies `plugins/dvtm/skills/commit-checks/scripts/install.py:385,390`, `plugins/dvtp/skills/commit-checks/scripts/install.py:385,390`)
  - **Code:** Line 385 reads `existing` into `body` only when `(conflict or target is not None)`, while line 390 tests `if has_legacy or (uses_unit and hashlib.sha256(body).hexdigest() == LEGACY_HOOK):` to decide whether to probe `python3 >= 3.11` for `legacy_works`.
  - **Breaking legal input (standing check):** An unselected repository with a legacy managed hook (`core.hooksPath` pointing to the unit's hooks directory, so `uses_unit=True` and `conflict=False`; `hooks/pre-commit` matching `LEGACY_HOOK`; external `python3` >= 3.11 on `PATH`) inspected via `install.py --root <repo> --doctor` (`passive=True`, `target=None`).
  - **What happens vs. expected:** Because `conflict` is `False` and `target` is `None`, line 385 skips reading `existing`, leaving `body = b""`. Line 390 then compares `sha256(b"")` against `LEGACY_HOOK`, which is always `False`, so `legacy_works` remains `False` instead of `True` (before this change `legacy_works` was computed whenever `python3` was on `PATH`). This breaks the spec requirement in `.planning/milestones/python-regex-review/notes/phase-2-spec.md` to "Preserve existing doctor and readiness consumers and unselected compatibility."
  - **Fix:** Gate line 385 on `(conflict or uses_unit)` instead of `(conflict or target is not None)`.

### Style / Minor Notes (Non-blocking)

- **Empty `DVT_PYTHON` handling (style / unverified against `hooks/dvt-python`)** — `skills/commit-checks/scripts/install.py:245`: `os.environ.get("DVT_PYTHON", "python3")` returns `""` when `DVT_PYTHON=""` is exported, making `shutil.which("")` return `None` and causing exit 1 even if external `python3` is valid. If `hooks/dvt-python` uses `${DVT_PYTHON:-python3}`, using `os.environ.get("DVT_PYTHON") or "python3"` would match it (`hooks/dvt-python` is not in the packet, so this cannot be confirmed as a breaking mismatch).
- **Schema shape inconsistency on refused non-independent inspector (style)** — `skills/commit-checks/scripts/install.py:297` vs. `276-278`: When `strict and not inspector["independent"]`, `checks["index"]` is populated with `{"configured": "unknown", "installed": "unknown", "result": "unknown"}`, whereas `_rule_evidence` only includes `"result": "unknown"` on `checks["project_rules"]` and omits `"result"` on `checks["index"]`.
- **POSIX-only path serialization (style)** — `skills/commit-checks/scripts/install.py:138,148`: Uses `str(prefix / ".devtools/regex-review.json")` and `str(prefix)` rather than `.as_posix()`. Fine on POSIX platforms; would diverge from Git pathspecs on Windows.

## Claim Assessment

- **Claim:** *"Inspection distinguishes the active hook and checker from the inspecting installation without executing consumer hooks."*
  - **Supported by the supplied patch** (with the P2-R1 regression in `--doctor` noted above):
    - `skills/commit-checks/scripts/install.py:146-157,229-236,296-303` report `inspector` (`path`, `provider`, `version`, `independent`) separately from `hook` (`path`, `dispatch`, `launcher`) and `checker` (`path`, `sha256`, `reader`, `reader_sha256`, `verified`), refusing to import candidate `regex_review.py` or `check.py` when `UNIT.is_relative_to(top)` under protected/pending/enrolled states.
    - `dispatch_identity` (`install.py:196-226`) inspects hook/launcher/runtime bytes and symlink resolution passively without invoking the hook or checker.
    - The legacy `python3` version probe (`install.py:390-394`) only runs for legacy hooks and skips any `python3` resolving inside `top`.

## What I Verified

- **Hook coverage and dispatch verification (`install.py:188-263`):** Verified that under strict mode (`selection != "unselected"` or `binding != "absent"`), inspection requires non-symlink executable `existing` matching exact managed `UNIT/hooks/pre-commit` bytes (plus `managed_project(unit, top) == root`) or exact manual `#!/bin/sh\n{line}\n` bytes, exact `hooks/dvt-python` launcher bytes, exact non-hook `RUNTIME` script bytes, and an absolute external `DVT_PYTHON`/`python3` outside `top`. Missing, modified, symlinked, or misleading hooks (e.g., `exit 0` before `{line}`) fail with exit 1 and a concrete `hook.fix`; unreadable files (`OSError`) and invalid target policy / unresolved targets (`ValueError`) propagate to exit 2.
- **Trusted vs. local evidence (`install.py:136-185,289-305`):** Verified that `regex_readiness` inspects the supplied `target` (`revision`) directly via `git ls-tree`, checks `selected["ref"] == target` and `resolve_target(...) == revision` (rejecting sibling branches at the same commit and short ref names), separates `selection` (`protected`/`pending`/`unselected`) and `binding` (`matched`/`mismatched`/`absent`/`unknown`) from `result="unknown"`, and refuses self-inspection (`UNIT.is_relative_to(top)`) whenever policy, local proposal, enrollment, or binding exists.
- **Spec O3, O4, O6 coverage:**
  - `tests/test_commit_install.py:1567-1792` covers `test_regex_review_guide` (both `dvtp` and `dvtm`, 0.2.45 old hook exiting 0 vs. inspector exit 1, refresh, new refusal naming `src/parser.py:3:12 parse compile`, clean recovery), all enrollment/binding field corruptions, unselected/pending/remote-only states, manual hooks, tampered/missing/symlinked runtime files, internal inspector refusal, sibling branch advance, nested project dispatch, and passive/unreadable-input checks.
  - `devtools/plugin_parity.py:1271-1285` and `tests/test_plugin_parity.py:1608-1668` cover managed verification, substituted checker refusal, missing hook readiness, and the `ignore-dispatch` mutation test.
  - Documentation updates in `skills/commit-checks/SKILL.md`, `plugins/dvtm/skills/commit-checks/SKILL.md`, `plugins/dvtp/skills/commit-checks/SKILL.md`, `docs/adopt.html`, and `docs/rules.html` match O4 requirements (`project_rules` vs. regex review, global-mutating helper and loop-closure caveats, linked-worktree recovery, provider-relative commands).
  - Manifest digests match across `devtools/ci_local.sh`, `devtools/plugin_parity.py`, `devtools/release_plugins.py`, `tests/fixtures/plugin-parity/cells.json`, and all three `install.py` copies (`=14`). Component index line numbers in `.devtools/components/modules/skills.md` match the patched `install.py` definitions (`136`, `188`, `196`, `289`, `328`).
- **Standing check — matchers and legal inputs statically traced (no execution tools available):**
  1. `install.py:385,390` (`(conflict or target is not None)` vs. `uses_unit and sha256(body) == LEGACY_HOOK`): traced with `--doctor` (`target=None`) on a legacy managed hook (`uses_unit=True, conflict=False`) -> **breaking input found (P2-R1)**.
  2. `install.py:138-141,148` (`git --literal-pathspecs ls-tree/ls-files` and `prefix / ".devtools/regex-review.json"`): traced with nested path containing spaces/globs/Unicode (`app/my [dir]`) and repo root (`Path(".")`); literal pathspecs and `--` handle POSIX names safely.
  3. `install.py:183` (`target.startswith(("refs/heads/", "refs/remotes/"))` + `shlex.quote(ref)`): traced with `refs/heads/release/my branch`, `refs/remotes/origin/main`, `main`, `HEAD`, `refs/tags/v1`; returns properly quoted full ref or `"REF"`.
  4. `install.py:188-193` (`managed_project`): traced with `.devtools/commit-checks`, nested `app/custom/unit`, nested `app/sub/.devtools/unit`, and intermediate `app/custom/.devtools.toml`; selects the expected root.
  5. `install.py:204` (exact byte comparison `#!/bin/sh\n{line}\n` for manual hooks): traced with extra comments, CRLF, and early `exit 0`; strictly rejected under protection per spec and tolerated by legacy unselected check (`splitlines()`).
  6. `install.py:233` (`UNIT.parent.name == "skills"` + `.claude-plugin/plugin.json`): traced with delivered `dvtp`/`dvtm` paths, source `skills/commit-checks`, and synced `.devtools/commit-checks`.
  7. `install.py:245-246` (`shutil.which(os.environ.get("DVT_PYTHON", "python3"))` + `is_absolute()` + `resolve().is_relative_to(top)`): traced with relative `PATH=.`, relative `DVT_PYTHON=../py`, symlink pointing inside `top`, and empty `DVT_PYTHON=""` (flagged above as style/unverified note).

## What I Could Not Check

- **Runtime execution:** This review is read-only over the supplied packet with no tools; none of the pytest, parity, build, component index, staged/range, or reach-gate verification commands were executed, and standing-check inputs were traced statically rather than executed.
- **Unincluded files and unchanged context:**
  - `skills/commit-checks/scripts/regex_review.py` (`locations`, `regular`, `entries`, `blob`, `read_policy`, `read_record`, `resolve_target`, `present`) — could not verify exact parity between `locations()` key hashing and `install.py:148`, or full field validation inside `resolve_target`.
  - `skills/commit-checks/hooks/pre-commit` and `skills/commit-checks/hooks/dvt-python` — could not verify that `managed_project` mirrors the shell launcher's exact root search or whether `dvt-python` treats empty `DVT_PYTHON=""` as unset.
  - Unchanged sections of `skills/commit-checks/scripts/install.py` — could not inspect `readiness_target`, `manual_lines`, `update_hint`, `RUNTIME`, the body of `report_hook` (how `legacy_works` and `state` interact), `main()` error handling for exit 2, or the exact definition of `managed` (specifically whether `managed` equals `uses_unit` even when `hooks/pre-commit` is deleted/tampered, which affects the `if managed:` repair branch at `install.py:252-259`).
  - `plugins/*/\.claude-plugin/plugin.json` and `devtools/PLUGIN_VERSION` — not included in the packet.

VERDICT: CHANGES_REQUESTED
