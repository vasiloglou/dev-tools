---
name: commit-checks
description: Install and inspect a project's Git commit checks, or run them against the staged tree or a pull request's commits. Use after cloning a project that takes the hook or when a commit reports a finding.
---

> **Installed from the `dvt-milestone` plugin.** This copy is shared by every project, so the project's own files live in the project: its rules for these skills in `.devtools/project.md`, and each script's settings in `.devtools/<script>.settings.json` (the same keys a synced copy keeps beside the script; a missing file means the defaults). The scripts are under `${CLAUDE_PLUGIN_ROOT}/skills/` and are run from the project root. `${CLAUDE_PLUGIN_ROOT}` is the plugin's folder, two levels above this file (`<plugin>/skills/<skill>/SKILL.md`): Claude Code fills it in, Codex leaves it empty, so under Codex write that folder's path in its place. The planning folder is `.planning`.

# Commit checks

The hook checks the staged tree for code added without a component and runs the project's configured checks before Git creates the commit. The pull-request job checks each commit against its parent.

Run these commands from a project that synced the example configuration.

```sh
python3 .devtools/commit-checks/scripts/install.py
python3 .devtools/commit-checks/scripts/check.py --staged
python3 .devtools/commit-checks/scripts/check.py --range BASE..TIP
```

The examples run the installer during the first sync. A fresh clone needs the install command again because Git keeps the hooks path in the clone's local configuration. `handoff.py doctor` reports that condition. If the project already uses hooks, the installer leaves them in place and prints the command to call from its existing pre-commit hook. Propagate the command's exit status.

With an installed plugin, run its `skills/commit-checks/scripts/install.py --root PROJECT`. Commit the delivered `.devtools/commit-checks` directory, including its `plugin` folder. This gives fresh clones and the pull-request job the component and phase tools used for the commit. If the project already has hooks, follow the printed `--prepare-manual` command to deliver the tools and add the printed invocation to the executable pre-commit hook. Doctor reports when that exact line is present.

The installer reports GND readiness when a project requirement needs it. An unavailable required check refuses the commit until its equipment is ready.

## Reachability evidence

The range checker also judges cumulative reachability obligations when the merge base has `.devtools/reachability.json`. Projects can set a positive growth threshold, configure logical roots and choose a repository-relative evidence file. The default threshold is 30 added code lines per existing Python function. Deletions require base-revision investigation. The checker reports missing or stale rows and returns nonzero while preserving the existing per-commit checks. GND dead-code reports remain advisory. The first enabling PR runs the proposed policy as an adoption trial.
