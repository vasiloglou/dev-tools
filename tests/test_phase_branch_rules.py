"""The phase branch checker judges the observed branch and its own phase together."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

import pytest


GND_REVISION = json.loads((Path(__file__).resolve().parents[1] / "devtools/toolchain.json").read_bytes())["gnd-revision"]
CHECKER = Path(__file__).resolve().parents[1] / "skills/components/scripts/rules_check.py"


def check(root, facts, env=None):
    packet = root / "branches.json"
    packet.write_text(json.dumps({"facts": facts}))
    return subprocess.run([sys.executable, CHECKER, "check", "--branches", packet, "--format", "json"],
                          capture_output=True, text=True, env=env)


@pytest.mark.skipif(not shutil.which("gnd"), reason="requires GND")
def test_phase_and_trial_registrations_cover_only_the_same_phase_and_branch(tmp_path):
    scan = {"phase": "05"}
    cited = {"phase": "05", "branch": "topic/a,b"}
    trial = {"phase": "05", "branch": "trial/05/001"}
    facts = {"branch_scan": [scan], "phase_work_branch": [cited, trial],
             "phase_registered_branch": [dict(cited, phase="06")],
             "phase_trial_branch": [trial, dict(cited, phase="04")]}
    result = check(tmp_path, facts)
    assert result.returncode == 1, result.stderr
    finding, = json.loads(result.stdout)["results"]
    assert finding["rule"] == "phase_work_branch_registered"
    assert finding["binding"] == {"$phase": "05", "$branch": "topic/a,b"} and "branch --register" in finding["remedy"]
    facts["phase_registered_branch"].append(cited)
    assert check(tmp_path, facts).returncode == 0
    facts["phase_work_branch"] = []
    assert check(tmp_path, facts).returncode == 0
    facts["branch_scan"] = []
    result = check(tmp_path, facts)
    assert result.returncode == 2 and "complete branch scan" in result.stderr


def test_explicit_branch_check_requires_a_judge_even_for_an_empty_scan(tmp_path):
    result = check(tmp_path, {"branch_scan": [{"phase": "05"}], "phase_work_branch": [],
                              "phase_registered_branch": [], "phase_trial_branch": []},
                   env=dict(os.environ, PATH=str(tmp_path)))
    assert result.returncode == 2 and "install" in result.stderr and GND_REVISION[:8] in result.stderr
