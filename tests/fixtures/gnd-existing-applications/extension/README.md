# Replay the badge extension

Use a clean checkout on beast-3 with the [pinned GND](../../../../CONTRIBUTING.md) on PATH.
Read the selected plugin’s installed `gnd-existing-applications/SKILL.md` and
`gnd-application/SKILL.md` under `plugins/`. Follow the [approved cases](../../../../.planning/milestones/gnd-application-extension/notes/phase-2-spec.md)
on disposable copies. These are procedural skills. The operator runs the
commands offline without starting a client.

From the repository root, set `out` to a fresh external directory. Run once
with each plugin, reviewing the results separately.

```sh
out=$(mktemp -d)
DVT_GND_CAPTURE="$out" DVT_GND_PLUGIN=dvtp uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_gnd_existing_applications.py::test_installed_extension
DVT_GND_CAPTURE="$out" DVT_GND_PLUGIN=dvtm uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_gnd_existing_applications.py::test_installed_extension
```

The driver checks the installed bytes, freezes the original tree and replays
the [phase 1 cases](../../../../.planning/milestones/gnd-application-extension/notes/phase-1/README.md).
Only the roster adapter changes for the provider trial. The native population
has no shift roster, so the fixture roster supplies a Boolean for
`rostered(person)` with the String person bound. It cannot list all members.
The regression and U1 must be incomplete. Inspect the refusal reasons and writer counts.
The new-app check lists an otherwise empty directory containing only `.keep`.

For check-out, the reviewed preview digest binds exactly one addition
([check_out.json](check_out.json)) to the original model. Evolution runs in
a model-only workspace. Inspect the separate validation and four conformance
assertions on the actual application, the generated and authored file changes,
and the [caller](checkout.py) results. Check-out removes every matching Ada
entry and preserves Eve’s entry. The cases cover reordered facts, repeated
entries and YAML input. An absent entry denies check-out (exit 1). A missing
or corrupt population makes check-out unavailable (exit 2). Neither failure
publishes a population on stdout. The original CLI cases run again.

Keep the earlier extension milestone's recordings unchanged. Retain the new
`dvtp.json` and `dvtm.json` under
`.planning/milestones/gnd-application-adoption/notes/phase-2/extension/`.
Follow the [combined capture procedure](../library/README.md) for delivery.
Replay compares
both files with fresh executions, including the driver, installed skill digests,
commands, exits, inputs, streams and tree changes. Recapture after an input changes.

```sh
DVT_GND_REPLAY=required uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_gnd_application_adoption.py tests/test_gnd_existing_applications.py tests/test_gnd_application.py -q
```
