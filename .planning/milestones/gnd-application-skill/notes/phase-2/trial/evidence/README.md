# Replay the badge trial

Start in the trial root, the directory containing `badge-plan.md`, `app/` and `evidence/`. The replay checks the installed GND source and revision before verification.

```sh
uv run --no-project --python 3.11 --with 'get-nick-done[synth] @ git+https://github.com/vasiloglou/gnd-public@391db8dea8f0fd488d1e07fce7fae34d3579bb52' python evidence/replay.py evidence/replayed

# Or, with that environment already active
python evidence/replay.py evidence/replayed
```

To replay elsewhere, copy those three inputs with hidden files intact and select a Python environment containing the distribution identified in `evidence/results/pin.stdout`. All application, fixture and evidence paths are relative to the trial tree. The replay creates fresh sibling directories named `generation` and `app` in temporary storage. The former regenerates the project and checks the manifest. The latter exercises the supplied application. Roster changes occur only in the temporary copy.

To exercise one decision directly, run the following from the trial root. Stdout publishes the entry on admission. Stderr carries the audit, including the raw GND report when the transition runs. Exit 0 means admitted, 1 denied and 2 unavailable. The caller can persist the published entry. Native input files are read-only.

```sh
(cd app && python -m service.badge --native fixtures/native.json --roster fixtures/on.json --person Ada)
```

To reproduce the independent capability trial, copy just `evidence/control/` outside any repository and run these commands from that copy with Python 3. They use only the standard library.

```sh
python -IS evaluate.py capabilities.json extension.json
python -IS evaluate.py capabilities.json membership.json
```

The first command exits 1 with U1 unresolved. The second exits 0 for a supported bound query. The evaluator compares each request's bindings and output against the same service declaration. The original texts are in `extension.md` and `contract.md`. The full replay runs both controls in a fresh directory before copying the badge application. Each command under `evidence/results/` has its argv, working directory, exit and both streams saved.

A malformed roster produces a bound lookup error. CLI usage errors produce an unavailable audit with the diagnostic `invalid_arguments`. Both exit 2 with empty stdout. Help exits 0 and prints the usage on stdout.

The six later
CLI controls inject a provider or factory at the same entry point. For completed
decisions, parse the entire stderr stream as one JSON audit. Its optional
`diagnostics` string contains incidental writes to either descriptor.
The interrupt control catches KeyboardInterrupt outside the CLI, writes
`interrupted` to the restored stderr and exits 130. The command arguments and
both streams for each added control are retained alongside the original results.
