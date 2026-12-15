# Replay library renewal

Run from the dev-tools root on beast-3 with the GND installation from
[CONTRIBUTING.md](../../../../../CONTRIBUTING.md) on `PATH`. The driver checks
the tool environment's distribution URL and Git revision
`391db8dea8f0fd488d1e07fce7fae34d3579bb52`. The ordinary gate needs no export.

```sh
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_gnd_application_adoption.py -q
```

For a full JSON capture, specify an unused absolute file outside the checkout.
Its parent must exist. Run the entire file in one pytest process. For example,

```sh
out=$(mktemp -d)
DVT_ADOPTION_EXPORT="$out/library.json" uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_gnd_application_adoption.py -q --junitxml="$out/library.xml"
```

Require exit 0 and compare JUnit case names with the 73 names in
[case-results.json](case-results.json). Require zero skips, failures or errors.
The JSON includes inputs, before and after triples (exit, stdout, stderr),
actual transition requests and reports, effective renewal rows, population
reports, file inventories, refusals and applied results. The export checks
the case list and refuses to replace an existing file. Keep JUnit alongside
it for the independent execution outcomes.

## What was frozen

[The original](../../../../../tests/fixtures/gnd-existing-applications/library/original/)
is the entire standalone application. [baseline.json](baseline.json) binds
each source, test and document to its bytes and records the six observations
from `afreeze2`. The scope is the original tree excluding interpreter caches.
The captured modes reflect the original private umask. Across checkouts
compare SHA-256, type and owner execute bit. Inside each trial compare all
mode bits, hashes and paths, including empty directories and the loan input.

The driver first runs `python -I -S -B tests/test_library.py` with an empty
`PATH` in a disposable copy. It repeats the six public commands there with
`python -S -B -E src/library.py renew loan.json` or `summary`. The approved
answers live outside the copy. The independent tests and original source
have no GND dependency. Missing or failing required tests stop the replay.

## Static evidence

In a separate fresh copy of the original the driver runs

```sh
gnd recovery inventory . --source src --tests tests --docs docs --out recovery-inventory.json
```

It compares the inventory with [the report](recovery/model.recovery.json),
normalizing only the diagnostic repository root to `.`. The report preserves
all five census entries and eight evidence IDs. Copy the three files from
[recovery](recovery/) directly into that same disposable root. Remove the
transient inventory after comparison. From there run

```sh
gnd recovery verify . model.recovery.json --model model.orm.yaml --verbalization model.verbalization.txt
```

The [model](recovery/model.orm.yaml) and [complete rendering](recovery/model.verbalization.txt)
are bound by the report. The rendering came from the pin's
`gnd.model_verbalization.render_model_verbalization`. Static verification
checks file bytes, locators, the census, verbalization and five modeled
elements. This pin maps objects, facts, roles and constraints. The operation
and its precondition are part of the model bytes and rendering. Runtime
checks below test their meaning.

The four lines of `src/renewal.py` directly give the branch and messages.
`ev-renew-function` and `ev-library-test-test` cite the function and the
two Boolean pairs for each outcome. The report keeps interpreting the string
as a loan ID, representing currency by a positive row and representing success
as a per-call fact as three proposed, deontic interpretations. No persistent
state or global uniqueness is inferred. The pin treats `type()` in the CLI
as a dynamic construct. Its frontier entry remains in the census. Its
digest, L4 and the host tests cover validation separately. Summary, parsing,
formatting and filesystem preservation stay outside the model.

| ID | Original evidence | Binding and observation |
|---|---|---|
| L1 | `renew` line 4 and `LibraryTest.test_renewal` | False overdue supplies `current(loan)`. Both reservation values yield one accepted `renew_loan` effect for the bound ID and exit 0. |
| L2 | `renew` lines 2–3 and the same test | True overdue supplies an empty declared current relation. The failed `current_only` precondition yields exit 1, `denied overdue` on stdout and no published renewal. |
| L3 | `src/summary.py` and `LibraryTest.test_summary` | Unchanged summary prints `L7 reserved` and exits 0 even when renewal is unavailable. |
| L4 | `src/library.py` and `LibraryTest.test_invalid` | Missing overdue exits 2 with only `invalid loan` on stderr. |
| L5 | Frozen inventory and `LibraryTest.check_cli` | Input, tests, documentation and summary retain bytes, type and mode. Only the renewal module and new subtree may differ. |

## Application replay

After recovery succeeds, the driver copies the [adapter and model](../../../../../tests/fixtures/gnd-existing-applications/library/adoption/)
into a third copy. The model must match the recovered bytes. In the new
`renewal_gnd/` directory the driver runs

```sh
gnd validate model.orm.yaml --format json
gnd codegen model.orm.yaml --out generated
gnd conformance model.orm.yaml generated --format json
```

The generated project is temporary. All four conformance assertions must
run without findings. The adapter calls the pinned library directly. Its
only input mapping is the loan ID and the explicit Boolean overdue flag.
The model alone decides renewal. Reservation stays independent.

With the tool's Python the driver runs `python -B -E src/library.py renew loan.json`
and the summary command from the candidate root. For each valid renewal it
also observes `library.main` with a wrapper that forwards the actual
`gnd.api.transition` call. Each L7 and L8 row binds the operation, loan ID,
model and operation digests. The pin computes a hypothetical post even on
denial. Only an accepted post supplies an effect. For a denial the effective
population is the unchanged input. In a separate directory per case the
driver checks that population against the copied model with

```sh
gnd verify model.orm.yaml population.json --no-extraction --format json
```

The loan facts are native, so there is no document extraction or Python
predicate provider. Population verification checks declared facts. The
transition checks eligibility. The public CLI and inventory checks show the
observable effect. An unconditional model in an isolated copy flips an
overdue denial to approval. A missing model or a mismatched request digest
gives exit 2, empty stdout and `renewal unavailable` on stderr.

The application rehearsal checks fresh target and candidate inventories
against the verified copies before either copy operation. Refusals watch
both copy calls and compare the whole target afterward. Success replays the
six commands on the applied tree. This local experiment covers disposable
copies only. It makes no live adoption or installed workflow claim.

## Observation history

The supervisor relayed each run separately. Probe failures exposed captured
stdout through the relay. The probes are absent from the gate.

| Key | Pytest exit | Observation |
|---|---|---|
| `ared1` | 1 | Independent host tests exited 0. Without a model the original still printed `renewed L7` and exited 0 where the control required 2. |
| `afreeze2` | 1 | Six cases matched. Captured the final baseline after allowing the host tests to inherit isolated Python mode. The missing-model control still failed. |
| `ainventory3`, `awords4` | 1 each | Captured the pinned inventory and deterministic rendering separately. |
| `averify5` | 0 | Seven tests. Static recovery exited 0. The stale source and missing report exited 3 and 66. |
| `aprobe6` | 1 | Captured real validation, generation, conformance and transition fields including the hypothetical post. |
| `acompare7`, `aall8`, `aguard9` | 0 each | 19, 28 and 30 tests respectively as controls were added. |
| `aexport10` | 1 | All 30 test bodies succeeded. A temporary teardown probe read the out-of-tree export and deliberately failed to relay the selected fields in [case-results.json](case-results.json). |
| `afinal11` | 0 | All 30 tests ran with the probes removed. |
| `aexport12` | 0 | A temporary export check compared fresh recovery, controls, requirements, adapter hash, CLI outcomes, transitions and effects with the retained selection. All 30 tests ran. |

The retained selection omits machine paths, repeated digests and most
report detail. It is a capture from the export probe. The ordinary gate
recomputes its results on new copies.

## Gemini repair controls

The [pre-repair run](review-controls.md) reproduced all three findings. The repaired gate checks report content and identity, observed requirement coverage and the fresh destination before invoking either copy. The contrary control edits parsed YAML. The checker control injects a stale digest at the actual transition boundary. The first repaired run executed 73 cases. A subsequent assertion requiring a nonempty verdict list caused 61 setup errors. The pin emits an empty list on acceptance. After correcting the assertion, all 73 cases ran again with no skips. Compare [executed IDs](executed.txt) with the retained results.
