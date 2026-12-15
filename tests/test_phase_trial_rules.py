"""The installed checker judges trial and paid-launch observations with GND."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

import pytest


GND_REVISION = json.loads((Path(__file__).resolve().parents[1] / "devtools/toolchain.json").read_bytes())["gnd-revision"]
CHECKER = Path(__file__).resolve().parents[1] / "skills/components/scripts/rules_check.py"
needs_gnd = pytest.mark.skipif(not shutil.which("gnd"), reason="requires GND")


def check(root, facts, env=None):
    packet = root / "observations.json"
    packet.write_text(json.dumps({"facts": facts}))
    return subprocess.run([sys.executable, CHECKER, "check", "--trials", packet, "--format", "json"],
                          capture_output=True, text=True, env=env)


@needs_gnd
def test_paid_launch_reports_distinct_remedies_and_limits_the_override(tmp_path):
    launch = {"entry": "batch", "mode": "resume", "step": "implement"}
    facts = {"launch": [launch], "override": [{"entry": "batch", "mode": "start", "decision": "DEC-001"}],
             "known_decision": [{"decision": "DEC-001"}]}
    result = check(tmp_path, facts)
    assert result.returncode == 1, result.stderr
    findings = json.loads(result.stdout)["results"]
    assert {row["rule"] for row in findings} == {"rehearsal_receipt", "launch_step_authorized"}
    assert all(row["remedy"] and row["binding"] for row in findings)
    facts["override"][0]["mode"] = "resume"
    facts["launch_decision"] = [{"entry": "batch", "decision": "DEC-001"}]
    assert check(tmp_path, facts).returncode == 0
    # An override for a missing receipt cannot validate an incomplete receipt.
    facts["receipt"] = [{"entry": "batch", "receipt": "incomplete"}]
    result = check(tmp_path, facts)
    assert result.returncode == 1, result.stderr
    assert {row["rule"] for row in json.loads(result.stdout)["results"]} == {
        "rehearsal_request", "rehearsal_digest", "rehearsal_mode", "rehearsal_assets",
        "rehearsal_matching_receipt"}


@needs_gnd
def test_one_receipt_must_match_every_launch_attribute(tmp_path):
    entry = {"entry": "batch"}
    a = dict(entry, receipt="old")
    b = dict(entry, receipt="new")
    facts = {
        "launch": [dict(entry, mode="resume", step="verify")],
        "launch_request": [dict(entry, request="one")], "launch_digest": [dict(entry, digest="current")],
        "asset_minimum": [dict(entry, count=2)], "receipt": [a, b],
        "receipt_request": [dict(a, request="one"), dict(b, request="two")],
        "receipt_digest": [dict(a, digest="stale"), dict(b, digest="current")],
        "receipt_assets": [dict(a, count=2), dict(b, count=3)],
        "receipt_mode": [dict(a, mode="start"), dict(b, mode="resume")],
    }
    result = check(tmp_path, facts)
    assert result.returncode == 1, result.stderr
    assert [f["rule"] for f in json.loads(result.stdout)["results"]] == ["rehearsal_matching_receipt"]
    facts["receipt_request"][1]["request"] = "one"
    assert check(tmp_path, facts).returncode == 0


@needs_gnd
def test_prove_requires_the_cited_trial_to_be_closed_kept_and_answered(tmp_path):
    phase = [{"phase": "04"}]
    trial = [{"trial": "EXP-001"}]
    facts = {"prove_document": phase, "trial_home": phase, "trial_log": phase, "trial": trial,
             "trial_folder": trial, "trial_rerun": trial, "closed_trial": trial, "closable_trial": trial,
             "unchanged_conclusions": trial, "method_trial": [{"method": "read", "trial": "EXP-001"}],
             "method_inside_home": [{"method": "read"}], "answered_trial": [{"trial": "EXP-002"}]}
    result = check(tmp_path, facts)
    assert result.returncode == 1, result.stderr
    assert {row["rule"] for row in json.loads(result.stdout)["results"]} == {"method_held_trial"}
    facts.update(kept_trial=trial, answered_trial=trial)
    assert check(tmp_path, facts).returncode == 0


def test_trial_check_fails_closed_without_a_judge(tmp_path):
    result = check(tmp_path, {"launch": [{"entry": "batch", "mode": "resume", "step": "verify"}]},
                   env=dict(os.environ, PATH=str(tmp_path)))
    assert result.returncode == 2
    assert "install" in result.stderr and GND_REVISION[:8] in result.stderr


def test_trial_commands_share_the_configured_judge_argv(tmp_path):
    checker = tmp_path / CHECKER.name
    shutil.copyfile(CHECKER, checker)
    settings = checker.with_suffix(".settings.json")
    settings.write_text(json.dumps({"gnd_command": "configured-runner --tool 'trial judge'"}))
    runner = tmp_path / "configured-runner"
    runner.write_text("#!/bin/sh\nexit 97\n")
    runner.chmod(0o755)
    env = dict(os.environ, PATH=str(tmp_path))
    cmd = [sys.executable, checker, "--root", tmp_path, "trial-gnd"]
    result = subprocess.run(cmd, text=True, capture_output=True, env=env)
    assert result.returncode == 0, result.stderr
    assert json.loads(result.stdout) == {"command": ["configured-runner", "--tool", "trial judge"], "available": True}
    runner.unlink()
    assert not json.loads(subprocess.check_output(cmd, env=env))["available"]
    settings.write_text(json.dumps({"gnd_command": "'unterminated"}))
    assert subprocess.run(cmd, capture_output=True, env=env).returncode == 2


@needs_gnd
def test_trial_rules_reject_an_empty_or_unknown_population(tmp_path):
    for facts in ({}, {"unexpected": []}):
        result = check(tmp_path, facts)
        assert result.returncode == 2 and "population" in result.stderr
