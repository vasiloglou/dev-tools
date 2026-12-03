I checked the packet's SHA-256 against the brief's value (`af7b4136…5fa68`) and it matches. The `packet_sha256` below is the value written inside the packet itself.

The new `schedule` at `src/widget/jobs.py:5` (candidate `e553d7c`) is a duplicate of the existing `enqueue` at line 1. Both functions append an item to the list only when it isn't already there.

```json
{
  "packet_sha256": "06cfcab00d19194bc7ed5dae4654df334d2b62ae0cb84c25607d5627485ab8f6",
  "rows": [
    {
      "id": "0f17cbc043d6c90ad18d",
      "verdict": "duplicate",
      "counterpart": {"path": "src/widget/jobs.py", "line": 1},
      "search": "Read src/widget/jobs.py at candidate e553d7ceaa55e31a46558f54e400826739474633 and listed every file under src/widget (only __init__.py and jobs.py). Ran git grep in src for 'def enqueue', 'def schedule' and 'queue.append': the only append-if-absent logic is enqueue (line 1) and the new schedule (line 5). The component index (COMPONENTS.md, graph.md, modules/_root.md) has no entries, so it names no canonical queue component.",
      "reason": "schedule(queue, item) does exactly what the existing enqueue(queue, item) at src/widget/jobs.py:1 does: same parameters, the same membership test 'if item not in queue', the same side effect queue.append(item), and both return None. Only the name differs. The new function does nothing enqueue doesn't already do, so it competes with enqueue instead of reusing it."
    }
  ]
}
```
