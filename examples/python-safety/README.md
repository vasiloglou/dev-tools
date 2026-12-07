# Reproduce the local Python safety pilot

From the dev-tools checkout, run the comparison with the exact interpreter that has pytest. This creates disposable Git repositories and never fetches project code from a remote.

```sh
uv run --offline --no-project --python 3.13 --with pytest python examples/python-safety/pilot.py --repo .
```

The developer checkout keeps its production state. The script clones its committed revision into a disposable project, and it creates a separate minimal adopter. Each pair compares the disabled and enabled policy against the same product edit. The first invocation pair for each selection is reported separately. The no-selection pair runs first in each project, so the first two-case pair can reuse warmed caches. Five subsequent pairs determine the median added time. The script does not flush the operating-system caches.

The controlled outcomes support narrow claims. A seeded failure exits 0 in the first adoption trial with a recorded violation, and exits 1 when the same contract is already required. The deadline example checks a normal child and a stalled child under a separate 10-second watchdog. Use the recipe for a direct child that starts no descendants. For a process tree, use a supervisor that can terminate and reap the full workload. The retention example measures the size of the observed registry and reports process-wide Python allocation deltas as context. The delta includes the measurement machinery and can rise even when the registry size stays flat. Hidden references outside the registry require a workload-specific measurement. Tailor both workloads to the adopter’s actual public behaviour before applying their thresholds.

For the phase-to-phase scenario from a fresh clone, run:

```sh
uv run --offline --no-project --python 3.13 --with pytest python -m pytest tests/test_python_safety_workflow.py::test_workflow_recovers_after_rename_without_believing_candidate_report -q
```
