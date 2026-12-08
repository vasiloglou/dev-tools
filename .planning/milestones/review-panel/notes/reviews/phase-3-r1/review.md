# Review: `panel_policy` and coordinator-backed gate evidence

I reviewed the diff only. I had no checkout or test output, so `pr_view`, `load_settings`, `SETTINGS_FILE`, `checkout_root`, `PanelCoordinator.transaction` and the rest of `freeze_panel_packet` are unseen.

## Blockers

### 1. `required` fails open, and its trust root sits in the checkout being gated

**Sequence:** this is the diff's own `test_required_panel_dedup_refuses_legacy_review`.
1. Set `.devtools/review_tool.settings.json` to `{"panel_policy":"required"}`.
2. Write a fabricated legacy `run.json`/`review.md` (`record_clean_fixture_review`).
3. `check --dedup` exits 1.
4. `config.unlink()`.
5. `check --dedup` exits 0.

The same downgrade happens in these cases:
- The file is edited to `legacy`.
- Work runs in a linked worktree where an untracked settings file is absent.
- `pl.root` differs from `checkout_root()`, so `phase_tool` and the CLI read different files.

`panel_coordinator.database` and `witness` come from that same file. Unless the coordinator authenticates rounds independently of those paths (not shown), a driver can point the gate at a store it wrote itself.

**Consequence:** the gated party can turn the policy off or choose its own evidence store. The returned `audit` digest does not record which evidence kind satisfied it, so nothing downstream can tell.

**Minimal correction:**
- Read the policy and coordinator identity from somewhere the driver does not write, such as operator-level settings or the settings blob at the audited `base` commit.
- Return the evidence kind, `round_id` and packet digest from `audit_check`.
- Replace the final `== 0` assertion with a legacy-only test that never had `required` set.

### 2. The `required` path has no producer and no positive proof

**Sequence:**
1. Under `required`, `dedup-audit` returns `run = [... "panel-prepare" ...]`, which only prints a digest.
2. `audit_check` then demands `review/panel-round.json`.
3. Nothing in the diff writes that file or opens a round; the test hand-writes it with `round_id: "absent"`.
4. That test's settings have no `panel_coordinator`, so the second refusal probably comes from the unconfigured coordinator, not the round lookup.

**Consequence:** enabling `required` makes the dedup gate unpassable with shipped tooling. It also blocks `run`, `status`, `post` and `_watch` for every other caller, with no replacement.

**Minimal correction:**
- Add or document the step that creates the round and writes the binding.
- Add one end-to-end positive test against the fixture coordinator: audit, prepare, round, binding, `check --dedup == 0`, then mutate the packet and expect 1.
- Assert refusal reasons, not just exit codes.

### 3. `pr["base"]` is now load-bearing but proven only by monkeypatch

**Sequence:** `cmd_brief --pr` now indexes `current_pr["base"]` on the legacy path too. `freeze_panel_packet` and `panel_caller_packet` also index `base`/`url` and require `pr["base"]` to equal a pinned commit OID. `pr_view` is not touched by the diff.

**Consequence:**
- If the real `pr_view` omits `base`, every `brief --pr` raises `KeyError`.
- If it returns a branch name, every PR packet is permanently `stale_subject`.

**Minimal correction:** show, or add, `baseRefOid` mapped to `base` in `pr_view`. Add a test that runs the real `pr_view` parser over a recorded `gh pr view --json` payload.

### 4. The `skills/review-panel` path change is incomplete either way

**Sequence:** `build_plugins.py` and both example configs now point at `skills/review-panel`. The diff contains no directory move and no regenerated `plugins/dvtm` or `plugins/dvtp`, which the new test executes.

**Consequence:**
- If the directory was not moved, the build and sync sources are dangling.
- If it was moved, downstream `.devtools.toml` files that still say `skills/milestone/review-panel` break on the next sync.
- The plugin test targets may also be stale or absent.

**Minimal correction:** include the move and rebuilt plugins in the change. Keep the old source path as an alias, or ship a migration note with a sync-time error naming the new path.

## Read-only dispatch: unproven

- **`panel-gate`:** it is described as a read, but it enters `coordinator.transaction()`. Confirm that this does not rewrite state or the witness.
- **`panel-prepare`:** it is described as "without dispatch". Confirm that `freeze_panel_packet(root, out, …)` writes nothing under `out`. For PR subjects it also makes a live `gh` call.

## Non-blocking

- **Unresolved root:** `panel_caller_packet` compares `out.resolve()` against an unresolved `root`. A symlinked checkout path, such as `/var` → `/private/var` on macOS, gives a false `unsafe_input`. Resolve `root` first.
- **Uncaught `Stop`:** `load_runtime_settings(pl.root)` sits outside the `try` in `audit_check`, and `Stop` is not in `cmd_dedup_audit`'s except tuple. An invalid settings file gives a traceback, not `AUDIT_FAILED`.
- **Exit-code assertions:** `returncode == 2` is also argparse's usage code, so `run review --dry-run` and `post review` prove nothing specific. Assert on stderr.
- **Missing positive control:** the checkout-binding test never shows that the unmodified packet succeeds, and `authorization_invalid` has several causes.
- **Loop variable:** the `freeze_panel_packet` loop no longer defines `key`. Confirm that the unseen loop body does not use it.
- **Caller-chosen inputs:** `--driver` and `--purpose` are self-declared. `audit_check` ignores `completed` and `roster_size`, so the "panel" gate is one seat's answer.
- **Settings replacement:** the project file replaces the script-adjacent settings instead of merging. A file containing only `panel_policy` drops reviewer, model, timeout and coordinator settings.
- **Git version:** `rev-parse --end-of-options` needs git 2.30 or later; older versions refuse every `--base` and `--ref`.
- **Phase subjects:** without `--ref`, a phase subject always reports `stale_subject`, which is misleading.
- **Base churn:** binding the PR base tip invalidates evidence on every base-branch push.

## Evidence

Everything here is local fixture proof:
- The coordinator is a fixture.
- `pr_view` and `run_gh` are monkeypatched.
- The "remote" refs are local `update-ref` branches.
- No test run output was supplied.

There is no live-provider proof for `gh` field shapes, real coordinator rounds or actual reviewer seats.

VERDICT: CHANGES_REQUESTED
