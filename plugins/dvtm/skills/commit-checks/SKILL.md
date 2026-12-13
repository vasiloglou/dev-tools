---
name: commit-checks
description: Install and inspect a project's Git commit checks, or run them against the staged tree or a pull request's commits. Use on a project upgrade to inspect missing Python reachability checks, select entry points and run the adoption trial, or after cloning a project that takes the hook or when a commit reports a finding.
---

> **Installed from the `dvtm` plugin.** This copy is shared by every project, so the project's own files live in the project: its rules for these skills in `.devtools/project.md`, and each script's settings in `.devtools/<script>.settings.json` (the same keys a synced copy keeps beside the script; a missing file means the defaults). The scripts are under `${CLAUDE_PLUGIN_ROOT}/skills/` and are run from the project root. `${CLAUDE_PLUGIN_ROOT}` is the plugin's folder, two levels above this file (`<plugin>/skills/<skill>/SKILL.md`): Claude Code fills it in, Codex leaves it empty, so under Codex write that folder's path in its place. The planning folder is `.planning`.

# Commit checks

The hook checks the staged tree for code added without a component and runs the project's configured checks before Git creates the commit. The pull-request job checks each commit against its parent.

Run these commands from a project that synced the example configuration.

```sh
${CLAUDE_PLUGIN_ROOT}/bin/dvt-python .devtools/commit-checks/scripts/install.py
${CLAUDE_PLUGIN_ROOT}/bin/dvt-python .devtools/commit-checks/scripts/check.py --staged
${CLAUDE_PLUGIN_ROOT}/bin/dvt-python .devtools/commit-checks/scripts/check.py --range BASE..TIP
```

The examples run the installer during the first sync. A fresh clone needs the install command again because Git keeps the hooks path in the clone's local configuration. `handoff.py doctor` reports that condition. If the project already uses hooks, the installer leaves them in place and prints the command to call from its existing pre-commit hook. Propagate the command's exit status.

With an installed plugin, run its `skills/commit-checks/scripts/install.py --root PROJECT`. Commit the delivered `.devtools/commit-checks` directory, including its `plugin` folder. This gives fresh clones and the pull-request job the component and phase tools used for the commit. If the project already has hooks, follow the printed `--prepare-manual` command to deliver the tools and add the printed invocation to the executable pre-commit hook. Doctor reports when that exact line is present.

The installer reports GND readiness when a project requirement needs it. An unavailable required check refuses the commit until its equipment is ready.

## Check the GND pin in copied CI workflows

Doctor compares the installed local GND with the revision tested by the selected dev-tools release.
Open the PR workflow's actual GND install step and compare its commit with the tested revision.
Follow any reusable workflow to the install step. For a tag or expression, use the resolved commit
from the release configuration or Actions run before claiming a match.

For a workflow still managed by sync, run ordinary sync against that release and inspect its diff.
If sync refuses because the workflow has local edits, or you maintain the file manually, change
the GND reference in the existing install step to the tested commit. Preserve the project steps,
checkout and base-runner selection. Review the workflow diff and rerun the PR check.

## Reachability evidence

The range checker also judges cumulative reachability obligations when the merge base has `.devtools/reachability.json`. Projects can set a positive growth threshold, configure logical roots and choose a repository-relative evidence file. The default threshold is 30 added code lines per existing Python function. Deletions require base-revision investigation. The checker reports missing or stale rows and returns nonzero while preserving the existing per-commit checks. GND dead-code reports remain advisory. The first enabling PR runs the proposed policy as an adoption trial.

### Complete a plugin update for each project

After updating `dvtm` or `dvtp` in the harness, run `python3 <release>/skills/commit-checks/scripts/reach_upgrade.py post-upgrade --project .` from each project using the updated plugin. For a Python project running `enable` below, that command includes the same gate before it writes the upgrade.

The gate skips projects without the Git-local `devtools.usageBackfill` setting. When the owner opts in, require a closed UTC window, a private snapshot and digest receipt, and verified replay before reporting the project upgrade complete. Changed evidence gets a new version under the same configured path. Report missing sources, unsupported or unavailable rows, unknown counters and unassigned phases from the replay. A verified snapshot may still have incomplete coverage. [Opt-in settings and coverage](https://vasiloglou.github.io/dev-tools/token-accounting.html#post-upgrade).

### Upgrade an existing Python project

After updating the plugin, run its trusted `skills/commit-checks/scripts/reach_upgrade.py` from the project. In a sync installation use the script in the updated dev-tools checkout. A successful sync reports missing wiring even on a no-op. A shared plugin update takes effect for each repository when its project upgrade is invoked.

Before an upgrade, inspect the existing installation and retain a trusted copy
of its plugin root outside the project. Run an approved `enable` from the
selected provider. A switch from the bundled checker's provider requires
`--previous-release PATH` pointing to that exact old installation, including
its manifest. For ownership, `dvt-phase` means `dvtp` and `dvt-milestone`
means `dvtm`.

With the same provider, known release files can update without that option.
If a file differs, compare it with the trusted original. For an unrecognized
release, supply the original with `--previous-release PATH`. Preserve and
reconcile local edits separately. Never use the project's own bundle as the
reference. Inspect the committed result again. Keep the workflow's existing
reach gates and the project's capture choices.

1. Run `${CLAUDE_PLUGIN_ROOT}/bin/dvt-python <release>/skills/commit-checks/scripts/reach_upgrade.py inspect --project . --target origin/main`. Substitute the actual PR target or a full offline commit. Show the maintainer each selectable command, source directory, scope and both endpoint bindings.
2. Ask which roots to enable and whether to run the trial in this project's test environment. Run `${CLAUDE_PLUGIN_ROOT}/bin/dvt-python <release>/skills/commit-checks/scripts/reach_upgrade.py enable --project . --target origin/main --root COMMAND` after that choice. Repeat `--root` for additional commands. For manual selection use `--root logical=path.py:callable` or a trailing colon for a script. Omit roots for an existing policy. Use `--include-path PATH` for each additional uncommitted source or evidence file to include.
3. Report the proposed SHA, changed paths, obligation count and evidence status. Review and commit the reported project files through the usual workflow. A first adoption with missing receipts is advisory. On an enabled base, missing evidence exits 1. For an explicit deferral run `decline --project .`; use `reconsider --project .` to resume prompts. Preserve custom workflow and hook decisions.

Invoke enable with the project's test Python (for example, .venv/bin/python) and the pinned GND executable on PATH. The enable invocation authorizes the replay in that environment. For automation, inspect returns next_actions. Enable with no existing policy and no selection exits 3 and lists selectable commands. Malformed configuration exits 2.


## Standalone Python safety contracts

Run `python_contracts.py compare --repo PROJECT --target TARGET --head HEAD --python TEST_PYTHON` beside the delivered commit-checks scripts. A version 1 `.devtools/python-safety.json` lists contracts, each with its stable ID, owner, promise, pytest node, watched source paths, accepted input paths and required flag. Only protected-base policy is enforced. On first adoption the comparison reports a trial. Use `--inspect` to compute selection without executing target code. A prior JSON result is a hint; run the selected case for current evidence.

When the protected base has enabled Python safety policy, the range command runs the same verifier against committed PR bytes. Use `--safety-python` for the project's test interpreter. Preserve the workflow's protected base runner selection. A hostile product can impersonate test output in an unrestricted process, so the project's execution isolation defines that authority boundary.
