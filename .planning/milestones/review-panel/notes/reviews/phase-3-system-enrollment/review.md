# Review: system registry enrollment and read-only coordinator transactions in `review_tool.py`

I reviewed the diff only; nothing was run, and I could not see `checkout_root`, `Stop`/`PanelRefusal`, the rest of `transaction()`, `main`, or the plugin copies.

## Blockers

### 1. No account can both pass `protected_panel_state` and write coordinator state
- **Sequence:** An admin enrolls a checkout and the workflow account runs any command that reaches a non-read-only `coordinator.transaction()`. The guard only passes if the lock, database and witness are not writable by the current euid, so `self.lock.open("r+b")` and `mode=rw` must then fail. If the coordinator account runs the tool instead, it owns the files, so the guard returns False. Root always fails too, because `/` is owned by uid 0.
- **First-time setup:** `initialize=True` needs the three files absent, but the guard needs them present.
- **Consequence:** Only the two readers switched to `read_only=True` can work on an enrolled checkout. Every end-to-end test hides this by stubbing `protected_panel_state` to `True` over workflow-owned state.
- **Minimal correction:** Name the writer entry point that bypasses this guard and test it. Otherwise apply the guard only to read-only commands and give the coordinator account an explicit, separately checked write path.

### 2. Enrollment lookup fails open on Git older than 2.31
- **Sequence:** `/usr/bin/git` is older than 2.31 (Ubuntu 20.04 ships 2.25). `rev-parse` does not know `--path-format=absolute`, echoes it, prints a relative `.git`, and exits 0. The code resolves that garbage string, finds no registry match and returns `None`.
- **Consequence:** A checkout enrolled by its common Git directory is silently treated as unenrolled and falls back to project settings.
- **Minimal correction:** Require the output to be a single absolute path and raise `Stop` otherwise.

### 3. The common-dir key is derived from workflow-writable metadata
- **Sequence:** The checkout is enrolled by common dir, the only form the fixtures use. A workflow writer runs `mv .git .git-real; echo 'gitdir: .git-real' > .git`, or writes `.git/commondir`. Git now reports a different common dir, so there is no match.
- **Consequence:** The checkout drops to project policy, the same downgrade `test_required_panel_dedup_refuses_legacy_review` asserts is impossible. This is not a regression, since `git config --unset` did it before, but the root-owned registry does not close it.
- **Minimal correction:** Treat only path or ancestor keys as authoritative for the checkout. Accept a common-dir match only for linked worktrees whose gitfile target is verified. Add a test for the relocation.

### 4. Existing `devtools.reviewPanel` pins are silently ignored
- **Sequence:** A deployment pinned through local Git config upgrades, and `/etc/devtools/review-panels.json` does not exist. `read_panel_registry` returns `{}` and the pin is never read.
- **Consequence:** A checkout that was operator-required reverts to project or legacy policy with no diagnostic.
- **Minimal correction:** If the local key is present and no registry entry matches, raise `Stop` with a migration message. The "forged" test still passes because a registry entry matches there.

### 5. Plugin copies are not in the diff but are still tested
- **Sequence:** `test_panel_caller_gate_binds_brief_checkout_driver_and_purpose` runs `plugins/dvtm` and `plugins/dvtp` copies of `review_tool.py`. The fixture no longer writes the Git-config pin, and stubbing `read_panel_registry` does nothing to a copy that lacks it.
- **Consequence:** Either those targets fail `panel-prepare`, or the shipped plugins still honor the workflow-writable pin.
- **Minimal correction:** Include the regenerated copies, or show the sync step and its check.

## Confirm before merge
- **Silent discard in read-only mode:** `if not read_only and panel_json(state) != previous` drops any mutation made by `panel_gate_evidence` or `current_panel_report`. If either ever marks consumption or expiry, that is lost. Raise `PanelRefusal` when a read-only state differs from `previous`.
- **Exception type:** `load_runtime_settings` now raises `PanelRefusal`. Confirm that callers which only handle `Stop` still exit with code 2.

## Non-blocking
- **Registry keys:** They are matched as raw strings, so `/tmp/repo` on macOS (really `/private/tmp/repo`) or a trailing slash silently fails to enroll. Reject non-canonical keys.
- **Git invocation:** A missing `/usr/bin/git` raises an uncaught `FileNotFoundError`. Disabling global and system config also drops `safe.directory`, so checkouts owned by another uid hit `Stop`.
- **Unenrolled hosts:** Ancestor checks on `/` and `/etc` run before the file is found absent, so a host with unusual ownership there gets a hard `Stop` on every command.
- **Uncaught error:** `NotImplementedError` from `os.access(effective_ids=True)` is not caught in `read_panel_registry`.
- **Test fixture:** `inject_operator_fixture` is a silent no-op if the marker is missing; assert that the replacement happened.
- **Lost coverage:** The linked-worktree refusal is no longer exercised against a plugin helper.

## Evidence
- **Fixture proof only:** Hash-pinned settings loading, lookup by common dir across a linked worktree, and the two negative guards are covered by local fixtures.
- **Not proven:** Nothing exercises a real root-owned `/etc` registry, a positive `protected_panel_state`, cross-account `mode=ro` with `LOCK_SH`, or a live provider.
- **Entry point:** The `runpy` bootstrap calls `main` directly and skips the `__main__` block.

VERDICT: CHANGES_REQUESTED
