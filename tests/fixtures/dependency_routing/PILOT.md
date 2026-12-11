# Revision routing pilot

From the repository root, set `PYTHONPATH=tests` for the driver and import
`Pilot` and `Refusal` from `dependency_routing_pilot`. Keep one pilot per
trial in the driver process. Call it serially and keep it running across
worker restarts.

The driver supplies a trusted artifact root and a map from contract names
to declarations with `producer`, `component` and `consumers`. The driver
resolves producer and consumer IDs from the authenticated worker session.
When starting a worker, bind an assignment ID to its worker, component and
contract. Retire that ID with `active=False` and create a new ID on restart
or reassignment. An active assignment for a declared consumer is eligible
even without a component edge.

Pass the component index's inner `facts` mapping to `suggest(contract, facts)`.
It returns worker IDs from active assignments whose components call or run
the producer component. To add a candidate, the driver repeats the binding
with `confirmed=True`. A suggestion leaves authority unchanged.

Supply the observed producer, a globally unique event ID, the previous
SHA-256 (or `None` initially), the root-relative path and the expected SHA-256
to `publish`. Give each publication its own regular file and preserve it at that
path. Digests identify revisions within each contract. The driver commits the
publication before calling `steer(notice)` once per eligible assignment.
The flat notice is a detached JSON-compatible dict. The adapter can serialize
it and send it to the session for `assignment` using existing steering.
Return from steering or raise on a known transport failure. The tuple returned
by `publish` lists assignment IDs whose callback raised. An exact publication
retry yields an empty tuple and sends nothing.

Use `receive` to validate an acknowledgement against that assignment and the
original notice. Duplicate and delayed acknowledgements for the same active
assignment are harmless. Immediately before dependent work, call `verify`
for the active assignment, even if steering was dropped or no acknowledgement
arrived. The worker uses the returned bytes and reports the digest it actually
used. Before taking the dependent result, call `integrate` with that reported
digest. If a successor was published, verify and do the affected work again
before integrating. A failed authority or artifact check raises `Refusal`.

## Lost notice and resumed worker

Run this example with `PYTHONPATH=tests` from the repository root. It uses
the same artifact files as the R1 `latest` replay.

```python
from hashlib import sha256
from pathlib import Path

from dependency_routing_pilot import Pilot

root = Path("tests/fixtures/dependency_routing")
pilot = Pilot(root, {
    "output": {"producer": "writer", "component": "shared", "consumers": ["reader"]},
})
pilot.assign("reader-1", "reader", "parser", "output")
sent = []
first = sha256((root / "output/v1.json").read_bytes()).hexdigest()
pilot.publish("writer", "output", "p1", None, "output/v1.json", first, sent.append)
assert pilot.verify("reader-1", "reader")[1] == first  # No receipt yet.

latest = (root / "output/v2.json").read_bytes()
second = sha256(latest).hexdigest()
pilot.publish("writer", "output", "p2", first, "output/v2.json", second, lambda notice: None)
pilot.receive("reader-1", "reader", sent[0])  # The older notice arrives late.

pilot.assign("reader-1", "reader", "parser", "output", active=False)
pilot.assign("reader-2", "reader", "parser", "output")  # Claude Code or Codex.
raw, digest = pilot.verify("reader-2", "reader")
assert (raw, digest) == (latest, second)
pilot.integrate("reader-2", "reader", sha256(raw).hexdigest())
```
