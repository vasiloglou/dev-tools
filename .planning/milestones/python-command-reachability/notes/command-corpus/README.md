# Console reachability corpus

Copy `project/` into a temporary Git repository and commit its contents. Run the reference launcher in that repository with `python -I reference.py <args>`. Run the command observation against that same committed tree with the scenario files under `scenarios/`. The reference launcher imports directly from the fixture’s source directory.

The cases and expected results are in [answers.json](answers.json). The phase tests also derive a renamed copy and exercise policy, environment and instrumentation controls. Source-sensitive phases extend this package with additional cases.
