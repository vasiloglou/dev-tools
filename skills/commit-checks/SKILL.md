---
name: commit-checks
description: Install and inspect a project's Git commit checks, or run them against the staged tree or a pull request's commits. Use after cloning a project that takes the hook or when a commit reports a finding.
---

# Commit checks

The hook checks the staged tree for code added without a component and runs the project's configured checks before Git creates the commit. The pull-request job checks each commit against its parent.

Run these commands from a project that synced the example configuration.

```sh
python3 .devtools/commit-checks/scripts/install.py
python3 .devtools/commit-checks/scripts/check.py --staged
python3 .devtools/commit-checks/scripts/check.py --range BASE..TIP
```

The examples run the installer during the first sync. A fresh clone needs the install command again because Git keeps the hooks path in the clone's local configuration. `handoff.py doctor` reports that condition. If the project already uses hooks, the installer leaves them in place and prints the command to call from its existing pre-commit hook. Propagate the command's exit status.

With an installed plugin, run its `skills/commit-checks/scripts/install.py --root PROJECT`. It copies the hook and scripts into `PROJECT/.devtools/commit-checks`. Keep those files with the project for other clones. The installer reports GND readiness when a project requirement needs it. An unavailable required check refuses the commit until its equipment is ready.
