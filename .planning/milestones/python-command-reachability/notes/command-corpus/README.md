# Console reachability corpus

Copy `project/` into a temporary Git repository and commit its contents. Run the reference launcher in that repository with `python -I reference.py <args>`. Run the command observation against that same committed tree with the scenario files under `scenarios/`. The reference launcher imports directly from the fixture’s source directory.

The cases and expected results are in [answers.json](answers.json). The phase tests also derive a renamed copy and exercise policy, environment and instrumentation controls. Source-sensitive phases extend this package with additional cases.

The `static` section of the answer key lists possible target witnesses for the named scenarios. It also names the import-only target and the observed but unresolved target. The wrapped and guarded-on cases list the required spans by role. The guarded-off case leaves the handler unseen and has no static handler witness.

With the project's pinned GND executable on `PATH`, run the [complete close replay](../replay-command-close.py) from dev-tools with Python 3.11. It reconstructs the Git fixture and both budget controls in temporary directories. Its JSON includes the actual and expected exit for each command, the working directory relative to the scratch directory, and all six command reports.
