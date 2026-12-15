### Findings

No findings.

### What I verified

1. **C1 paired refusal and `test_parity_claim_controls` mutation** (`tests/test_plugin_parity.py:673-684`, `skills/phase/process-phase/scripts/phase_tool.py` excerpt, `devtools/plugin_parity.py` `_claim_controls`/`_challenge` excerpt):
   - Production code in `skills/phase/process-phase/scripts/phase_tool.py` is unchanged by `8e153623`, so C1 paired refusal behavior is preserved.
   - Previously, `test_parity_claim_controls` mutated `def check_prove(pl: Planning, nn: str, notes=None) -> list:` to `return []`, which also bypassed `check_challenge(...)` inside `check_prove`. Because `_claim_controls` calls `self._challenge(...)` before the missing-negative `prove(...)` call, that mutation failed early with the `challenge:` diagnostic instead of `claim controls:`.
   - The repair (`tests/test_plugin_parity.py:676-677`) narrows the mutation to `def check_claim_controls(pl: Planning, nn: str, methods: list, *, facts, retained, text, path) -> list:`, asserting `original.count(dispatch) == 1`. This leaves `check_prove` structural checks and `check_challenge` intact so `_claim_controls` passes `pair` (`[good, bad]`, exit 0) and `_challenge` (advisory exit 0, enforced exit 1), and then fails specifically on `missing = prove({"a": "active"}, {"a": "allow"}, [good], 1)` where all digests are rebound and only the negative case is omitted, producing `phase_tool.py: claim controls:` with `expected exit 1` and `got 0` for both providers in `SIDES`.

2. **C6 upgrade compatibility and refusal of locally edited companions** (`skills/commit-checks/references/upgrade-prior.json:224-226`, `reach_adopt.py` excerpt, `tests/test_reach_upgrade.py:19, 440-455`):
   - Adding `"skills/process-phase/templates/PROVE.md": ["707f337bfea44800c0ddc68fbfafc924618db402d7687b1201992f9071d8cbd7"]` supplies a single exact 64-hex SHA-256 digest for the unchanged historical `PROVE.md` template.
   - In `reach_adopt.py:matches_release` and `prepare`, an existing file at `dest` is accepted only if its bytes equal the current release source, `--previous-release`, or a SHA-256 listed under its exact relative key in `upgrade-prior.json`. Any local edit changes the digest and still triggers `ValueError(f"{dest} differs from release; preserve and reconcile the local file{hint}")`.
   - `tests/test_reach_upgrade.py:440-455` generalizes `test_upgrade_refuses_edited_verification_selection` into parametrized `test_upgrade_refuses_edited_companion` covering both `("dvt-milestone", "dvtm", SELECTION)` and `("dvt-phase", "dvtp", PROVE)`, passing `plugin=ROOT / "plugins" / new` so the `dvt-phase -> dvtp` case tests companion refusal (a 1-byte `b" "` append) rather than wrong-provider refusal, and asserts exit code 2, exact refusal text, unchanged snapshot, unchanged `HEAD`, and clean git status.

3. **Catalog provenance and both copied providers** (`tests/test_reach_upgrade.py:400-427`, `skills/commit-checks/references/upgrade-prior.json`, `plugins/dvtm/skills/commit-checks/references/upgrade-prior.json`, `plugins/dvtp/skills/commit-checks/references/upgrade-prior.json`, `plugins/dvtm/.claude-plugin/plugin.json:3`, `plugins/dvtp/.claude-plugin/plugin.json:3`, `devtools/PLUGIN_VERSION:1`, `tests/fixtures/plugin-parity/cells.json:365`, `devtools/plugin_parity.py:94`, `devtools/ci_local.sh:42-43`, `devtools/release_plugins.py:196-197`):
   - `test_upgrade_prior_catalog` derives expected digests from pinned commit SHAs in `SUPPORTED_RELEASES` via `git --no-replace-objects cat-file blob`, taking `PROVE` from `dvt-phase` at `plugins-v0.1.53` and `dvtp` at `plugins-v0.1.54` through `plugins-v0.2.0`, and requires exact dict equality (`==`) against `skills/commit-checks/references/upgrade-prior.json`, preventing unverified digests.
   - All three copies of `upgrade-prior.json` (source, `plugins/dvtm`, `plugins/dvtp`) share identical Git blob hashes (`0dd9141e..46dfdb6c`, mode `100644`), and `test_upgrade_prior_catalog` asserts byte equality for both `"dvtp"` and `"dvtm"`.
   - `devtools/PLUGIN_VERSION` and both `plugins/dvtm/.claude-plugin/plugin.json` and `plugins/dvtp/.claude-plugin/plugin.json` are bumped consistently from `0.2.28` to `0.2.29`.
   - `tests/fixtures/plugin-parity/cells.json:365` updates the shared `upgrade-prior.json` digest (`02d4edc5...`) across both providers, and `devtools/plugin_parity.py:94`, `devtools/ci_local.sh:42-43`, and `devtools/release_plugins.py:196-197` agree identically on the updated SHA-256 pins for `devtools/plugin_parity.py` (`d40ebad9...`) and `tests/fixtures/plugin-parity/cells.json` (`3f4084ce...`).
   - `.devtools/components/COMPONENTS.md:584, 597, 864` accurately document the catalog verification and gate pinning, and the 6 added `.devtools/reach-evidence.json` entries are well-formed JSON in sorted key order.

4. **Standing check (code fitted to its examples)**:
   - No new regexes, parsers, or string matchers were added to production code in this repair.
   - Checked test matchers introduced/changed in the diff:
     - `tests/test_plugin_parity.py:677`: exact literal function-header match `dispatch = "def check_claim_controls(pl: Planning, nn: str, methods: list, *, facts, retained, text, path) -> list:"` guarded by `assert original.count(dispatch) == 1`. Not a parser over general input; a mutation anchor that fails fast if the signature changes.
     - `tests/test_reach_upgrade.py:404`: `phase = "dvt-phase" if tag == "plugins-v0.1.53" else "dvtp"`. Maps the fixed 7-tag historical `SUPPORTED_RELEASES` table across the `0.1.53 -> 0.1.54` plugin rename, matching the adjacent existing `provider` mapping on line 403.
     - `tests/test_reach_upgrade.py:451`: substring check `f"{path} differs from release; preserve and reconcile the local file" in error`, matching the exact refusal message format emitted by `reach_adopt.py:prepare`.

### What I could not check

- The supplied packet truncated inside `.devtools/reach-evidence.json` (`<truncated 3169138 bytes>`), so full file contents for `devtools/plugin_parity.py`, `tests/fixtures/plugin-parity/cells.json`, `skills/commit-checks/references/upgrade-prior.json`, `skills/phase/process-phase/scripts/phase_tool.py` (including the body of `check_claim_controls`), `devtools/build_plugins.py`, and `.claude-plugin/marketplace.json` were not present.
- Because full file bytes and Git object history are not available and no execution tool is available in this review environment, I could not independently recompute the updated SHA-256 digests (`02d4edc5...`, `3f4084ce...`, `d40ebad9...`, or `707f337b...` from the 7 `SUPPORTED_RELEASES` commits), inspect the end of `_challenge` (e.g., restoration of `04-CONTEXT.md`), verify whether `.claude-plugin/marketplace.json` requires a version update, verify the 6 new `.devtools/reach-evidence.json` obligation keys against git history, or run the reported test suites (137, 66+4, and 60 cases).

VERDICT: APPROVE
