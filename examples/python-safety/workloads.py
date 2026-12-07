"""Run controlled deadline and retained-object examples for Python safety contracts."""

import argparse
from collections import deque
import json
import subprocess
import sys
import time
import tracemalloc

DEADLINE = 2
BATCH = 20
WARMUP = 2
OBSERVATIONS = 5


def child(code):
    started = time.monotonic()
    with subprocess.Popen([sys.executable, "-I", "-B", "-c", code],
                          stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                          stderr=subprocess.DEVNULL) as process:
        timed_out = False
        try:
            process.wait(timeout=DEADLINE)
        except subprocess.TimeoutExpired:
            timed_out = True
            process.kill()
            process.wait(timeout=DEADLINE)
    return {"timed_out": timed_out, "returncode": process.returncode,
            "elapsed_seconds": round(time.monotonic() - started, 6)}


def deadline():
    return {"deadline_seconds": DEADLINE, "normal": child("pass"),
            "stalled": child("import time; time.sleep(20)")}


def observe(registry):
    tracemalloc.start()
    try:
        for _ in range(WARMUP):
            registry.extend(bytearray(128) for _ in range(BATCH))
        baseline = tracemalloc.take_snapshot()
        counts, differences = [], []
        for _ in range(OBSERVATIONS):
            registry.extend(bytearray(128) for _ in range(BATCH))
            counts.append(len(registry))
            snapshot = tracemalloc.take_snapshot()
            differences.append(sum(row.size_diff for row in snapshot.compare_to(baseline, "filename")))
    finally:
        tracemalloc.stop()
    return {"retained": counts, "allocation_diff_bytes": differences}


def retention():
    return {"warmup_batches": WARMUP, "batch_size": BATCH,
            "growing": observe([]), "bounded": observe(deque(maxlen=BATCH))}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("workload", choices=["deadline", "retention"])
    args = parser.parse_args()
    print(json.dumps(deadline() if args.workload == "deadline" else retention(), sort_keys=True))


if __name__ == "__main__":
    main()
