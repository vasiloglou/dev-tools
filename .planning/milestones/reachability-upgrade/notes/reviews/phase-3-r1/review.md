# Review phase-3-r1: the diff from `24724f6` to the working tree

All 20 files in the brief match their SHA-256 values, so I reviewed the bytes the brief names. I edited nothing in the repository. I ran the focused tests and a few small scripts, all in temporary Git repositories.

## 1. Findings

**F1: sync keeps telling a fully adopted project to set up reachability.** `skills/commit-checks/scripts/reach_upgrade.py:307`, reached from `devtools/sync.py:483-495`.
- **What is wrong:** `advice` prints its message whenever the overall state is `partial` or `missing`. But in a milestone project the `phase` row is always `manual` by design ("milestone skill instructs begin and completion; procedural wiring", `reach_upgrade.py:254`). So the state can never become `ready`.
- **What the owner sees:** after a complete, committed adoption, every successful `sync.py apply` (no-op or not) still prints "Reachability partial. Inspect entry points with …". The only way to stop it is `decline`, and after a decline `enable` refuses ("project declined reachability; explicitly reconsider first"). That makes the next upgrade harder.
- **How to reproduce:**
  1. Make a project from `examples/milestone-project.devtools.toml` (with `after_apply = []`) and run `sync.py apply --as-is`.
  2. Run `python3 skills/commit-checks/scripts/reach_upgrade.py enable --project P --target <base> --root demo` and commit.
  3. Run sync apply again. It reports `applied: {"keep": 63}` and still prints "Reachability partial".
  4. `inspect` shows policy, verifier, worker, index and pr all `present`, and only `phase` `manual`.
- **Suggested fix:** base the advice on the same rows `inspect_proposal` requires (policy, worker, verifier, index, pr), not on the overall state.

**F2: an uncommitted edit to the component catalog blocks `enable` with a message that can never succeed.** `skills/commit-checks/scripts/reach_adopt.py:189`, reached from `enable` at line 310 (`publish(project, shadow, names, start)`).
- **What is wrong:**
  - The worktree files copied into the trial are only the control files and the `--include-path` files. Files under the docs directory (`docs/components/`) are not among them, so the trial regenerates the index from the committed `COMPONENTS.md`.
  - When the trial's results are written back, the preimage check compares the owner's dirty file with the blob at `start` and refuses.
- **What the owner sees:** the trial runs and prints "Trial inputs …", then the command exits 2 with "docs/components/COMPONENTS.md changed during preparation; retry with the current checkout". Retrying fails the same way every time. `COMPONENTS.md` is written by hand, so an edit in progress is a normal state. The spec lists "owner-edited work" as evidence to check.
- **How to reproduce:**
  1. Commit a project with `docs/components/COMPONENTS.md`.
  2. Edit one `does:` line without committing.
  3. Run `enable --target <base> --root demo`. It exits 2 and does so again on retry.
- **Workaround (tested):** adding `--include-path docs/components/COMPONENTS.md` makes it exit 0.
- **Suggested fix:** include dirty files under the docs directory automatically, or refuse before the trial and name the real fix.

**F3 (hardening): sync into a subdirectory of a Git repository prints an error on every apply.** `devtools/sync.py:483-492`.
- **What is wrong:** the check that HEAD exists passes in a subdirectory, but `inspect_project` requires `--project` to be the Git root.
- **What the owner sees:** every successful apply prints "Reachability inspection unavailable: upgrade refused: --project must name the Git root". The exit code stays 0.
- **How to reproduce:** in a repository with a subdirectory `sub/` that has its own `.devtools.toml`, run `sync.py apply --project <repo>/sub --source <dev-tools> --as-is`.

## 2. What I checked and found true

- **The focused tests:** `tests/test_reach_upgrade.py` ran 18 tests, all passed (22 s).
- **C1, the trial is real:** `enable` runs `reach_gate.run(shadow, "pr", target, tip)`. That uses the verifier installed at the trial tip for a first adoption and the one at the base once a policy is enabled. A trial with missing rows stays advisory: `ok` is true and the files are written. On an enabled base, missing evidence exits 1 with nothing written. A run with no obligations succeeds as an empty comparison.
- **C1, the PR job:** `test_shipped_pr_job_uses_enabled_base` runs the unchanged shell from the shipped workflow. After adoption it runs the base's `check.py` (the planted `HEAD_SENTINEL` in the head runner never fires). It fails without evidence and accepts with it. The template is byte-identical to `examples/components-check.yml`.
- **The proposed revision is fixed and repeatable:**
  - The trial commit takes its author and committer dates from its parent, so running it again gives the same tree.
  - The trial objects are copied into the project without a ref. `git gc` can prune them after its expiry; that is a note, not a finding.
  - The real index, HEAD and unrelated files are unchanged: the test checks `write-tree` and HEAD, and I re-ran it.
- **Staging conflicts:** a file both staged and changed again in the worktree is refused. A staged deletion with the file still on disk is also caught. Overlaying a directory is refused. A gitignored `--include-path` gets a clear refusal, exit 2.
- **Linked worktree:** `enable` run from a `git worktree add` checkout exits 0.
- **Base verifier check:** the files checked are exactly those `pinned_verifier` copies. The verifier files are unchanged since `plugins-v0.1.46`, and `upgrade-prior.json` lists the 0.1.46 hashes for `install.py`, `reach_gate.py` and both plugins' `plugin.json`. So upgrading from the last tagged release is not refused. One latent risk: the next release that changes `reach_evidence.py` or `check.py` must add the old hashes, or every enabled project will need `--previous-release`. I could not reproduce that today.
- **Sync:** dry-run and exit codes are unchanged, because the advice runs only on the final `return 0` path. A project without a Git repository is skipped.
- **Standing check (code fitted to its examples):**
  - The new code adds no regular expression or text parsing of structured input. All `-z` outputs are split on NUL, and pathspecs use `:(literal)`.
  - The adjacent settings name `*.settings.json` matches `components_index.py:153`.
  - `workflow.split("        run: |\n")` exists only in a test.
  - I tried COMPONENTS.md with a changed `does:` line (F2), a gitignored include path, and a linked worktree.

## 3. What I could not check

- **The GitHub `pull_request` event path** for the target (`GITHUB_EVENT_PATH`): I read it only; there was no event to run it with.
- **GND on a fresh machine without it installed:** the trial here used the local environment's GND.
- **Windows, Git LFS or line-ending filters in the temporary clone:** it does not copy the project's `.git/config` or `info/exclude`. I did not exercise this.

VERDICT: CHANGES_REQUESTED
