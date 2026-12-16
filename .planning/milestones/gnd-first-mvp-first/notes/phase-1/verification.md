# Phase 1 verification · 2026-12-15

## Recovery of O1

See the [checkpoint](checkpoint.md) and [48 case IDs](red.ids). The unchanged selection ran in the disposable Python 3.11 environment on beast-3, with GND 0.7.4 and synth from the [baseline](baseline.md). The driver supplied the source, tests, examples, parity probe and documentation. The supervisor applied the measured patch bodies, rebuilt 0.2.46, updated the digest pins for the reviewed content and regenerated the index. No client was launched by the installed workflow tests.

At 19:55:35 Eastern the focused command exited 0 on both generated packages, about 21 minutes from the start of implementation. This is the first full recovery after the miss. No project adoption work preceded it.

```text
$ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k gnd_first_core
................................................                         [100%]
48 passed, 927 deselected in 367.78s (0:06:07)
```

For each package × workflow × client route, two T1 cases covered reordered and renamed edges. Both rejected export and accepted the necessary reader. Two T2 cases covered the selected inventory, proof, constraint and stale inputs. T3 changed the consequent, removed the rule and tested an unavailable judge and unusable reports. T4 held filtering after partial output, withheld permission on stale evidence, then observed both filenames followed by only the requested suffix. The forced filter failed the locked listing. The authority to proceed came from the test project's separate approval. The original 55 scanner and plan-rule cases exited 0 in 113.95 seconds. The 10 branch, trial and search cases exited 0 in 5.52 seconds.

## Paired delivery

Adding rule examples and user guidance changed the final packages after the first recovery. The staged product, tests, index and reachability evidence in the two clones gave tree `6da8106c3ffdb2ccb90bae86bf94caa889fc5845` before staging these notes. Tests exercise copies rendered from the source. Offline parity uses an isolated judge double. The core tests use real GND.

```text
$ bash devtools/ci_local.sh parity
plugin parity: 8 solo, 12 dual, 197 paths, 56 executable pairs, 0 skipped, sha256=f0f976b42f50df732a62ed0cae64b64166eb70eac2ae9c65ec627fc76133f77f
$ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugin_parity.py -k prerequisite --tb=short
1 passed, 284 deselected in 3.90s
```

Both exited 0. The mutation changed only dvtp to return success for a rejected edge. The probe refused it and accepted both restored copies. Both transitional maps remain empty.

## Component review and reachability

The initial strict change check exited 1 on seven descriptions. Reread and updated plugins.parity, plugins.release, components.rules, phase.state, subsystem.release, subsystem.rule_check and subsystem.phase_status. Changed comparisons with b1bc7e9a and origin/main then exited 0 with no outstanding items. Of the five capability suggestions, reuse components.rules bindings and phase.state plan order. Adapt phase.state’s existing plan identity for wave admission. Reject handoff.notes ignored-file discovery for release validation and components.index search input hashing for historical evidence. They neither verify a committed release nor bind a plan ruling. The optional project-wide rules check exited 2 because there is no project rules file. The shipped rule examples and staged component search are separate checks.

The first reachability comparison exited 1 with 18 missing dispositions. The [final comparison](reach-result.json) exited 0 on both the phase and cumulative bases after adding 18 rows to the project evidence. All were changed arms classified against the base. Each replay checked the configured build command at both ends. None established execution of the removed span, and the static results remain unproved. Use the installed, wave, estimate and release controls for behavior.

## Additional consumers

The first focused delivery run exited 1 with four failures out of 22. The two independent installation inventories lacked the new rule file. Each roadmap protocol had an obsolete suffix digest. Comparing each installed protocol against its predecessor showed the five added guidance lines in the roadmap suffix and an unchanged milestone suffix. The new milestone guidance precedes its pinned suffix. Keep both invocation contracts and add an assertion for each new command.

Only tests/test_plugins.py changed after the tree above. The revised candidate tree is `014228a0f8b154bd90fe4bfa894dc2e9d941b5b0` on both machines. The delivery selection exited 0 with 22 cases and 409 deselections in 8.67 seconds. Seven targeted planning and estimate cases exited 0 in 43.39 seconds. Thirteen release preflight cases exited 0 in 301.32 seconds. No release action was performed on this repository.

The measured implementation observations were 21 for the tests, 50 for the core, 28 for the installed probe and guidance, and 4 for the delivery expectations. The installed controller verified entry and completion in each case. A separate no-edit qualification had one observation. A fresh read of all five completed checks exited 0 with no trace issues. Private identifiers remain outside Git.
