# First supervised walk

The [owner gate](phase-1-gate.md) was committed at 21:10:57 EST on 2026-12-21.
Use that earlier event as an upper bound on elapsed time from implementation
entry. The [capture ruling](phase-1-capture.md) covers the development
session. No live Codex turn was used for this demonstration.

The unchanged providers at a1daff59 had no automatic first use. Under the
new installed fixtures the first two runs also exposed a test harness
problem. A child's traceback included a private path. The fixture now
propagates only the exception class or a public reason. On beast-3 at
21:15:36 EST, before controller edits, the selection below exited 1.

```sh
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_progress.py -k qualification
```

```text
12 failed, 148 deselected in 2.71s
```

The red controls and capture ruling were committed at 2614b5b8.
After adding the supervised path and rebuilding both providers, the
following first comparison exited 0 on beast-3 at 21:19:46 EST.

```sh
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_progress.py::test_qualification_reuse
```

```text
4 passed in 32.22s
```

The upper bound is 8 minutes 49 seconds against 60 minutes. Each story
started in a child process with an empty store and continued on a different
branch with its own one-turn ledger. The synthetic peer observed three launches
and three distinct sessions. Only the first thread lacked a write tool.
Both startup policies produced one no-edit measurement and two measured
work completions. This first control used the default 0.177.4 fixture
separately in each installation. The final control uses the 0.179.0 export
and changes provider between the two processes. Both use the installed
Desktop example. Neither checks live service availability.

## Model evidence

Run in the isolated entry snapshot of d8c9229b with GND 0.7.4. The
[recovery census](phase-1-model/model.recovery.json) names the controller,
the worker, the three test modules and the exact five top-level function
slices. The [verification](phase-1-model/recovery-results.json) checked
the census and prior vocabulary before adapting the two new decisions.

```sh
mkdir -p slices
python3 - <<'PY'
import ast, pathlib
file=pathlib.Path("skills/coders/scripts/usage_controller.py").read_text()
for fn in ast.parse(file).body:
 if isinstance(fn,ast.FunctionDef) and fn.name in {'drive','ledger','verified_thread','measured_turn','advance'}:
  pathlib.Path('slices/'+fn.name+'.py').write_text(ast.get_source_segment(file,fn)+'\n')
PY
gnd recovery inventory . --source skills/coders/scripts --source skills/milestone/process-roadmap/scripts --source slices --tests tests --out original.json
gnd recovery verify . model.recovery.json
for src in . qualification;do
gnd validate "$src/model.orm.yaml"
gnd verbalize model "$src/model.orm.yaml" > "$src/model.verbalization.txt"
gnd codegen "$src/model.orm.yaml" --out "$src/generated" > "$src/generated.log"
gnd conformance "$src/model.orm.yaml" "$src/generated" --format json > "$src/conformance.json"
head -c 280 "$src/conformance.json";echo
done
gnd diff model.orm.yaml qualification/model.orm.yaml --format json > delta.json
```

The prior and additive models each executed four conformance assertions.
The [delta](phase-1-model/delta.json) compares these isolated models.
This was first adoption of two new operations. The three protocol, route
and usage operations are unchanged. [Replay](phase-1-model/README.md)
exercises both positive and negative rules with the synthetic peer,
forces the bypass and restores the original. No GND process runs during
a supervised launch.
