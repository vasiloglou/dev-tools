# Review: operator-pinned review-panel policy (`review_tool.py`, `phase_tool.py`, tests)

I reviewed the diff only and ran nothing. The change fails closed in most paths, but the trust anchor it introduces is not a real boundary, so I am requesting changes.

## Blockers

**B1. The operator pin lives inside the checkout it is meant to constrain.**
`load_runtime_settings` rejects a settings file or coordinator state under `root` as untrusted, yet reads the pin from `root/.git/config` (or the shared common dir).
- **Sequence (downgrade):** in an enrolled checkout, run `git config --local --unset-all devtools.reviewPanel` and ensure `.devtools/review_tool.settings.json` is absent or `legacy`. The lookup returns 1, the code falls through to legacy settings, and `run`, `post`, `status` and the `run.json`/`review.md` dedup path all work again.
- **Sequence (repoint):** write a `required` settings file and a self-made coordinator under `/tmp`, then set the pin to that path and hash. Every check passes, and `panel-gate` reports `project_panel` evidence from state the caller authored.
- **Consequence:** anyone who can write the working tree can remove or replace the "required" policy. The only trace is `evidence.kind == "legacy"` in the dedup result, and nothing in this diff rejects that.
- **Minimal correction:** read the pin from a location the checkout's writer cannot modify, such as system/global Git config keyed by the absolute common dir, or an operator-owned path outside any checkout. Add a regression test that unsetting or rewriting the local key does not re-enable `run` or change the coordinator.
- **Alternative:** if deployment guarantees `.git/config` is read-only to the agent, state that in the docstring and test it; I can't see that guarantee here.

**B2. `panel-gate` emits gate evidence with no operator pin.**
- **Sequence:** with no pin, set project settings to `panel_policy: legacy` plus a `panel_coordinator` at any absolute path, including inside the checkout. `cmd_panel_caller` never checks the policy or where the settings came from, so `panel-gate` exits 0.
- **Consequence:** the output is byte-for-byte the same shape as operator-anchored evidence, so a consumer cannot tell them apart.
- **Minimal correction:** refuse `panel-gate` unless the settings came from the pin (have `load_runtime_settings` mark this), or emit the provenance in the JSON.

**B3. Pin lookup is skipped when `root/.git` does not exist.**
- **Sequence:** if `checkout_root()` or `pl.root` can be a subdirectory of a repository (a monorepo project), `(root / ".git").exists()` is false. The pin is never read and policy silently becomes legacy. I can't see `checkout_root()`, so this is conditional on it not always returning the Git toplevel.
- **Minimal correction:** ask Git (`rev-parse --is-inside-work-tree`) instead of probing for `.git`, and add a subdirectory test.

## Should fix

- **`--ref` does not prove a ref exists.** `rev-parse --verify <name>^{commit}` also resolves describe-style names, and `refs/x-0-g<abbrev>` matches the regex. Any local commit can therefore satisfy the PR and phase `stale_subject` checks. Use `git show-ref --verify` (exact ref) instead.
- **Dedup uses one seat's answer.** `audit_check` parses only the gate seat's answer and ignores `completed` and `roster_size`. Unless `panel_gate_evidence` already refuses incomplete rounds (not visible), a round where only that seat answered passes as `project_panel`. Require the quorum and record both counts in `evidence`.
- **Result shape is inconsistent.** Legacy results gain an `evidence` key, while the empty-inventory return has none. Check any stored receipts that compare this dict.
- **Two different `packet_sha256` values.** The `dedup-audit` output and `panel-round.json` use the same name for different digests; rename one.
- **Git version.** `rev-parse --end-of-options` needs Git 2.30 or later; on older Git every `--base` brief fails. State the minimum version.
- **Wider refusal than before.** `status` is now refused under `required`, and `_watch` now depends on settings, so a legacy round in flight when the pin is added cannot be inspected or posted.

## Fixture proof versus live proof

- **Proven locally, if the tests pass:**
  - Packet, checkout-root, driver and purpose binding.
  - Coordinator database and witness bytes unchanged across one success and three refusals.
  - Legacy commands refused under a pin, including from a linked worktree.
  - Pin hash mismatch refused.
- **Not proven:** every seat answer comes from `overrides`, and authorization is `owner_ruling="local test authorization"`. No live provider dispatch is exercised.
- **PR path is mocked.** The "remote" PR test monkeypatches `run_gh` and uses local `update-ref` refs. Real `baseRefOid` behaviour is untested: if GitHub's value lags the base branch tip, no local ref matches and every PR prepare refuses.
- **No production path.** Nothing in the diff takes a caller from `panel-prepare` to an authorized round and `panel-round.json`; the test writes that file by hand. Required mode is therefore enforce-only as shown.

## Cannot confirm from this artifact

- **Plugin copies.** Tests execute `plugins/dvtm` and `plugins/dvtp` copies of `review_tool.py`, and `phase_tool.py` loads `SCRIPT_DIR/review_tool.py`. None of these appear in the diff; if they are tracked, they are stale and the new tests fail.
- **Directory move.** `skills/review-panel` is referenced, but no rename appears in the diff.
- **Other commands.** The command table is truncated, so I can't tell whether any other legacy command lacks `require_legacy_review`.
- **`freeze_panel_packet` loop.** The rewritten loop drops `key`; confirm nothing below it still uses that name.

VERDICT: CHANGES_REQUESTED
