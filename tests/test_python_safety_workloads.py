"""Controls for deadline and retained-allocation examples."""
import json
from pathlib import Path
import subprocess
import sys

SCRIPT = Path(__file__).resolve().parents[1] / "examples/python-safety/workloads.py"


def workload(*args):
    result = subprocess.run([sys.executable, str(SCRIPT), *args], capture_output=True, text=True, timeout=10)
    assert result.returncode == 0, result.stdout + result.stderr
    return json.loads(result.stdout)


def test_trial_deadline_reaps_both_children():
    outcome = workload("deadline")
    assert outcome["deadline_seconds"] == 2
    assert outcome["normal"]["returncode"] == 0
    assert outcome["normal"]["timed_out"] is False
    assert outcome["stalled"]["timed_out"] is True
    assert outcome["stalled"]["returncode"] is not None


def test_trial_retention_detects_growing_registry():
    outcome = workload("retention")
    assert outcome["warmup_batches"] == 2
    assert outcome["batch_size"] == 20
    assert outcome["growing"]["retained"] == [60, 80, 100, 120, 140]
    assert outcome["bounded"]["retained"] == [20] * 5
    assert len(outcome["growing"]["allocation_diff_bytes"]) == 5
    assert isinstance(outcome["bounded"]["allocation_diff_bytes"][-1], int)
